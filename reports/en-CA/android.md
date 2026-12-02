# Firefox for Android l10n QA — en-CA

| | |
|---|---|
| **Generated** | 2026-12-02 |
| **Locale tree** | `https://github.com/mozilla-l10n/android-l10n` @ `226bc011a2b6` |
| **en-US reference** | `https://github.com/mozilla-l10n/android-l10n` @ `226bc011a2b6` |
| **Previous run** | 2026-11-30 @ `4cdfb7b1098d` |
| **Mode** | incremental |
| **Strings reviewed this run** | 3 of 2,625 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for en-CA: [Firefox](firefox.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (1)

- `wrex_widget_remove_widget` — `mozilla-mobile/fenix/app/src/main/res/values-en-rCA/strings.xml` — The menu item uses title case ("Remove Widget") where the en-US source and Android menu style use sentence case.
    - Current: `Remove Widget`
    - Source: `Remove widget`
    - Suggest: `Remove widget`
    - en-CA follows en-US capitalization, and no en-CA convention calls for title case. Other menu items in this batch, such as "Move up" and "Move down", use sentence case, so this one is inconsistent.

### ✅ Fixed since the last run (0)

_Nothing was fixed._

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
| Files | 44 |
| Strings | 2,625 |
| Missing strings | 50 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Android escaping (apostrophes, quotes, ampersands) | 0 |
| printf placeholder mismatches | 0 |
| Plural / select selector mismatches | 0 |
| Text quoting a UI label that no longer matches | 0 |
| Source-language spellings left unchanged | 0 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

**50 strings** are not translated yet, concentrated in:

- `mozilla-mobile/fenix/app/src/main/res/values-en-rCA/strings.xml` — 26
- `mozilla-mobile/android-components/components/compose/menu/src/main/res/values-en-rCA/strings.xml` — 23
- `mozilla-mobile/android-components/components/compose/base/src/main/res/values-en-rCA/strings.xml` — 1

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

The count includes Focus for Android's strings for this locale, which the same team translates, so both projects infer the same conventions. Nothing there is checked here.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 19, `curly-single` 1 | **curly-double** |
| apostrophe | `typographic` 175 | **typographic** |
| ellipsis | `char` 21 | **char** |
| dash | `em` 3 | **em** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (1)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 0 |
| 3 | Degraded language (grammar, spelling, terminology) | 0 |
| 4 | Cosmetic (typography, spacing) | 1 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

_Nothing in this category._

### C. Grammar, agreement & spelling

_Nothing in this category._

### D. Terminology, register & consistency

_Nothing in this category._

### E. Typography, punctuation & spacing

- `wrex_widget_remove_widget` — `mozilla-mobile/fenix/app/src/main/res/values-en-rCA/strings.xml` — The menu item uses title case ("Remove Widget") where the en-US source and Android menu style use sentence case.
    - Current: `Remove Widget`
    - Source: `Remove widget`
    - Suggest: `Remove widget`
    - en-CA follows en-US capitalization, and no en-CA convention calls for title case. Other menu items in this batch, such as "Move up" and "Move down", use sentence case, so this one is inconsistent.

---

## 4. Appendix

### Dismissed by hand (0)

_Nothing dismissed._

_One line each in `locales/en-CA/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (0)

_Nothing closed by the fixer._

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/en-CA/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (0)

_Nothing fixed yet._
