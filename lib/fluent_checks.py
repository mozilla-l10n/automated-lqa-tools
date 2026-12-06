"""Checks for Fluent, shared by the projects that ship it.

Firefox (`firefox/`) and Mozilla accounts (`mozilla_accounts/`) are both
Fluent, so what is peculiar to the format lives here rather than being
copied into each project's `tools/checks.py` -- the same arrangement as
`android_checks.py` for the two Android projects.

**Term parameters.** A message calls a term with a parameter
(``{ -brand-firefox(case: "gen") }``) that the locale's own term does not
select on. Fluent falls back to the term's default variant, so the intended
form is silently never chosen.

Access keys stay in `firefox/tools/checks.py`: Mozilla accounts has none.
"""

from __future__ import annotations

from moz.l10n.model import Expression, PatternMessage, SelectMessage

from common_checks import _mk, _selectors
from findings import Finding


def _term_calls(msg) -> dict[str, frozenset]:
    """Term references and the parameter names each is called with."""
    calls: dict[str, frozenset] = {}

    def walk(pattern):
        for part in pattern:
            if isinstance(part, Expression) and isinstance(part.arg, str):
                if part.arg.startswith("-"):
                    calls[part.arg] = frozenset(part.options)

    if isinstance(msg, PatternMessage):
        walk(msg.pattern)
    elif isinstance(msg, SelectMessage):
        for variant in msg.variants.values():
            walk(variant)
    return calls


def check_term_params(locale, l10n, source) -> list[Finding]:
    """A term called with parameters its definition does not select on."""
    out = []
    term_selectors: dict[str, set[str]] = {}
    for (file, mid), msg in l10n.items():
        if not mid.startswith("-"):
            continue
        names: set[str] = set()
        for raw in msg.raw.values():
            names.update(_selectors(raw))
        term_selectors.setdefault(mid, set()).update(names)

    for key, msg in l10n.items():
        for prop, raw in msg.raw.items():
            for term, params in _term_calls(raw).items():
                if not params:
                    continue
                known = term_selectors.get(term)
                if known is None:
                    continue  # term defined elsewhere/not parsed: do not guess
                unused = set(params) - known
                if not unused or not known:
                    # A parameter a flat term ignores is harmless in Fluent
                    # (confirmed in the Dutch review), so only flag it when
                    # the term *does* select, on something else.
                    continue
                label = f"`{msg.id}`" + (f" (`.{prop}`)" if prop else "")
                out.append(
                    _mk(
                        locale,
                        msg,
                        "A",
                        "term_params",
                        f"{label} calls `{term}` with {sorted(unused)}, but that term "
                        f"selects on {sorted(known)}",
                        current=msg.props.get(prop, ""),
                        rationale=(
                            "The term falls back to its catch-all variant, so the "
                            "intended form is never selected."
                        ),
                        impact=1,
                    )
                )
    return out


CHECKS = {
    "term_params": lambda c: check_term_params(c.locale, c.l10n, c.source),
}
