#!/usr/bin/env python3
"""Tell Pontoon's reviewers why a suggestion was made, in a comment on it.

A record in ``<project>/pontoon_suggestions/<locale>.json`` carries the
comment as ``reviewer_note``: text written for this purpose, by the fixer
together with its edit (`autosuggest`) or with ``suggest.py note``. The
finding's own summary is not used. It is written for the backlog, may name
several strings at once, and describes the defect rather than the change the
reviewer is looking at.

`send` posts it right after the upload, on the translation whose ID Pontoon
returned (``pontoon_pk``), restored translations included, and records the
comment as ``posted_comment``. The token is the one that submitted the
suggestion, so both come from the same account; `pontoon_review` leaves that
account's comments out when it looks for a reviewer's reason. A comment that
fails is reported and left for later: the suggestion is already in Pontoon,
and a failure here must never look like a failure to send it.

Run as a script, this catches up on pending suggestions that have no comment,
sent before comments existed or whose comment failed:

    python lib/pontoon_comment.py               # report; writes nothing
    ... --draft                                 # save missing IDs, and write
                                                # missing notes with the model
    ... --submit                                # post the notes already saved

Drafting and posting are separate so that what is posted is exactly what was
there to be read. Each run asks Pontoon first: a suggestion reviewed in the
meantime, or already carrying our comment, is not commented on.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import json
import os
import sys
import urllib.error

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import config  # noqa: E402
import local_secrets  # noqa: E402
import pontoon_review  # noqa: E402
import suggest  # noqa: E402
import tracker  # noqa: E402
from llm_incremental import _call, _close, language_of  # noqa: E402

BATCH_SIZE = 20
# Reads of Pontoon and model calls made at once; comments are posted serially.
WORKERS = 4


# --- posting -------------------------------------------------------------------

def due(record: dict) -> bool:
    """Whether ``record`` has a comment to post and somewhere to post it."""
    return bool(record.get("status", "pending") == "pending"
                and record.get("pontoon_pk") and record.get("reviewer_note")
                and not record.get("posted_comment"))


def send(records: list[dict], token: str | None, save, *, user: str | None = None,
         log=print, post=suggest._post) -> int:
    """Post the comment of every record that is `due`. Returns how many failed.

    ``save`` is called after each one, so a run that dies does not forget a
    comment it posted. With ``user``, stops as soon as a comment turns out to
    have been posted by another account.
    """
    waiting = [r for r in records if due(r)]
    for i, record in enumerate(waiting):
        try:
            result = post(
                f"{record['pontoon']['server']}/api/v2/translation-comment/",
                json.dumps({"translation": record["pontoon_pk"],
                            "content": record["reviewer_note"],
                            # It already awaits review: nobody needs telling twice.
                            "notify": False}).encode(),
                "application/json", token, log=log)
        except (OSError, ValueError) as exc:
            # A timeout or an unreadable answer. It may have been posted, and
            # the script asks Pontoon before it posts again.
            result = {"error": "unreachable", "detail": str(exc)}
        if "error" in result:
            log(f"  NO COMMENT {record['string_id']}: {result['error']} "
                f"{str(result.get('detail', ''))[:200]}")
            if result["error"] in (401, 429, "unreachable"):
                # Not about this string: the rest would fail the same way.
                left = len(waiting) - i
                log(f"  {left} comment(s) left for pontoon_comment.py")
                return left
            continue
        author = (result.get("author") or {}).get("username", "")
        record["posted_comment"] = {"id": result.get("id"), "author": author,
                                    "date": (result.get("date") or "")[:10]}
        save()
        if user and not pontoon_review.same_account(author, user):
            raise SystemExit(f"stopped: PONTOON_TOKEN belongs to {author}, not {user}; "
                             f"one comment was posted, on {record.get('pontoon_url') or record['string_id']}")
    return sum(1 for r in waiting if not r.get("posted_comment"))


# --- drafting --------------------------------------------------------------------

def _tool() -> dict:
    tool = {
        "name": "report_notes",
        "description": "One comment for the reviewer per suggestion.",
        "input_schema": {
            "type": "object",
            "properties": {"notes": {"type": "array", "items": {
                "type": "object",
                "properties": {"ref": {"type": "integer"},
                               "comment": {"type": "string"}},
                "required": ["ref", "comment"],
            }}},
            "required": ["notes"],
        },
    }
    _close(tool["input_schema"])
    return {**tool, "strict": True}


def draft(client, project, locale: str, records: list[dict]) -> dict[int, str]:
    """``{index: note}`` for ``records``, from one plain API request."""
    with open(os.path.join(os.path.dirname(__file__), "prompts",
                           "reviewer_note.md"), encoding="utf-8") as fh:
        system = fh.read().format(language=language_of(locale), locale=locale)
    batch = suggest.shown([{
        "ref": i, "string_id": r["string_id"], "source": r["source"],
        "before": tracker.text_of(r, "original"), "after": tracker.text_of(r, "text"),
        "findings": r["findings"],
    } for i, r in enumerate(records)])
    cfg = project.llm
    response = _call(client, cfg["model"], system, batch, _tool(),
                     int(cfg.get("max_output_tokens", 16000)), effort=cfg.get("effort"))
    for block in response.content:
        if getattr(block, "type", "") == "tool_use" and block.name == "report_notes":
            return {n["ref"]: n["comment"].strip() for n in block.input.get("notes", [])
                    if isinstance(n.get("ref"), int) and 0 <= n["ref"] < len(records)
                    and n["comment"].strip()}
    return {}


# --- catching up -------------------------------------------------------------------

def catch_up(records: list[dict], results: list[dict], user: str) -> tuple[list[dict], dict]:
    """``(records still to comment on, counts)``, filling in what Pontoon knows.

    Sets a missing ``pontoon_pk``, and ``posted_comment`` where our comment is
    there but its record was lost. A suggestion Pontoon has already reviewed
    gets its ID and nothing else: `pontoon_review` records the review.
    """
    wanting, counts = [], {}

    def count(what):
        counts[what] = counts.get(what, 0) + 1

    for r in records:
        if r.get("status", "pending") != "pending" or r.get("posted_comment"):
            continue
        found = pontoon_review.match(r, results)
        if found is None:
            count("not found in Pontoon")
            continue
        if not r.get("pontoon_pk"):
            r["pontoon_pk"] = found["translation_pk"]
            r["pontoon_url"] = found.get("url", "")
            count("ID filled in")
        if found["status"] not in ("unreviewed", "pretranslated"):
            count("already reviewed")
            continue
        ours = [c for c in pontoon_review.since_sent(r, found)
                if pontoon_review.is_ours(c, user)]
        if ours:
            r["posted_comment"] = {"id": None, "author": user,
                                   "date": (ours[-1].get("date") or "")[:10]}
            count("already commented")
            continue
        count("to comment on")
        wanting.append(r)
    return wanting, counts


def _read(project, locale: str, data: dict, user: str, token: str) -> list[dict]:
    """Pontoon's side of a locale's pending suggestions without a comment."""
    pending = [r for r in data["suggestions"] if r.get("status", "pending") == "pending"
               and not r.get("posted_comment")]
    out = []
    for server, slug in sorted({(r["pontoon"]["server"], r["pontoon"]["project"])
                                for r in pending}):
        # A day of slack: the record's date is the runner's, Pontoon's is UTC.
        start = min(datetime.date.fromisoformat(r["date"]) for r in pending
                    if r["pontoon"]["project"] == slug) - datetime.timedelta(days=1)
        out += pontoon_review.fetch(server, user, slug, locale, start,
                                    datetime.date.today() + datetime.timedelta(days=1), token)
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--project", default="all", choices=[*config.project_names(), "all"])
    ap.add_argument("--locale", action="append", help="repeatable; default: all")
    ap.add_argument("--user", default=pontoon_review.DEFAULT_USER,
                    help="the account that sent the suggestions; PONTOON_TOKEN must be its own")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--draft", action="store_true",
                      help="save missing IDs and write missing notes with the model; posts nothing")
    mode.add_argument("--submit", action="store_true", help="post the notes already saved")
    args = ap.parse_args(argv)
    local_secrets.load("PONTOON_TOKEN", *(["ANTHROPIC_API_KEY"] if args.draft else []))
    token = os.environ.get("PONTOON_TOKEN")
    if not token:
        sys.exit("set PONTOON_TOKEN to the token of the account that sent the suggestions")
    if args.draft and not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("--draft needs ANTHROPIC_API_KEY")

    work = []
    for name in config.project_names() if args.project == "all" else [args.project]:
        project = config.load(name)
        for locale in args.locale or project.locales:
            path, data = tracker.open_for(project, locale)
            if any(r.get("status", "pending") == "pending" and not r.get("posted_comment")
                   for r in data["suggestions"]):
                work.append((project, locale, path, data))

    failed = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        reads = [pool.submit(_read, p, loc, data, args.user, token)
                 for p, loc, _, data in work]
        todo = []
        for (project, locale, path, data), read in zip(work, reads):
            try:
                wanting, counts = catch_up(data["suggestions"], read.result(), args.user)
            except (urllib.error.URLError, KeyError, ValueError) as exc:
                print(f"{project.name} {locale}: could not read Pontoon: {exc}")
                failed += 1
                continue
            print(f"{project.name} {locale}: "
                  + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
            if args.draft or args.submit:
                tracker.save(path, data)
            todo.append((project, locale, path, data, wanting))

        if args.draft:
            import anthropic
            client = anthropic.Anthropic()
            jobs = []
            for project, locale, path, data, wanting in todo:
                bare = [r for r in wanting if not r.get("reviewer_note")]
                for i in range(0, len(bare), BATCH_SIZE):
                    batch = bare[i:i + BATCH_SIZE]
                    jobs.append((project, locale, path, data, batch,
                                 pool.submit(draft, client, project, locale, batch)))
            for project, locale, path, data, batch, job in jobs:
                try:
                    notes = job.result()
                except Exception as exc:  # noqa: BLE001 - keep the other batches
                    print(f"{project.name} {locale}: no notes for {len(batch)} string(s): {exc}")
                    failed += 1
                    continue
                for i, note in notes.items():
                    batch[i]["reviewer_note"] = note
                tracker.save(path, data)
                failed += len(batch) - len(notes)

    for project, locale, path, data, wanting in todo:
        for r in wanting:
            print(f"  {project.name} {locale} {r['string_id']}: "
                  f"{r.get('reviewer_note') or '(no note yet; run --draft)'}")
        if args.submit:
            failed += send(wanting, token, lambda: tracker.save(path, data), user=args.user)
    if not args.submit:
        print("\nnothing posted; --submit posts the notes that are saved")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
