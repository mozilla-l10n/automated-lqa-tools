# Focus for Android l10n QA — sl

| | |
|---|---|
| **Generated** | 2026-12-28 |
| **Locale tree** | `https://github.com/mozilla-l10n/android-l10n` @ `45c7e8cd6890` |
| **en-US reference** | `https://github.com/mozilla-l10n/android-l10n` @ `45c7e8cd6890` |
| **Previous run** | 2026-12-22 @ `dcc8e6c0977a` |
| **Mode** | incremental |
| **Strings reviewed this run** | 0 of 252 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for sl: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Firefox iOS](firefox_ios.md) · [Mozilla accounts](mozilla_accounts.md)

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

- `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — 1

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

The count includes Firefox for Android's strings for this locale, which the same team translates, so both projects infer the same conventions. Nothing there is checked here.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `straight-double` 25, `curly-double` 2 | **straight-double** |
| ellipsis | `char` 21 | **char** |
| dash | `en` 5 | **en** |
| register | `informal` 4, `formal` 81 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

### Proposed conventions — not applied (1)

Recurring reasons in this locale's tool-written dismissals. Nothing here reaches the reviewer until a person adds it to `focus_android/locales/sl/conventions.md`; an inferred reason is a model's guess at why a Pontoon reviewer said no.

- Bulleted/list items may start with a lowercase letter. Slovenian spelling rules for lists differ from English: items either start lowercase, or each item ends with final punctuation. Do not flag lowercase list items or ask for them to be capitalised (e.g. "upravitelj gesel", "zaupanja vredna shramba v oblaku"). A list remains defective if it mixes the two styles (one capitalised item among lowercase siblings), or if items are capitalised without closing punctuation.
    _Behind it: 3 dismissals, 3 of them rejected in Pontoon._

    - `preference_doh_increased_protection_info_2` (android) — _rejected, reviewer's comment_: vX1Hk3se1FZ1WU5PoOJOALMcZjw: <p>Glede na kontekst je v redu, da je mala začetnica. Slovenski pravopis ima malo drugačna pravila za alinejno naštevanje kot angleški. Bodisi morajo biti male začetnice, bodisi mora biti na koncu vsake alineje končno ločilo.</p>
    - `flow-recovery-key-download-storage-ideas-cloud` (mozilla_accounts) — _rejected, reason inferred_: The finding was likely wrong: the sibling item visible here ("upravitelj gesel") is also lowercase, so the list was already consistent and capitalizing only this item would break that.
    - `flow-recovery-key-download-storage-ideas-pwd-manager` (mozilla_accounts) — _rejected, reason inferred_: The finding was likely wrong: the sibling item visible here ("zaupanja vredna shramba v oblaku") is also lowercase, so the list was already consistent and capitalizing only this item would break that.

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

_One line each in `locales/sl/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (11)

- `dismiss_no_suggestions_prompt_button` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — auto-suggest (2026-11-09, string eab6c12f): unreliable finding: "V redu" is a common, acceptable label for a button that dismisses a prompt; the action is the same.
- `menu_share` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — auto-suggest (2026-11-03, string 76af4239): Slovenian typography and the sl Mozilla localization put a space before an ellipsis that follows a complete word (e.g. "Shrani kot …").
- `preference_exceptions_description` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — auto-suggest (2026-11-09, string d09e626c): unreliable finding: "zavračanje vsebine" is a plausible rendering of content blocking and no evidence of an established conflicting term is shown.
- `preference_https_only_summary3` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — auto-suggest (2026-11-09, string d6b1c3b4): unreliable finding: "vzpostaviti povezavo" implicitly refers to connecting to sites; the meaning is preserved.
- `preference_https_only_title` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — auto-suggest (2026-11-09, string b60e8bc8): Straight double quotes are the measured majority convention in the sl tree, and quoting a mode name is a legitimate stylistic choice.
- `preference_licensing_info` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — auto-suggest (2026-11-03, string a487408b): "Dovoljenje" is the standard Slovenian term for a software licence (e.g. GPL = "Splošno javno dovoljenje GNU").
- `preference_privacy_secure_mode` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — auto-suggest (2026-11-09, string e54b2d59): unreliable finding: "Skrivni način" is a reasonable rendering of Stealth; the alternative is a matter of preference.
- `preference_switch_autocomplete_topsites` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — auto-suggest (2026-11-09, string 4429dd49): unreliable finding: No inconsistent top-site term is shown; "glavne strani" is a plausible rendering.
- `search_add_error_duplicate_name` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — auto-suggest (2026-11-09, string 3f62f692): unreliable finding: Slovenian has no articles; the sentence naturally reads as some installed search engine using the name.
- `share_dialog_title` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — auto-suggest (2026-11-09, string 869b596f): unreliable finding: "preko" is an accepted standard variant of "prek" in Slovenian; the change is stylistic.
- `social` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — auto-suggest (2026-11-09, string bc37e965): unreliable finding: As a tracker category label, "Družbeni" (implied "sledilci") is plausibly acceptable.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/sl/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (1)

- `onboarding_first_screen_title` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — raised by `placeholders`, withdrawn 2026-08-24

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (8)

- `certificate_details_issued_to_label` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — fixed 2026-12-02
- `preference_auto_battery_theme` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — fixed 2026-11-16
- `notification_browsing_session_channel_description` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — fixed 2026-11-05
- `preference_autocomplete_title_remove` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — fixed 2026-11-05
- `preference_privacy_should_block_cookies_cross_site_option` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — fixed 2026-11-05
- `preference_privacy_should_block_cookies_yes_option2` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — fixed 2026-11-05
- `preference_safe_browsing_title` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — fixed 2026-11-05
- `tab_crash_report_description` — `mozilla-mobile/focus-android/app/src/main/res/values-sl/strings.xml` — fixed 2026-11-05
