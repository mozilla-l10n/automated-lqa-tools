#!/usr/bin/env python3
"""Self-test for the Mozilla accounts project, against a real clone.

Same intent as the other suites: the checks must catch the defects that are
really there, and stay silent on everything correct. The layout gets its own
assertions, because this is the one mirrored project whose reference is a
directory inside the localization repository rather than a repository of
its own.

    python mozilla_accounts/tools/selftest.py --l10n-dir ~/github/fxa-content-server-l10n

The defects pinned here are in unconfigured locales:
Italian is clean on every deterministic check, and a suite that pinned
nothing could not tell a clean tree from a broken check. Locale codes are
the repository's directory names.
"""

from __future__ import annotations

import argparse
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(_HERE)), "lib"))

import checks  # noqa: E402
import config  # noqa: E402
import selftest_lib  # noqa: E402

# Real defects in fxa-content-server-l10n e4042bb930 (2026-12-05), each read
# in the file rather than taken from the check's word for it.
MUST_FIND = [
    # The parameter *name* was translated: `majuskulaz: "uppercase"` where
    # the term selects on `capitalization`, so every one of these renders
    # the term's default variant.
    ("eu", "term_params", "subplat-moz-terms"),
    ("su", "term_params", "moz-accounts-terms-url"),
    # `-brand-mozilla(ending: ...)` against a term that selects on `case`.
    ("hu", "term_params", "verify-title-3"),
    # `capitalization:` against a term that selects only on `case`.
    ("ru", "term_params", "terms-privacy-agreement-mozilla-2"),
    # `Sartu zure { ... }</span> berrespen-kodea<span>` -- the close and the
    # open swapped, against en's `<span> for your { ... }</span>`.
    ("eu", "markup", "signin-token-code-heading-2"),
    # A stale translation: en no longer passes `$currencyDisplayName`.
    ("ia", "variables", "select-tax-location-invalid-currency-change-default"),
    # Quotes the button as "Pokračovat"; the button reads "Pokračovat se
    # synchronizací".
    ("cs", "ui_references", "pair-download-step-continue-sync"),
    # Only [one] and [other], where the rest of pl's tree carries few/many.
    ("pl", "plurals", "datablock-download-success"),
]

# Defects the locale teams have since fixed. Listed rather than deleted, so
# "the check broke" and "the defect is gone" cannot be mistaken for each
# other.
FIXED_UPSTREAM: list = []

# Correct localization these checks really reported once.
NOT_A_DEFECT = [
    # babel answers a language CLDR has no plural data for (gn, tg, tt)
    # exactly as one with only `other`, so every `[one]` these teams were
    # asked for in Pontoon read as unreachable: 25 findings. Plural
    # categories now come from Pontoon first (lib/plurals.py).
    ("gn", "plurals", "datablock-copy-success"),
    ("tg", "plurals", "datablock-copy-success"),
    ("tt", "plurals", "lowRecoveryCodes-subject-2"),
]

# Locales and checks that must produce nothing.
MUST_BE_SILENT = [
    ("it", "variables", "Italian variables match en"),
    ("it", "term_params", "Italian term calls use parameters its terms select on"),
    ("it", "plurals", "Italian plurals mirror en"),
    ("it", "markup", "Italian markup is balanced"),
    ("it", "ui_references", "Italian quoted labels match the strings they name"),
    ("it", "typography", "Italian typography is consistent"),
]


def run(l10n_dir, project) -> int:
    suite = selftest_lib.Suite()
    check = suite.check
    results = selftest_lib.load_results(
        project, checks, l10n_dir, l10n_dir,
        [loc for loc, *_ in MUST_FIND + FIXED_UPSTREAM + NOT_A_DEFECT
         + MUST_BE_SILENT],
    )

    print("Layout: the reference is locale/en/ inside the same repository")
    health, _found, trees = results["it"]
    check(trees.source_root.endswith(os.path.join("locale", "en")),
          f"the source tree is rooted at locale/en ({trees.source_root})")
    check(trees.root.endswith(os.path.join("locale", "it")),
          f"the locale tree is rooted at locale/it ({trees.root})")
    check(len(trees.source) > 2000, f"en parses ({len(trees.source)} strings)")
    check(trees.source_files == trees.l10n_files,
          f"every file pairs by its relative path ({sorted(trees.source_files)})")
    check(all("/" not in f for f in trees.source_files),
          "file keys are relative to locale/<code>, so Pontoon resource paths match")
    check(not trees.syntax_errors and not trees.source_errors,
          "both sides parse cleanly")
    check(health.missing == 0,
          f"it: fully translated ({health.strings} of {len(trees.source)})")

    suite.section("A Mozilla code finds its underscore directory")
    import layout
    for code, directory in (("pt-BR", "pt_BR"), ("sv-SE", "sv_SE"), ("fy-NL", "fy_NL")):
        other = layout.load(project, code, l10n_dir, l10n_dir)
        check(other.root.endswith(os.path.join("locale", directory))
              and len(other.l10n) > 1000,
              f"{code} reads locale/{directory} ({len(other.l10n)} strings), "
              "the directory Pontoon writes, not the bare language one")

    suite.section("Brand terms are present, and called with parameters")
    terms = [k for k in trees.l10n if k[1].startswith("-")]
    check(any(k[0] == "branding.ftl" for k in terms),
          f"branding.ftl defines the terms ({len(terms)})")

    selftest_lib.must_find(suite, results, MUST_FIND)
    selftest_lib.fixed_upstream(suite, results, FIXED_UPSTREAM)
    selftest_lib.not_a_defect(suite, results, NOT_A_DEFECT)
    selftest_lib.must_be_silent(suite, results, MUST_BE_SILENT)

    suite.section("Project wiring")
    for absent in ("accesskey", "selectors", "placeholders", "escaping"):
        check(absent not in project.checks,
              f"`{absent}` is not run: it cannot fire in this project")
    check("term_params" in checks.CHECKS,
          "term_params comes from the shared Fluent module")
    check(project.baseline_strategy == "batched",
          "from-scratch reviews are batched, not agent-driven")
    check(project.locales == ["de", "fr", "it", "sl"],
          f"the configured locales are de, fr, it, sl ({project.locales})")

    selftest_lib.deliberate_flag_wiring(suite, project)
    selftest_lib.comment_is_evidence(suite, project)
    return suite.report()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--project", default="mozilla_accounts")
    ap.add_argument("--l10n-dir", default="~/github/fxa-content-server-l10n")
    args = ap.parse_args(argv)
    return run(os.path.expanduser(args.l10n_dir), config.load(args.project))


if __name__ == "__main__":
    raise SystemExit(main())
