"""The record of suggestions submitted to Pontoon.

One file per locale, ``<project>/pontoon_suggestions/<locale>.json``, written
by every path that submits: ``suggest.py upload --submit`` (a person's
edits), ``autosuggest.py run --submit`` (the model's) and
``suggest.py backfill`` (submissions made before this file existed). A
string listed here may be suggested again only for a different reason --
see `blocked`. A finding is asked about once: pending is waiting on a
reviewer, approved is done, and rejected was a person's answer. But a string
can carry more than one defect, and it used to be that the first suggestion
on it shut the rest out for good: fy-NL's ``set-password-message`` kept its
typo after an approved fix for something else.

``text`` and ``original`` are in Pontoon's simple rendering, which is what
its feed calls ``preview`` and its entities endpoint returns. For a Fluent
message with attributes that rendering is one part of it -- the value, or
the first attribute by name -- so a record also keeps ``full_text`` and
``full_original``, every part, whenever they differ. Read both through
`text_of`.

Only suggestions Pontoon actually stored are recorded, each with its review
``status`` (``pending`` until Pontoon answers), the ``status_date`` it last
changed and an optional ``comment``, typically why it was rejected.

``pontoon_pk`` is the ID of the translation in Pontoon, from the answer to
the upload. ``reviewer_note`` is what we tell the reviewer about the
suggestion, and ``posted_comment`` (``id``, ``author``, ``date``) says it was
posted there; see ``pontoon_comment.py``. ``comment`` is the other direction,
what the reviewer told us.

``pretranslation`` is true when the text replaced a pretranslation instead of
being added as a suggestion: it can reach the repository before anybody
reviews it. ``status`` is ``pending`` until somebody does.

``pontoon_review.py`` moves ``status`` on, from Pontoon's own record of the
review, and adds what it did about it: ``outcome`` (``approved``,
``adopted``, ``moved``, ``kept``, ``dismissed`` or ``obsolete``), a ``note``
saying why, ``pontoon_url``, a ``pontoon_pk`` the upload did not give, and for a dismissal the
``dismissal`` line it wrote. Records written before that have none of these
fields; read them with ``.get``.
"""

from __future__ import annotations

import json
import os
import subprocess

TRACKER_DIR = "pontoon_suggestions"


def path(project, locale: str) -> str:
    return os.path.join(project.root, TRACKER_DIR, f"{locale}.json")


def load(file: str) -> dict:
    if not os.path.exists(file):
        return {"suggestions": []}
    with open(file, encoding="utf-8") as fh:
        return json.load(fh)


def save(file: str, data: dict) -> None:
    data["suggestions"].sort(key=lambda s: (s["date"], s["file"], s["string_id"]))
    data = {"project": data.get("project"), "locale": data.get("locale"),
            **{k: v for k, v in data.items() if k not in ("project", "locale")}}
    os.makedirs(os.path.dirname(file), exist_ok=True)
    with open(file, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def identity(entry: dict) -> tuple:
    return (entry["file"], entry["string_id"], entry["text"])


def text_of(record: dict, field: str) -> str:
    """``original`` or ``text`` in full: every part of the message."""
    return record.get(f"full_{field}", record[field])


def blocked(records: list[dict], key: tuple, fids, *, now: tuple | None = None,
            new: tuple | None = None) -> str:
    """Why string ``key`` cannot be suggested again for ``fids``; "" if it can.

    ``now`` and ``new`` are ``(simple, full)`` renderings of the clone's
    current text and of the proposed one, when known; without them only the
    checks that need no text are made, so a worklist can be filtered before
    any file is read.
    """
    fids = set(fids)
    for r in records:
        if (r["file"], r["string_id"]) != tuple(key):
            continue
        status = r.get("status", "pending")
        if status == "pending":
            return "a suggestion on it is still waiting for a reviewer"
        if fids & set(r.get("fids") or []):
            return f"already suggested for the same finding ({status})"
        full = "full_original" in r
        if now is not None and status == "approved" \
                and (now[1] if full else now[0]) == text_of(r, "original"):
            # A fix built on the old text would undo the approved one.
            return "an approved suggestion on it has not reached the repository yet"
        if new is not None and (new[1] if full else new[0]) == text_of(r, "text"):
            # Re-sending it would un-reject it in Pontoon.
            return f"this exact text was suggested before ({status})"
    return ""


def entry(*, date: str, group: str, file: str, string_id: str, server: str,
          slug: str, resource: str, key: list, fids: list[str],
          findings: list[str], source: str, original: str, text: str,
          full_original: str = "", full_text: str = "",
          reviewer_note: str = "", pontoon_pk: int | None = None,
          pretranslation: bool = False) -> dict:
    full = ({"full_original": full_original, "full_text": full_text}
            if (full_original or original, full_text or text) != (original, text)
            else {})
    return {
        "date": date,
        "group": group,
        "file": file,
        "string_id": string_id,
        "pontoon": {"server": server, "project": slug, "resource": resource,
                    "key": list(key)},
        "fids": fids,
        "findings": findings,
        "source": source,
        "original": original,
        "text": text,
        **full,
        "status": "pending",
        "status_date": date,
        "comment": "",
        **({"reviewer_note": reviewer_note} if reviewer_note else {}),
        **({"pontoon_pk": pontoon_pk} if pontoon_pk else {}),
        **({"pretranslation": True} if pretranslation else {}),
    }


def add(data: dict, new: dict) -> bool:
    """Append ``new`` unless the same text is already recorded for its string."""
    if identity(new) in {identity(s) for s in data["suggestions"]}:
        return False
    data["suggestions"].append(new)
    return True


def open_for(project, locale: str) -> tuple[str, dict]:
    """``(path, data)`` for a locale, with its header filled in."""
    file = path(project, locale)
    data = load(file)
    data.setdefault("project", project.name)
    data.setdefault("locale", locale)
    return file, data


def at(project, locale: str, ref: str) -> dict:
    """The locale's records at git ``ref``; empty if it had none there."""
    rel = os.path.relpath(path(project, locale), os.path.dirname(project.root))
    shown = subprocess.run(
        ["git", "-C", os.path.dirname(project.root), "show", f"{ref}:{rel}"],
        capture_output=True, text=True,
    )
    if shown.returncode:
        return {"suggestions": []}
    return json.loads(shown.stdout)


def changes(project, before: str, after: str | None = None) -> list[tuple[str, dict]]:
    """``(locale, record)`` for every Pontoon outcome new since ``before``.

    ``after`` is a git ref, or the working tree when None.
    """
    out = []
    for locale in project.locales:
        now = at(project, locale, after) if after else load(path(project, locale))
        was = {identity(s): s.get("outcome") for s in at(project, locale, before)["suggestions"]}
        out += [(locale, s) for s in now["suggestions"]
                if s.get("outcome") and was.get(identity(s)) != s.get("outcome")]
    return out
