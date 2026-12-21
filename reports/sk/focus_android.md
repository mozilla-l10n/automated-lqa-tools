# Focus for Android l10n QA — sk

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/android-l10n` @ `4430b5598a85` |
| **en-US reference** | `https://github.com/mozilla-l10n/android-l10n` @ `4430b5598a85` |
| **Previous run** | 2026-12-14 @ `8823d7cf075d` |
| **Mode** | incremental |
| **Strings reviewed this run** | 2 of 252 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for sk: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Firefox iOS](firefox_ios.md)

---

## Changes in this run

### 🆕 New findings (0)

_No new findings._

### ✅ Fixed since the last run (2)

- `certificate_details_verified_by_label` — `mozilla-mobile/focus-android/app/src/main/res/values-sk/strings.xml` — The feminine pronoun "ju" does not agree with the masculine "certifikát" it refers to.
    - Current: `Overil ju:`
    - Source: `Verified by:`
    - Suggest: `Overil:`
    - The label names the certificate authority that verified the certificate. "Certifikát" is masculine, so "ju" (feminine accusative) is the wrong form; it should be "ho". A bare "Overil:" also avoids the problem. The neighbouring nouns do not explain "ju" either: "pripojenie" is neuter.
- `preference_https_only_title` — `mozilla-mobile/focus-android/app/src/main/res/values-sk/strings.xml` — `preference_https_only_title` uses straight double quotes
    - Current: `Režim "Len HTTPS"`
    - Source: `HTTPS-Only Mode`
    - The locale's quote convention is `curly-double` (19 occurrences).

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
| Files | 1 |
| Strings | 252 |
| Missing strings | 0 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Android escaping (apostrophes, quotes, ampersands) | 0 |
| printf placeholder mismatches | 0 |
| Text quoting a UI label that no longer matches | 0 |
| Source-language spellings left unchanged | 0 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

The locale is complete against the en-US source.

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

The count includes Firefox for Android's strings for this locale, which the same team translates, so both projects infer the same conventions. Nothing there is checked here.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 22, `german-double` 6 | **curly-double** |
| apostrophe | `straight` 2 | **straight** |
| ellipsis | `char` 21 | **char** |
| dash | `en` 6 | **en** |
| nbsp | `total` 9, `space-before-punctuation` 1 | **total** |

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

### Dismissed by hand (0)

_Nothing dismissed._

_One line each in `locales/sk/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (0)

_Nothing closed by the fixer._

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/sk/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (9)

- `certificate_details_verified_by_label` — `mozilla-mobile/focus-android/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-21
- `preference_https_only_title` — `mozilla-mobile/focus-android/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-21
- `about_content` — `mozilla-mobile/focus-android/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `notification_browsing_session_channel_description` — `mozilla-mobile/focus-android/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `preference_privacy_block_ads_summary` — `mozilla-mobile/focus-android/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `preference_privacy_block_analytics_summary` — `mozilla-mobile/focus-android/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `preference_privacy_category_cookies` — `mozilla-mobile/focus-android/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `preference_privacy_stealth_summary` — `mozilla-mobile/focus-android/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `promote_search_widget_button_text` — `mozilla-mobile/focus-android/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
