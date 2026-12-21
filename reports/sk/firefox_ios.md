# Firefox iOS l10n QA — sk

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefoxios-l10n` @ `6705272e6a6e` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefoxios-l10n` @ `6705272e6a6e` |
| **Previous run** | 2026-12-14 @ `7721bdfc0ad9` |
| **Mode** | incremental |
| **Strings reviewed this run** | 10 of 2,145 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for sk: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (0)

_No new findings._

### ✅ Fixed since the last run (6)

- `NSMicrophoneUsageDescription` — `sk/firefox-ios.xliff` — The translation leaves out that Firefox uploads the recorded audio; it only mentions recording.
    - Current: `na nahrávanie zvuku`
    - Source: `Firefox uses your microphone to record and upload audio.`
    - Suggest: `na nahrávanie a nahrávanie zvuku na server`
    - The en-US says Firefox uses the microphone 'to record and upload audio'. The sk drops 'upload'. In a privacy permission description, this tells the user the audio is only recorded and not sent anywhere.
- `Menu.EnhancedTrackingProtection.Details.TrackersStrictModeFooterText.v150` — `sk/firefox-ios.xliff` — Strict mode is described as blocking "common" trackers rather than "more" trackers, and the hedge "may see" became a certain outcome.
    - Current: `blokuje bežné sledovacie prvky ešte pred načítaním stránky, čo vedie k`
    - Source: `Strict blocks more trackers by stopping them before a page loads, so you may see a lower tracker count. %@`
    - Suggest: `blokuje viac sledovacích prvkov tým, že ich zastaví ešte pred načítaním stránky, takže môžete vidieť`
    - The source says Strict blocks MORE trackers by stopping them before the page loads, so the user MAY see a lower count. The translation says Strict blocks "bežné" (common) trackers, which repeats the Standard footer and loses the contrast between the two modes. It also states the lower count as a certainty.
- `NativeErrorPage.Security.HTTPAuthDisabled.Description.v162` — `sk/firefox-ios.xliff` — The last item in the list is in the accusative case, but the other items after "ako je" are in the nominative.
    - Current: `heslo alebo e‑mailovú adresu`
    - Source: `Someone pretending to be the site could try to steal things like your username, password, or email.`
    - Suggest: `heslo alebo e‑mailová adresa`
    - After "veci, ako je …", every item in the list must be in the nominative. "vaše používateľské meno" and "heslo" are nominative, but "e‑mailovú adresu" is accusative. That breaks agreement within the list.
- `ContextualHints.Summarize.Description.v142` — `sk/firefox-ios.xliff` — Case error: the genitive after "obsah" requires "tejto stránky", not "tejto stránku".
    - Current: `obsah tejto stránku`
    - Source: `Tap to summarize this page. Touch and hold for Reader View.`
    - Suggest: `obsah tejto stránky`
    - "stránku" is accusative; the noun depends on "obsah" and must be genitive ("stránky") to agree with "tejto".
- `DefaultBrowserCard.Description` — `sk/firefox-ios.xliff` — Translation says websites, emails and messages themselves open in Firefox, dropping 'links from'.
    - Current: `automatické otváranie webových stránok, e‑mailov a správ vo Firefoxe`
    - Source: `Set links from websites, emails, and Messages to open automatically in Firefox.`
    - Suggest: `automatické otváranie odkazov z webových stránok, e‑mailov a správ vo Firefoxe`
    - Source is about links from websites, emails and Messages opening in Firefox; the sk claims emails and messages open in Firefox.
- `Settings.Disconnect.Body` — `sk/firefox-ios.xliff` — "Browsing data on this device" is narrowed to "browsing history" and "on this device" is dropped.
    - Current: `neodstráni žiadnu históriu prehliadania`
    - Source: `Firefox will stop syncing with your account, but won’t delete any of your browsing data on this device.`
    - Suggest: `neodstráni žiadne údaje prehliadania v tomto zariadení`
    - The source promises that none of the browsing data on this device is deleted. The translation only says history won't be deleted, so it leaves out the other local data (bookmarks, passwords and so on) and the 'on this device' scope.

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
