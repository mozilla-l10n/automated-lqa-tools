"""A locale's landing page: where it stands in every product, and links in.

Opened when a locale is picked, at ``#/<locale>``. Built from the same
records as the reports -- ``<project>/state/<locale>/findings.json`` and
``meta.json``, plus the Pontoon suggestion records -- so its counts are the
ones the reports show. As with `site/progress.py`, only counts leave
``state/``: no finding, string or quote does.

Products are listed by open findings, most first. "Open" is what the report
calls open, which includes findings waiting for a re-read.
"""

from __future__ import annotations

import html
import json
import os

import bot
import findings

E = html.escape

# Short forms of `findings.IMPACT`, whose own wording is a sentence.
IMPACT = {1: "Broken output", 2: "Wrong content", 3: "Degraded language", 4: "Cosmetic"}


def _load(path: str, default):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def stats(project: str, rows: list, meta: dict, suggestions: list) -> dict:
    """One product's counts for one locale."""
    still_open = [f for f in rows if f.get("status") in findings.OPEN_STATUSES]
    return {
        "project": project,
        "open": len(still_open),
        "impact": {i: sum(1 for f in still_open if f.get("impact") == i) for i in IMPACT},
        "category": {c: sum(1 for f in still_open if f.get("category") == c)
                     for c in findings.CATEGORIES},
        "fixed": sum(1 for f in rows if f.get("status") == "fixed"),
        "strings": meta.get("strings") or 0,
        "missing": meta.get("missing") or 0,
        "last_run": meta.get("last_run") or "",
        "suggestions": bot._tally(suggestions),
    }


def collect(projects: list, locale: str, suggestions: list) -> list:
    """`stats` for each of ``projects`` (config objects), most open first."""
    out = []
    for p in projects:
        state = p.state_dir(locale)
        out.append(stats(
            p.name,
            _load(os.path.join(state, "findings.json"), []),
            _load(os.path.join(state, "meta.json"), {}),
            [s for s in suggestions if (s["project"], s["locale"]) == (p.name, locale)]))
    return sorted(out, key=lambda s: (-s["open"], s["project"]))


def _table(head: list, rows: list) -> str:
    """``rows`` hold ints, plain text, or ``(text, href)`` for a link."""
    def cell(c):
        if isinstance(c, tuple):
            return f'<td><a href="{E(c[1])}">{E(c[0])}</a></td>'
        if isinstance(c, int):
            return f'<td class="num">{c:,}</td>'
        return f"<td>{E(c)}</td>"
    return ("<table><thead><tr>" + "".join(f"<th>{E(h)}</th>" for h in head)
            + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(map(cell, r)) + "</tr>" for r in rows)
            + "</tbody></table>")


def render(locale: str, products: list, names: dict) -> str:
    def link(s):
        return names.get(s["project"], s["project"]), f"#/{locale}/{s['project']}"

    def total(*path):
        n = 0
        for s in products:
            for key in path:
                s = s[key]
            n += s
        return n

    several = len(products) > 1
    n_open = total("open")
    sent = total("suggestions", "sent")
    out = [
        f"<h1>{E(locale)} — localization QA</h1>",
        '<div class="tiles">',
        bot._tile("Open findings", f"{n_open:,}",
                  f"in {sum(1 for s in products if s['open'])} of {len(products)} products"
                  if several else ""),
        bot._tile("Broken output", f"{total('impact', 1):,}", "open, highest impact"),
        bot._tile("Fixed", f"{total('fixed'):,}", "to date"),
        bot._tile("Awaiting review in Pontoon", f"{total('suggestions', 'pending'):,}",
                  f"of {sent:,} suggestions sent"),
        "</div>",
        "<h2>Open findings by product</h2>",
        '<p class="muted">Select a product to open its report. Impact is how much '
        "a user would notice, from broken output down to cosmetic.</p>",
    ]
    rows = [[link(s), s["open"], *(s["impact"][i] for i in IMPACT), s["fixed"],
             s["last_run"] or "–"] for s in products]
    if several:
        rows.append(["Total", n_open, *(total("impact", i) for i in IMPACT),
                     total("fixed"), ""])
    out.append(_table(["Product", "Open", *IMPACT.values(), "Fixed", "Last run"], rows))

    if n_open:
        shown = [s for s in products if s["open"]]
        out += ["<h2>Open findings by category</h2>",
                _table(["Category", *(names.get(s["project"], s["project"]) for s in shown)],
                       [[f"{c}. {label}", *(s["category"][c] for s in shown)]
                        for c, label in findings.CATEGORIES.items()])]
    if sent:
        out += ["<h2>Pontoon suggestions</h2>",
                '<p class="muted">Fixes the <a href="#/bot">suggestion bot</a> proposed '
                "for this locale, to date.</p>",
                _table(["Product", "Sent", "Approved", "Rejected", "Awaiting review"],
                       [[names.get(s["project"], s["project"]),
                         *(s["suggestions"][k] for k in ("sent", "approved", "rejected", "pending"))]
                        for s in products if s["suggestions"]["sent"]])]
    out += ["<h2>Strings</h2>",
            _table(["Product", "Strings", "Missing"],
                   [[names.get(s["project"], s["project"]), s["strings"], s["missing"]]
                    for s in products])]
    return "\n".join(out)
