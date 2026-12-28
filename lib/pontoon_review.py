#!/usr/bin/env python3
"""Record what Pontoon's reviewers did with the suggestions we sent.

Every suggestion Pontoon stored is listed in
``<project>/pontoon_suggestions/<locale>.json`` as ``pending``. This reads
the submitting account's translations back from Pontoon
(``/api/v2/users/<user>/translations/``) and moves each record on:

``approved``
    Recorded, and nothing else. The finding closes as **fixed** through the
    normal lifecycle once the sync changes the string in the repository:
    Pontoon approving it is not the repository changing, and closing it
    early would credit a fix nobody can see yet.

``rejected``
    What happens next depends on the string in the clone, rendered the way
    Pontoon renders it (``suggest.pontoon_preview``) and compared literally
    with what it said when the suggestion was sent:

    - it now reads as the suggestion: adopted through another submission,
      and the lifecycle records the fix;
    - it has moved to something else: the reviewer fixed it their own way or
      changed it for another reason. The finding stays open, and the next
      incremental review reads the new text and raises whatever is wrong
      with it on its own;
    - it has not moved: the reviewer said no. The string is dismissed in
      ``dismissed.txt`` with the reviewer's comment as the reason or, with
      no comment, a reason the model infers and is labelled as inferred.
      As in ``autosuggest``, a dismissal covers the whole string, so this
      only happens when every open finding on it is one the suggestion was
      for.

A record marked ``pretranslation`` replaced a pretranslation, and its
rejection says nothing for the text it replaced: that was machine output which
our upload rejected, not a translation the reviewer chose to keep. So it never
dismisses, and the repository still having our text is only the sync not having
caught up, not the text adopted.

A dismissal written here carries the ``pontoon-rejected`` tag and is this
tool's to withdraw: if the outcome later changes, or the string moves after
all, the line is removed and the finding comes back. A line a person wrote
is never touched.

An upload whose text Pontoon already has on that string as a rejected
translation -- an older one by someone else -- is not stored as a new
translation by the submitting account: Pontoon restores the existing one
(unrejects it), and the reviewer answers on *that*. The feed lists those
too when asked with ``include=restored`` (mozilla/pontoon#4649), flagged
``restored``, so one endpoint answers for both. Such a translation can
carry review history and comments from before it was restored; only what
happened from the day the suggestion was sent counts as its answer.

A suggestion Pontoon has not answered -- unreviewed, pretranslated, or simply absent from
the window that was read -- stays ``pending``. Not hearing back is not an
answer, the same rule as for the reviewer model.

Once a locale's dismissals are written, `proposals.refresh` looks for a
reason that keeps recurring among them and proposes it as a convention.
It proposes only; ``conventions.md`` is a person's to edit.

The QA workflows run this for the last two weeks before each review, so the
dismissals take effect in the same run. ``--since`` reaches further back;
ranges longer than Pontoon's limit are read in windows.

    python lib/pontoon_review.py --project android --locale it \\
        --l10n-dir ~/github/android-l10n            # show; writes nothing
    ... --write                                     # record it
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import sys
import urllib.error
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import config  # noqa: E402
import local_secrets  # noqa: E402
import dismiss  # noqa: E402
import findings as findings_mod  # noqa: E402
import layout  # noqa: E402
import proposals  # noqa: E402
import suggest  # noqa: E402
import tracker  # noqa: E402
from llm_incremental import _call, _close, language_of  # noqa: E402

PONTOON_TAG = "pontoon-rejected"
DEFAULT_USER = "l10n-qa-bot"
# Pontoon answers for an account under the name chosen in its profile, but names
# the author of a comment by the internal username behind it.
INTERNAL_USERNAMES = {DEFAULT_USER: "V44eFCZ5-QJsScR8gBcqjr9g-aQ"}
DEFAULT_DAYS = 14
# Pontoon refuses a range spanning more than this many days.
MAX_DAYS = 30
ANSWERED = ("approved", "rejected")


# --- reading Pontoon -----------------------------------------------------------

def entity_of(key: list) -> str:
    """The ``entity`` the API returns for Pontoon key ``key``: innermost first."""
    return " • ".join(reversed(key))


def windows(start: datetime.date, end: datetime.date) -> list[tuple]:
    """``[start, end]`` cut into inclusive ranges Pontoon accepts."""
    out = []
    while start <= end:
        stop = min(end, start + datetime.timedelta(days=MAX_DAYS))
        out.append((start, stop))
        start = stop + datetime.timedelta(days=1)
    return out


def fetch(server: str, user: str, slug: str, locale: str, start, end,
          token: str, get=suggest._get_json) -> list[dict]:
    """Every translation by ``user``, or restored by them, that changed in range."""
    seen = {}
    for a, b in windows(start, end):
        query = urllib.parse.urlencode({
            "project": slug, "locale": locale,
            "start_date": a.isoformat(), "end_date": b.isoformat(),
            # Translations by others the account restored by uploading
            # their text (see the module docstring).
            "include": "restored",
        })
        url = (f"{server}/api/v2/users/{urllib.parse.quote(user)}/translations/"
               f"?{query}")
        while url:
            data = get(url, token)
            for row in data.get("results", []):
                seen[row["translation_pk"]] = row
            url = data.get("next")
    return list(seen.values())


def match(record: dict, results: list[dict]) -> dict | None:
    """The Pontoon translation that is this suggestion, or None.

    By ID when the record has one. Without it the text has to be equal as well as the entity: a later suggestion with
    different text on the same string is a different suggestion. Compared
    with the feed's ``preview``, which is Pontoon's simple preview -- the
    form `suggest.pontoon_preview` gives the record -- and not with
    ``value``: that is the whole message in moz-l10n's JSON model, which
    nothing here holds.
    """
    if record.get("pontoon_pk"):
        return next((r for r in results
                     if r["translation_pk"] == record["pontoon_pk"]), None)
    p = record["pontoon"]
    entity = entity_of(p["key"])
    found = [r for r in results
             if r["project"] == p["project"] and r["resource"] == p["resource"]
             and r["entity"] == entity
             and r["preview"] == record["text"]
             # The preview is one part of a message with attributes, so two
             # suggestions on different attributes look alike in it; the
             # feed's whole message tells them apart.
             and ("full_text" not in record
                  or suggest.full_preview_of_feed(r) == record["full_text"])]
    if not found:
        return None
    return max(found, key=lambda r: max(filter(None, (
        r.get("date"), r.get("approved_date"), r.get("unapproved_date"),
        r.get("rejected_date"), r.get("unrejected_date")))))


def same_account(username: str | None, user: str) -> bool:
    return username is not None and username in (user, INTERNAL_USERNAMES.get(user))


def is_ours(comment: dict, user: str) -> bool:
    """Whether ``user``, the account that sends the suggestions, wrote it.

    By author and not by text: a comment whose record was lost must still not
    read as a reviewer's.
    """
    return same_account((comment.get("author") or {}).get("username"), user)


def _sent_after(record: dict) -> str:
    return (datetime.date.fromisoformat(record["date"])
            - datetime.timedelta(days=1)).isoformat()


def since_sent(record: dict, result: dict) -> list[dict]:
    """The comments on ``result`` made since ``record`` was sent."""
    return [c for c in result.get("comments") or []
            if (c.get("date") or "9999")[:10] >= _sent_after(record)]


def answer(record: dict, result: dict | None, user: str = DEFAULT_USER) -> dict | None:
    """``result`` as an answer to ``record``, or None if it cannot be one.

    A restored translation keeps the dates and comments of its earlier life,
    and an own translation can be matched by a later suggestion of the same
    text. A review dated before the suggestion was sent answered something
    else, and a comment from then explains something else. One day of slack:
    the record's date is the runner's, Pontoon's is UTC.

    Our own comment (`pontoon_comment`) is left out: taken for the reviewer's,
    it would be recorded as the reason for rejecting what it argues for.
    """
    if result is None:
        return None
    status = result["status"]
    if status in ANSWERED and (result.get(f"{status}_date") or result["date"])[:10] < _sent_after(record):
        return None
    return dict(result, comments=[c for c in since_sent(record, result)
                                  if not is_ours(c, user)])


# --- deciding --------------------------------------------------------------------

def comment_text(result: dict) -> str:
    return "; ".join(
        f"{(c.get('author') or {}).get('username') or 'deleted user'}: "
        f"{' '.join(c['content'].split())}"
        for c in result.get("comments") or [] if c.get("content", "").strip()
    )


def decide(record: dict, result: dict | None, current: str | None,
           open_fids: set[str]) -> dict | None:
    """The fields that change on ``record``, or None if nothing does.

    ``current`` is the string in the clone, rendered as the record holds it
    (in full, `tracker.text_of`), None if the clone no longer has it;
    ``open_fids`` are the open findings on the
    same string, whatever raised them. Pure, so the tests can pin it.
    ``needs_reason`` asks the caller for an inferred reason; ``dismiss``
    says whether a dismissal is wanted.
    """
    if result is None or result["status"] not in ANSWERED:
        return None
    status = result["status"]
    if status == record.get("status") and record.get("outcome"):
        return None
    when = (result.get(f"{status}_date") or result["date"])[:10]
    out = {"status": status, "status_date": when,
           "pontoon_pk": result["translation_pk"],
           "pontoon_url": result.get("url", ""),
           "comment": comment_text(result), "dismiss": False,
           "needs_reason": False}
    if status == "approved":
        return dict(out, outcome="approved", note=(
            "approved in Pontoon; the finding closes as fixed when the "
            "repository has the new text"))
    if current is None:
        return dict(out, outcome="obsolete",
                    note="rejected; the string is no longer in the repository")
    if record.get("pretranslation") and current in (
            tracker.text_of(record, "text"), tracker.text_of(record, "original")):
        return dict(out, outcome="kept", note=(
            "rejected; it had replaced a pretranslation, which nobody chose to "
            "keep either, so nothing is dismissed"))
    if current == tracker.text_of(record, "text"):
        return dict(out, outcome="adopted", note=(
            "rejected, but the repository now has this text, through another "
            "submission"))
    if current != tracker.text_of(record, "original"):
        return dict(out, outcome="moved", note=(
            "rejected, and the translation has changed since the suggestion; "
            "the finding stays open for the next review"))
    fids = set(record.get("fids") or [])
    if not fids:
        return dict(out, outcome="kept", note=(
            "rejected; sent without a finding, so there is nothing to dismiss"))
    if not open_fids & fids:
        return dict(out, outcome="kept",
                    note="rejected; its findings were already closed")
    others = open_fids - fids
    if others:
        return dict(out, outcome="kept", note=(
            f"rejected, but the string has {len(others)} other open finding(s), "
            "and a dismissal would cover them too; not dismissed"))
    return dict(out, outcome="dismissed", dismiss=True,
                needs_reason=not out["comment"],
                note="rejected with the translation unchanged; dismissed")


def reason_for(change: dict, inferred: str | None) -> str:
    if change["comment"]:
        return f"rejected in Pontoon: {change['comment']}"
    if inferred and inferred.strip().lower().rstrip(".") != "unclear":
        return ("rejected in Pontoon without comment; likely reason "
                f"(inferred): {inferred.strip()}")
    return "rejected in Pontoon without comment; reason unclear"


def _prefix(record: dict) -> str:
    """How every line this tool writes for ``record``'s string starts."""
    return f"{record['string_id']} @ {record['file']} — {PONTOON_TAG} ("


# --- the inferred reason -------------------------------------------------------

def _tool() -> dict:
    tool = {
        "name": "report_reasons",
        "description": "One likely rejection reason per string, or `unclear`.",
        "input_schema": {
            "type": "object",
            "properties": {"reasons": {"type": "array", "items": {
                "type": "object",
                "properties": {"ref": {"type": "integer"},
                               "reason": {"type": "string"}},
                "required": ["ref", "reason"],
            }}},
            "required": ["reasons"],
        },
    }
    _close(tool["input_schema"])
    return {**tool, "strict": True}


def infer_reasons(client, project, locale: str, items: list[dict]) -> dict[int, str]:
    """``{ref: reason}`` from one plain API request; no tools, no files."""
    with open(os.path.join(os.path.dirname(__file__), "prompts",
                           "rejection_reason.md"), encoding="utf-8") as fh:
        system = fh.read().format(
            language=language_of(locale), locale=locale,
            conventions=project.conventions(locale).strip()
            or "_No conventions recorded yet for this locale._")
    batch = json.dumps([{
        "ref": i, "string_id": r["string_id"], "source": r["source"],
        "original": r["original"], "rejected_suggestion": r["text"],
        "findings": r["findings"],
    } for i, r in enumerate(items)], ensure_ascii=False, indent=1)
    cfg = project.llm
    response = _call(client, cfg["model"], system, batch, _tool(), 4000,
                     effort=cfg.get("effort"))
    for block in response.content:
        if getattr(block, "type", "") == "tool_use" and block.name == "report_reasons":
            return {r["ref"]: r["reason"] for r in block.input.get("reasons", [])
                    if isinstance(r.get("ref"), int)}
    return {}


# --- one locale ------------------------------------------------------------------

def _current_reader(project, locale: str, l10n_dir: str, source_dir: str):
    trees = layout.load(project, locale, l10n_dir, source_dir)
    localized_of = suggest._localized_resolver(project, trees, l10n_dir)
    cache = {}

    def current(record: dict) -> str | None:
        path = os.path.join(l10n_dir, localized_of(record["file"]))
        if path not in cache:
            cache[path] = suggest._entries(path) if os.path.exists(path) else None
        if cache[path] is None:
            return None
        res, entries = cache[path]
        entry = entries.get(tuple(record["pontoon"]["key"]))
        if entry is None:
            return None
        # In the form the record compares with: in full where it has that.
        render = suggest.full_preview if "full_original" in record else suggest.pontoon_preview
        return render(res.format, entry)

    return current


def reconcile(project, locale: str, *, l10n_dir: str, source_dir: str,
              start, end, token: str, user: str = DEFAULT_USER,
              client=None, write: bool = False, log=print, get=suggest._get_json,
              current=None) -> dict:
    """Bring one locale's records up to date with Pontoon. Returns counts."""
    tpath, data = tracker.open_for(project, locale)
    records = data["suggestions"]
    counts: dict[str, int] = {}
    if not records:
        return counts
    current = current or _current_reader(project, locale, l10n_dir, source_dir)
    open_by_string: dict[tuple, set] = {}
    for f in findings_mod.load(project, locale):
        if f.status in findings_mod.OPEN_STATUSES:
            open_by_string.setdefault(f.key, set()).add(f.fid)

    results = {}
    for server, slug in sorted({(r["pontoon"]["server"], r["pontoon"]["project"])
                                for r in records}):
        results[(server, slug)] = fetch(server, user, slug, locale, start, end,
                                        token, get=get)

    decided, identified = [], False
    for record in records:
        server, slug = record["pontoon"]["server"], record["pontoon"]["project"]
        matched = match(record, results[(server, slug)])
        if matched and not record.get("pontoon_pk"):
            record["pontoon_pk"] = matched["translation_pk"]
            record["pontoon_url"] = matched.get("url", "")
            identified = True
        found = answer(record, matched, user)
        now = current(record)
        change = decide(record, found, now,
                        open_by_string.get((record["file"], record["string_id"]), set()))
        if change is None and record.get("outcome") == "dismissed" \
                and now is not None and now != tracker.text_of(record, "original"):
            # Dismissed because the reviewer kept the old text, which has now
            # moved after all: the dismissal no longer describes the string.
            change = {"outcome": "moved", "dismiss": False, "needs_reason": False,
                      "note": "rejected, then the translation changed; the "
                              "dismissal was withdrawn and the finding reopened"}
        if change is not None and found and found.get("restored"):
            change["note"] += (" (Pontoon restored an existing translation with "
                               "this text rather than storing a new one)")
        if change is not None:
            decided.append((record, change))

    wanting = [r for r, c in decided if c["needs_reason"]]
    inferred: dict[int, str] = {}
    if wanting and client is not None:
        try:
            inferred = infer_reasons(client, project, locale, wanting)
        except Exception as exc:  # noqa: BLE001 - a missing reason is not fatal
            log(f"  could not infer rejection reasons: {exc}")
    by_id = {id(r): i for i, r in enumerate(wanting)}

    path = dismiss.path(project, locale)
    to_remove = []
    for record, change in decided:
        if record.get("outcome") == "dismissed" and change["outcome"] != "dismissed":
            to_remove.append(_prefix(record))
            record.pop("dismissal", None)
        if change["dismiss"]:
            reason = reason_for(change, inferred.get(by_id.get(id(record))))
            record["dismissal"] = dismiss.line(
                record["string_id"], record["file"], PONTOON_TAG,
                change["status_date"], reason)
        for key in ("status", "status_date", "comment", "pontoon_pk",
                    "pontoon_url", "outcome", "note"):
            if key in change:
                record[key] = change[key]
        counts[record["outcome"]] = counts.get(record["outcome"], 0) + 1
        log(f"  {record['outcome'].upper():9} {record['string_id']}: {record['note']}")
        if record.get("dismissal"):
            log(f"            {record['dismissal']}")
    # Every run, not only on a change: a merge that let the base's copy of
    # dismissed.txt win would otherwise lose a line for good.
    to_add = [r["dismissal"] for r in records
              if r.get("outcome") == "dismissed" and r.get("dismissal")]

    if write:
        removed = dismiss.remove(path, to_remove)
        added = dismiss.append(path, to_add)
        if decided or identified:
            tracker.save(tpath, data)
        if removed or added:
            log(f"  {os.path.relpath(path, config.REPO_ROOT)}: "
                f"+{added} -{removed}")
    return counts


def main(argv=None) -> int:
    local_secrets.load("ANTHROPIC_API_KEY", "PONTOON_TOKEN")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--project", required=True)
    ap.add_argument("--locale", action="append", required=True,
                    help="repeatable, or `all` for every locale with records")
    ap.add_argument("--l10n-dir", required=True)
    ap.add_argument("--source-dir", help="defaults to --l10n-dir")
    today = datetime.date.today()
    ap.add_argument("--since", type=datetime.date.fromisoformat,
                    default=today - datetime.timedelta(days=DEFAULT_DAYS))
    ap.add_argument("--until", type=datetime.date.fromisoformat, default=today)
    ap.add_argument("--user", default=DEFAULT_USER)
    ap.add_argument("--no-llm", action="store_true",
                    help="never infer a reason; an uncommented rejection "
                         "reads 'reason unclear'")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args(argv)

    project = config.load(args.project)
    locales = args.locale
    if "all" in locales:
        locales = [loc for loc in project.locales
                   if os.path.exists(tracker.path(project, loc))]
    locales = [loc for loc in locales
               if tracker.load(tracker.path(project, loc))["suggestions"]]
    if not locales:
        print("no suggestions recorded; nothing to reconcile")
        return 0
    token = os.environ.get("PONTOON_TOKEN")
    if not token:
        print("::warning::PONTOON_TOKEN is not set; Pontoon review outcomes "
              "were not read")
        return 0
    client = None
    if not args.no_llm and os.environ.get("ANTHROPIC_API_KEY"):
        import anthropic
        client = anthropic.Anthropic()

    for locale in locales:
        print(f"== {project.name} {locale} ({args.since} → {args.until})")
        try:
            counts = reconcile(
                project, locale, l10n_dir=args.l10n_dir,
                source_dir=args.source_dir or args.l10n_dir,
                start=args.since, end=args.until, token=token, user=args.user,
                client=client, write=args.write)
        except (urllib.error.URLError, KeyError, ValueError) as exc:
            # A failure here must not stop the review that follows it.
            print(f"::warning::{locale}: could not read Pontoon: {exc}")
            continue
        print("  " + (", ".join(f"{k} {v}" for k, v in sorted(counts.items()))
                      or "no change"))
        # After the dismissals above, which are its evidence. Proposes only:
        # conventions.md is a person's to edit (see `proposals`).
        try:
            proposals.refresh(project, locale, client, write=args.write)
        except Exception as exc:  # noqa: BLE001 - must not stop the review
            print(f"::warning::{locale}: could not refresh convention proposals: {exc}")
    if not args.write:
        print("\ndry run: pass --write to record this")
    # Zero even when every locale failed: the QA review runs straight after
    # this, and must not be stopped by Pontoon being unreachable.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
