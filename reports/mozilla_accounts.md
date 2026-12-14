# Mozilla accounts (sign-in, settings, emails, subscriptions) — l10n QA

- **Generated:** 2026-12-14
- **Locales tracked:** 4 (4 with recorded state)
- **Findings:** 226 raised, 126 fixed (55%), 89 open
- **Closed by a person:** 7 dismissed, 0 suppressed by rule
- **Closed by the fixer:** 4 — the suggestions workflow's model judged them wrong or could not confirm them; no person has decided, and each lapses when its string changes

Counts come from `state/`, not from the rendered reports, so they always reflect what the pipeline recorded.

## Read these first

### Reads as a deliberate edit (0)

_None. The reviewer sets this flag only on a finding where the localized text changes what the product says about itself, its users or its behaviour; it is left unset on the vast majority of mistranslations._

### Broken output — impact 1 (3)

The value does not render as intended: a blank string, broken markup, a variable the source never passes.

`de` 2 · `sl` 1

- **`de`** `free-trial-start-message-halfyearly` — `payments-next.ftl`
    - `free-trial-start-message-halfyearly` references ['amount'], which en-US does not pass
    - Current: `Heute ist keine Zahlung erforderlich. Nach dem Ende der kostenlosen Testversion am { $endDate } werden Ihnen { $amount } pro 6 Monate berechnet.`
- **`de`** `free-trial-start-message-yearly` — `payments-next.ftl`
    - `free-trial-start-message-yearly` references ['amount'], which en-US does not pass
    - Current: `Heute ist keine Zahlung erforderlich. Nach dem Ende der kostenlosen Testversion am { $endDate } werden Ihnen { $amount } pro Jahr berechnet.`
- **`sl`** `terms-privacy-agreement-mozilla-2` — `settings.ftl`
    - `terms-privacy-agreement-mozilla-2` calls `-product-mozilla-accounts` with ['capitalization'], but that term selects on ['sklon', 'zacetnica']
    - Current: `{ -product-mozilla-accounts }: <mozillaAccountsTos>pogoji uporabe</mozillaAccountsTos> in <mozillaAccountsPrivacy>obvestilo o zasebnosti</mozillaAccountsPrivacy>`

### Wrong content — impact 2 (52)

Too many to list here; the per-locale counts are in the table below and every one of them is in `reports/<locale>/mozilla_accounts.md`.

| Locale | Last run | Mode | Commit | Strings | Missing | Open | Impact 1–2 | Fixed | Dismissed | Suppressed | Closed by fixer |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [de](de/mozilla_accounts.md) | 2026-12-14 | incremental | `cd1b21b1` | 2,341 | 0 | **6** | 6 | 85 | 1 | 0 | 0 |
| [fr](fr/mozilla_accounts.md) | 2026-12-14 | incremental | `cd1b21b1` | 2,341 | 0 | **2** | 1 | 24 | 0 | 0 | 0 |
| [it](it/mozilla_accounts.md) | 2026-12-14 | incremental | `cd1b21b1` | 2,341 | 0 | **0** | 0 | 8 | 1 | 0 | 1 |
| [sl](sl/mozilla_accounts.md) | 2026-12-14 | incremental | `cd1b21b1` | 2,341 | 0 | **81** | 48 | 9 | 5 | 0 | 3 |

**Impact 1–2** is the queue that matters: broken output and wrong content. Impact 3–4 is language polish and typography.

## Adding a locale

Add its code to `mozilla_accounts/config.yaml` and run the workflow. The first run has no stored state, so it takes the from-scratch baseline path over the whole tree; every run after that reviews only what changed.

## Flagging a false positive

Write a rule in `mozilla_accounts/locales/<code>/suppressions.yaml`, or better, a sentence in `mozilla_accounts/locales/<code>/conventions.md`. Both are re-applied to the entire backlog on the next run, so a rule added today retires findings raised months ago. See `docs/suppressions.md`.
