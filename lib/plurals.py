"""Plural-category facts, kept in one place.

Two independent sources of truth, and the plural check needs both:

``moz.l10n`` tells us whether a select is a *plural* at all. It annotates
the selector it parsed -- ``function="number"`` for ``{ $count -> [one] … }``
and ``function="string"`` for a custom select like Slovenian's grammatical
case parameter. Guessing from the variant keys instead would misread
``[one]`` used as an ordinary string key, and would miss a plural whose
categories are all unfamiliar.

**Pontoon** supplies the categories a language has, and the rule that
puts a number in one of them. Pontoon is what the translator works in: it
shows one field per category it lists for the locale and writes exactly
those back. So a variant it lists is one the translator was asked to fill
and cannot remove, and reporting it as one "the language does not have"
blames the locale for its tool. That happened with babel as the source:
CLDR has no plural data for Guarani, Tajik or Tatar, babel answers a
language it has no rule for exactly as it answers one with only `other`,
and every `[one]` those teams had been asked for was reported as dead.

Where the two disagree, Pontoon wins, in both directions: Guarani's
`[one]` is no longer reported, and Czech and Slovak `[many]` -- which CLDR
has for decimals but Pontoon does not ask for -- now is.

The data is a snapshot, ``pontoon_plurals.json``, refreshed by hand with
``python lib/plurals.py --refresh``: checks run offline and the suites are
hermetic, so nothing here calls Pontoon at run time. Categories and rule
come from the same record, so they cannot disagree about a number. babel
is the fallback for a code Pontoon does not know, and for fractional keys,
which gettext rules do not take.

CLDR is deliberately **not** used to decide that a variant is *missing*.
The categories a language possesses and the categories a UI string needs
are different questions: CLDR gives Mexican Spanish a ``many`` category for
compact notation, yet no Firefox Spanish string uses it, so requiring the
full CLDR set would flag every plural in the locale. Completeness is
measured from the locale's own tree instead; see ``check_plurals``.
"""

from __future__ import annotations

import gettext
import json
import os
import re

from moz.l10n.model import CatchallKey, Expression, SelectMessage, VariableRef

try:
    from babel import Locale
    from babel.core import UnknownLocaleError
except ImportError:  # pragma: no cover - babel is a hard requirement
    Locale = None
    UnknownLocaleError = Exception

# CLDR always allows `other`; babel's `tags` omits it when the rule set is
# trivial, so it is added back explicitly.
_ALWAYS = {"other"}

_NUMERIC = re.compile(r"^-?\d+(\.\d+)?$")

_cache: dict[str, object] = {}

PONTOON_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "pontoon_plurals.json")
PONTOON_API = "https://pontoon.mozilla.org/api/v2/locales/"
# The order Pontoon's `cldr_plurals` indices refer to (Locale.CLDR_PLURALS).
CLDR_ORDER = ("zero", "one", "two", "few", "many", "other")

_pontoon_data: dict | None = None
_pontoon_rules: dict[str, object] = {}


def _pontoon_locales() -> dict:
    global _pontoon_data
    if _pontoon_data is None:
        try:
            with open(PONTOON_PATH, encoding="utf-8") as fh:
                _pontoon_data = json.load(fh)["locales"]
        except FileNotFoundError:
            _pontoon_data = {}
    return _pontoon_data


def _pontoon_entry(locale: str) -> dict | None:
    """Pontoon's record for a Mozilla locale code, or None.

    Tried whole, then trimmed to two segments (``ja-JP-mac`` -> ``ja-JP``).
    Never to the bare language: ``pt`` is not ``pt-BR``, and a missing
    record falls back to babel rather than to a neighbour's.
    """
    data = _pontoon_locales()
    code = locale.replace("_", "-")
    for candidate in (code, "-".join(code.split("-")[:2])):
        if candidate in data:
            return data[candidate]
    return None


def _pontoon_rule(locale: str):
    """Number -> category, from Pontoon's gettext rule; None if unusable."""
    if locale in _pontoon_rules:
        return _pontoon_rules[locale]
    rule = None
    entry = _pontoon_entry(locale)
    if entry is not None:
        try:
            index_of = gettext.c2py(entry["rule"] or "0")
        except (ValueError, SyntaxError):
            index_of = None
        categories = entry["categories"]
        # A rule is only usable if it lands on every category Pontoon lists
        # and nothing past them. Eleven records do not (`aa` lists three
        # categories with the rule `0`, `pap` one with a two-way rule);
        # none is a configured locale, and for them babel resolves numeric
        # keys while the categories still come from Pontoon.
        if index_of is not None and (
            {index_of(n) for n in range(1000)} == set(range(len(categories)))
        ):
            def rule(n, index_of=index_of, categories=categories):
                index = index_of(n)
                return categories[index] if 0 <= index < len(categories) else None
    _pontoon_rules[locale] = rule
    return rule


def _parse_locale(locale: str):
    """babel's ``Locale`` for a Mozilla locale code, or None.

    Mozilla codes are BCP-47-ish (``es-MX``, ``fy-NL``, ``ja-JP-mac``); babel
    wants underscores and knows nothing of the ``-mac`` variant, so the code
    is tried whole, then trimmed to two segments, then to the bare language.
    One resolver for both the category set and the plural rule: they were
    two loops that tried different candidate lists, so they could disagree
    about a code like ``ja-JP-mac``.
    """
    if locale in _cache:
        return _cache[locale]
    parsed = None
    if Locale is not None:
        candidates = [locale.replace("-", "_")]
        if locale.count("-") >= 2:
            candidates.append("_".join(locale.split("-")[:2]))
        candidates.append(locale.split("-")[0])
        for candidate in candidates:
            try:
                parsed = Locale.parse(candidate)
                break
            except (UnknownLocaleError, ValueError, TypeError):
                continue
    _cache[locale] = parsed
    return parsed


def categories_for(locale: str) -> frozenset[str] | None:
    """Plural categories for a locale, or None if it cannot be resolved.

    Pontoon's list takes precedence; babel's CLDR data is used only for a
    code Pontoon does not know. A maintainer decision (2026-12-06): Pontoon
    defines the forms a team is asked for, so a variant outside them is
    reported even where CLDR has the category. That includes Czech and
    Slovak `[many]`, which CLDR keeps for decimals and Pontoon does not
    list -- about 150 such variants each in Firefox cs and sk, which arrive
    as one systemic item per locale rather than as separate findings.

    Returning None rather than guessing matters: an unrecognized locale code
    must disable the check, not produce findings against the wrong
    language's rules.
    """
    entry = _pontoon_entry(locale)
    if entry is not None:
        return frozenset(set(entry["categories"]) | _ALWAYS)
    parsed = _parse_locale(locale)
    if parsed is None:
        return None
    return frozenset(set(parsed.plural_form.tags) | _ALWAYS)


def is_numeric_key(key: str) -> bool:
    """`[0]` and `[1]` are exact-match keys, not plural categories."""
    return bool(_NUMERIC.match(key))


def _rule(locale: str):
    parsed = _parse_locale(locale)
    return parsed.plural_form if parsed is not None else None


def covered_categories(locale: str, keys) -> frozenset[str]:
    """Which plural categories a set of variant keys actually handles.

    Fluent matches an exact number before it matches a category, so
    ``[1]`` already covers whatever category the number 1 falls into --
    ``one`` in Spanish, ``one`` in Polish, ``other`` in Japanese. Treating
    a numeric key as "not a category" makes ``[1] … *[other]`` look like it
    is missing the singular, which is how en-US writes many of these and
    how locales correctly mirror them.
    """
    pontoon = _pontoon_rule(locale)
    rule = _rule(locale)
    out: set[str] = set()
    for key in keys:
        if is_numeric_key(key):
            # gettext rules take integers only; a fractional key goes to
            # babel, which handles CLDR's operands.
            use = pontoon if pontoon is not None and "." not in key else rule
            if use is not None:
                try:
                    category = use(float(key) if "." in key else int(key))
                except Exception:  # noqa: BLE001 - a weird key is just not a category
                    continue
                if category is not None:
                    out.add(category)
        else:
            out.add(key)
    return frozenset(out)


def variant_categories(msg) -> list[frozenset[str]]:
    """The variant keys of a SelectMessage, one set per selector position."""
    if not isinstance(msg, SelectMessage) or not msg.variants:
        return []
    width = max(len(k) for k in msg.variants)
    columns: list[set[str]] = [set() for _ in range(width)]
    for key in msg.variants:
        for index, part in enumerate(key):
            columns[index].add(part.value if isinstance(part, CatchallKey) else str(part))
    return [frozenset(c) for c in columns]


def plural_selectors(msg) -> list[frozenset[str]]:
    """Variant keys for each selector that moz.l10n parsed as a *number*.

    A message can select on several things at once, only some of which are
    plurals, so this returns one set of categories per numeric selector and
    skips the rest.
    """
    if not isinstance(msg, SelectMessage):
        return []
    columns = variant_categories(msg)
    if not columns:
        return []
    out: list[frozenset[str]] = []
    for index, selector in enumerate(msg.selectors):
        if index >= len(columns):
            break
        name = selector.name if isinstance(selector, VariableRef) else None
        declaration = msg.declarations.get(name) if name else None
        function = (
            declaration.function
            if isinstance(declaration, Expression)
            else None
        )
        if function == "number":
            out.append(columns[index])
    return out


def refresh(path: str = PONTOON_PATH) -> int:
    """Rewrite the snapshot from Pontoon's public locale API."""
    import datetime
    import urllib.request

    url = f"{PONTOON_API}?fields=code,cldr_plurals,plural_rule&page_size=1000"
    locales: dict[str, dict] = {}
    while url:
        request = urllib.request.Request(url, headers={"User-Agent": "llm-l10n-qa"})
        with urllib.request.urlopen(request, timeout=60) as response:
            page = json.load(response)
        for item in page["results"]:
            indices = [int(i) for i in item["cldr_plurals"].split(",") if i.strip()]
            locales[item["code"]] = {
                # Pontoon's own reading of an empty field.
                "categories": [CLDR_ORDER[i] for i in indices] or ["other"],
                "rule": item["plural_rule"] or "0",
            }
        url = page.get("next")
    # One locale per line: reviewable as a diff when Pontoon changes one.
    lines = [
        f"  {json.dumps(code)}: {json.dumps(locales[code], ensure_ascii=False)}"
        for code in sorted(locales)
    ]
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("{\n")
        fh.write(f' "source": {json.dumps(PONTOON_API)},\n')
        fh.write(f' "fetched": "{datetime.date.today().isoformat()}",\n')
        fh.write(' "locales": {\n' + ",\n".join(lines) + "\n }\n}\n")
    return len(locales)


if __name__ == "__main__":
    import sys

    if sys.argv[1:] != ["--refresh"]:
        raise SystemExit("usage: python lib/plurals.py --refresh")
    print(f"wrote {refresh()} locales to {PONTOON_PATH}")
