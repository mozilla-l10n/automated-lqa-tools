"""Checks specific to Fluent and the legacy `.properties` files.

Everything that reasons about messages in the abstract is in `lib/checks.py`.
What is left here is Firefox's own: access keys paired with a label
attribute. Term parameters are Fluent rather than Firefox, and live in
`lib/fluent_checks.py` because Mozilla accounts runs them too.

Not run, and why -- checked against the repository rather than assumed:

``selectors``
    Subsumed by ``variables`` here. ``_vars()`` folds a message's selectors
    back into the variable set precisely so a plural message compares equal
    to a flattened one, and both checks then measure the same thing against
    the same ``_message_vars(src)``. Across all twenty locales `selectors`
    raised 7 findings and `variables` had already raised every one of them,
    on the same string. Two findings for one defect is a false positive with
    extra steps, and this one was invisible until `merge` stopped letting
    them overwrite each other. Android runs `selectors` and not `variables`,
    which is the same trade made the other way round.
"""

from __future__ import annotations

import re

import common_checks as common
import fluent_checks
from common_checks import Health, _mk, _message_vars, _selectors, _vars  # noqa: F401
from findings import Finding
from fluent_checks import _term_calls, check_term_params  # noqa: F401

# Only attributes that carry a *visible* label, because an access key is
# underlined in one and is meaningless without one.
#
# `aria-label`, `tooltiptext`, `title` and `placeholder` were all in this
# list and all produced false positives, because the first present partner
# wins: fr's `bookmarks-toolbar` was checked against its `.aria-label`
# ("Marque-pages") instead of its `.toolbarname` ("Barre personnelle"),
# which does contain the B, and the same happened in es-AR, es-ES and id.
# The context-menu icon buttons (`main-context-menu-back-2`,
# `main-context-menu-stop`, ...) carry only `.tooltiptext` and
# `.aria-label`, so there is no visible label at all and the check cannot
# apply -- with the list trimmed they resolve to no partner and are skipped
# rather than measured against a screen-reader name.
#
# Trimming also unmasked two real defects the tooltip had been covering for:
# fy-NL `styleeditor-save-button` (value "Bewarje", key `s`) and it
# `detail-contributions-button` (value "Fai una donazione", key `C`), both
# of which were passing on a `.tooltiptext`/`.title` that happened to
# contain the letter.
_ACCESSKEY_PARTNERS = ("label", "value", "toolbarname")


def check_accesskeys(locale, l10n, source) -> list[Finding]:
    """An access key that does not occur in the label it belongs to."""
    out = []
    flat: dict[str, str] = {}
    for (file, mid), msg in l10n.items():
        flat[mid] = msg.value or next(iter(msg.props.values()), "")

    ref = re.compile(r"\{\s*(-[^}\s]+)\s*\}")

    def expand(text: str, depth: int = 0) -> str:
        if depth > 3:
            return text
        return ref.sub(lambda m: expand(flat.get(m.group(1), ""), depth + 1), text)

    for key, msg in l10n.items():
        for prop, value in msg.props.items():
            if not prop.endswith("accesskey"):
                continue
            akey = value.strip()
            if len(akey) != 1:
                continue
            base = prop[: -len("accesskey")]
            label = None
            candidate = None
            for candidate in [base + p for p in _ACCESSKEY_PARTNERS] + ["", *_ACCESSKEY_PARTNERS]:
                if candidate in msg.props and candidate != prop:
                    label = msg.props[candidate]
                    break
            # An empty label is no label: nothing to underline, so there is
            # nothing to check rather than a key that is trivially absent.
            if not label:
                continue
            if akey.lower() in expand(label).lower():
                continue
            # en-US carries a handful of access keys that are not in their own
            # label (`inspect` -> Q). The locale inherited those; they are not
            # its defect, and the runbook says so explicitly.
            src = source.get(key)
            if src is not None:
                src_key = src.props.get(prop, "").strip()
                src_label = src.props.get(candidate)
                if src_label is not None and len(src_key) == 1:
                    if src_key.lower() not in src_label.lower():
                        continue
            out.append(
                _mk(
                    locale,
                    msg,
                    "A",
                    "accesskey",
                    f"Access key `{akey}` of `{msg.id}` is not present in its label",
                    current=akey,
                    rationale=(
                        f"The label is “{expand(label)}”. An access key not in "
                        "the label cannot be underlined and is unreachable by keyboard."
                    ),
                    impact=2,
                )
            )
    return out




CHECKS = {
    **common.CHECKS,
    **fluent_checks.CHECKS,
    "accesskey": lambda c: check_accesskeys(c.locale, c.l10n, c.source),
}


def run_all(project, locale, trees, counts):
    return common.run_all(project, locale, trees, counts, CHECKS)
