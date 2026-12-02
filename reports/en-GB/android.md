# Firefox for Android l10n QA — en-GB

| | |
|---|---|
| **Generated** | 2026-12-02 |
| **Locale tree** | `https://github.com/mozilla-l10n/android-l10n` @ `226bc011a2b6` |
| **en-US reference** | `https://github.com/mozilla-l10n/android-l10n` @ `226bc011a2b6` |
| **Previous run** | 2026-11-30 @ `4cdfb7b1098d` |
| **Mode** | incremental |
| **Strings reviewed this run** | 38 of 2,675 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for en-GB: [Firefox](firefox.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (1)

- `wrex_widget_remove_widget` — `mozilla-mobile/fenix/app/src/main/res/values-en-rGB/strings.xml` — Capitalisation changed to title case ("Remove Widget") where the source and sibling menu labels use sentence case.
    - Current: `Remove Widget`
    - Source: `Remove widget`
    - Suggest: `Remove widget`
    - en-US has "Remove widget". British English does not call for a capital here, and the menu labels in this batch ("Hide item", "Move up", "Retry") use sentence case. The change is unmotivated and inconsistent.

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
| Strings | 2,675 |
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
| quotes | `curly-double` 24, `curly-single` 1 | **curly-double** |
| apostrophe | `typographic` 180 | **typographic** |
| ellipsis | `char` 21 | **char** |
| dash | `em` 3 | **em** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (5)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 1 |
| 3 | Degraded language (grammar, spelling, terminology) | 3 |
| 4 | Cosmetic (typography, spacing) | 1 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

- `addresses_state` — `mozilla-mobile/fenix/app/src/main/res/values-en-rGB/strings.xml` — "State" has been changed to "County", which is a different address field and duplicates the separate addresses_county label.
    - Current: `County`
    - Source: `State`
    - Suggest: `State`
    - The developer comment says this is the header for the subregion of an address when "state" should be used; there is already a distinct addresses_county string for county. "State" is understood in en-GB and must not be replaced with a different administrative division.

### C. Grammar, agreement & spelling

_Nothing in this category._

### D. Terminology, register & consistency

- `mozac_feature_prompts_edit_credit_card_expiry_month` — `mozilla-mobile/android-components/components/feature/prompts/src/main/res/values-en-rGB/strings.xml` — The en-US term "Expiration Date" is kept where British English uses "Expiry Date" for payment cards.
    - Current: `Expiration Date Month`
    - Suggest: `Expiry Date Month`
    - In British English the standard term for a card's validity end date is "expiry date"; "expiration date" reads as American.
- `mozac_feature_prompts_edit_credit_card_expiry_year` — `mozilla-mobile/android-components/components/feature/prompts/src/main/res/values-en-rGB/strings.xml` — The en-US term "Expiration Date" is kept where British English uses "Expiry Date" for payment cards.
    - Current: `Expiration Date Year`
    - Suggest: `Expiry Date Year`
    - In British English the standard term for a card's validity end date is "expiry date"; "expiration date" reads as American.
- `wrex_widget_live_game_content_description` — `mozilla-mobile/fenix/app/src/main/res/values-en-rGB/strings.xml` — The football widget uses the US term "game" where British English says "match".
    - Current: `live game`
    - Source: `%s, live game`
    - Suggest: `live match`
    - The sports widget is about football: the comment's example competition is the FA Cup, and the widget's other strings and comments say "match". British English calls a football fixture a "match", so "live game" reads as American and doesn't match the rest of the widget.

### E. Typography, punctuation & spacing

- `wrex_widget_remove_widget` — `mozilla-mobile/fenix/app/src/main/res/values-en-rGB/strings.xml` — Capitalisation changed to title case ("Remove Widget") where the source and sibling menu labels use sentence case.
    - Current: `Remove Widget`
    - Source: `Remove widget`
    - Suggest: `Remove widget`
    - en-US has "Remove widget". British English does not call for a capital here, and the menu labels in this batch ("Hide item", "Move up", "Retry") use sentence case. The change is unmotivated and inconsistent.

---

## 4. Appendix

### Dismissed by hand (2)

- `mozac_feature_prompts_no_more_dialogs` — `mozilla-mobile/android-components/components/feature/prompts/src/main/res/values-en-rGB/strings.xml` — "dialogues" is the house form here; reviewed and accepted
- `share_hiscore` — `mozilla-mobile/fenix/app/longfox/src/main/res/values-en-rGB/strings.xml` — "hi-score" is the house form here; reviewed and accepted

_One line each in `locales/en-GB/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (0)

_Nothing closed by the fixer._

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/en-GB/dismissed.txt` brings the finding back now._

### Suppressed as false positives (55)

- **`en-GB-backwards-forwards`** (8) — "Backwards" and "Forwards" are the en-GB house forms for the en-US "Back" and "Forward", in navigation labels and accessibility descriptions alike. See conventions.md.
    - `add_login_navigate_back_button_content_description`, `bookmark_navigate_back_button_content_description`, `debug_drawer_back_button_content_description`, `edit_login_navigate_back_button_content_description`, `ip_protection_locations_navigate_back_button_content_description`, `ip_protection_navigate_back_button_content_description`, `login_details_navigate_back_button_content_description`, `stories_back_button_content_description`
- **`en-GB-post-code`** (1) — "Post Code" is the deliberate en-GB rendering of the en-US "Postal Code"; "Postcode" must not be suggested in its place. See conventions.md.
    - `addresses_postal_code`
- **`en-GB-sync-expanded-form-accepted`** (6) — "synchronise" / "synchronised" / "synchronising" / "synchronisation" are accepted en-GB renderings of the en-US "sync" family, so a suggestion to shorten one back to "sync" must never be accepted -- including one arguing that "Sync" is a feature name. See conventions.md.
    - `bookmark_empty_list_guest_cta`, `delete_history_prompt_body_2`, `nova_onboarding_sync_button`, `onboarding_redesign_sync_positive_button`, `tab_manager_empty_synced_tabs_page_description`, `tabs_header_synced_tabs_counter_title`
- **`en-GB-web-site-two-words`** (40) — "web site" / "web sites" is the en-GB house form; a suggestion to close it up to the en-US "website" must never be accepted. See conventions.md.
    - `mozac_browser_errorpages_content_crashed_message`, `mozac_browser_errorpages_corrupted_content_message`, `mozac_browser_errorpages_invalid_content_encoding_message`, `mozac_browser_errorpages_security_bad_cert_techInfo`, `mozac_browser_errorpages_security_bad_hsts_cert_message`, `mozac_browser_errorpages_security_bad_hsts_cert_title`, `mozac_browser_errorpages_security_ssl_message`, `mozac_browser_errorpages_unsafe_content_type_message`, `mozac_feature_addons_permissions_all_urls_description`, `mozac_feature_addons_permissions_all_urls_description_for_update` …and 30 more

_Suppressions live in `locales/en-GB/suppressions.yaml`. Removing a rule brings its findings back._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (0)

_Nothing fixed yet._
