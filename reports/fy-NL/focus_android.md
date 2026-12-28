# Focus for Android l10n QA — fy-NL

| | |
|---|---|
| **Generated** | 2026-12-28 |
| **Locale tree** | `https://github.com/mozilla-l10n/android-l10n` @ `45c7e8cd6890` |
| **en-US reference** | `https://github.com/mozilla-l10n/android-l10n` @ `45c7e8cd6890` |
| **Previous run** | 2026-12-22 @ `dcc8e6c0977a` |
| **Mode** | incremental |
| **Strings reviewed this run** | 0 of 252 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for fy-NL: [Firefox for Android](android.md) · [Firefox](firefox.md)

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

- `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — 1

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

The count includes Firefox for Android's strings for this locale, which the same team translates, so both projects infer the same conventions. Nothing there is checked here.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-single` 26 | **curly-single** |
| apostrophe | `typographic` 117 | **typographic** |
| ellipsis | `char` 21 | **char** |
| dash | `en` 6 | **en** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

### Proposed conventions — not applied (1)

Recurring reasons in this locale's tool-written dismissals. Nothing here reaches the reviewer until a person adds it to `focus_android/locales/fy-NL/conventions.md`; an inferred reason is a model's guess at why a Pontoon reviewer said no.

- In developer-tools strings, English DOM/debugger technical terms such as 'node' and 'breakpoint' may deliberately be left untranslated. Do not flag them as untranslated or suggest a Frisian rendering (e.g. do not change 'Node' or 'breakpoint' to a Frisian word like 'Brekpunt'). Examples: 'Node' in markup-context-menu-break-on-node-removal; 'breakpoint' in debugger-editor-disable/enable/remove-breakpoints-on-line. Real errors in the rest of the string (grammar, spelling of the Frisian words) are still defects.
    _Behind it: 4 dismissals, 1 of them rejected in Pontoon._

    - `markup-context-menu-break-on-node-removal` (firefox) — _rejected, reviewer's comment_: FuCRYUMI0a4YWn6RR8XbLCpsI2M: <p>‘Node’ should not be translated being an English term.</p>
    - `debugger-editor-disable-breakpoints-on-line` (firefox) — _model_: unreliable finding: The sibling strings that supposedly use 'Brekpunt' can't be checked, and keeping the English 'breakpoint' is a plausible deliberate choice in the debugger.
    - `debugger-editor-enable-breakpoints-on-line` (firefox) — _model_: unreliable finding: The sibling strings that supposedly use 'Brekpunt' can't be checked, and keeping the English 'breakpoint' is a plausible deliberate choice in the debugger.
    - `debugger-editor-remove-breakpoints-on-line` (firefox) — _model_: unreliable finding: The sibling strings that supposedly use 'Brekpunt' can't be checked, and keeping the English 'breakpoint' is a plausible deliberate choice in the debugger.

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

_One line each in `locales/fy-NL/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (11)

- `about_content` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — auto-suggest (2026-11-06, string 417523ee): Frisian orthography customarily omits diacritics on capital letters (cf. 'Us Heit', 'Us Mem'), so 'Us' is the expected capitalized form of 'ús'.
- `content_description_dismiss_input` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — auto-suggest (2026-11-30, string be4fa543): unreliable finding: 'Fuortsmite' is a plausible Frisian rendering of 'Dismiss' for overlays; the claim it implies data deletion is not clearly established and 'Slute' is a preference.
- `crash_report_send_crash_label` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — auto-suggest (2026-11-06, string 3b5342fa): Frisian customarily drops the circumflex on a capital initial (as in 'Us Mem'), so 'Ungelok-' is the normal capitalized spelling.
- `dismiss_no_suggestions_prompt_button` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — auto-suggest (2026-11-30, string be4fa543): unreliable finding: 'Fuortsmite' is a plausible Frisian rendering of 'Dismiss' for a message; replacing it is a stylistic choice.
- `phone_feature_blocked_step_permissions` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — auto-suggest (2026-11-30, string 9b1fcd65): unreliable finding: The string names an Android system menu item, which on Frisian users' devices is shown in Dutch ('Machtigingen'), so matching that label is likely intentional; the finding itself is self-contradictory.
- `preference_advanced_summary` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — auto-suggest (2026-11-05, string 2f9db6da): The fy-NL tree writes capital Û as U (e.g. 'Untskoattelje'), and 'Untwikkelersark' is a correct compound for 'developer tools'.
- `preference_crashes` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — auto-suggest (2026-11-05, string 790b91f0): Mozilla fy-NL uses 'ûngelok' (e.g. ûngelokrapporten) as the term for software crashes, and capital Û is written U in this tree (cf. 'Untskoattelje').
- `preference_privacy_stealth_summary` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — auto-suggest (2026-11-30, string 4e36a264): unreliable finding: The sentence structure 'X ferstopje by ... en ... blokkearje' is understandable as is; adding articles is a stylistic clarification, not a clear error.
- `preference_state_off` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — auto-suggest (2026-11-06, string 1c0d693a): Frisian customarily omits diacritics on capital letters, so 'Ut' is the normal capitalized form of 'út'.
- `search_add_error_format` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — auto-suggest (2026-11-30, string 5d8e8bfc): unreliable finding: 'sykterm' is the regular Frisian compound (cf. 'sykmasine'); if anything the other string's 'syksterm' is the outlier, so changing this one is not confirmed as correct.
- `show_biometric_button_text` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — auto-suggest (2026-11-06, string 3a59d31b): Frisian customarily omits diacritics on capital letters, so 'Untskoattelje' is the normal capitalized spelling of 'ûntskoattelje'.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/fy-NL/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (8)

- `exit_fullscreen_with_back_button_short` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — fixed 2026-11-08
- `feedback_erase_custom_tab` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — fixed 2026-11-08
- `onboarding_first_screen_title` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — fixed 2026-11-08
- `preference_privacy_should_block_cookies_third_party_only_option` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — fixed 2026-11-08
- `preference_security_biometric_summary2` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — fixed 2026-11-08
- `preference_security_biometric_summary2` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — fixed 2026-11-08
- `search_add_manually_example` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — fixed 2026-11-08
- `tabs_tray_action_add_new_tab` — `mozilla-mobile/focus-android/app/src/main/res/values-fy-rNL/strings.xml` — fixed 2026-11-08
