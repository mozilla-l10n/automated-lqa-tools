# Mozilla accounts l10n QA — it

| | |
|---|---|
| **Generated** | 2026-12-28 |
| **Locale tree** | `https://github.com/mozilla/fxa-content-server-l10n` @ `5623319ed391` |
| **en-US reference** | `https://github.com/mozilla/fxa-content-server-l10n` @ `5623319ed391` |
| **Previous run** | 2026-12-22 @ `5fec1622fdf1` |
| **Mode** | incremental |
| **Strings reviewed this run** | 1 of 2,351 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for it: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (0)

_No new findings._

### ✅ Fixed since the last run (2)

- `auth-error-226-2` — `settings.ftl` — This string uses a straight apostrophe where the locale's convention is the typographic apostrophe.
    - Current: `un'altra`
    - Source: `Passkey limit reached. Delete one to create another.`
    - Suggest: `un’altra`
    - The locale's established convention is the typographic apostrophe (’), used 514 times in the tree, but this string has a straight ASCII apostrophe.
- `auth-error-226-2` — `settings.ftl` — `auth-error-226-2` uses a straight apostrophe
    - Current: `Hai raggiunto il limite di passkey. Eliminane una per crearne un'altra.`
    - Source: `Passkey limit reached. Delete one to create another.`
    - The tree uses ’ 515 times against 1 straight.

### ↩︎ Withdrawn — no longer considered a defect (0)

_Nothing withdrawn._

### 🔁 String changed, defect not verifiable — needs a re-read (0)

_Nothing to re-read._

### 🗑 Retired — the string no longer exists upstream (0)

_Nothing retired._

---

## 1. Health check

| Check | Result |
|---|---|
| Files | 6 |
| Strings | 2,351 |
| Missing strings | 0 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 0 |
| Text quoting a UI label that no longer matches | 0 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

The locale is complete against the en-US source.

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 5 | **curly-double** |
| apostrophe | `typographic` 516 | **typographic** |
| ellipsis | `char` 19 | **char** |
| dash | `en` 1 | **en** |
| register | `informal` 415 | **informal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (0)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 0 |
| 3 | Degraded language (grammar, spelling, terminology) | 0 |
| 4 | Cosmetic (typography, spacing) | 0 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

_Nothing in this category._

### C. Grammar, agreement & spelling

_Nothing in this category._

### D. Terminology, register & consistency

_Nothing in this category._

### E. Typography, punctuation & spacing

_Nothing in this category._

---

## 4. Appendix

### Dismissed by hand (1)

- `freeTrialEndingReminder-content-signature` — `auth.ftl` — pontoon-rejected (2026-12-06): rejected in Pontoon: mZuzEFP7EcmgBBTbvtgJP2LFFTY: <p>This is displayed after freeTrialEndingReminder-content-closing, which ends with a comma</p>

_One line each in `locales/it/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (1)

- `checkbox-payment-required-no-charge` — `payments-next.ftl` — auto-suggest (2026-12-06, string 3311ab34): unreliable finding: Whether the article is needed depends on the date format, which isn't visible here, and "fino a" plus a date is acceptable.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/it/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (10)

- `auth-error-226-2` — `settings.ftl` — fixed 2026-12-28
- `auth-error-226-2` — `settings.ftl` — fixed 2026-12-28
- `codes-reminder-description-create-codes` — `emails.ftl` — fixed 2026-12-07
- `churn-cancel-flow-thanks-valued-subscriber` — `payments-next.ftl` — fixed 2026-12-07
- `footer-nav-label` — `settings.ftl` — fixed 2026-12-07
- `pair2-authority-timeout-and-cancel-sync-settings-button` — `settings.ftl` — fixed 2026-12-07
- `permissions-page-title` — `settings.ftl` — fixed 2026-12-07
- `recent-activity-show-more-button` — `settings.ftl` — fixed 2026-12-07
- `report-signin-link-damaged-page-title` — `settings.ftl` — fixed 2026-12-07
- `signin-token-code-page-title` — `settings.ftl` — fixed 2026-12-07
