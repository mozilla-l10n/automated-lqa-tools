#!/usr/bin/env python3
"""Turn a category of open findings into Pontoon suggestions.

Three steps, each a subcommand, run in order:

``prepare``
    Copies the localized files holding a category's open findings into
    ``work/suggestions/<project>/<locale>/<category>/files/`` and writes
    ``worklist.json`` next to them. Edits happen on those copies, never on
    the clone: ``run.py`` reads the clone exactly as it is on disk, so an
    edited clone would make the next run close findings as fixed before
    anybody in Pontoon had accepted anything.

``include``
    Adds a string with no finding to the worklist, with the reason a person
    gave for fixing it anyway -- typically the same defect spotted in a
    neighbour the reviewer missed. Without it, ``diff`` refuses the edit.

``note``
    Records the comment posted on a string's suggestion, telling the reviewer
    why it was made (`pontoon_comment`).

``diff``
    Compares the copies with the clone and lists every string that changed,
    with the finding it addresses. Fails on an edit that does not parse,
    that changes placeholders or markup, or that touches a string with no
    finding in the worklist and no ``include``.

``upload``
    Sends each changed resource to Pontoon's ``upload/suggestions`` endpoint
    as a partial file holding only the changed strings, so nothing else in
    the file can be re-suggested from a clone that is behind Pontoon. Before
    that, each string's current approved translation is fetched and compared
    with the clone: a string that has moved in Pontoon since the clone was
    pulled is left out, because the suggestion would be built on text that
    is no longer there. Without ``--submit`` this is a dry run that writes
    the partial files and calls nothing but the read-only API.

    A string with no approved translation, in a locale Pontoon pretranslates,
    holds a pretranslation: it goes to ``upload/pretranslations`` instead,
    and replaces it (see `pretranslated_in`).

Suggestions are authored by the owner of the token, need translator rights
for the locale, and land unreviewed: nothing is approved or rejected.
Replacing a pretranslation rejects the old one, and the new one reaches the
repository without waiting for a review, as the old one did. The account has
to be in Pontoon's ``pretranslators`` group for that; without it the upload is
a 403.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from collections import Counter
from dataclasses import replace
from fnmatch import fnmatch
from json import dumps
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import config  # noqa: E402
import local_secrets  # noqa: E402
import findings as findings_mod  # noqa: E402
import layout  # noqa: E402
import parse  # noqa: E402
import tracker  # noqa: E402

from moz.l10n.formats import Format  # noqa: E402
from moz.l10n.formats.fluent import fluent_serialize_message  # noqa: E402
from moz.l10n.formats.mf2 import mf2_serialize_message  # noqa: E402
from moz.l10n.message import message_from_json  # noqa: E402
from moz.l10n.model import (  # noqa: E402
    CatchallKey,
    Entry,
    Expression,
    Markup,
    PatternMessage,
    VariableRef,
)
from moz.l10n.resource import parse_resource, serialize_resource  # noqa: E402

DEFAULT_SERVER = "https://pontoon.mozilla.org"
# Pontoon throttles per user: 30 uploads a minute and 180 an hour, 60 comments
# a minute and 600 an hour (`*_burst` / `*_sustained` in
# pontoon/settings/base.py, the defaults production runs). Nothing is paced for
# that: a refusal is a 429 with Retry-After, and `_post` waits that long and
# sends the same thing again. A 429 means nothing was stored, so a second send
# cannot duplicate anything.
# Throttled sends of one file before it is given up as `NOT STORED`, and the
# longest single wait honoured: four of these fit inside the job's timeout.
UPLOAD_THROTTLE_RETRIES = 4
UPLOAD_THROTTLE_MAX_WAIT = 900
# Seconds before each new try of a read Pontoon answered with a 5xx.
READ_ERROR_WAITS = (5, 15, 30)
# The same for an upload of suggestions, and for a 409: Pontoon's answer when a
# concurrent upload, review or sync got in the way, deadlocks included. Sending
# the same file again is safe: the import is one transaction, and a text it did
# store comes back as `unchanged`. Never for a comment, which would be posted
# twice.
UPLOAD_ERROR_WAITS = (10, 30, 60)
# Strings compared with Pontoon at once before an upload; reads only.
VERIFY_WORKERS = 4
# Pontoon lists at most 100 failed and 100 undefined keys per response, so a
# larger upload could reject strings it never names. Kept at that size, every
# refusal is listed and `refused` can answer for each string.
UPLOAD_MAX_STRINGS = 100
# What `pontoon_current` says of a string that is untranslated, only has
# suggestions, or is pretranslated: Pontoon's API does not tell them apart.
NO_APPROVED = "no approved translation in Pontoon"


# Shown to the model as JSON escapes: raw, they are invisible in the prompt
# and the model is told to write them back the same way.
_INVISIBLE = {
    " ": "\\u00a0", " ": "\\u202f", " ": "\\u2009",
    "​": "\\u200b", "‌": "\\u200c", "‍": "\\u200d",
    "‎": "\\u200e", "‏": "\\u200f", "⁠": "\\u2060",
}


def shown(value) -> str:
    """``value`` as JSON for a prompt, invisible characters escaped."""
    text = json.dumps(value, ensure_ascii=False, indent=1)
    for char, escape in _INVISIBLE.items():
        text = text.replace(char, escape)
    return text


# --- paths -------------------------------------------------------------------

def work_dir(project, locale: str, category: str) -> str:
    return os.path.join(
        config.REPO_ROOT, "work", "suggestions", project.name, locale, category
    )


def _localized_resolver(project, trees, l10n_dir: str):
    """Reference path -> clone-relative path of the localized file holding it."""
    def resolve(rel: str) -> str:
        if project.data.get("layout", "mirrored") == "mirrored":
            return os.path.relpath(os.path.join(trees.root, rel), l10n_dir)
        return trees.locale_paths.get(rel, rel)
    return resolve


def _load_worklist(wdir: str) -> dict:
    path = os.path.join(wdir, "worklist.json")
    if not os.path.exists(path):
        sys.exit(f"no worklist at {path}: run `prepare` first")
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


# --- Pontoon's view of a string ------------------------------------------------
#
# A port of pontoon/base/simple_preview.py, which is what the API returns as
# a translation's `preview` in the user translations feed. Applying the same function to the clone's message
# is what makes "has Pontoon moved on?" an exact comparison: Pontoon keeps
# Android escapes such as `‌` as written, which no flattening of ours
# would reproduce.

def _simple_pattern(msg):
    if isinstance(msg, list):
        return msg
    if isinstance(msg, PatternMessage):
        return msg.pattern
    return next(
        pattern
        for keys, pattern in msg.variants.items()
        if all(isinstance(key, CatchallKey) for key in keys)
    )


def _preview_part(part) -> str:
    if isinstance(part, str):
        return part
    if isinstance(ps := part.attributes.get("source", None), str):
        return ps
    if isinstance(part, Expression):
        if part.function == "html" and isinstance(part.arg, str):
            return part.arg
        if part.function == "entity" and isinstance(part.arg, VariableRef):
            return part.arg.name
    elif part.kind in ("open", "standalone"):
        res = "<" + part.name
        for name, val in part.options.items():
            valstr = dumps(val) if isinstance(val, str) else "$" + val.name
            res += f" {name}={valstr}"
        return res + (">" if part.kind == "open" else " />")
    elif part.kind == "close" and not part.options:
        return f"</{part.name}>"
    return mf2_serialize_message(PatternMessage([part]))


def pontoon_preview(fmt, entry) -> str:
    if fmt == Format.fluent:
        msg = entry.value
        if msg.is_empty():
            msg = next(
                (entry.properties[n] for n in sorted(entry.properties or {})
                 if not entry.properties[n].is_empty()),
                msg,
            )
        return fluent_serialize_message(PatternMessage(_simple_pattern(msg)))
    return "".join(_preview_part(p) for p in _simple_pattern(entry.value))


def full_preview(fmt, entry) -> str:
    """Every part of the message: the value, then each attribute as `.name = …`.

    `pontoon_preview` is what Pontoon shows and returns, and for a Fluent
    message with attributes that is one part only -- the value, or failing
    that the first attribute by name. A fix to any other part looks like no
    change at all in it: `genai-menu-ask-smart-window` read `F` → `F` (its
    access key) for a fix to `.label`, and the upload dropped it as already
    in Pontoon. This is the form to show a change in and to tell one from
    none; other formats have no attributes, and it equals the preview.
    """
    if fmt != Format.fluent or not entry.properties:
        return pontoon_preview(fmt, entry)

    def simple(msg) -> str:
        return fluent_serialize_message(PatternMessage(_simple_pattern(msg)))

    parts = [] if entry.value.is_empty() else [simple(entry.value)]
    parts += [f".{name} = {simple(entry.properties[name])}"
              for name in sorted(entry.properties)]
    return "\n".join(parts)


# Characters that render as nothing in any script. An edit that only adds
# or removes these looks like no change at all to a Pontoon reviewer: zh-TW
# rejected the removal of a U+200B from 透明度 with "no difference from
# approved string?". ZWNJ is not here on purpose: it changes how Persian is
# shaped, and fa reviewers approved every edit to it.
UNSEEN = frozenset("\u200b\u2060\ufeff\u00ad")


def unseen_only(before: str, after: str) -> bool:
    """Do ``before`` and ``after`` differ only in `UNSEEN` characters?"""
    def shown(s):
        return "".join(ch for ch in s if ch not in UNSEEN)
    return before != after and shown(before) == shown(after)


def full_preview_of_feed(row: dict) -> str | None:
    """`full_preview` of a translation in the user translations feed.

    The feed carries the whole message as moz-l10n JSON (``value`` and
    ``properties``); ``None`` for a row without attributes, where its
    ``preview`` already is the whole thing.
    """
    if row.get("format") != "fluent" or not row.get("properties"):
        return None
    entry = SimpleNamespace(
        value=message_from_json(row.get("value") or []),
        properties={n: message_from_json(p) for n, p in row["properties"].items()},
    )
    return full_preview(Format.fluent, entry)


def check_against_pontoon(change: dict, current: str) -> str:
    """Why ``change`` must not be sent, given Pontoon's ``current`` text; "" if it may.

    ``current`` is Pontoon's simple rendering, all its entities endpoint
    returns, so it can only speak for the part of the message that rendering
    shows. Where the edit is elsewhere -- an attribute behind the one Pontoon
    shows -- whether Pontoon already has it cannot be told from here, and the
    suggestion is sent: an identical upload comes back ``unchanged``.
    """
    visible = change["new"] != change["old"]
    if visible and current == change["new"]:
        return "Pontoon already has this translation"
    if current != change["old"]:
        return f"Pontoon has moved on: {current}"
    return ""


def _placeables(entry) -> Counter:
    """Every placeholder and markup element in a message, as Pontoon shows it.

    A typography fix moves spaces and punctuation around these; it never
    adds, drops or rewrites one. Counted, not listed: reordering them is a
    legitimate edit in a right-to-left or verb-final language.

    Options are compared by name, not position: their order means nothing
    in Fluent or MF2, and moz.l10n's Fluent serializer writes named
    arguments sorted. Keyed on the written order, every edited string with
    `DATETIME($date, year: …, month: …)` read back from its work copy as a
    changed placeholder, and refused its whole locale.
    """
    out: Counter = Counter()
    messages = [entry.value, *(entry.properties or {}).values()]
    for msg in messages:
        patterns = [msg] if isinstance(msg, list) else (
            [msg.pattern] if isinstance(msg, PatternMessage)
            else list(msg.variants.values())
        )
        for pattern in patterns:
            for part in pattern:
                if isinstance(part, (Expression, Markup)):
                    part = replace(
                        part,
                        options=dict(sorted(part.options.items())),
                        attributes=dict(sorted(part.attributes.items())),
                    )
                    out[_preview_part(part)] += 1
    return out


# --- reading files -----------------------------------------------------------

def _entries(path: str):
    """``{key: entry}`` for one resource, ``key`` being Pontoon's entity key."""
    res = parse_resource(path)
    out = {}
    for section in res.sections:
        # Pontoon does not import Android's sectioned entries (string arrays).
        if res.format == Format.android and section.id:
            continue
        for entry in section.entries:
            if isinstance(entry, Entry):
                out[tuple(section.id) + tuple(entry.id)] = entry
    return res, out


def _finding_key(project, rel: str, key: tuple) -> tuple[str, str]:
    """The ``(file, string_id)`` a finding uses for Pontoon key ``key``."""
    if project.data.get("layout") == "xliff":
        return ("/".join(key[:-1]), key[-1])
    return (rel, ".".join(key))


def changes(project, worklist: dict, l10n_dir: str) -> tuple[list[dict], list[str]]:
    """Every string edited in the work copies, and every reason to refuse them."""
    wdir = worklist["_dir"]
    by_key = {(w["file"], w["string_id"]): w for w in worklist["findings"]}
    extras = {(x["file"], x["string_id"]) for x in worklist.get("extras", [])}
    out, errors = [], []
    for localized, rels in sorted(worklist["files"].items()):
        orig_path = os.path.join(l10n_dir, localized)
        edit_path = os.path.join(wdir, "files", localized)
        try:
            res, edited = _entries(edit_path)
        except Exception as exc:  # noqa: BLE001 - reported, not raised
            errors.append(f"{localized}: edited copy does not parse: {exc}")
            continue
        _, original = _entries(orig_path)
        for key, entry in edited.items():
            before = original.get(key)
            if before is None:
                errors.append(f"{localized}: {'.'.join(key)} is not in the clone")
                continue
            if before.value == entry.value and before.properties == entry.properties:
                continue
            # For XLIFF one localized file holds many reference groups; for
            # every other layout it holds exactly one.
            rel = rels[0] if len(rels) == 1 else "/".join(key[:-1])
            fkey = _finding_key(project, rel, key)
            work = by_key.get(fkey)
            change = {
                "localized": localized,
                "file": fkey[0],
                "string_id": fkey[1],
                "key": list(key),
                "format": res.format.name,
                "old": pontoon_preview(res.format, before),
                "new": pontoon_preview(res.format, entry),
                "full_old": full_preview(res.format, before),
                "full_new": full_preview(res.format, entry),
                "fids": [w["fid"] for w in worklist["findings"] if (w["file"], w["string_id"]) == fkey],
            }
            if work is None and fkey not in extras:
                errors.append(
                    f"{fkey[1]}: edited, but no finding in the worklist asks for it "
                    "(use `include` if a person wants it fixed anyway)"
                )
            if _placeables(before) != _placeables(entry):
                errors.append(
                    f"{fkey[1]}: placeholders or markup changed "
                    f"({dict(_placeables(before))} -> {dict(_placeables(entry))})"
                )
            out.append(change)
    return out, errors


# --- prepare -----------------------------------------------------------------

def _refuse_readonly(project, locale: str) -> None:
    if project.pontoon_readonly(locale):
        sys.exit(f"{locale} is read-only in Pontoon for {project.name} "
                 f"(pontoon.readonly_locales in {project.name}/config.yaml); "
                 "nothing can be suggested")


def cmd_prepare(args) -> int:
    project = config.load(args.project)
    _refuse_readonly(project, args.locale)
    category = args.category.upper()
    if category not in findings_mod.CATEGORIES:
        sys.exit(f"unknown category {category!r}; one of {', '.join(findings_mod.CATEGORIES)}")
    wdir = work_dir(project, args.locale, category)
    if os.path.exists(wdir):
        if not args.reset:
            sys.exit(f"{wdir} exists and may hold edits; pass --reset to start over")
        shutil.rmtree(wdir)

    source_dir = args.source_dir or args.l10n_dir
    trees = layout.load(project, args.locale, args.l10n_dir, source_dir)
    picked = [
        f for f in findings_mod.load(project, args.locale)
        if f.category == category and f.status in findings_mod.OPEN_STATUSES
    ]
    # Already asked about, or waiting on a reviewer: not again. A string
    # suggested once for another finding is fine (`tracker.blocked`).
    _, recorded = tracker.open_for(project, args.locale)
    held = [f for f in picked
            if tracker.blocked(recorded["suggestions"], f.key, [f.fid])]
    already = sorted({f.string_id for f in held})
    picked = [f for f in picked if f not in held]

    work, files, missing = [], {}, []
    localized_of = _localized_resolver(project, trees, args.l10n_dir)
    for f in sorted(picked, key=lambda f: (f.file, f.string_id)):
        msg = trees.l10n.get(f.key)
        if msg is None:
            missing.append(f"{f.string_id} ({f.file})")
            continue
        src = trees.source.get(f.key)
        localized = localized_of(f.file)
        files.setdefault(localized, [])
        if f.file not in files[localized]:
            files[localized].append(f.file)
        work.append({
            "fid": f.fid,
            "check": f.check,
            "status": f.status,
            "impact": f.impact,
            "file": f.file,
            "string_id": f.string_id,
            "localized": localized,
            "summary": f.summary,
            "rationale": f.rationale,
            "current": f.current,
            "suggest": f.suggest,
            "source": src.text() if src else "",
            "translation": msg.text(),
            "line": msg.line,
            # The string moved since the finding was raised: the defect may
            # be gone, or the quote may no longer match. Read it again.
            "moved": bool(f.string_hash) and f.string_hash != msg.hash(),
        })

    os.makedirs(os.path.join(wdir, "files"), exist_ok=True)
    for localized in files:
        dest = os.path.join(wdir, "files", localized)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copyfile(os.path.join(args.l10n_dir, localized), dest)
    with open(os.path.join(wdir, "worklist.json"), "w", encoding="utf-8") as fh:
        json.dump({
            "project": project.name,
            "locale": args.locale,
            "category": category,
            "category_name": findings_mod.CATEGORIES[category],
            "l10n_dir": os.path.abspath(args.l10n_dir),
            "prepared": datetime.date.today().isoformat(),
            "source_dir": os.path.abspath(source_dir),
            "files": files,
            "findings": work,
            "extras": [],
        }, fh, ensure_ascii=False, indent=1)

    print(f"{len(work)} open {category} findings in {len(files)} files -> {wdir}")
    moved = sum(w["moved"] for w in work)
    if moved:
        print(f"  {moved} on strings that moved since the finding was raised")
    if missing:
        print(f"  {len(missing)} skipped, not in the clone: {', '.join(missing)}")
    if already:
        print(f"  {len(already)} skipped, already suggested "
              f"({os.path.relpath(tracker.path(project, args.locale))}): {', '.join(already)}")
    return 0


# --- include -----------------------------------------------------------------

def cmd_include(args) -> int:
    project = config.load(args.project)
    wdir = work_dir(project, args.locale, args.category.upper())
    worklist = _load_worklist(wdir)
    worklist.setdefault("extras", [])
    if not args.reason.strip():
        sys.exit("--reason is required: say why a string with no finding is being fixed")
    l10n_dir = worklist["l10n_dir"]
    trees = layout.load(project, args.locale, l10n_dir, worklist.get("source_dir") or l10n_dir)
    key = (args.file, args.string_id)
    if args.file is None:
        matches = [k for k in trees.l10n if k[1] == args.string_id]
        if len(matches) != 1:
            sys.exit(f"{args.string_id}: {len(matches)} matches in the clone; pass --file")
        key = matches[0]
    msg = trees.l10n.get(key)
    if msg is None:
        sys.exit(f"{args.string_id} is not in {args.file or 'the clone'}")
    if any((w["file"], w["string_id"]) == key for w in worklist["findings"]):
        sys.exit(f"{args.string_id} already has a finding in the worklist")
    if any((x["file"], x["string_id"]) == key for x in worklist["extras"]):
        print(f"{args.string_id} is already included")
        return 0
    why = tracker.blocked(tracker.open_for(project, args.locale)[1]["suggestions"], key, [])
    if why:
        sys.exit(f"{args.string_id}: {why} "
                 f"(recorded in {tracker.path(project, args.locale)})")

    localized = _localized_resolver(project, trees, l10n_dir)(key[0])
    if localized not in worklist["files"]:
        dest = os.path.join(wdir, "files", localized)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copyfile(os.path.join(l10n_dir, localized), dest)
        worklist["files"][localized] = []
    if key[0] not in worklist["files"][localized]:
        worklist["files"][localized].append(key[0])
    src = trees.source.get(key)
    worklist["extras"].append({
        "file": key[0], "string_id": key[1], "localized": localized,
        "reason": args.reason.strip(),
        "source": src.text() if src else "", "translation": msg.text(),
    })
    with open(os.path.join(wdir, "worklist.json"), "w", encoding="utf-8") as fh:
        json.dump(worklist, fh, ensure_ascii=False, indent=1)
    print(f"included {key[1]} ({localized})")
    return 0


# --- note --------------------------------------------------------------------

def _note_key(file: str, string_id: str) -> str:
    return f"{string_id} @ {file}"


def cmd_note(args) -> int:
    project = config.load(args.project)
    wdir = work_dir(project, args.locale, args.category.upper())
    worklist = _load_worklist(wdir)
    keys = {(w["file"], w["string_id"])
            for w in worklist["findings"] + worklist.get("extras", [])
            if w["string_id"] == args.string_id and args.file in (None, w["file"])}
    if len(keys) != 1:
        sys.exit(f"{args.string_id}: {len(keys)} matches in the worklist"
                 + ("; pass --file" if len(keys) > 1 else ""))
    if not args.text.strip():
        sys.exit("--text is empty")
    worklist.setdefault("notes", {})[_note_key(*keys.pop())] = args.text.strip()
    with open(os.path.join(wdir, "worklist.json"), "w", encoding="utf-8") as fh:
        json.dump({k: v for k, v in worklist.items() if k != "_dir"}, fh,
                  ensure_ascii=False, indent=1)
    return 0


# --- diff --------------------------------------------------------------------

def _print_changes(found: list[dict], errors: list[str]) -> None:
    for c in found:
        print(f"{c['string_id']}  [{', '.join(c['fids']) or 'included, no finding'}]")
        for sign, text in (("-", c.get("full_old", c["old"])),
                           ("+", c.get("full_new", c["new"]))):
            first, *rest = text.split("\n")
            print(f"  {sign} {first}")
            for line in rest:
                print(f"    {line}")
    for e in errors:
        print(f"ERROR {e}", file=sys.stderr)


def cmd_diff(args) -> int:
    project = config.load(args.project)
    wdir = work_dir(project, args.locale, args.category.upper())
    worklist = _load_worklist(wdir)
    worklist["_dir"] = wdir
    found, errors = changes(project, worklist, worklist["l10n_dir"])
    _print_changes(found, errors)
    addressed = {fid for c in found for fid in c["fids"]}
    untouched = [w for w in worklist["findings"] if w["fid"] not in addressed]
    print(f"\n{len(found)} strings changed; {len(untouched)} of "
          f"{len(worklist['findings'])} findings left untouched")
    return 1 if errors else 0


# --- upload ------------------------------------------------------------------

def _pontoon_target(project, rel: str) -> tuple[str, str]:
    """``(project slug, resource path)`` in Pontoon for reference path ``rel``."""
    conf = project.data.get("pontoon") or {}
    for p in conf.get("projects", []):
        if any(fnmatch(rel, pattern) for pattern in p.get("paths", ["*"])):
            return p["slug"], p.get("resource") or rel
    sys.exit(f"no Pontoon project in {project.name}/config.yaml matches {rel}")


def _get_json(url: str, token: str | None, *, sleep=time.sleep):
    """One read. A 429 or a 5xx is waited out: failing would drop its string."""
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    throttled = 0
    error_waits = iter(READ_ERROR_WAITS)
    while True:
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as exc:
            if exc.code == 429 and throttled < UPLOAD_THROTTLE_RETRIES:
                throttled += 1
                wait = _retry_after(exc.headers.get("Retry-After") if exc.headers else None)
                why = "throttled by Pontoon"
            elif exc.code >= 500:
                wait = next(error_waits, None)
                why = f"HTTP {exc.code} from Pontoon"
            else:
                wait = None
            if wait is None:
                raise
            print(f"  {why} on a read; trying again in {wait}s")
            sleep(wait)


def pontoon_current(server: str, slug: str, resource: str, key: list, locale: str,
                    token: str | None) -> tuple[str | None, str]:
    """The approved translation in Pontoon, and why it could not be read if not."""
    url = (
        f"{server}/api/v2/entities/{slug}/{urllib.parse.quote(resource)}/"
        f"{urllib.parse.quote(key[-1], safe='')}/?include_translations=true"
    )
    try:
        data = _get_json(url, token)
    except urllib.error.HTTPError as exc:
        why = f"HTTP {exc.code} reading the entity"
        if exc.code == 400:
            # Pontoon says why: an iOS ID such as `Done` is in several files.
            detail = " ".join(exc.read().decode("utf-8", "replace").split())
            why += f": {detail[:200]}" if detail else ""
        return None, why
    except OSError as exc:  # URLError, or a timeout reading the answer
        return None, f"cannot reach Pontoon: {getattr(exc, 'reason', exc)}"
    if data.get("key") != key:
        return None, f"Pontoon returned a different entity {data.get('key')}"
    for t in data.get("translations", []):
        if t["locale"]["code"] == locale:
            return t["string"], ""
    return None, NO_APPROVED


def pretranslated_in(server: str, slug: str, locale: str, token: str | None) -> bool:
    """Whether ``locale`` has pretranslations in Pontoon project ``slug``.

    With `NO_APPROVED` on a string the repository does have, this is as close
    as the API gets to saying the string is pretranslated: it returns approved
    translations only. The other way to get there is a translation that en-US
    outgrew, which is why a locale without pretranslations is left alone. A
    failed read is a no: the string waits, as it would have.
    """
    url = (f"{server}/api/v2/{urllib.parse.quote(locale)}/{urllib.parse.quote(slug)}/"
           "?fields=pretranslated_strings")
    try:
        return bool(_get_json(url, token).get("pretranslated_strings"))
    except (OSError, ValueError) as exc:  # HTTPError is an OSError
        print(f"  cannot tell whether {slug} {locale} is pretranslated: {exc}")
        return False


def _multipart(fields: dict, filename: str, content: bytes) -> tuple[bytes, str]:
    boundary = uuid.uuid4().hex
    parts = []
    for name, value in fields.items():
        parts.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n'
            f"{value}\r\n".encode()
        )
    parts.append(
        f'--{boundary}\r\nContent-Disposition: form-data; name="uploadfile"; '
        f'filename="{filename}"\r\nContent-Type: application/octet-stream\r\n\r\n'.encode()
        + content + b"\r\n"
    )
    parts.append(f"--{boundary}--\r\n".encode())
    return b"".join(parts), f"multipart/form-data; boundary={boundary}"


def _partial_file(edit_path: str, keys: set[tuple]) -> str:
    """The edited resource with every entry but ``keys`` taken out."""
    res = parse_resource(edit_path)
    for section in res.sections:
        section.entries = [
            e for e in section.entries
            if isinstance(e, Entry) and tuple(section.id) + tuple(e.id) in keys
        ]
    res.sections = [s for s in res.sections if s.entries]
    return "".join(serialize_resource(res))


def _retry_after(value) -> int:
    """Seconds to wait for a 429's ``Retry-After``; a minute if it gives none."""
    try:
        wait = int(float(value))
    except (TypeError, ValueError):
        wait = 60
    return max(1, min(wait, UPLOAD_THROTTLE_MAX_WAIT))


def _post(url: str, body: bytes, ctype: str, token: str | None, *, log=print,
          sleep=time.sleep, error_waits: tuple = ()) -> dict:
    """Pontoon's answer to one request, or ``{"error": ..., "detail": ...}``.

    A 429 is sent again. A 409 or a 5xx is only sent again after each of
    ``error_waits``: a 5xx may have come after Pontoon stored the content, so a
    caller passes them only where a second send cannot duplicate anything.
    """
    throttled = 0
    error_waits = iter(error_waits)
    while True:
        req = urllib.request.Request(
            url, data=body, method="POST",
            headers={"Authorization": f"Bearer {token}", "Content-Type": ctype,
                     "Accept": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")
            if exc.code == 429 and throttled < UPLOAD_THROTTLE_RETRIES:
                throttled += 1
                wait = _retry_after(exc.headers.get("Retry-After") if exc.headers else None)
                log(f"  throttled by Pontoon; sending again in {wait}s "
                    f"({throttled} of {UPLOAD_THROTTLE_RETRIES})")
            elif ((exc.code == 409 or exc.code >= 500)
                  and (wait := next(error_waits, None)) is not None):
                log(f"  HTTP {exc.code} from Pontoon; sending again in {wait}s")
            else:
                return {"error": exc.code, "detail": detail}
            sleep(wait)
        except OSError as exc:  # URLError, or a timeout reading the answer
            return {"error": "unreachable", "detail": str(getattr(exc, "reason", exc))}


def upload(project, locale: str, wdir: str, found: list[dict], *, server: str,
           token: str | None, submit: bool, verify: bool = True,
           log=print, on_sent=None, known: tuple = ()) -> list[dict]:
    """Send ``found`` (from ``changes``) to Pontoon, one call per resource.

    Returns one record per resource: its Pontoon ``project`` and
    ``resource``, the changes it carried as ``items`` and, when submitted,
    Pontoon's ``result``. Strings Pontoon has moved past are logged as
    ``SKIP`` and left out. One that is pretranslated goes in a separate call
    that replaces the pretranslation, its record marked ``pretranslation``;
    what it replaces cannot be read, so it is not compared with the clone.
    Without ``submit`` only the partial files are
    written. ``on_sent`` is called with each record as soon as Pontoon has
    answered for it, so a caller can persist what was published even if a
    later call dies.

    The locale's tracker -- and the ``known`` ones -- are read from disk
    here rather than trusted from whenever the worklist was made, and a
    string is skipped where `tracker.blocked` says so: re-sending a text a
    reviewer has since rejected would un-reject it in Pontoon.
    """
    # Group by Pontoon resource, dropping strings Pontoon has moved past.
    batches: dict[tuple[str, str, str, bool], list[dict]] = {}
    skipped = []
    records = [s for t in (tracker.open_for(project, locale)[1], *known)
               for s in t["suggestions"]]
    wanted = []
    for c in found:
        why = tracker.blocked(
            records, (c["file"], c["string_id"]), c["fids"],
            now=(c["old"], c.get("full_old", c["old"])),
            new=(c["new"], c.get("full_new", c["new"])))
        if why:
            skipped.append((c, f"{why}; listed in "
                               f"{os.path.relpath(tracker.path(project, locale))}"))
            continue
        wanted.append((c, *_pontoon_target(project, c["file"])))
    with concurrent.futures.ThreadPoolExecutor(max_workers=VERIFY_WORKERS) as pool:
        reads = [pool.submit(pontoon_current, server, slug, resource, c["key"], locale, token)
                 if verify else None for c, slug, resource in wanted]
    pretranslated: dict[str, bool] = {}
    for (c, slug, resource), read in zip(wanted, reads):
        replaces = False
        if read:
            current, why = read.result()
            if why == NO_APPROVED:
                if slug not in pretranslated:
                    pretranslated[slug] = pretranslated_in(server, slug, locale, token)
                replaces = pretranslated[slug]
            if replaces:
                pass
            elif current is None:
                skipped.append((c, why))
                continue
            elif why := check_against_pontoon(c, current):
                skipped.append((c, why))
                continue
        batches.setdefault((slug, resource, c["localized"], replaces), []).append(c)

    for c, why in skipped:
        log(f"SKIP {c['string_id']}: {why}")

    out_dir = os.path.join(wdir, "upload")
    os.makedirs(out_dir, exist_ok=True)
    sent = []
    chunks = [
        (slug, resource, localized, replaces, items[i:i + UPLOAD_MAX_STRINGS],
         i // UPLOAD_MAX_STRINGS)
        for (slug, resource, localized, replaces), items in sorted(batches.items())
        for i in range(0, len(items), UPLOAD_MAX_STRINGS)
    ]
    for slug, resource, localized, replaces, items, part in chunks:
        kind = "pretranslations" if replaces else "suggestions"
        content = _partial_file(
            os.path.join(wdir, "files", localized), {tuple(c["key"]) for c in items}
        )
        filename = os.path.basename(resource)
        partial = os.path.join(out_dir, *([kind] if replaces else []),
                               *([f"part-{part + 1}"] if part else []),
                               slug, resource)
        os.makedirs(os.path.dirname(partial), exist_ok=True)
        with open(partial, "w", encoding="utf-8") as fh:
            fh.write(content)
        log(f"{slug} {resource}: {len(items)} {kind}")
        record = {"project": slug, "resource": resource, "items": items,
                  "pretranslation": replaces}
        sent.append(record)
        if not submit:
            continue
        body, ctype = _multipart(
            {"project": slug, "locale": locale, "resource": resource},
            filename, content.encode("utf-8"),
        )
        result = _post(f"{server}/api/v2/upload/{kind}/", body, ctype, token,
                       log=log, error_waits=UPLOAD_ERROR_WAITS)
        log(f"  {json.dumps(result, ensure_ascii=False)}")
        record["result"] = result
        if on_sent:
            on_sent(record)
    return sent


def refused(result: dict, key: list) -> str:
    """Why Pontoon did not store the text sent for ``key``, or "" if it did."""
    if "error" in result:
        return f"upload failed: {result['error']}"
    for entry in result.get("failed_checks", []):
        if list(entry.get("key", [])) == list(key):
            # A pretranslation is refused for a warning too.
            return "failed Pontoon's checks: " + "; ".join(
                entry.get("errors") or entry.get("warnings") or [])
    undefined = result.get("undefined_keys", [])
    if list(key) in [list(k) for k in undefined]:
        return "no such string in Pontoon"
    # Past 100 entries Pontoon only counts. A string missing from a truncated
    # list may still have been refused, so it is not claimed as stored.
    if (result.get("failed_checks_count", 0) > len(result.get("failed_checks", []))
            or result.get("undefined_keys_count", 0) > len(undefined)):
        return "Pontoon's answer was truncated; cannot tell whether it was stored"
    # Only the answer about pretranslations has ``skipped``, and only as a
    # count. An unchanged string has no ID either, but it is there: a second
    # send after a 5xx finds what the first one stored.
    if result.get("skipped") and stored_id(result, key) is None:
        if result.get("unchanged"):
            return "Pontoon skipped some strings without naming them; cannot tell whether it was stored"
        return "it has an approved translation in Pontoon now"
    return ""


def stored_count(sent: list[dict]) -> int:
    """How many strings of ``upload``'s submitted records Pontoon stored."""
    return sum(not refused(r["result"], c["key"]) for r in sent for c in r["items"])


def stored_id(result: dict, key: list) -> int | None:
    """The ID of the translation Pontoon created or restored for ``key``.

    None when it wrote nothing: an ``unchanged`` string already had this text
    as a translation, which may be anybody's.
    """
    for t in result.get("translations", []):
        if list(t["key"]) == list(key):
            return t["id"]
    return None


def _tracker_entry(worklist: dict, c: dict, record: dict, *, server: str,
                   date: str) -> dict:
    """The tracker record for change ``c``, sent in upload ``record``."""
    fkey = (c["file"], c["string_id"])
    works = [w for w in worklist["findings"] if (w["file"], w["string_id"]) == fkey]
    extras = [x for x in worklist.get("extras", []) if (x["file"], x["string_id"]) == fkey]
    return tracker.entry(
        date=date, group=worklist["category"], file=c["file"],
        string_id=c["string_id"], server=server, slug=record["project"],
        resource=record["resource"], key=c["key"],
        fids=[w["fid"] for w in works],
        findings=[w["summary"] for w in works]
        + [f"included without a finding: {x['reason']}" for x in extras],
        source=(works or extras)[0]["source"] if works or extras else "",
        original=c["old"], text=c["new"],
        full_original=c.get("full_old", ""), full_text=c.get("full_new", ""),
        reviewer_note=worklist.get("notes", {}).get(_note_key(*fkey), ""),
        pontoon_pk=stored_id(record.get("result", {}), c["key"]),
        pretranslation=record.get("pretranslation", False),
    )


def cmd_upload(args) -> int:
    project = config.load(args.project)
    _refuse_readonly(project, args.locale)
    category = args.category.upper()
    wdir = work_dir(project, args.locale, category)
    worklist = _load_worklist(wdir)
    worklist["_dir"] = wdir
    token = os.environ.get("PONTOON_TOKEN")
    if args.submit and not token:
        sys.exit("set PONTOON_TOKEN to a Personal Access Token from your Pontoon settings")

    found, errors = changes(project, worklist, worklist["l10n_dir"])
    if errors:
        _print_changes([], errors)
        sys.exit("refusing to upload: fix the errors `diff` reports first")
    if not found:
        print("nothing changed, nothing to upload")
        return 0

    tpath, recorded = tracker.open_for(project, args.locale)
    today = datetime.date.today().isoformat()

    import pontoon_comment  # it imports this module

    bare = [c["string_id"] for c in found
            if not worklist.get("notes", {}).get(_note_key(c["file"], c["string_id"]))]
    if bare:
        print(f"NO COMMENT WRITTEN for {', '.join(bare)}; add one with `note`")

    def on_sent(record: dict) -> None:
        stored = []
        for c in record["items"]:
            why = refused(record["result"], c["key"])
            if why:
                print(f"  NOT STORED {c['string_id']}: {why}")
                continue
            new = _tracker_entry(worklist, c, record, server=args.server, date=today)
            if tracker.add(recorded, new):
                stored.append(new)
        tracker.save(tpath, recorded)
        pontoon_comment.send(stored, token, lambda: tracker.save(tpath, recorded))

    sent = upload(project, args.locale, wdir, found, server=args.server,
                  token=token, submit=args.submit, verify=not args.no_verify,
                  on_sent=on_sent if args.submit else None)
    if not args.submit:
        print(f"\ndry run: partial files in {os.path.join(wdir, 'upload')}; "
              "pass --submit to send them")
        return 0
    log = [{"project": r["project"], "resource": r["resource"],
            "pretranslation": r["pretranslation"],
            "strings": [c["string_id"] for c in r["items"]],
            "fids": [f for c in r["items"] for f in c["fids"]],
            "result": r["result"]} for r in sent]
    with open(os.path.join(wdir, "uploaded.json"), "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"at": datetime.datetime.now().isoformat(timespec="seconds"),
                             "server": args.server, "uploads": log},
                            ensure_ascii=False) + "\n")
    return 1 if any("error" in entry["result"] for entry in log) else 0


# --- backfill ----------------------------------------------------------------

def _text(entry) -> str:
    """``Msg.text()`` for a bare entry: what ``worklist.json`` calls ``translation``."""
    props = {"": parse.flatten(entry.value)}
    for name, value in (entry.properties or {}).items():
        props[name] = parse.flatten(value)
    return parse.Msg(file="", id="", props=props).text()


def _entry_at(l10n_dir: str, localized: str, at: str, key: tuple):
    """The entry for ``key`` in the clone's last commit before ``at``, or None."""
    rev = subprocess.run(
        ["git", "-C", l10n_dir, "rev-list", "-1", f"--before={at}", "HEAD"],
        capture_output=True, text=True,
    ).stdout.strip()
    if not rev:
        return None
    shown = subprocess.run(["git", "-C", l10n_dir, "show", f"{rev}:{localized}"],
                           capture_output=True)
    if shown.returncode:
        return None
    suffix = os.path.splitext(localized)[1]
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "file" + suffix)
        with open(path, "wb") as fh:
            fh.write(shown.stdout)
        return _entries(path)[1].get(key)


def cmd_backfill(args) -> int:
    """Record suggestions submitted before the tracker existed.

    Rebuilt from each work directory's ``uploaded.json``: the submitted text
    from the partial file that was sent, which must agree with the edited
    copy, and the original from the clone's last commit before the upload,
    which must agree with the translation ``prepare`` saw. A string that
    fails either check is left out and listed, never guessed.
    """
    root = os.path.join(config.REPO_ROOT, "work", "suggestions")
    left_out = []
    for log in sorted(glob.glob(os.path.join(root, "*", "*", "*", "uploaded.json"))):
        wdir = os.path.dirname(log)
        project = config.load(os.path.relpath(wdir, root).split(os.sep)[0])
        worklist = _load_worklist(wdir)
        locale = worklist["locale"]
        tpath, recorded = tracker.open_for(project, locale)
        before = len(recorded["suggestions"])
        candidates = worklist["findings"] + worklist.get("extras", [])
        with open(log, encoding="utf-8") as fh:
            submissions = [json.loads(line) for line in fh if line.strip()]
        for sub in submissions:
            date = sub["at"][:10]
            for up in sub["uploads"]:
                slug, resource = up["project"], up["resource"]
                result = up["result"]
                _, partial = _entries(os.path.join(wdir, "upload", slug, resource))
                for sid in dict.fromkeys(up["strings"]):
                    def skip(why, sid=sid):
                        left_out.append(f"{project.name} {locale} {sid}: {why}")
                    works = [w for w in candidates if w["string_id"] == sid
                             and _pontoon_target(project, w["file"]) == (slug, resource)]
                    if not works:
                        skip("not in the worklist")
                        continue
                    fkey = (works[0]["file"], sid)
                    localized = works[0]["localized"]
                    keys = [k for k in partial
                            if _finding_key(project, fkey[0], k) == fkey]
                    if len(keys) != 1:
                        skip("not found in the partial file that was sent")
                        continue
                    key = keys[0]
                    if why := refused(result, list(key)):
                        skip(f"not stored: {why}")
                        continue
                    res_fmt = parse_resource(
                        os.path.join(wdir, "upload", slug, resource)).format
                    sent = pontoon_preview(res_fmt, partial[key])
                    edited = _entries(os.path.join(wdir, "files", localized))[1].get(key)
                    if edited is None or pontoon_preview(res_fmt, edited) != sent:
                        skip("the edited copy no longer matches what was sent")
                        continue
                    old = _entry_at(worklist["l10n_dir"], localized, sub["at"], key)
                    if old is None:
                        skip("no revision of the clone before the upload holds it")
                        continue
                    if _text(old) != works[0]["translation"]:
                        skip("the clone's history does not match what `prepare` saw")
                        continue
                    original = pontoon_preview(res_fmt, old)
                    if original == sent:
                        skip("the original equals what was sent")
                        continue
                    record = {"project": slug, "resource": resource}
                    change = {"file": fkey[0], "string_id": sid, "key": list(key),
                              "old": original, "new": sent}
                    tracker.add(recorded, _tracker_entry(
                        worklist, change, record, server=sub["server"], date=date))
        added = len(recorded["suggestions"]) - before
        if added and args.write:
            tracker.save(tpath, recorded)
        print(f"{os.path.relpath(wdir, root)}: {added} recorded")
    for line in left_out:
        print(f"LEFT OUT {line}")
    if not args.write:
        print("\ndry run: pass --write to save the records")
    return 0


def main() -> int:
    local_secrets.load("PONTOON_TOKEN")
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="command", required=True)
    backfill = sub.add_parser(
        "backfill", help="record suggestions already submitted, from work/suggestions")
    backfill.add_argument("--write", action="store_true",
                          help="save the records; without it, only report")
    for name in ("prepare", "include", "note", "diff", "upload"):
        p = sub.add_parser(name)
        p.add_argument("--project", required=True)
        p.add_argument("--locale", required=True)
        p.add_argument("--category", required=True, help="finding category, A-E")
        if name == "prepare":
            p.add_argument("--l10n-dir", required=True)
            p.add_argument("--source-dir", help="defaults to --l10n-dir")
            p.add_argument("--reset", action="store_true",
                           help="discard an existing work directory and its edits")
        if name == "include":
            p.add_argument("--string-id", required=True)
            p.add_argument("--file", help="reference path, if the id is not unique")
            p.add_argument("--reason", required=True,
                           help="why it is being fixed without a finding")
        if name == "note":
            p.add_argument("--string-id", required=True)
            p.add_argument("--file", help="reference path, if the id is not unique")
            p.add_argument("--text", required=True,
                           help="comment for the Pontoon reviewer: what is wrong and what changed")
        if name == "upload":
            p.add_argument("--server", default=DEFAULT_SERVER)
            p.add_argument("--submit", action="store_true",
                           help="really upload; without it, a dry run")
            p.add_argument("--no-verify", action="store_true",
                           help="skip comparing each string with Pontoon first")
    args = ap.parse_args()
    return {"prepare": cmd_prepare, "include": cmd_include, "note": cmd_note, "diff": cmd_diff,
            "upload": cmd_upload, "backfill": cmd_backfill}[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
