# Mozilla accounts l10n QA

Localization quality review for **Mozilla accounts**: sign-up and sign-in,
account settings, two-step authentication and recovery, the transactional
emails the service sends, and the subscription and payment pages.

| | |
|---|---|
| Repository | [`mozilla/fxa-content-server-l10n`](https://github.com/mozilla/fxa-content-server-l10n) |
| Format | Fluent — six files per locale under `locale/<code>/` |
| Source | `locale/en/` in the same repository |
| Locales checked | 4 — de, fr, it, sl (from [`config.yaml`](config.yaml)) |
| Pontoon | [`mozilla-accounts`](https://pontoon.mozilla.org/projects/mozilla-accounts/) |
| Workflow | **Actions → Mozilla accounts l10n QA** |

Results arrive as a pull request on `l10n-qa/mozilla_accounts`, separate
from the other projects so no team reads another's findings.

Start at [`../reports/mozilla_accounts.md`](../reports/mozilla_accounts.md),
then the per-locale report at `../reports/<locale>/mozilla_accounts.md`,
which sits beside that locale's reports for the other projects.

## How this differs from the other projects

Everything format-agnostic is shared, in [`../lib/`](../lib/).

**Firefox's layout, one level down.** The reference and every locale sit
side by side, `locale/en/settings.ftl` beside `locale/it/settings.ftl`, so
this is the `mirrored` layout with `repos.source.locale_path: locale/en`.
File keys are relative to `locale/<code>/`, which is also how Pontoon names
the resources.

**Locale directories use underscores** — `pt_BR`, `es_ES`, `sv_SE`.
`locales:` holds Mozilla codes (`pt-BR`), and `locale_path:
locale/{locale_underscore}` converts them for the path alone; state,
reports and Pontoon keep the Mozilla code. Where a bare directory sits
beside an underscore one (`sv` and `sv_SE`, `pt` and `pt_PT`, `fy` and
`fy_NL`, `es` and `es_ES`), the underscore one is what Pontoon writes; the
bare ones are touched only by the product's string merges.

**Brand terms carry grammatical parameters.** Localized files call
`-product-mozilla-account` and `-brand-firefox` with `case:` and
`capitalization:` hundreds of times. `term_params` — shared with Firefox,
in [`../lib/fluent_checks.py`](../lib/fluent_checks.py) — catches a call
whose parameter the locale's term does not select on, which silently
renders the default form. The review prompt tells the model it cannot see
those parameters, so it does not judge the case of a brand name it was
shown as a bare placeable.

**A from-scratch review batches through the API.** `settings.ftl` alone
holds about 1,300 messages. `--baseline-strategy agent` still works, with
one partition per file (auth, react and branding together).

## What is deliberately not checked

Each decision was taken against the repository, not assumed:

| Not run | Why |
|---|---|
| `accesskey` | not one `accesskey` attribute in the reference: these are web pages and emails |
| `selectors` | subsumed by `variables`, as in Firefox |
| `placeholders`, `escaping` | printf and Android concepts with no counterpart in Fluent |
| `variant_spelling` | no variant locale is configured |

What is left is `variables`, `term_params`, `plurals`, `markup`,
`ui_references` and `typography`. Before Italian was configured, all six
were run over the 86 locale directories in the repository: 124 findings in
36 locales, and nothing in Italian. That sweep also found 25 `plurals`
findings in `gn`, `tg` and `tt` that were the tool's fault: CLDR has no
plural data for them, and babel answers that exactly as it answers "only
`other`". Plural categories now come from Pontoon first
(`lib/pontoon_plurals.json`, refreshed with `python lib/plurals.py
--refresh`), and those 25 are pinned as not-a-defect.

## Running it

From the repository root:

```bash
# deterministic checks only, writes nothing
.venv/bin/python lib/run.py --project mozilla_accounts --locale it --no-llm --dry-run \
    --l10n-dir ~/github/fxa-content-server-l10n --source-dir ~/github/fxa-content-server-l10n

# the real thing
# keys in secrets.env (copy secrets.env-dist), or export them
.venv/bin/python lib/run.py --project mozilla_accounts --locale it \
    --l10n-dir ~/github/fxa-content-server-l10n --source-dir ~/github/fxa-content-server-l10n
```

Both `--dir` flags are the same path: the repository is its own reference.
They are used exactly as they are on disk, so pull first.

## Verifying a change

```bash
.venv/bin/python mozilla_accounts/tools/selftest.py --l10n-dir ~/github/fxa-content-server-l10n
```

The layout resolves both sides from `locale/`, Italian is complete and
silent on every check, and the checks catch defects that exist in the
repository today in other locales — `eu` and `su` translated the
*parameter name* of `-product-mozilla-accounts(capitalization: …)`, `eu`
swapped a `</span>` and a `<span>`, `ia` still uses a variable en dropped.
