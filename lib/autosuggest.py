#!/usr/bin/env python3
"""Fix open findings with the model and submit the fixes to Pontoon.

The unattended counterpart of ``suggest.py``, where a person makes the
edits. ``--group`` picks the strings to work on -- those with an open finding
in the groups -- and every open finding on them goes to the model together
(`select`), so one suggestion covers all of a string's defects. The model
gives each finding one verdict:

``fix``
    The edit is applied to a copy of the localized file, verified -- it must
    change the string, leave every placeholder and markup element in place
    and parse -- and sent to Pontoon as a suggestion through ``suggest.py``'s
    upload, which first drops any string Pontoon has moved past since the
    clone was pulled. A pretranslated string has its pretranslation replaced
    instead. The model also writes a comment telling the reviewer
    why, posted on the suggestion (`pontoon_comment`). Each suggestion
    Pontoon stores is recorded in
    ``<project>/pontoon_suggestions/<locale>.json`` with its review status,
    ``pending`` until somebody updates it.

``false_positive``
    The string is written to the locale's ``dismissed.txt`` with the model's
    reason, prefixed ``auto-suggest`` so it reads as what it is, and the hash
    of the string as it was judged: once the string changes, the QA run
    withdraws the line (`dismiss.withdraw_moved`). A dismissal covers the
    whole string, so this happens only when every open finding on it -- in
    any group -- was judged a false positive or unreliable.

``unreliable``
    The model cannot confirm the finding is a defect at all: the wording is
    plausibly fine, the change would be a matter of taste, or nothing in
    front of it shows an error. Closed exactly as a false positive, with the
    reason labelled ``unreliable finding``. This used to be a ``skip``, and a
    skip is only offered again when the same group runs again -- fy-NL's
    group B ran once, so its doubted findings sat open with nothing recorded
    against them.

``skip``
    The defect is real but cannot be removed with a small literal edit:
    rewording, a moved placeholder. Nothing is recorded; the finding stays
    open for a person, and is offered again when its group next runs.

Before the model is asked, each string is looked up in Pontoon, and one whose
fix could not be sent -- a newer translation there than the clone's, or no
approved one in a locale without pretranslations -- is left for another time.

There are two halves, `prepare` (the model, the edits, their verification)
and `send_plan` (Pontoon). ``run`` does both for a locale, which is what one
wants by hand. The workflow separates them: ``run --save DIR`` leaves a plan
per locale, from as many jobs at once as we like, and a single ``send`` takes
the plans one after the other: every upload counts against the same quota, and
one job is simpler to re-run. A plan also holds the exact text to send: sending it again after a failure repeats
the same suggestion instead of asking the model for another.

Without ``--submit`` nothing is sent and nothing in the repository is
written: the edits are shown, and the partial files are left under
``work/autosuggest/``. With it, suggestions are published under the
``PONTOON_TOKEN`` owner's account, which cannot be undone from here.

``absorb`` folds the tracker records and dismissals produced elsewhere (the
workflow's send job) into this tree, adding and never removing.
``summary`` writes the pull request body: what this tree records that a base
ref does not, dismissals first, because those are what a person must read.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import copy
import datetime
import glob
import json
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import anthropic  # noqa: E402

import config  # noqa: E402
import local_secrets  # noqa: E402
import dismiss  # noqa: E402
import findings as findings_mod  # noqa: E402
import layout  # noqa: E402
import pontoon_comment  # noqa: E402
import suggest  # noqa: E402
import tracker  # noqa: E402
from llm_incremental import _call, _close, language_of  # noqa: E402

from moz.l10n.model import PatternMessage  # noqa: E402
from moz.l10n.resource import serialize_resource  # noqa: E402

PROJECTS = tuple(config.project_names())
BATCH_SIZE = 10
# Model batches for one locale are asked concurrently. The answers are
# handled in batch order afterwards. `_call` retries 429s.
MODEL_WORKERS = 4
DISMISS_TAG = dismiss.FIXER_TAG


# --- dismissals --------------------------------------------------------------

def _dismissed(entries: dict, f) -> bool:
    """Whether ``dismissed.txt`` already covers finding ``f`` (as ``dismiss.apply``)."""
    return any(
        f.string_id == sid and (not where or where in f.file)
        for sid, where in entries
    )


def _dismiss_line(f, reason: str, today: str, anchor: str = "") -> str:
    """``anchor`` is the judged string's hash: the line lapses when it changes."""
    return dismiss.line(f.string_id, f.file, DISMISS_TAG, today, reason, anchor)


# Verdicts that close a string's findings through a dismissal, and how each
# one's reason is labelled there.
CLOSING = {"false_positive": "", "unreliable": "unreliable finding: "}


def closing(verdicts: dict, others: int) -> tuple[str | None, str | None]:
    """``(dismissal reason, None)``, ``(None, why it stays open)`` or neither.

    Only when every verdict on the string closes: a dismissal covers the whole
    string, so one finding the model would fix or leave keeps it open -- and
    so does an open finding outside the groups this run was given.
    """
    if not verdicts or not all(v["verdict"] in CLOSING for v in verdicts.values()):
        return None, None
    if others:
        return None, (f"judged a false positive or unreliable, but the string has "
                      f"{others} other open finding(s)")
    return "; ".join(CLOSING[v["verdict"]] + v["reason"] for v in verdicts.values()), None


append_dismissals = dismiss.append


# --- editing a parsed message ------------------------------------------------

def _patterns(entry) -> list[list]:
    """Every pattern of a message -- value, attributes, plural variants."""
    out = []
    for msg in [entry.value, *(entry.properties or {}).values()]:
        if isinstance(msg, list):
            out.append(msg)
        elif isinstance(msg, PatternMessage):
            out.append(msg.pattern)
        else:
            out.extend(msg.variants.values())
    return out


def apply_edits(entry, edits: list[dict]) -> str:
    """Apply ``edits`` to the text parts of ``entry`` in place.

    Returns "" on success or why it refused, in which case ``entry`` may be
    half-edited and the caller must restore it. Matching is literal and per
    text part, so a fragment spanning a placeholder never matches.
    """
    if not edits:
        return "no edits supplied"
    for e in edits:
        find, replace = e["find"], e["replace"]
        if not find:
            return "empty `find`"
        if find == replace:
            return f"edit {find!r} changes nothing"
        parts = [(p, i) for p in _patterns(entry) for i, part in enumerate(p)
                 if isinstance(part, str)]
        count = sum(p[i].count(find) for p, i in parts)
        if count == 0:
            return f"{find!r} is not in the text"
        if count != e["occurrences"]:
            return f"{find!r} occurs {count} times, the edit expected {e['occurrences']}"
        for p, i in parts:
            p[i] = p[i].replace(find, replace)
    return ""


_NAMES = {
    "\u00a0": "<NBSP>", "\u202f": "<NNBSP>", "\u2009": "<THINSP>",
    "\u200b": "<ZWSP>", "\u200c": "<ZWNJ>", "\u200d": "<ZWJ>",
    "\u200e": "<LRM>", "\u200f": "<RLM>", "\u2060": "<WJ>",
}


# --- the model ---------------------------------------------------------------

def render_batch(items: list[dict]) -> str:
    blocks = []
    for ref, item in enumerate(items, 1):
        blocks.append(f"### String {ref}\n\n```json\n" + suggest.shown({
            "ref": ref,
            "file": item["file"],
            "string_id": item["string_id"],
            "source_en_US": item["source"],
            "translation": item["translation"],
            "findings": [
                {
                    "fid": f.fid,
                    "group": f.category,
                    "impact": f.impact,
                    "summary": f.summary,
                    "quoted": f.current,
                    "reviewer_suggests": f.suggest,
                    "rationale": f.rationale,
                    **({"note": "the string changed after this finding was raised; "
                                "the defect may be gone and the quote may not match"}
                       if item["moved"].get(f.fid) else {}),
                }
                for f in item["findings"]
            ],
        }) + "\n```")
    return "\n\n".join(blocks)


def system_prompt(project, locale: str, groups: list[str]) -> str:
    with open(os.path.join(os.path.dirname(__file__), "prompts", "fix_findings.md"),
              encoding="utf-8") as fh:
        template = fh.read()
    measured_path = os.path.join(project.state_dir(locale), "conventions.json")
    measured = "{}"
    if os.path.exists(measured_path):
        with open(measured_path, encoding="utf-8") as fh:
            measured = fh.read().strip()
    return template.format(
        language=language_of(locale),
        locale=locale,
        groups="\n".join(f"- **{g}** — {findings_mod.CATEGORIES[g]}" for g in groups),
        conventions=project.conventions(locale).strip()
        or "_No conventions recorded yet for this locale._",
        measured=measured,
    )


def _tool() -> dict:
    with open(os.path.join(os.path.dirname(__file__), "prompts", "fix_schema.json"),
              encoding="utf-8") as fh:
        tool = json.load(fh)
    _close(tool["input_schema"])
    return {**tool, "strict": True}


def ask(client, project, system: str, items: list[dict]) -> dict[int, dict]:
    """``{ref: answer}`` for one batch; strings with no readable answer are absent."""
    cfg = project.llm
    response = _call(client, cfg["model"], system, render_batch(items), _tool(),
                     int(cfg.get("max_output_tokens", 16000)),
                     effort=cfg.get("effort"))
    for block in response.content:
        if getattr(block, "type", "") == "tool_use" and block.name == "report_fixes":
            return {s["ref"]: s for s in block.input.get("strings", [])
                    if isinstance(s.get("ref"), int)}
    return {}


# --- one locale --------------------------------------------------------------

def _paths(values: list[str], projects: list[str], what: str) -> dict[str, str]:
    """``--l10n-dir``/``--source-dir`` values, as ``{project: path}``."""
    out = {}
    for v in values or []:
        name, sep, path = v.partition("=")
        if sep and name in PROJECTS:
            out[name] = path
        elif len(projects) == 1:
            out[projects[0]] = v
        else:
            sys.exit(f"{what} {v!r}: with several projects, write it as project=PATH")
    return out


# Checks whose evidence the model cannot see. It is shown `Msg.text()`, which
# drops the arguments of a term call, so a `term_params` finding reads as a
# bare `{ -product-mozilla-accounts }` with nothing wrong in it: sl's
# `terms-privacy-agreement-mozilla-2`, which passes `capitalization:` to a
# term that selects on `sklon`/`zacetnica`, was dismissed as "the claimed
# mismatch can't be seen" -- closing the locale's only impact-1 finding. Its
# fix is in the call's arguments, which no edit made here can reach either.
# Such a finding is never offered, and since it stays open on the string,
# `closing` keeps any other verdict there from dismissing it.
FIXER_BLIND_CHECKS = frozenset({"term_params"})


def select(open_findings: list, groups: list[str], records: list[dict],
           dismissed: dict) -> tuple[list, int, int]:
    """The findings to work on: ``(candidates, held back, added from other groups)``.

    ``groups`` chooses the *strings* -- those with a workable open finding in
    one of them -- and every workable open finding on those strings comes
    along, whatever its group. Picking findings by group left a string's
    other defects out of its one suggestion: fixed for its E finding, fy-NL's
    `page-info-page` kept its C one, and a C finding judged wrong could not
    be dismissed because a B finding on the same string was still open.
    Workable: not dismissed, and not barred by `tracker.blocked`. A finding
    from one of `FIXER_BLIND_CHECKS` is not offered at all.
    """
    open_findings = [f for f in open_findings if f.check not in FIXER_BLIND_CHECKS]

    def workable(f) -> bool:
        return not tracker.blocked(records, f.key, [f.fid]) and not _dismissed(dismissed, f)

    in_group = [f for f in open_findings if f.category in groups]
    strings = {f.key for f in in_group if workable(f)}
    candidates = [f for f in open_findings if f.key in strings and workable(f)]
    held = sum(1 for f in in_group if not workable(f))
    added = sum(1 for f in candidates if f.category not in groups)
    return candidates, held, added


def workload(project, locale: str, groups: list[str], known: list[dict]):
    """``(open findings, tracker path, tracker, select(...))`` for a locale.

    Read from the repository alone -- no clone, no model, no Pontoon -- so
    the workflow's plan job calls this too, and leaves out the locales with
    nothing to do before a runner is started for them. One function, so the
    plan and the run cannot disagree about what "nothing to do" means.
    """
    all_findings = findings_mod.load(project, locale)
    open_findings = [f for f in all_findings if f.status in findings_mod.OPEN_STATUSES]
    tpath, record_data = tracker.open_for(project, locale)
    # A finding is asked about once, and a string waiting on a reviewer is
    # left alone; a string suggested before for another finding is not
    # (`tracker.blocked`). `upload` checks again, with the texts.
    records = [s for t in (record_data, *known) for s in t["suggestions"]]
    dismissed = dismiss.load(project, locale)
    return open_findings, tpath, record_data, select(open_findings, groups, records, dismissed)


PLAN = "plan.json"


def plan_dir(root: str, project, locale: str) -> str:
    return os.path.join(root, project.name, locale)


def known_records(project, locale: str, refs: list[str]) -> list[dict]:
    """The locale's records at each git ref: what other branches say was sent."""
    return [tracker.at(project, locale, ref) for ref in refs]


def unsendable(project, locale: str, items: list[dict], server: str,
               token: str | None) -> list[tuple[dict, str]]:
    """``(item, why)`` for each string whose fix Pontoon could not take now.

    Asked before the model is: 93 fixes written in one run, for fr and sl,
    could not be sent because their strings had no approved translation in
    Pontoon, and the same ones were written again on the next. Where the
    locale is pretranslated such a string can be sent after all, in place of
    its pretranslation. ``upload`` still compares each string right before
    sending it.
    """
    def why(item) -> str:
        current, problem = suggest.pontoon_current(
            server, *suggest._pontoon_target(project, item["file"]),
            item["key"], locale, token)
        if current is None:
            return problem
        return suggest.check_against_pontoon(
            {"old": item["shown"], "new": item["shown"]}, current)

    # An entry Pontoon does not import has nothing to compare; its findings
    # can still be judged false.
    asked = [i for i in items if i["key"]]
    with concurrent.futures.ThreadPoolExecutor(max_workers=suggest.VERIFY_WORKERS) as pool:
        found = [(i, w) for i, w in zip(asked, pool.map(why, asked)) if w]

    def slug(item) -> str:
        return suggest._pontoon_target(project, item["file"])[0]
    pretranslated = {s: suggest.pretranslated_in(server, s, locale, token)
                     for s in {slug(i) for i, w in found if w == suggest.NO_APPROVED}}
    return [(i, w) for i, w in found
            if w != suggest.NO_APPROVED or not pretranslated[slug(i)]]


def prepare(project, locale: str, groups: list[str], l10n_dir: str,
            source_dir: str, args, client, known: list[dict],
            wdir: str) -> tuple[dict | None, int]:
    """Ask for the fixes of one locale and verify them: ``(plan, errors)``.

    The plan is everything `send_plan` needs, as JSON, with the edited files
    beside it in ``wdir``. None when there is nothing to send or dismiss.
    Nothing is written to Pontoon or to the repository.
    """
    today = datetime.date.today().isoformat()
    print(f"\n== {project.name} {locale} ({', '.join(groups)})")
    if project.pontoon_readonly(locale):
        # Before the model is asked anything: a run that could only dismiss
        # would hide findings for a locale nobody can fix through Pontoon.
        print(f"  read-only in Pontoon ({project.name}/config.yaml); skipped")
        return None, 0
    open_findings, _, _, (candidates, held, added) = workload(
        project, locale, groups, known)
    if held:
        print(f"  {held} already suggested or dismissed")
    if added:
        print(f"  {added} finding(s) from other groups on the same strings, "
              "handled with them")
    if not candidates:
        print("  nothing to do")
        return None, 0

    trees = layout.load(project, locale, l10n_dir, source_dir)
    localized_of = suggest._localized_resolver(project, trees, l10n_dir)
    shutil.rmtree(wdir, ignore_errors=True)

    by_string: dict[tuple, list] = {}
    for f in candidates:
        by_string.setdefault(f.key, []).append(f)
    items, files, unusable = [], {}, []
    for key, fs in sorted(by_string.items()):
        msg, src = trees.l10n.get(key), trees.source.get(key)
        if msg is None or src is None:
            # No source: never review a string whose English we have not got.
            unusable.append(f"{key[1]} ({'not in the clone' if msg is None else 'no en-US'})")
            continue
        localized = localized_of(key[0])
        files.setdefault(localized, [])
        if key[0] not in files[localized]:
            files[localized].append(key[0])
        items.append({
            "file": key[0], "string_id": key[1], "localized": localized,
            "source": src.text(), "translation": msg.text(), "findings": fs,
            "hash": msg.hash(),
            "moved": {f.fid: bool(f.string_hash) and f.string_hash != msg.hash() for f in fs},
        })
    if unusable:
        print(f"  {len(unusable)} string(s) left out: {', '.join(unusable)}")
    if not items:
        return None, 0

    # Parsed copies of each localized file, edited in memory.
    resources = {}
    for localized in files:
        dest = os.path.join(wdir, "files", localized)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copyfile(os.path.join(l10n_dir, localized), dest)
        resources[localized] = suggest._entries(dest)

    def locate(item):
        rels = files[item["localized"]]
        _, entries = resources[item["localized"]]
        for k, entry in entries.items():
            rel = rels[0] if len(rels) == 1 else "/".join(k[:-1])
            if suggest._finding_key(project, rel, k) == (item["file"], item["string_id"]):
                return k, entry
        return None, None

    for item in items:
        key, entry = locate(item)
        item["key"] = list(key) if key else None
        if key:
            fmt = resources[item["localized"]][0].format
            item["shown"] = suggest.pontoon_preview(fmt, entry)
    waiting = unsendable(project, locale, items, args.server,
                         os.environ.get("PONTOON_TOKEN"))
    for item, why in waiting:
        print(f"NOT ASKED {item['string_id']}: {why}")
    left_out = {id(item) for item, _ in waiting}
    items = [i for i in items if id(i) not in left_out]
    if not items:
        print(f"  nothing to ask about: {len(waiting)} string(s) cannot be sent now")
        return None, 0

    # Every group the findings in front of the model belong to, not only the
    # ones asked for: a string brings all its open findings with it.
    system = system_prompt(project, locale,
                           sorted({f.category for i in items for f in i["findings"]}))
    errors = 0
    fixed, dismissals, skipped = [], [], []
    batch_size = args.batch_size
    batches = [items[start:start + batch_size]
               for start in range(0, len(items), batch_size)]
    print(f"  asking about {len(items)} strings in {len(batches)} batch(es)")
    with concurrent.futures.ThreadPoolExecutor(
            max_workers=max(1, min(args.model_workers, len(batches)))) as pool:
        pending = [pool.submit(ask, client, project, system, b) for b in batches]
    start = 0
    for batch, future in zip(batches, pending):
        start += len(batch)
        try:
            answers = future.result()
        except Exception as exc:  # noqa: BLE001 - keep going with the next batch
            print(f"  model call failed for strings {start - len(batch) + 1}-{start}, "
                  f"batch left for next time: {exc}")
            errors += 1
            continue
        for ref, item in enumerate(batch, 1):
            answer = answers.get(ref)
            fids = {f.fid for f in item["findings"]}
            verdicts = {v["fid"]: v for v in (answer or {}).get("findings", [])
                        if v.get("fid") in fids}
            if set(verdicts) != fids:
                skipped.append((item, "the model did not give a verdict on every finding"))
                continue
            to_fix = [fid for fid, v in verdicts.items() if v["verdict"] == "fix"]
            if to_fix:
                _, entry = locate(item)
                if entry is None:
                    skipped.append((item, "Pontoon does not import this entry"))
                    continue
                saved = (copy.deepcopy(entry.value), copy.deepcopy(entry.properties))
                before = suggest._placeables(entry)
                fmt = resources[item["localized"]][0].format
                shown = suggest.full_preview(fmt, entry)
                why = apply_edits(entry, answer["edits"])
                if not why and suggest._placeables(entry) != before:
                    why = "the edit changed a placeholder or markup"
                if not why and (entry.value, entry.properties) == saved:
                    why = "the edit left the string as it was"
                if not why and suggest.unseen_only(shown, suggest.full_preview(fmt, entry)):
                    # Left open rather than sent: the reviewer would reject
                    # what looks like no change, and that rejection would
                    # dismiss a real defect.
                    why = ("the edit only changes characters a Pontoon reviewer "
                           "cannot see; a person has to fix this one")
                if why:
                    entry.value, entry.properties = saved
                    skipped.append((item, f"edit refused: {why}"))
                    continue
                item["fix_fids"] = to_fix
                item["note"] = answer.get("comment", "").strip()
                if not item["note"]:
                    print(f"  no comment written for {item['string_id']}")
                fixed.append(item)
            others = [f for f in open_findings if f.key == (item["file"], item["string_id"])
                      and f.fid not in fids]
            reason, why = closing(verdicts, len(others))
            if why:
                skipped.append((item, why))
            elif reason:
                dismissals.append((item, _dismiss_line(item["findings"][0], reason, today,
                                                       item["hash"])))
            for fid, v in verdicts.items():
                if v["verdict"] == "skip":
                    skipped.append((item, f"{fid} skipped: {v['reason']}"))

    for localized, (res, _) in resources.items():
        with open(os.path.join(wdir, "files", localized), "w", encoding="utf-8") as fh:
            fh.write("".join(serialize_resource(res)))

    # The same guard a person's edits go through.
    worklist = {
        "_dir": wdir, "files": files, "extras": [],
        "findings": [{"fid": f.fid, "file": i["file"], "string_id": i["string_id"]}
                     for i in fixed for f in i["findings"] if f.fid in i["fix_fids"]],
    }
    found, problems = suggest.changes(project, worklist, l10n_dir)
    suggest._print_changes(found, problems)
    if problems:
        print("  refusing to upload this locale: the edits failed verification")
        return None, errors + 1

    for item, line in dismissals:
        print(f"DISMISS {line}")
    for item, why in skipped:
        print(f"LEAVE {item['string_id']}: {why}")

    print(f"  {len(found)} fix(es), {len(dismissals)} dismissal(s), "
          f"{len(skipped)} left open, {len(waiting)} not asked about")
    if not found and not dismissals:
        return None, errors
    strings = []
    for i in fixed:
        used = [f for f in i["findings"] if f.fid in i["fix_fids"]]
        strings.append({
            "file": i["file"], "string_id": i["string_id"], "source": i["source"],
            "note": i["note"], "group": "".join(sorted({f.category for f in used})),
            "fids": [f.fid for f in used], "findings": [f.summary for f in used],
        })
    return {"project": project.name, "locale": locale, "found": found,
            "strings": strings, "dismissals": [line for _, line in dismissals]}, errors


def save_plan(wdir: str, plan: dict) -> None:
    with open(os.path.join(wdir, PLAN), "w", encoding="utf-8") as fh:
        json.dump(plan, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def send_plan(project, plan: dict, wdir: str, *, server: str, token: str | None,
              submit: bool, known: list[dict]) -> int:
    """Send one locale's plan and record it. Returns an error count."""
    locale, found = plan["locale"], plan["found"]
    today = datetime.date.today().isoformat()
    tpath, record_data = tracker.open_for(project, locale)
    source_of = {(i["file"], i["string_id"]): i for i in plan["strings"]}
    errors = 0

    if submit:
        # First: they need nothing from Pontoon, so nothing there can lose them.
        added = append_dismissals(dismiss.path(project, locale), plan["dismissals"])
        print(f"  {added} dismissal(s) written to {dismiss.path(project, locale)}")

    def record(sent: dict) -> None:
        nonlocal errors
        result = sent["result"]
        stored = []
        for c in sent["items"]:
            why = suggest.refused(result, c["key"])
            if why:
                print(f"  NOT STORED {c['string_id']}: {why}")
                errors += 1
                continue
            item = source_of[(c["file"], c["string_id"])]
            stored.append(tracker.entry(
                date=today, group=item["group"],
                file=c["file"], string_id=c["string_id"], server=server,
                slug=sent["project"], resource=sent["resource"], key=c["key"],
                fids=item["fids"], findings=item["findings"],
                source=item["source"], original=c["old"], text=c["new"],
                full_original=c.get("full_old", ""), full_text=c.get("full_new", ""),
                reviewer_note=item["note"], pontoon_pk=suggest.stored_id(result, c["key"]),
                pretranslation=sent["pretranslation"],
            ))
        stored = [s for s in stored if tracker.add(record_data, s)]
        # What was sent is on disk before anything else can go wrong.
        tracker.save(tpath, record_data)
        # A comment that fails is not an error of the run: the suggestion is in.
        pontoon_comment.send(stored, token, lambda: tracker.save(tpath, record_data))

    sent = []
    if found:
        sent = suggest.upload(project, locale, wdir, found, server=server,
                              token=token, submit=submit,
                              on_sent=record if submit else None,
                              known=tuple(known))
    # Stored, not attempted: an upload Pontoon refused is not a fix sent.
    done = suggest.stored_count(sent) if submit else sum(len(r["items"]) for r in sent)
    print(f"  {done} of {len(found)} fix(es) "
          f"{'stored in Pontoon' if submit else 'ready to send'}, "
          f"{len(plan['dismissals'])} dismissal(s)")
    return errors


def cmd_send(args) -> int:
    """Send every plan under ``--plans``, one after the other."""
    token = os.environ.get("PONTOON_TOKEN")
    if args.submit and not token:
        sys.exit("set PONTOON_TOKEN to a Personal Access Token from your Pontoon settings")
    paths = sorted(glob.glob(os.path.join(args.plans, "*", "*", PLAN)))
    print(f"{len(paths)} plan(s) in {args.plans}")
    errors = 0
    for path in paths:
        with open(path, encoding="utf-8") as fh:
            plan = json.load(fh)
        project, locale = config.load(plan["project"]), plan["locale"]
        print(f"\n== {project.name} {locale}")
        try:
            errors += send_plan(project, plan, os.path.dirname(path), server=args.server,
                                token=token, submit=args.submit,
                                known=known_records(project, locale, args.known_ref or []))
        except Exception as exc:  # noqa: BLE001 - the other locales still go
            print(f"  stopped, on to the next locale: {type(exc).__name__}: {exc}")
            errors += 1
    if not args.submit:
        print("\ndry run: nothing sent and nothing written; pass --submit to send")
    return 1 if errors else 0


def cmd_run(args) -> int:
    projects = list(PROJECTS) if args.project == "all" else [args.project]
    groups = (list(findings_mod.CATEGORIES) if args.group.lower() == "all"
              else sorted({g.strip().upper() for g in args.group.split(",") if g.strip()}))
    unknown = [g for g in groups if g not in findings_mod.CATEGORIES]
    if unknown or not groups:
        sys.exit(f"unknown group {', '.join(unknown) or repr(args.group)}; "
                 f"comma-separated {', '.join(findings_mod.CATEGORIES)}, or all")
    l10n_dirs = _paths(args.l10n_dir, projects, "--l10n-dir")
    source_dirs = _paths(args.source_dir, projects, "--source-dir")
    missing = [p for p in projects if p not in l10n_dirs]
    if missing:
        sys.exit(f"--l10n-dir is needed for {', '.join(missing)}")
    if args.submit and not os.environ.get("PONTOON_TOKEN"):
        sys.exit("set PONTOON_TOKEN to a Personal Access Token from your Pontoon settings")
    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("fixing findings needs ANTHROPIC_API_KEY")
    client = anthropic.Anthropic()

    requested = None if args.locales.lower() == "all" else [
        x.strip() for x in args.locales.split(",") if x.strip()
    ]
    errors = 0
    for name in projects:
        project = config.load(name)
        if requested is None:
            locales = project.locales
        else:
            locales = [x for x in requested if x in project.locales]
            if len(locales) < len(requested):
                print(f"{name}: not configured for "
                      f"{', '.join(x for x in requested if x not in project.locales)}")
        for locale in locales:
            wdir = plan_dir(args.save or os.path.join(config.REPO_ROOT, "work", "autosuggest"),
                            project, locale)
            known = known_records(project, locale, args.known_ref or [])
            plan, failed = prepare(project, locale, groups, l10n_dirs[name],
                                   source_dirs.get(name, l10n_dirs[name]), args,
                                   client, known, wdir)
            errors += failed
            if plan is None:
                continue
            if args.save:
                save_plan(wdir, plan)
            else:
                errors += send_plan(project, plan, wdir, server=args.server,
                                    token=os.environ.get("PONTOON_TOKEN"),
                                    submit=args.submit, known=known)
    if args.save:
        print(f"\nnothing sent; plans are in {args.save}, for `send --plans`")
    elif not args.submit:
        print("\ndry run: nothing sent and nothing written; pass --submit to send")
    return 1 if errors else 0


# --- absorb ------------------------------------------------------------------

def cmd_absorb(args) -> int:
    """Fold trackers and dismissals from other trees into this one."""
    for src in args.sources:
        # Files, but none where records go: the wrong directory. Passing over
        # it once left two published suggestions recorded nowhere.
        if any(files for _, _, files in os.walk(src)) and not (
                glob.glob(os.path.join(src, "*", tracker.TRACKER_DIR, "*.json"))
                or glob.glob(os.path.join(src, "*", "locales", "*", "dismissed.txt"))):
            sys.exit(f"{src} has files but no records: is it laid out like the repository?")
        for path in sorted(glob.glob(os.path.join(src, args.project or "*", tracker.TRACKER_DIR, "*.json"))):
            rel = os.path.relpath(path, src)
            dest = os.path.join(config.REPO_ROOT, rel)
            incoming, current = tracker.load(path), tracker.load(dest)
            for key in ("project", "locale"):
                current.setdefault(key, incoming.get(key))
            new = [s for s in incoming["suggestions"] if tracker.add(current, s)]
            if new:
                tracker.save(dest, current)
            print(f"{rel}: {len(new)} new suggestion(s)")
        for path in sorted(glob.glob(os.path.join(src, args.project or "*", "locales", "*", "dismissed.txt"))):
            rel = os.path.relpath(path, src)
            with open(path, encoding="utf-8") as fh:
                lines = [line.rstrip("\n") for line in fh
                         if line.strip() and not line.lstrip().startswith("#")]
            added = append_dismissals(os.path.join(config.REPO_ROOT, rel), lines)
            print(f"{rel}: {added} new dismissal(s)")
    return 0


# --- summary -----------------------------------------------------------------

# GitHub refuses a pull request body over 65,536 characters.
BODY_LIMIT = 60000


def _code(text: str) -> str:
    """``text`` as an inline code span, invisible characters named."""
    for char, name in _NAMES.items():
        text = text.replace(char, name)
    text = " ".join(text.split("\n"))
    fence = "`"
    while fence in text:
        fence += "`"
    return f"{fence} {text} {fence}" if text.startswith("`") or text.endswith("`") \
        else f"{fence}{text}{fence}"


def _at(ref: str, path: str) -> str:
    rel = os.path.relpath(path, config.REPO_ROOT)
    out = subprocess.run(["git", "show", f"{ref}:{rel}"], cwd=config.REPO_ROOT,
                         capture_output=True, text=True)
    return out.stdout if out.returncode == 0 else ""


def cmd_summary(args) -> int:
    """A pull request body: what this branch records that ``--base`` does not."""
    project = config.load(args.project)
    dismissals, suggestions = {}, {}
    for path in sorted(glob.glob(os.path.join(project.root, "locales", "*", "dismissed.txt"))):
        locale = os.path.basename(os.path.dirname(path))
        before = {line.strip() for line in _at(args.base, path).splitlines()}
        with open(path, encoding="utf-8") as fh:
            new = [line.strip() for line in fh
                   if DISMISS_TAG in line and line.strip() not in before]
        if new:
            dismissals[locale] = new
    for path in sorted(glob.glob(os.path.join(project.root, tracker.TRACKER_DIR, "*.json"))):
        locale = os.path.splitext(os.path.basename(path))[0]
        old = _at(args.base, path)
        have = {tracker.identity(s) for s in json.loads(old)["suggestions"]} if old else set()
        new = [s for s in tracker.load(path)["suggestions"]
               if tracker.identity(s) not in have]
        if new:
            suggestions[locale] = new

    def link(rel: str) -> str:
        return f"[`{rel}`]({args.link_base.rstrip('/')}/{rel})" if args.link_base \
            else f"`{rel}`"

    head = [f"# Pontoon suggestions: {project.display_name}", ""]
    head.append(
        "The model was asked to fix open findings. Fixes it made were verified "
        "and **have already been submitted to Pontoon** as suggestions, where "
        "the locale's reviewers accept or reject them. One marked as replacing "
        "a pretranslation is already in use, and reaches the repository "
        "without waiting for a review. Merging this records "
        f"them in `{project.name}/{tracker.TRACKER_DIR}/`. Findings it judged false "
        "positives are added to `dismissed.txt`, and are hidden once this is "
        "merged. The workflow merges it **as soon as its checks pass**; to "
        "undo a dismissal afterwards, delete its line."
    )
    head.append("")

    # Each section is (heading, [(locale, rel, [item, ...])]); an item is one
    # dismissal or suggestion as a block of lines. Items are added in order,
    # dismissals first, while the whole body stays under the limit; whatever
    # does not fit is counted per locale and linked instead. Room for those
    # notes is set aside up front so adding them cannot break the limit.
    sections = []
    groups = []
    for locale, lines in dismissals.items():
        by_string = {}
        for f in findings_mod.load(project, locale):
            if f.status in findings_mod.OPEN_STATUSES:
                by_string.setdefault((f.string_id, f.file), []).append(f)
        items = []
        for line in lines:
            target, _, reason = line.partition(" — ")
            sid, _, where = target.partition(" @ ")
            item = [f"- {_code(sid)} in {_code(where)}"]
            for f in by_string.get((sid, where), []):
                item.append(f"  - finding ({f.category}): {f.summary}")
            item.append(f"  - **why dismissed:** {reason.split(': ', 1)[-1]}")
            items.append(item)
        groups.append((locale, f"{project.name}/locales/{locale}/dismissed.txt", items))
    sections.append(("Dismissals to review", groups))
    groups = []
    for locale, entries in suggestions.items():
        items = [[f"- {_code(s['string_id'])} ({s['group']}): " + "; ".join(s["findings"])
                  + (" (replaces a pretranslation)" if s.get("pretranslation") else ""),
                  f"  - before: {_code(s['original'])}",
                  f"  - after: {_code(s['text'])}",
                  *([f"  - comment: {_code(s['reviewer_note'])}"]
                    if s.get("reviewer_note") else [])] for s in entries]
        groups.append((locale, f"{project.name}/{tracker.TRACKER_DIR}/{locale}.json", items))
    sections.append(("Submitted suggestions", groups))

    reserve = 200 + sum(300 for _, gs in sections for _ in gs)
    budget = BODY_LIMIT - reserve - sum(len(x) + 1 for x in head)
    out = list(head)
    full = False
    for title, gs in sections:
        out += [f"## {title} ({sum(len(items) for _, _, items in gs)})", ""]
        if not gs:
            out += ["None.", ""]
        omitted = []
        for locale, rel, items in gs:
            shown = []
            for item in items:
                size = sum(len(x) + 1 for x in item)
                # Once one item is cut, so is everything after it: a smaller
                # one squeezed in further down would read as complete.
                if full or size > budget:
                    full = True
                    break
                budget -= size
                shown.append(item)
            if shown:
                if title.startswith("Submitted"):
                    out += [f"<details><summary>{locale}: {len(items)}</summary>", ""]
                else:
                    out += [f"### {locale}", ""]
                for item in shown:
                    out += item
                out += ["", "</details>", ""] if title.startswith("Submitted") else [""]
            if len(shown) < len(items):
                omitted.append(f"- {locale}: {len(items) - len(shown)} more in {link(rel)}")
        if omitted:
            out += ["Not listed here, for length (GitHub caps the description):", "",
                    *omitted, ""]
    print("\n".join(out))
    return 0


def main() -> int:
    local_secrets.load("ANTHROPIC_API_KEY", "PONTOON_TOKEN")
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="fix findings and submit them")
    run.add_argument("--project", required=True, choices=[*PROJECTS, "all"])
    run.add_argument("--locales", default="all", help='comma-separated, or "all"')
    run.add_argument("--group", default="all",
                     help='finding group A-E, comma-separated, or "all": works on the strings '
                          'with an open finding in these groups, and on every open finding '
                          'on them')
    run.add_argument("--l10n-dir", action="append",
                     help="the clone; with --project all, repeat as project=PATH")
    run.add_argument("--source-dir", action="append",
                     help="the en-US clone where it differs (firefox); project=PATH form too")
    run.add_argument("--known-ref", action="append",
                     help="a git ref whose records count as already suggested; repeatable")
    run.add_argument("--batch-size", type=int, default=BATCH_SIZE)
    run.add_argument("--model-workers", type=int, default=MODEL_WORKERS,
                     help="model batches asked at once for a locale; Pontoon calls stay serial")
    run.add_argument("--server", default=suggest.DEFAULT_SERVER)
    mode = run.add_mutually_exclusive_group()
    mode.add_argument("--submit", action="store_true",
                      help="really submit and record; without it, a dry run")
    mode.add_argument("--save", metavar="DIR",
                      help="send nothing; leave a plan per locale here for `send`")
    send = sub.add_parser("send", help="send the plans `run --save` left, one by one")
    send.add_argument("--plans", required=True, metavar="DIR")
    send.add_argument("--known-ref", action="append",
                      help="a git ref whose records count as already suggested; repeatable")
    send.add_argument("--server", default=suggest.DEFAULT_SERVER)
    send.add_argument("--submit", action="store_true",
                      help="really submit and record; without it, a dry run")
    absorb = sub.add_parser("absorb", help="merge trackers and dismissals from other trees")
    absorb.add_argument("--project", choices=PROJECTS, help="only this project's records")
    absorb.add_argument("sources", nargs="+", help="directories laid out like the repository")
    summary = sub.add_parser("summary", help="pull request body for what --base lacks")
    summary.add_argument("--project", required=True, choices=PROJECTS)
    summary.add_argument("--base", default="origin/main", help="git ref to compare with")
    summary.add_argument("--link-base",
                         help="URL that repository paths are appended to, for omitted items")
    args = ap.parse_args()
    return {"run": cmd_run, "send": cmd_send, "absorb": cmd_absorb, "summary": cmd_summary}[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
