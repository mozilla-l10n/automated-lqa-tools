# Firefox iOS l10n QA — sk

| | |
|---|---|
| **Generated** | 2026-12-22 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefoxios-l10n` @ `d17bb0c9158c` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefoxios-l10n` @ `d17bb0c9158c` |
| **Previous run** | 2026-12-21 @ `6705272e6a6e` |
| **Mode** | incremental |
| **Strings reviewed this run** | 0 of 2,145 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for sk: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Focus for Android](focus_android.md)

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
| Files | 100 |
| Strings | 2,145 |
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
| quotes | `curly-single` 10, `curly-double` 7 | _mixed_ |
| apostrophe | `typographic` 10 | **typographic** |
| ellipsis | `char` 42 | **char** |
| dash | `en` 7 | **en** |
| nbsp | `total` 6 | **total** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (1)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 0 |
| 3 | Degraded language (grammar, spelling, terminology) | 1 |
| 4 | Cosmetic (typography, spacing) | 0 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

_Nothing in this category._

### C. Grammar, agreement & spelling

- `Onboarding.Modern.BrandRefresh.TermsOfUse.AgreementButtonTitle.v148` — `sk/firefox-ios.xliff` — Button label mixes a first-person verb (Súhlasím) with an infinitive (pokračovať), which is ungrammatical.
    - Current: `Súhlasím a pokračovať`
    - Source: `Agree and continue`
    - Suggest: `Súhlasiť a pokračovať`
    - Coordinated verbs in a button label must share the same form; other buttons in this file use the infinitive (e.g. 'Uložiť a začať prehliadať').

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

### Fixed to date (37)

- `NSMicrophoneUsageDescription` — `sk/firefox-ios.xliff` — fixed 2026-12-21
- `Menu.EnhancedTrackingProtection.Details.TrackersStrictModeFooterText.v150` — `sk/firefox-ios.xliff` — fixed 2026-12-21
- `NativeErrorPage.Security.HTTPAuthDisabled.Description.v162` — `sk/firefox-ios.xliff` — fixed 2026-12-21
- `ContextualHints.Summarize.Description.v142` — `sk/firefox-ios.xliff` — fixed 2026-12-21
- `DefaultBrowserCard.Description` — `sk/firefox-ios.xliff` — fixed 2026-12-21
- `Settings.Disconnect.Body` — `sk/firefox-ios.xliff` — fixed 2026-12-21
- `Biometry.Screen.UniversalAuthenticationReason.v122` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `Bookmarks.EmptyState.Root.BodySignedOut.v135` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `Bookmarks.Menu.EditBookmarkChangeLocationLabel.v154` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `LoginsList.NoLoginsFound.Description.v122` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `Menu.EnhancedTrackingProtection.SwitchOff.Text.v129` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `ContextualHints.FirefoxHomepage.JumpBackIn.SyncedTab.v106` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `MainMenu.PanelLinkSection.AccessibilityLabels.Downloads.v132` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `MainMenu.ToolsSection.AccessibilityLabels.SummarizePage.v142` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `MainMenu.ToolsSection.SummarizePage.Title.v142` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `ReaderModeBar.SummarizeButtonAccessibilityLabel.v150` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `UnifiedSearch.SearchEngineSelection.AccessibilityLabels.SearchSettings.Label.v133` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `Settings.Summarize.FooterTitle.v142` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `VPN.Settings.DataLimitResetFooter.v160` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `Summarizer.TabSnapshot.Accessibility.Label.v145` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `Translations.Sheet.TranslateTo.AccessibilityLabel.v145` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `Offline Website Data` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `AddPass.Error.Title` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `Added page to Reading List` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `Decrease text size` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `ErrorPages.AdvancedWarning2.Text` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `HomePanel.ContextMenu.Bookmark` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `Menu.TrackingProtectionCrossSiteTrackers.Title` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `ReaderMode.Available.VoiceOverAnnouncement` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `SendTo.Error.Title` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `Settings.Disconnect.Body` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `Settings.Disconnect.Body` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `Settings.Tabs.CustomizeTabsSection.Title` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `Menu.NewPrivateTabAction.Title` — `sk/firefox-ios.xliff` — fixed 2026-12-14
- `Addresses.EditAddress.AutofillAddressPostTown.v129` — `sk/firefox-ios.xliff` — fixed 2026-12-02
- `Settings.Siri.SectionName` — `sk/firefox-ios.xliff` — fixed 2026-12-02
- `TopSites.RemovePage.Button` — `sk/firefox-ios.xliff` — fixed 2026-12-02
