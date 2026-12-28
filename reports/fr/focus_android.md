# Focus for Android l10n QA — fr

| | |
|---|---|
| **Generated** | 2026-12-28 |
| **Locale tree** | `https://github.com/mozilla-l10n/android-l10n` @ `45c7e8cd6890` |
| **en-US reference** | `https://github.com/mozilla-l10n/android-l10n` @ `45c7e8cd6890` |
| **Previous run** | 2026-12-22 @ `dcc8e6c0977a` |
| **Mode** | incremental |
| **Strings reviewed this run** | 0 of 252 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for fr: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Firefox iOS](firefox_ios.md) · [Mozilla accounts](mozilla_accounts.md)

---

## Changes in this run

### 🆕 New findings (0)

_No new findings._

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
| Files | 1 |
| Strings | 252 |
| Missing strings | 1 |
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

**1 strings** are not translated yet, concentrated in:

- `mozilla-mobile/focus-android/app/src/main/res/values-fr/strings.xml` — 1

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

The count includes Firefox for Android's strings for this locale, which the same team translates, so both projects infer the same conventions. Nothing there is checked here.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `guillemet` 33 | **guillemet** |
| apostrophe | `typographic` 713 | **typographic** |
| ellipsis | `char` 21 | **char** |
| dash | `em` 2 | **em** |
| nbsp | `total` 258, `before-punctuation` 169, `space-before-punctuation` 62 | _mixed_ |
| register | `formal` 465 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

### Proposed conventions — not applied (1)

Recurring reasons in this locale's tool-written dismissals. Nothing here reaches the reviewer until a person adds it to `focus_android/locales/fr/conventions.md`; an inferred reason is a model's guess at why a Pontoon reviewer said no.

- Strings that hold only an access key (a single letter, e.g. the accesskey attribute of a menu or context-menu item) contain none of the label's wording. Do not raise findings about the label's wording on these strings, and do not suggest a fix that just repeats the current access key. Wording problems belong on the label string itself. Examples: main-context-menu-bookmark-link-3 (access key "M", finding was about "this page" in the label), markup-context-menu-paste-inner-html ("i"), markup-context-menu-paste-outer-html ("e"), text-action-copy-clean-link-to-highlight-2 ("C").
    _Behind it: 4 dismissals, 4 of them rejected in Pontoon._

    - `main-context-menu-bookmark-link-3` (firefox) — _rejected, reason inferred_: The suggestion is identical to the original accesskey “M”, so it fixes nothing, and the finding is about the label’s wording (“this page”), which this accesskey-only string doesn’t contain.
    - `markup-context-menu-paste-inner-html` (firefox) — _rejected, reason inferred_: The suggestion is the same as the original accesskey "i", so it changed nothing; the finding is about the label wording, which isn't in this string.
    - `markup-context-menu-paste-outer-html` (firefox) — _rejected, reason inferred_: The suggestion is the same as the original accesskey "e", so it changed nothing; the finding is about the label wording, which isn't in this string.
    - `text-action-copy-clean-link-to-highlight-2` (firefox) — _rejected, reason inferred_: The suggestion was the same as the original ("C"), so it changed nothing; the finding is about the wording of the label, not this accesskey value.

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

_One line each in `locales/fr/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (3)

- `content_description_back` — `mozilla-mobile/focus-android/app/src/main/res/values-fr/strings.xml` — auto-suggest (2026-11-09, string 0acb46a5): unreliable finding: "Précédent" is the standard French label for a back button and correctly conveys the action to screen-reader users; aligning it with the sibling string is a stylistic preference, not a mistranslation.
- `preference_phone_feature_notification` — `mozilla-mobile/focus-android/app/src/main/res/values-fr/strings.xml` — auto-suggest (2026-11-02, string d0da86d5): French UI idiomatically names this permission category in the plural ("Notifications"), as in Firefox's French site-permission settings.
- `preference_switch_autocomplete_topsites` — `mozilla-mobile/focus-android/app/src/main/res/values-fr/strings.xml` — auto-suggest (2026-11-02, string a1573859): In Focus this setting autocompletes from a bundled list of globally popular sites, not the user's history, so "sites les plus populaires" is accurate.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/fr/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (1)

- `qualified_text` — `mozilla-mobile/focus-android/app/src/main/res/values-fr/strings.xml` — fixed 2026-10-18
