# Firefox for Android l10n QA — sk

| | |
|---|---|
| **Generated** | 2026-12-28 |
| **Locale tree** | `https://github.com/mozilla-l10n/android-l10n` @ `45c7e8cd6890` |
| **en-US reference** | `https://github.com/mozilla-l10n/android-l10n` @ `45c7e8cd6890` |
| **Previous run** | 2026-12-22 @ `dcc8e6c0977a` |
| **Mode** | incremental |
| **Strings reviewed this run** | 8 of 2,725 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for sk: [Firefox](firefox.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (1)

- `protections_dashboard_fingerprinters_no_details` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — "Fingerprinters" (trackers that fingerprint) is rendered as "odtlačky prehliadača" (the browser fingerprints themselves), so the text says Firefox blocks fingerprints that have domains.
    - Current: `domény známych odtlačkov prehliadača, ktoré blokuje. Podozrivé odtlačky prehliadača sa započítavajú`
    - Source: `%1$s shows the domains of known fingerprinters it blocks here. Suspected fingerprinters are counted, but their domains aren’t recorded.`
    - Suggest: `domény známych zberačov odtlačkov prehliadača, ktoré blokuje. Podozrivé zberače odtlačkov prehliadača sa započítavajú`
    - The source and comment refer to fingerprinters, the tracking entities whose domains get recorded. A fingerprint has no domain and is not something you block. To my knowledge, Slovak Firefox uses "zberače odtlačkov prehliadača" for fingerprinters.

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
| Strings | 2,725 |
| Missing strings | 6 |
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

**6 strings** are not translated yet, concentrated in:

- `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — 6

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

The count includes Focus for Android's strings for this locale, which the same team translates, so both projects infer the same conventions. Nothing there is checked here.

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

## 3. Open findings (1)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 1 |
| 3 | Degraded language (grammar, spelling, terminology) | 0 |
| 4 | Cosmetic (typography, spacing) | 0 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

- `protections_dashboard_fingerprinters_no_details` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — "Fingerprinters" (trackers that fingerprint) is rendered as "odtlačky prehliadača" (the browser fingerprints themselves), so the text says Firefox blocks fingerprints that have domains.
    - Current: `domény známych odtlačkov prehliadača, ktoré blokuje. Podozrivé odtlačky prehliadača sa započítavajú`
    - Source: `%1$s shows the domains of known fingerprinters it blocks here. Suspected fingerprinters are counted, but their domains aren’t recorded.`
    - Suggest: `domény známych zberačov odtlačkov prehliadača, ktoré blokuje. Podozrivé zberače odtlačkov prehliadača sa započítavajú`
    - The source and comment refer to fingerprinters, the tracking entities whose domains get recorded. A fingerprint has no domain and is not something you block. To my knowledge, Slovak Firefox uses "zberače odtlačkov prehliadača" for fingerprinters.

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

### Closed by the fixer (1)

- `search_add_custom_engine_suggest_string_example_2` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — auto-suggest (2026-11-30, string bc812c8f): unreliable finding: Quote usage in the sk tree is split (curly-double 13, german-double 7) and the source itself uses “”, so this is not a confirmed defect.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/sk/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (51)

- `mozac_browser_errorpages_httpsonly_message` — `mozilla-mobile/android-components/components/browser/errorpages/src/main/res/values-sk/strings.xml` — fixed 2026-12-21
- `add_login_hostname_invalid_text_3` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-21
- `expanded_tab_group_header_description` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-21
- `preferences_https_only_title` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-21
- `mozac_browser_errorpages_invalid_content_encoding_message` — `mozilla-mobile/android-components/components/browser/errorpages/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `mozac_browser_errorpages_net_timeout_message` — `mozilla-mobile/android-components/components/browser/errorpages/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `mozac_browser_errorpages_safe_browsing_unwanted_uri_title` — `mozilla-mobile/android-components/components/browser/errorpages/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `mozac_browser_errorpages_security_bad_cert_techInfo` — `mozilla-mobile/android-components/components/browser/errorpages/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `mozac_browser_errorpages_unknown_proxy_host_message` — `mozilla-mobile/android-components/components/browser/errorpages/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `mozac_extension_install_progress_caption` — `mozilla-mobile/android-components/components/feature/addons/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `mozac_feature_addons_permissions_browser_data_description` — `mozilla-mobile/android-components/components/feature/addons/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `mozac_feature_prompt_before_unload_dialog_body` — `mozilla-mobile/android-components/components/feature/prompts/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `mozac_feature_relay_email_masks_cfr` — `mozilla-mobile/android-components/components/feature/prompts/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `mozac_summarize_shake_consent_on_device_message` — `mozilla-mobile/android-components/components/feature/summarize/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `ai_controls_block_dialog_body` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `bookmark_add_folder` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `bookmark_item_menu_button_content_description` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `bookmark_select_folder_fragment_label` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `collections_migration_homepage_card_message` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `debug_drawer_cfr_tools_reset_cfr_title` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `default_browser_experiment_card_text` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `deleting_browsing_data_in_progress` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `download_item_in_progress_description_pending` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `etp_known_fingerprinters_description` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `ip_protection_data_reset_info` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `ip_protection_locations_unavailable_description` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `nimbus_notification_default_browser_title` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `open_in_app_cfr_info_message_2` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `preference_accessibility_auto_size_summary` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `preference_accessibility_force_enable_zoom_summary` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `preference_enhanced_tracking_protection_custom_cookies_1` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `preference_enhanced_tracking_protection_standard_description_5` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `preference_enhanced_tracking_protection_summary` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `preference_option_autoplay_allowed_wifi_subtext` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `preferences_https_only_off` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `preferences_passwords_saved_logins_description_empty_text_2` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `search_add_custom_engine_search_string_example` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `search_hint` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `settings_search_title` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
- `sign_out_confirmation_message_2` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — fixed 2026-12-14
