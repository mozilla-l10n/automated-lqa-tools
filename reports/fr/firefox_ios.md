# Firefox iOS l10n QA — fr

| | |
|---|---|
| **Generated** | 2026-12-22 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefoxios-l10n` @ `d17bb0c9158c` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefoxios-l10n` @ `d17bb0c9158c` |
| **Previous run** | 2026-12-21 @ `6705272e6a6e` |
| **Mode** | incremental |
| **Strings reviewed this run** | 0 of 2,145 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for fr: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Focus for Android](focus_android.md) · [Mozilla accounts](mozilla_accounts.md)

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
| quotes | `guillemet` 21 | **guillemet** |
| apostrophe | `typographic` 436 | **typographic** |
| ellipsis | `char` 42 | **char** |
| dash | `em` 4, `en` 1 | **em** |
| nbsp | `total` 181, `before-punctuation` 110 | _mixed_ |
| register | `formal` 368 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

### Proposed conventions — not applied (1)

Recurring reasons in this locale's tool-written dismissals. Nothing here reaches the reviewer until a person adds it to `firefox_ios/locales/fr/conventions.md`; an inferred reason is a model's guess at why a Pontoon reviewer said no.

- Access-key strings (where the value is just one letter, e.g. IDs ending in an access-key attribute or a separate accesskey entry) contain no label text. Do not raise findings about the wording of the related label (for example "this page" or "inner/outer HTML") on these strings, and never suggest a fix that is the same as the current letter. Examples: main-context-menu-bookmark-link-3 ("M"), markup-context-menu-paste-inner-html ("i"), markup-context-menu-paste-outer-html ("e"), text-action-copy-clean-link-to-highlight-2 ("C"). Raise any label-wording problem on the label string itself.
    _Behind it: 4 dismissals, 4 of them rejected in Pontoon._

    - `main-context-menu-bookmark-link-3` (firefox) — _rejected, reason inferred_: The suggestion is identical to the original accesskey “M”, so it fixes nothing, and the finding is about the label’s wording (“this page”), which this accesskey-only string doesn’t contain.
    - `markup-context-menu-paste-inner-html` (firefox) — _rejected, reason inferred_: The suggestion is the same as the original accesskey "i", so it changed nothing; the finding is about the label wording, which isn't in this string.
    - `markup-context-menu-paste-outer-html` (firefox) — _rejected, reason inferred_: The suggestion is the same as the original accesskey "e", so it changed nothing; the finding is about the label wording, which isn't in this string.
    - `text-action-copy-clean-link-to-highlight-2` (firefox) — _rejected, reason inferred_: The suggestion was the same as the original ("C"), so it changed nothing; the finding is about the wording of the label, not this accesskey value.

---

## 3. Open findings (1)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 0 |
| 3 | Degraded language (grammar, spelling, terminology) | 0 |
| 4 | Cosmetic (typography, spacing) | 1 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

_Nothing in this category._

### C. Grammar, agreement & spelling

_Nothing in this category._

### D. Terminology, register & consistency

_Nothing in this category._

### E. Typography, punctuation & spacing

- `TabGroups.ShowSelectedTabs.v163` — `fr/firefox-ios.xliff` — The opening parenthesis before the count is missing, which leaves an unbalanced ")".
    - Current: `sélectionnés %@)`
    - Source: `Show Selected (%@)`
    - Suggest: `sélectionnés (%@)`
    - The en-US "Show Selected (%@)" puts the count in parentheses. The French keeps only the closing one, so the button would read like "… sélectionnés 3)".

---

## 4. Appendix

### Dismissed by hand (5)

- `PasswordGenerator.Description.v132` — `fr/firefox-ios.xliff` — pontoon-rejected (2026-11-02): rejected in Pontoon without comment; reason unclear
- `Search.SuggestSectionTitle.v102` — `fr/firefox-ios.xliff` — pontoon-rejected (2026-11-02): rejected in Pontoon without comment; reason unclear
- `Settings.Translation.AutoTranslate.Footer.v151` — `fr/firefox-ios.xliff` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; likely reason (inferred): The suggestion is a word-for-word rendering of "top preferred language" ("première langue préférée"), so the reviewer probably kept the more natural original and accepted the small loss of meaning.
- `Summarizer.Error.Unknown.Message.v142` — `fr/firefox-ios.xliff` — pontoon-rejected (2026-11-03): rejected in Pontoon without comment; reason unclear
- `There was a problem accessing tabs from your other devices. Try again in a few moments.` — `fr/firefox-ios.xliff` — pontoon-rejected (2026-11-02): rejected in Pontoon without comment; reason unclear

_One line each in `locales/fr/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (25)

- `Addresses.EditAddress.AutofillAddressTownland.v129` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-09, string f8651f61): unreliable finding: Townland has no exact French equivalent; adapting it to "Commune" is a plausible localizer choice.
- `CloseTab.ArrivingNotification.title.v133` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-09, string 53dda1f1): unreliable finding: "Onglets Firefox fermés" carries the same reading as the source "Firefox tabs closed", and the placeholder's meaning can't be verified here.
- `Hotkeys.Forward.DiscoveryTitle` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-09, string 395e0e18): unreliable finding: « Suivant » is an acceptable label for forward navigation in a hotkey discovery list paired with « Retour »; « Avancer » is a preference, not a correction of an error.
- `Keyboard.Shortcuts.FindAgain` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-02, string 1e54dae2): 'Find Again' (Cmd+G) jumps to the next match, and French Firefox labels this action 'Rechercher le suivant'.
- `LibraryPanel.Section.Older` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-09, string 17921018): unreliable finding: "Avant le mois dernier" is a plausible label for entries older than about a month; the change would be stylistic.
- `Microsurvey.Survey.Sheet.AccessibilityLabel.v130` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-09, string 81ca3edc): unreliable finding: "Enquête" is a valid French word for a survey/questionnaire; no evidence the tree standardizes on "sondage".
- `NSMicrophoneUsageDescription` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-09, string 44935fa5): unreliable finding: "Charger" is commonly used in French for uploading content; "envoyer" would be a stylistic alternative, not a clear correction.
- `NativeErrorPage.BadCertDomain.HideAdvancedButton.v149` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-09, string 6fb7feb1): unreliable finding: A short toggle label "Masquer" paired with the "Avancé" button is plausibly a deliberate, acceptable rendering.
- `NativeErrorPage.CellularDataRestricted.Description.v156` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-09, string 263ac79b): unreliable finding: Allowing the app to use cellular data in iOS settings is the same action as turning on cellular data for it; meaning is preserved.
- `NativeErrorPage.GenericError.Description.v134` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-09, string cf080c59): unreliable finding: "n’a pas pu être établie" is a natural French phrasing for a connection error and does not change the message.
- `Onboarding.Modern.BrandRefresh.TermsOfUse.Description.v148` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-30, string 5587a347): unreliable finding: Marketing copy adapted idiomatically; "digne de confiance" conveys the trust promise and the change is stylistic.
- `Onboarding.Modern.Customization.Toolbar.Description.v145` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-30, string 8d6327e0): unreliable finding: Descriptive onboarding text, not a settings label; the established fr term for Top Sites cannot be confirmed here and "sites préférés" is plausible.
- `Onboarding.Modern.TermsOfService.Description.v145` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-30, string 15608f0a): unreliable finding: The finding itself calls the wording acceptable; "Conçu par" vs "Proposé par" is a stylistic preference.
- `Open Last Bookmark` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-09, string 3774d852): unreliable finding: As a 3D Touch quick-action label, a concise noun phrase « Dernier marque-page » is a common and understandable style; adding the verb is a stylistic preference.
- `QuickAnswers.ContentView.Answering.v158` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-30, string 2c09c8df): unreliable finding: A noun with an ellipsis is a standard French progress label (cf. "Chargement…"), so "Réponse…" is plausibly fine.
- `Search Input Field` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-09, string cbf9608f): unreliable finding: For a VoiceOver label on a search field (whose role is announced by the system), describing its purpose « Rechercher des identifiants » is plausibly acceptable.
- `Settings.AppIconSelection.SectionNames.Gradients.Title.v139` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-09, string 5b94592a): unreliable finding: "Fond en dégradé" correctly describes the gradient icon category; singular vs plural heading is a stylistic choice.
- `Settings.Home.Option.Wallpaper.CollectionTitle` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-02, string 7ac1c1f7): The en-US source is literally "OPENING SCREEN" and "ÉCRAN À L’OUVERTURE" translates it faithfully; any mismatch with the section purpose lies in the source.
- `Settings.Notifications.TipsAndFeaturesNotificationsStatus.v112` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-30, string 71817c3c): unreliable finding: "des conseils pour tirer le meilleur parti" is an idiomatic rendering of "how to get the most out of"; the meaning is kept.
- `Settings.ScrollToHideTabAndAddressBar.Title.v138` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-30, string 50bbee44): unreliable finding: The elliptical construction matches the source's "Tab and Address Bar" and is readable as two bars; the change is stylistic.
- `Settings.Search.Suggest.PrivateSession.Description.v125` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-30, string 62680dbd): unreliable finding: Keeping the product name "Firefox Suggest" in English is legitimate; which of the two renderings is canonical cannot be confirmed here.
- `Settings.Search.Suggest.ShowNonSponsoredSuggestions.Description.v124.v2` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-30, string 48043b6c): unreliable finding: Noun apposition with a brand name ("suggestions Firefox") is normal in French, so this is not clearly ungrammatical.
- `Settings.TrackingProtection.ProtectionLevelStandard.Description` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-09, string af5bdb64): unreliable finding: « certains traqueurs publicitaires » conveys the same meaning as allowing some ad tracking and uses the established Firefox term « traqueurs »; « des sites » vs « les sites web » is stylistic.
- `Summarizer.Error.RateLimited.Message.v142` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-02, string 0e68199e): In this Summarizer error, 'this one' means the page being summarized, so 'Impossible de résumer cette page pour l’instant' says the same thing.
- `Summarizer.Footnote.Label.v144` — `fr/firefox-ios.xliff` — auto-suggest (2026-11-02, string cfb40d5c): 'Le résumé peut contenir des erreurs' is a natural and accurate disclaimer for 'Summarization can make errors'.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/fr/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (25)

- `TabGroups.Accessibility.OptionsButton.v163` — `fr/firefox-ios.xliff` — fixed 2026-12-21
- `ScanQRCode.ConfirmOpenURL.Message.v129` — `fr/firefox-ios.xliff` — fixed 2026-12-02
- `Settings.Sync.UpdateBanner.Title.v162` — `fr/firefox-ios.xliff` — fixed 2026-12-02
- `NativeErrorPage.BadCertDomain.Description.v149` — `fr/firefox-ios.xliff` — fixed 2026-11-16
- `Settings.Search.GoogleLens.Footnote.v153` — `fr/firefox-ios.xliff` — fixed 2026-11-16
- `Settings.AppIconSelection.AppIconNames.Sunrise.Title.v137` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `Logins.PaymentMethods.DevicePasscodeRequired.Message.v124.v2` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `ContextualHints.FirefoxHomepage.JumpBackIn.SyncedTab.v106` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `Microsurvey.Survey.RadioButton.Unselected.AccessibilityLabel.v129` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `Onboarding.Customization.Intro.Description.v123` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `Onboarding.Wallpaper.Accessibility.LimitedEdition.v114` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `QuickAnswers.OptInRedesign.PrivateByDesignTitle.v158` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `QuickAnswers.PrivacyBanner.Title.v158` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `VPN.LocationPicker.FindingLocationsText.v160` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `VPN.Settings.DataUsage.AccessibilityLabel.v160` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `Summarizer.Error.MissingPageContent.Message.v142` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `VPN.ReachedDataLimitPopup.AltPopupBody.v160` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `Logins.PasscodeRequirement.Warning` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `Quick-Search Engines` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `Settings.WebsiteData.SelectedConfirmPrompt` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `Clear Search` — `fr/firefox-ios.xliff` — fixed 2026-11-02
- `BrowserDataTransfer.ImportSuccess.Title.v160` — `fr/firefox-ios.xliff` — fixed 2026-10-26
- `BrowserDataTransfer.ImportedBookmarksFolder.Title.v160` — `fr/firefox-ios.xliff` — fixed 2026-10-26
- `TopSites.RemovePage.Button` — `fr/firefox-ios.xliff` — fixed 2026-10-17
- `QuickAnswers.ContentView.Footer.v158` — `fr/firefox-ios.xliff` — fixed 2026-09-28
