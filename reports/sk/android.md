# Firefox for Android l10n QA — sk

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/android-l10n` @ `4430b5598a85` |
| **en-US reference** | `https://github.com/mozilla-l10n/android-l10n` @ `4430b5598a85` |
| **Previous run** | 2026-12-14 @ `d4b2317a6e43` |
| **Mode** | incremental |
| **Strings reviewed this run** | 18 of 2,699 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for sk: [Firefox](firefox.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (0)

_No new findings._

### ✅ Fixed since the last run (4)

- `mozac_browser_errorpages_httpsonly_message` — `mozilla-mobile/android-components/components/browser/errorpages/src/main/res/values-sk/strings.xml` — `mozac_browser_errorpages_httpsonly_message` uses straight double quotes
    - Current: `Webové stránky prehliadate v režime "Len HTTPS", ale zabezpečená verzia stránky { <em> }%1$s{ </em> } nie je k dispozícii.`
    - Source: `You’ve enabled HTTPS-Only Mode for enhanced security, and a HTTPS version of { <em> }%1$s{ </em> } is not available.`
    - The locale's quote convention is `curly-double` (19 occurrences).
- `add_login_hostname_invalid_text_3` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — `add_login_hostname_invalid_text_3` uses straight double quotes
    - Current: `Webová adresa musí obsahovať "https://" alebo "http://"`
    - Source: `Web address must contain “https://” or “http://”`
    - The locale's quote convention is `curly-double` (19 occurrences).
- `expanded_tab_group_header_description` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — In the singular variant, the noun after "obsahujúca" is in the nominative instead of the accusative.
    - Current: `obsahujúca %2$d karta`
    - Source: `{$quantity ->} [one] %1$s tab group with %2$d tab, color %3$s [other] %1$s tab group with %2$d tabs, color %3$s`
    - Suggest: `obsahujúca %2$d kartu`
    - The participle "obsahujúca" needs an accusative object, so the singular must be "kartu". The few and other variants ("karty", "kariet") are already correct.
- `preferences_https_only_title` — `mozilla-mobile/fenix/app/src/main/res/values-sk/strings.xml` — `preferences_https_only_title` uses straight double quotes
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
| Files | 44 |
| Strings | 2,699 |
| Missing strings | 0 |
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

The locale is complete against the en-US source.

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
