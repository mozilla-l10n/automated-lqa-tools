# Firefox for Android l10n QA — zh-TW

| | |
|---|---|
| **Generated** | 2026-12-28 |
| **Locale tree** | `https://github.com/mozilla-l10n/android-l10n` @ `45c7e8cd6890` |
| **en-US reference** | `https://github.com/mozilla-l10n/android-l10n` @ `45c7e8cd6890` |
| **Previous run** | 2026-12-22 @ `dcc8e6c0977a` |
| **Mode** | incremental |
| **Strings reviewed this run** | 14 of 2,731 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for zh-TW: [Firefox](firefox.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (2)

- `mozac_protections_dashboard_empty_30_day_title` — `mozilla-mobile/android-components/components/feature/protection-dashboard/src/main/res/values-zh-rTW/strings.xml` — "Browse" (meaning go browse the web) is rendered as 瀏覽此處, "browse this place", which gives the user the wrong instruction.
    - Current: `瀏覽此處，即可檢視`
    - Source: `Browse to see your 30-day tracker count`
    - Suggest: `開始上網，即可檢視`
    - This text appears when no trackers have been blocked yet. The source asks the user to browse the web so that counts build up. 瀏覽此處 tells the user to browse or look at the current screen, which does not produce a tracker count.
- `mozac_protections_dashboard_trackers_blocked_in_total` — `mozilla-mobile/android-components/components/feature/protection-dashboard/src/main/res/values-zh-rTW/strings.xml` — The translation drops "in total", so the all-time count can't be told apart from the 30-day count shown in the same header.
    - Current: `已封鎖 %1$s 組追蹤器`
    - Source: `{$quantity ->} [one] %1$s tracker blocked in total [other] %1$s trackers blocked in total`
    - Suggest: `總共已封鎖 %1$s 組追蹤器`
    - The developer comment says this line summarizes the all-time total, and it sits under the 30-day count. Without 總共/累計 the reader can't tell which period the number covers.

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
| Strings | 2,731 |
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
| quotes | `corner` 44 | **corner** |
| ellipsis | `char` 21 | **char** |
| fullwidth | `punctuation` 1154 | **punctuation** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

### Proposed conventions — not applied (1)

Recurring reasons in this locale's tool-written dismissals. Nothing here reaches the reviewer until a person adds it to `android/locales/zh-TW/conventions.md`; an inferred reason is a model's guess at why a Pontoon reviewer said no.

- For a visible "Dismiss" button on a prompt, message or dialog, 知道了！ is an accepted zh-TW rendering. Do not flag it as wrong, as sounding like an acceptance (e.g. of saving a payment method), or as unsuitable for a button, and do not suggest 取消 instead, since 取消 means "Cancel", which is a different action. Examples: mozac_feature_prompts_save_payment_method_dismiss, ip_protection_settings_message_dismiss and webcompat_reporter_edit_url_dialog_dismiss all keep 知道了！. A finding is still valid if the Dismiss string is not a button label, or if the translation changes what the action does.
    _Behind it: 3 dismissals, 2 of them rejected in Pontoon._

    - `ip_protection_settings_message_dismiss` — _rejected, reason inferred_: The string ID points to a visible dismiss button on a settings message, not an accessibility description, and 知道了！ is a normal, valid acknowledgement label for that button, so the finding was likely wrong.
    - `webcompat_reporter_edit_url_dialog_dismiss` — _rejected, reason inferred_: Likely rejected because 取消 means "Cancel", which is a different action from "Dismiss"; the original 知道了！ is an acceptable, natural wording for closing the dialog, so the finding is a wording preference, not an error.
    - `mozac_feature_prompts_save_payment_method_dismiss` — _model_: unreliable finding: 知道了！ is a common zh-TW Mozilla rendering for Dismiss buttons on prompts, and nothing shows it would be read as accepting the save.

---

## 3. Open findings (2)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 2 |
| 3 | Degraded language (grammar, spelling, terminology) | 0 |
| 4 | Cosmetic (typography, spacing) | 0 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

- `mozac_protections_dashboard_empty_30_day_title` — `mozilla-mobile/android-components/components/feature/protection-dashboard/src/main/res/values-zh-rTW/strings.xml` — "Browse" (meaning go browse the web) is rendered as 瀏覽此處, "browse this place", which gives the user the wrong instruction.
    - Current: `瀏覽此處，即可檢視`
    - Source: `Browse to see your 30-day tracker count`
    - Suggest: `開始上網，即可檢視`
    - This text appears when no trackers have been blocked yet. The source asks the user to browse the web so that counts build up. 瀏覽此處 tells the user to browse or look at the current screen, which does not produce a tracker count.
- `mozac_protections_dashboard_trackers_blocked_in_total` — `mozilla-mobile/android-components/components/feature/protection-dashboard/src/main/res/values-zh-rTW/strings.xml` — The translation drops "in total", so the all-time count can't be told apart from the 30-day count shown in the same header.
    - Current: `已封鎖 %1$s 組追蹤器`
    - Source: `{$quantity ->} [one] %1$s tracker blocked in total [other] %1$s trackers blocked in total`
    - Suggest: `總共已封鎖 %1$s 組追蹤器`
    - The developer comment says this line summarizes the all-time total, and it sits under the 30-day count. Without 總共/累計 the reader can't tell which period the number covers.

### C. Grammar, agreement & spelling

_Nothing in this category._

### D. Terminology, register & consistency

_Nothing in this category._

### E. Typography, punctuation & spacing

_Nothing in this category._

---

## 4. Appendix

### Dismissed by hand (17)

- `download_item_paused_description` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-11-04): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>correct but original approved translation provides more context</p>
- `home_bookmarks_menu_item_remove` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-11-04): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>interchangable</p>
- `ip_protection_data_limit_value_styled` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-12-18): rejected in Pontoon without comment; likely reason (inferred): The reviewer likely read 可用 as an accurate label for the total allowance, so changing it to 共 was only a rewording of the kind the locale's instructions say not to flag.
- `ip_protection_location_recommended_label` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-11-04): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>interchangeable; not better from original translation</p>
- `ip_protection_settings_message_dismiss` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-12-01): rejected in Pontoon without comment; likely reason (inferred): The string ID points to a visible dismiss button on a settings message, not an accessibility description, and 知道了！ is a normal, valid acknowledgement label for that button, so the finding was likely wrong.
- `mozac_browser_errorpages_no_internet_message_2` — `mozilla-mobile/android-components/components/browser/errorpages/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-11-04): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>the suggested translation is less accurate from the original approved translation</p>
- `mozac_compose_base_cfr_dismiss_button_content_description` — `mozilla-mobile/android-components/components/compose/base/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-12-18): rejected in Pontoon without comment; reason unclear
- `mozac_feature_addons_enabled` — `mozilla-mobile/android-components/components/feature/addons/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-11-04): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>chinese does not have a past perfect tense, simply use 啟用 for indicators</p>
- `mozac_feature_addons_failed_to_load_extensions` — `mozilla-mobile/android-components/components/feature/addons/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-11-04): rejected in Pontoon without comment; reason unclear
- `mozac_feature_addons_permissions_browser_settings_description_for_update` — `mozilla-mobile/android-components/components/feature/addons/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-11-04): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>interchangable</p>
- `mozac_feature_addons_permissions_content_description_item` — `mozilla-mobile/android-components/components/feature/addons/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-11-04): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>interchangable for quantifiers for permission items</p>
- `preference_enhanced_tracking_protection_explanation_2` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-11-04): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>correct but doesn't sound natural</p>
- `protection_panel_banner_protected_no_blocked_trackers_description` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-11-04): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>not better from original translation</p>
- `startup_crash_positive` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-11-04): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>報表, 報告 for is interchangable</p>
- `trackers_blocked_empty` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-11-04): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>not better from original translation</p>
- `unsubmitted_crash_dialog_positive_button` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-11-04): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>報表, 報告 for is interchangable</p>
- `webcompat_reporter_edit_url_dialog_dismiss` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — pontoon-rejected (2026-11-11): rejected in Pontoon without comment; likely reason (inferred): Likely rejected because 取消 means "Cancel", which is a different action from "Dismiss"; the original 知道了！ is an acceptable, natural wording for closing the dialog, so the finding is a wording preference, not an error.

_One line each in `locales/zh-TW/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (1)

- `mozac_feature_prompts_save_payment_method_dismiss` — `mozilla-mobile/android-components/components/feature/prompts/src/main/res/values-zh-rTW/strings.xml` — auto-suggest (2026-11-30, string 58d69fa5): unreliable finding: 知道了！ is a common zh-TW Mozilla rendering for Dismiss buttons on prompts, and nothing shows it would be read as accepting the save.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/zh-TW/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (50)

- `mozac_menu_customize_hide` — `mozilla-mobile/android-components/components/compose/menu/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-12-02
- `mozac_menu_customize_unhide` — `mozilla-mobile/android-components/components/compose/menu/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-12-02
- `mozac_browser_errorpages_malformed_uri_message_alternative` — `mozilla-mobile/android-components/components/browser/errorpages/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `mozac_feature_addons_updater_dialog_last_attempt` — `mozilla-mobile/android-components/components/feature/addons/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `mozac_feature_addons_updater_dialog_status` — `mozilla-mobile/android-components/components/feature/addons/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `mozac_feature_addons_user_rating_count_2` — `mozilla-mobile/android-components/components/feature/addons/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `mozac_feature_ipprotection_unavaliable_dialog_body` — `mozilla-mobile/android-components/components/feature/ipprotection/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `automotive_authentication_setup_dialog_title` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `browser_menu_add_to_homescreen_xiaomi` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `browser_menu_remove_from_shortcuts` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `download_languages_default_system_language_require_preference` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `etp_redirect_trackers_description` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `login_deletion_confirmation_2` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `nimbus_survey_message_text` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `nova_onboarding_marketing_body` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `nova_onboarding_marketing_body_2` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `nova_onboarding_marketing_body_4` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `nova_onboarding_marketing_body_5` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `nova_onboarding_marketing_body_6` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `nova_onboarding_marketing_body_7` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `onboarding_marketing_body_1` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `onboarding_marketing_redesign_opt_out_checkbox` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `open_in_app_cfr_info_message_2` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `phone_feature_blocked_intro` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `preference_doh_increased_protection_summary` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `preference_doh_title` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `preferences_android_autofill_description` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `preferences_marketing_data_description_4` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `preferences_passwords_autofill2` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `preferences_pbm_lock_screen_summary_3` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `preferences_search_engines_suggestions` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `preferences_usage_data_description_1` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `search_add_custom_engine_search_string_example` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `search_add_custom_engine_url_label` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `search_header_menu_item_2` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `setup_checklist_subtitle_3_steps_initial_state` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `setup_checklist_subtitle_5_steps_initial_state` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `setup_checklist_subtitle_6_steps_initial_state` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `shortcut_url_hint` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
- `sync_failed_never_synced_summary` — `mozilla-mobile/fenix/app/src/main/res/values-zh-rTW/strings.xml` — fixed 2026-11-05
