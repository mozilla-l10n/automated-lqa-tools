# Firefox iOS l10n QA — zh-TW

| | |
|---|---|
| **Generated** | 2026-12-14 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefoxios-l10n` @ `7721bdfc0ad9` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefoxios-l10n` @ `7721bdfc0ad9` |
| **Previous run** | 2026-12-07 @ `b518737a9a24` |
| **Mode** | incremental |
| **Strings reviewed this run** | 39 of 2,143 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for zh-TW: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (1)

- `NativeErrorPage.NoInternet.Description.v162` — `zh-TW/firefox-ios.xliff` — "Try connecting on a different device" is rendered as "try connecting to another device".
    - Current: `試著連線到其他裝置`
    - Source: `Try connecting on a different device. Check your modem or router. Disconnect and reconnect to Wi-Fi.`
    - Suggest: `試著用其他裝置連線`
    - The source means trying to get online using a different device. 連線到其他裝置 means connecting to another device, which is not the troubleshooting step the source suggests.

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
| Files | 100 |
| Strings | 2,143 |
| Missing strings | 0 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| printf placeholder mismatches | 0 |
| Text quoting a UI label that no longer matches | 0 |
| Source-language spellings left unchanged | 0 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

The locale is complete against the en-US source.

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `corner` 32 | **corner** |
| ellipsis | `char` 42 | **char** |
| dash | `em` 2 | **em** |
| fullwidth | `punctuation` 767 | **punctuation** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

### Proposed conventions — not applied (1)

Recurring reasons in this locale's tool-written dismissals. Nothing here reaches the reviewer until a person adds it to `firefox_ios/locales/zh-TW/conventions.md`; an inferred reason is a model's guess at why a Pontoon reviewer said no.

- 知道了！ is an accepted zh-TW rendering for "Dismiss" buttons on prompts, dialogs and settings messages. Do not flag it as wrong, as sounding like acceptance, or as something to replace with 取消, which means "Cancel", a different action. Examples: mozac_feature_prompts_save_payment_method_dismiss, ip_protection_settings_message_dismiss and webcompat_reporter_edit_url_dialog_dismiss all use 知道了！. This only covers 知道了！ for Dismiss. A Dismiss translation that actually says something else, such as accepting or saving, can still be flagged.
    _Behind it: 3 dismissals, 2 of them rejected in Pontoon._

    - `ip_protection_settings_message_dismiss` (android) — _rejected, reason inferred_: The string ID points to a visible dismiss button on a settings message, not an accessibility description, and 知道了！ is a normal, valid acknowledgement label for that button, so the finding was likely wrong.
    - `webcompat_reporter_edit_url_dialog_dismiss` (android) — _rejected, reason inferred_: Likely rejected because 取消 means "Cancel", which is a different action from "Dismiss"; the original 知道了！ is an acceptable, natural wording for closing the dialog, so the finding is a wording preference, not an error.
    - `mozac_feature_prompts_save_payment_method_dismiss` (android) — _model_: unreliable finding: 知道了！ is a common zh-TW Mozilla rendering for Dismiss buttons on prompts, and nothing shows it would be read as accepting the save.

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

- `NativeErrorPage.NoInternet.Description.v162` — `zh-TW/firefox-ios.xliff` — "Try connecting on a different device" is rendered as "try connecting to another device".
    - Current: `試著連線到其他裝置`
    - Source: `Try connecting on a different device. Check your modem or router. Disconnect and reconnect to Wi-Fi.`
    - Suggest: `試著用其他裝置連線`
    - The source means trying to get online using a different device. 連線到其他裝置 means connecting to another device, which is not the troubleshooting step the source suggests.

### C. Grammar, agreement & spelling

_Nothing in this category._

### D. Terminology, register & consistency

_Nothing in this category._

### E. Typography, punctuation & spacing

_Nothing in this category._

---

## 4. Appendix

### Dismissed by hand (8)

- `FirefoxHomepage.TrackerBlocker.NoTrackersBlocked.v153` — `zh-TW/firefox-ios.xliff` — pontoon-rejected (2026-11-12): rejected in Pontoon without comment; reason unclear
- `NativeErrorPage.NoInternetConnection.Description.v131` — `zh-TW/firefox-ios.xliff` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `Onboarding.Modern.BrandRefresh.Customization.Toolbar.Description.v148` — `zh-TW/firefox-ios.xliff` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `Onboarding.Modern.TermsOfService.PrivacyNoticeLink.v140` — `zh-TW/firefox-ios.xliff` — pontoon-rejected (2026-11-12): rejected in Pontoon without comment; likely reason (inferred): The English source ends with a full stop too, so the reviewer probably kept the original's 。 as matching the source, and nothing provided shows the sentence the finding says it sits in.
- `Onboarding.Modern.TermsOfService.PrivacyNoticeLink.v145` — `zh-TW/firefox-ios.xliff` — pontoon-rejected (2026-11-12): rejected in Pontoon without comment; likely reason (inferred): The English source ends with a full stop too, so the reviewer probably kept the original's 。 as matching the source, and nothing provided shows the sentence the finding says it sits in.
- `QuickAnswers.Errors.OpenSettings.v158` — `zh-TW/firefox-ios.xliff` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `VPN.LocationPicker.LocationUnavailableTitle.v162` — `zh-TW/firefox-ios.xliff` — pontoon-rejected (2026-12-01): rejected in Pontoon without comment; reason unclear
- `fi3W24-scEmjs` — `zh-TW/firefox-ios.xliff` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear

_One line each in `locales/zh-TW/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (1)

- `VPN.Settings.DataUsage.AccessibilityLabel.v160` — `zh-TW/firefox-ios.xliff` — auto-suggest (2026-11-09, string 29af2740): unreliable finding: zh-TW almost always writes gigabytes as GB, and VoiceOver reads it out fine; 十億位元組 is rarely used and would read oddly, so GB here is acceptable and not clearly a defect.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/zh-TW/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (27)

- `FirefoxSync.AddressAutofillEngine.v124` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-16
- `fi3W24-xRJbBP` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-16
- `Menu.EnhancedTrackingProtection.Details.TrackersStrictModeFooterText.v150` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `CreditCard.ErrorState.CardExpirationDateSublabel.v112` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `Onboarding.Modern.BrandRefresh.Marketing.Description.v148` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `RelayMask.RelayEmailMaskAvailableCFR.v146` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `Settings.Search.Suggest.SearchBrowsingHistory.Title.v124` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `Settings.TechnicalData.Message.v136` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `Address.Bar.Reload.A11y.Hint.v124` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `VPN.ErrorBrowsingPopup.Body.v160` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `VPN.ErrorBrowsingPopup.ClosedOneTab.v160` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `VPN.ErrorBrowsingPopup.ClosedXTabs.v160` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `VPN.ReachedDataLimitPopup.ClosedOneTab.v160` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `VPN.ReachedDataLimitPopup.ClosedXTabs.v160` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `A username and password are being requested by %@. The site says: %@` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `ActivityStream.JumpBackIn.TabGroup.SiteCount` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `ErrorPages.AdvancedWarning1.Text` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `FxAPush_DeviceConnected_body` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `FxAPush_DeviceDisconnected_UnknownDevice_body` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `Keyboard.Shortcuts.ClearRecentHistory` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `LibraryPanel.History.SyncedHistory.v100` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `PhotoLibrary.FirefoxWouldLikeAccessMessage` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `SendTo.DeviceList.Text` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `Settings.DisplayTheme.SectionFooter` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `Settings.Home.Option.Wallpaper.Accessibility.DefaultWallpaper.v99` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `TopSites.RemovePage.Button` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
- `TodayWidget.NewTabButtonLabelV1` — `zh-TW/firefox-ios.xliff` — fixed 2026-11-09
