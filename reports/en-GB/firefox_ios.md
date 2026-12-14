# Firefox iOS l10n QA — en-GB

| | |
|---|---|
| **Generated** | 2026-12-14 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefoxios-l10n` @ `1fce504a8131` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefoxios-l10n` @ `1fce504a8131` |
| **Previous run** | 2026-12-07 @ `b518737a9a24` |
| **Mode** | incremental |
| **Strings reviewed this run** | 39 of 2,143 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for en-GB: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (2)

- `PrivacyDashboard.HeaderLabelForNoTrackersBlocked.v155` — `en-GB/firefox-ios.xliff` — The two sentences of the source have been merged into a comma splice.
    - Current: `as you browse, you’ll see them here.`
    - Source: `%@ blocks trackers as you browse. You’ll see them here.`
    - Suggest: `as you browse. You’ll see them here.`
    - The en-US has two separate sentences. Joining two independent clauses with only a comma is ungrammatical in en-GB.
- `VPN.Onboarding.LimitBody.v160` — `en-GB/firefox-ios.xliff` — The closing full stop from the source is missing.
    - Current: `Start using it without signing in`
    - Source: `Start using it without signing in.`
    - Suggest: `Start using it without signing in.`
    - The en-US body text ends with a full stop, and the en-GB string has dropped it.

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
| Source-language spellings left unchanged | 2 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

The locale is complete against the en-US source.

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-single` 10, `curly-double` 7 | _mixed_ |
| apostrophe | `typographic` 144 | **typographic** |
| ellipsis | `char` 42 | **char** |
| dash | `em` 3, `en` 2 | _mixed_ |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (9)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 4 |
| 3 | Degraded language (grammar, spelling, terminology) | 2 |
| 4 | Cosmetic (typography, spacing) | 3 |

### A. Functional, markup, variables & plurals

- `TodayWidget.ClosePrivateTabsLabelV2` — `en-GB/firefox-ios.xliff` — The deliberate line break in the widget label has been removed, collapsing the two-line layout into one line.
    - Current: `Close Private Tabs`
    - Source: `Close Private Tabs`
    - Suggest: `Close Private Tabs`
    - The en-US source contains an explicit newline between "Close" and "Private Tabs" so the widget button wraps as intended; the en-GB string drops it.
- `TodayWidget.GoToCopiedLinkLabelV2` — `en-GB/firefox-ios.xliff` — The deliberate line break in the widget label has been removed.
    - Current: `Go to Copied Link`
    - Source: `Go to Copied Link`
    - Suggest: `Go to Copied Link`
    - The en-US source has an explicit newline between "Go to" and "Copied Link" for the widget's two-line layout; the en-GB string is a single line.
- `TodayWidget.SearchInFirefoxV2` — `en-GB/firefox-ios.xliff` — The deliberate line break in the widget label has been removed.
    - Current: `Search in Firefox`
    - Source: `Search in Firefox`
    - Suggest: `Search in Firefox`
    - The en-US source breaks the line after "Search in" for the widget layout; the en-GB string collapses it to one line.
- `TodayWidget.SearchInPrivateTabLabelV2` — `en-GB/firefox-ios.xliff` — The deliberate line break in the widget label has been removed.
    - Current: `Search in Private Tab`
    - Source: `Search in Private Tab`
    - Suggest: `Search in Private Tab`
    - The en-US source breaks the line after "Search in" for the widget layout; the en-GB string collapses it to one line.

### B. Mistranslation, reversed meaning, wrong names & brand

_Nothing in this category._

### C. Grammar, agreement & spelling

- `PrivacyDashboard.HeaderLabelForNoTrackersBlocked.v155` — `en-GB/firefox-ios.xliff` — The two sentences of the source have been merged into a comma splice.
    - Current: `as you browse, you’ll see them here.`
    - Source: `%@ blocks trackers as you browse. You’ll see them here.`
    - Suggest: `as you browse. You’ll see them here.`
    - The en-US has two separate sentences. Joining two independent clauses with only a comma is ungrammatical in en-GB.
- `TabGroups.ColorNames.Gray.v163` — `en-GB/firefox-ios.xliff` — The colour name keeps the en-US spelling "Gray" instead of the British "Grey".
    - Current: `Gray`
    - Suggest: `Grey`
    - British English spells this colour "grey". The same file already adapts "color" to "colour" in the colour-picker labels, so leaving the swatch name in the US spelling is inconsistent.

### D. Terminology, register & consistency

- `CreditCard.SnackBar.RemovedCardLabel.v112` — `en-GB/firefox-ios.xliff` — Capitalisation changed from the source title case, inconsistently with the sibling string in the same file.
    - Current: `Card removed`
    - Source: `Card Removed`
    - Suggest: `Card Removed`
    - The en-US source uses title case ("Card Removed") and the neighbouring CreditCard.SnackBar.UpdatedCardLabel keeps title case ("Card Information Updated"), so lowercasing here is an unwarranted and inconsistent change; British English does not require a capitalisation change.
- `CreditCard.SnackBar.SavedCardLabel.v112` — `en-GB/firefox-ios.xliff` — Capitalisation changed from the source title case, inconsistently with the sibling string in the same file.
    - Current: `New card saved`
    - Source: `New Card Saved`
    - Suggest: `New Card Saved`
    - The en-US source uses title case ("New Card Saved") and CreditCard.SnackBar.UpdatedCardLabel in the same file retains title case, so this lowercasing is inconsistent within the file and not required by en-GB convention.

### E. Typography, punctuation & spacing

- `VPN.Onboarding.LimitBody.v160` — `en-GB/firefox-ios.xliff` — The closing full stop from the source is missing.
    - Current: `Start using it without signing in`
    - Source: `Start using it without signing in.`
    - Suggest: `Start using it without signing in.`
    - The en-US body text ends with a full stop, and the en-GB string has dropped it.

---

## 4. Appendix

### Dismissed by hand (0)

_Nothing dismissed._

_One line each in `locales/en-GB/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (2)

- `Onboarding.Modern.Sync.Description.v145` — `en-GB/firefox-ios.xliff` — auto-suggest (2026-11-30, string ab158e1b): unreliable finding: The serial comma is copied from the en-US source, and dropping it in en-GB is optional style. The recorded conventions don't set a rule for it.
- `Onboarding.Sync.Description.v123` — `en-GB/firefox-ios.xliff` — auto-suggest (2026-11-30, string b2586aff): unreliable finding: The serial comma is copied from the en-US source, and dropping it in en-GB is optional style. The recorded conventions don't set a rule for it.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/en-GB/dismissed.txt` brings the finding back now._

### Suppressed as false positives (52)

- **`en-GB-backwards-forwards`** (3) — "Backwards" and "Forwards" are the en-GB house forms for the en-US "Back" and "Forward", in navigation labels and accessibility descriptions alike. See conventions.md.
    - `Back`, `Forward`, `Hotkeys.Forward.DiscoveryTitle`
- **`en-GB-post-code`** (1) — "Post Code" is the deliberate en-GB rendering of the en-US "Postal Code"; "Postcode" must not be suggested in its place. See conventions.md.
    - `Addresses.EditAddress.AutofillAddressPostalCode.v129`
- **`en-GB-sync-expanded-form-accepted`** (21) — "synchronise" / "synchronised" / "synchronising" / "synchronisation" are accepted en-GB renderings of the en-US "sync" family, so a suggestion to shorten one back to "sync" must never be accepted -- including one arguing that "Sync" is a feature name. See conventions.md.
    - `CreditCard.SnackBar.RemoveCardSublabel.v112`, `Bookmarks.EmptyState.Root.Body.v135`, `Bookmarks.EmptyState.Root.BodySignedOut.v135`, `Bookmarks.EmptyState.Root.ButtonTitle.v136`, `LoginsList.NoLoginsFound.Description.v122`, `Addresses.EditAddress.Alert.Message.v129`, `ContextualHints.FirefoxHomepage.JumpBackIn.SyncedTab.v106`, `Onboarding.Modern.BrandRefresh.Sync.SignIn.Action.v148`, `Onboarding.Modern.Sync.Description.v145`, `Onboarding.Modern.Sync.SignIn.Action.v140` …and 11 more
- **`en-GB-sync-variant-spelling`** (2) — `variant_spelling` counts the tree and reports the minority form, so it reads the strings that kept "syncing" as a missed substitution. Both forms are accepted here, so the split is not a defect. See conventions.md.
    - `This action will clear all of your private data, including history from your synced devices.`, `Menu.OpenSyncedTabsAction.AccessibilityLabel.v2`
- **`en-GB-web-site-two-words`** (25) — "web site" / "web sites" is the en-GB house form; a suggestion to close it up to the en-US "website" must never be accepted. See conventions.md.
    - `NSLocationWhenInUseUsageDescription`, `Menu.EnhancedTrackingProtection.ClearData.AlertText.v128`, `FirefoxHomepage.Shortcuts.AddShortcut.AlertDescription.v153.v2`, `FirefoxHomepage.Shortcuts.AddShortcut.URLTextFieldPlaceholder.v153`, `MainMenu.Submenus.Tools.WebsiteDarkMode.Title.v141`, `MainMenu.ToolsSection.AccessibilityLabels.WebsiteDarkMode.Title.v142`, `Settings.Summarize.LanguageSection.WebsiteLanguageLabel.v149`, `Summarizer.Error.UnsupportedContent.Message.v142`, `Offline Website Data`, `DefaultBrowserCard.Description` …and 15 more

_Suppressions live in `locales/en-GB/suppressions.yaml`. Removing a rule brings its findings back._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (4)

- `QuickAnswers.Errors.OK.v158` — `en-GB/firefox-ios.xliff` — fixed 2026-12-02
- `MainMenu.Account.AccessibilityLabels.MainButton.v132` — `Shared/Supporting Files/en.lproj/MainMenu.strings` — fixed 2026-09-01
- `TabLocation.Share.A11y.Label.v119` — `Shared/Supporting Files/en.lproj/TabLocation.strings` — fixed 2026-09-01
- `HistoryPanel.RecentlyClosedTabsButton.Title` — `Shared/en.lproj/Localizable.strings` — fixed 2026-09-01
