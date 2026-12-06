"""Checks for Mozilla accounts.

Every check this project runs is shared: the format-agnostic ones from
`lib/common_checks.py`, and term parameters from `lib/fluent_checks.py`,
which Firefox runs too. This module composes the registry and records what
is deliberately *not* run -- each decision taken against the repository
rather than assumed (fxa-content-server-l10n, December 2026):

**No access-key check.** There is not one `accesskey` attribute in the
reference: these are web pages and emails, not XUL menus.

**No selectors check.** Subsumed by ``variables``, for the reason given in
`firefox/tools/checks.py`: both compare against the same
``_message_vars(src)``, so every selector it would report is already an
undefined variable.

**No placeholders or escaping.** printf placeholders and Android escaping
do not exist in Fluent.

**No variant_spelling.** The project has no variant locales configured;
add it with `variants:` if en-GB or en-CA are ever checked.

Term parameters matter more here than in Firefox: localized files call
``-product-mozilla-account`` and ``-brand-firefox`` with ``case:`` and
``capitalization:`` hundreds of times, so a term whose variants are renamed
in `branding.ftl` silently changes the case of every one of them.
"""

from __future__ import annotations

import common_checks as common
import fluent_checks

CHECKS = {**common.CHECKS, **fluent_checks.CHECKS}


def run_all(project, locale, trees, counts):
    return common.run_all(project, locale, trees, counts, CHECKS)
