# Firefox iOS l10n QA — sl

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefoxios-l10n` @ `6705272e6a6e` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefoxios-l10n` @ `6705272e6a6e` |
| **Previous run** | 2026-12-14 @ `7721bdfc0ad9` |
| **Mode** | incremental |
| **Strings reviewed this run** | 12 of 2,018 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for sl: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Focus for Android](focus_android.md) · [Mozilla accounts](mozilla_accounts.md)

---

## Changes in this run

### 🆕 New findings (1)

- `NativeErrorPage.Security.BadCert.Description.v162` — `sl/firefox-ios.xliff` — "emails" is rendered as "druge vnesene podatke" (other entered data), so e-mails are dropped from the list of things at risk.
    - Current: `podatke o bančni kartici, gesla ali druge vnesene podatke`
    - Source: `Someone pretending to be the site could try to steal things like credit card info, passwords, or emails.`
    - Suggest: `podatke o bančni kartici, gesla ali e-poštna sporočila`
    - The en-US lists credit card info, passwords or emails. The Slovenian swaps emails for a vague 'other entered data', which changes the content of the warning.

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
| Strings | 2,018 |
| Missing strings | 127 |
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

**127 strings** are not translated yet, concentrated in:

- `sl/firefox-ios.xliff` — 35
- `sl/firefox-ios.xliff` — 28
- `sl/firefox-ios.xliff` — 22
- `sl/firefox-ios.xliff` — 12
- `sl/firefox-ios.xliff` — 8
- `sl/firefox-ios.xliff` — 6
- `sl/firefox-ios.xliff` — 3
- `sl/firefox-ios.xliff` — 2
- `sl/firefox-ios.xliff` — 2
- `sl/firefox-ios.xliff` — 2
- `sl/firefox-ios.xliff` — 1
- `sl/firefox-ios.xliff` — 1

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `straight-double` 15 | **straight-double** |
| ellipsis | `char` 32 | **char** |
| dash | `en` 11 | **en** |
| register | `informal` 2, `formal` 66 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

### Proposed conventions — not applied (1)

Recurring reasons in this locale's tool-written dismissals. Nothing here reaches the reviewer until a person adds it to `firefox_ios/locales/sl/conventions.md`; an inferred reason is a model's guess at why a Pontoon reviewer said no.

- Bulleted lists (alinejno naštevanje): Slovenian rules for capitalising list items differ from English. If list items do not end with a final punctuation mark, they start with a lowercase letter. Do not flag a lowercase first letter in a bullet or list item, and do not ask for it to be capitalised to match the English source. Examples: "upravitelj gesel", "zaupanja vredna shramba v oblaku". What is still a defect: a list that mixes the two styles. Flag a list where some items are capitalised and others are not. Also flag a list whose items start with a capital letter but do not end with a final punctuation mark. Do not suggest capitalising just one item in a list whose items are all lowercase.
    _Behind it: 3 dismissals, 3 of them rejected in Pontoon._

    - `preference_doh_increased_protection_info_2` (android) — _rejected, reviewer's comment_: vX1Hk3se1FZ1WU5PoOJOALMcZjw: <p>Glede na kontekst je v redu, da je mala začetnica. Slovenski pravopis ima malo drugačna pravila za alinejno naštevanje kot angleški. Bodisi morajo biti male začetnice, bodisi mora biti na koncu vsake alineje končno ločilo.</p>
    - `flow-recovery-key-download-storage-ideas-cloud` (mozilla_accounts) — _rejected, reason inferred_: The finding was likely wrong: the sibling item visible here ("upravitelj gesel") is also lowercase, so the list was already consistent and capitalizing only this item would break that.
    - `flow-recovery-key-download-storage-ideas-pwd-manager` (mozilla_accounts) — _rejected, reason inferred_: The finding was likely wrong: the sibling item visible here ("zaupanja vredna shramba v oblaku") is also lowercase, so the list was already consistent and capitalizing only this item would break that.

---

## 3. Open findings (8)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 4 |
| 3 | Degraded language (grammar, spelling, terminology) | 4 |
| 4 | Cosmetic (typography, spacing) | 0 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

- `ExternalLink.ExternalMailLinkConfirmation.v136` — `sl/firefox-ios.xliff` — Translation drops "open email", saying only "open the default mail application".
    - Current: `Želite odpreti privzeto aplikacijo za e-pošto?`
    - Source: `Open email in the default mail application?`
    - Suggest: `Želite odpreti e-pošto v privzeti aplikaciji za e-pošto?`
    - Source is "Open email in the default mail application?"; the object of opening (the email) is lost.
- `ExternalLink.ExternalSmsLinkConfirmation.v136` — `sl/firefox-ios.xliff` — Translation drops "open sms", saying only "open an external messaging application".
    - Current: `Želite odpreti zunanjo aplikacijo za sporočila?`
    - Source: `Open sms in an external application?`
    - Suggest: `Želite odpreti sporočilo SMS v zunanji aplikaciji?`
    - Source is "Open sms in an external application?"; the object of opening (the SMS) is lost.
- `NativeErrorPage.Security.BadCert.Description.v162` — `sl/firefox-ios.xliff` — "emails" is rendered as "druge vnesene podatke" (other entered data), so e-mails are dropped from the list of things at risk.
    - Current: `podatke o bančni kartici, gesla ali druge vnesene podatke`
    - Source: `Someone pretending to be the site could try to steal things like credit card info, passwords, or emails.`
    - Suggest: `podatke o bančni kartici, gesla ali e-poštna sporočila`
    - The en-US lists credit card info, passwords or emails. The Slovenian swaps emails for a vague 'other entered data', which changes the content of the warning.
- `Offline Website Data` — `sl/firefox-ios.xliff` — "Offline Website Data" translated as "Podatke pri delu brez povezave", dropping "Website".
    - Current: `Podatke pri delu brez povezave`
    - Source: `Offline Website Data`
    - Suggest: `Podatke spletnih strani brez povezave`
    - The source names data stored by websites for offline use; the translation says only "data when working offline", losing the website reference.

### C. Grammar, agreement & spelling

- `Settings.AppIconSelection.Accessibility.AppIconSelectionHint.v136` — `sl/firefox-ios.xliff` — The placeholder (app name, e.g. Firefox) is given a Slovenian genitive suffix glued to it, producing "ikono Firefoxa" via "%@a" which mangles the brand name for other values.
    - Current: `Izberite ikono %@a`
    - Source: `Select the %@ app icon`
    - Suggest: `Izberite ikono aplikacije %@`
    - Appending the case ending directly to the placeholder alters the brand name string and breaks for any app name not ending in a consonant.
- `MainMenu.HeaderBanner.Subtitle.v142` — `sl/firefox-ios.xliff` — "Kadarkoli" should be written as two words ("kadar koli") and the plural "seconds" is rendered as singular.
    - Current: `Vzame vam sekundo. Kadarkoli lahko spremenite.`
    - Source: `Takes seconds. Change anytime.`
    - Suggest: `Vzame le nekaj sekund. Kadar koli lahko spremenite.`
    - en-US says "Takes seconds" (plural, a few seconds); the Slovenian says "takes you a second". Also, Slovenian orthography requires "kadar koli" as two words.
- `VPN.ReachedDataLimitPopup.ClosedXTabs.v160` — `sl/firefox-ios.xliff` — Fixed genitive plural "zavihkov zaprtih" is ungrammatical for counts 2–4 (the comment's own example is 3).
    - Current: `%1$@ zavihkov zaprtih`
    - Source: `Closed %1$@ Tabs`
    - Suggest: `Zaprti zavihki: %1$@`
    - The string has no plural variants, so a single form is used for every count above one. In Slovenian "zavihkov zaprtih" is correct only for 5 and above. For 2 it should be "zavihka zaprta" and for 3–4 "zavihki zaprti", and the comment gives 3 as an example. A form that works for any number avoids the agreement error.

### D. Terminology, register & consistency

- `Scan QR Code` — `sl/firefox-ios.xliff` — QR code term inconsistent with "kode QR" used in NSCameraUsageDescription.
    - Current: `Skeniraj QR-kodo`
    - Source: `Scan QR Code`
    - Suggest: `Skeniraj kodo QR`
    - The same source term "QR code" is rendered "kode QR" elsewhere in the same file; one form should be used.

### E. Typography, punctuation & spacing

_Nothing in this category._

---

## 4. Appendix

### Dismissed by hand (4)

- `FxA.FirefoxAccount` — `sl/firefox-ios.xliff` — pontoon-rejected (2026-11-03): rejected in Pontoon without comment; likely reason (inferred): The original capitalizes "Račun", so it likely treats "Firefox Račun" as a fixed product name, and the reviewer probably kept that brand form instead of reordering it into an ordinary noun phrase.
- `Onboarding.IntroDescriptionPart1.v114` — `sl/firefox-ios.xliff` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; likely reason (inferred): Inference: the original was probably already acceptable. "For good" in the English source is a deliberate double meaning, and its usual idiomatic sense is "permanently", so "Za vedno" is a valid reading and the finding was wrong to treat it as a mistranslation.
- `SendTo.NoDevicesFound.Message` — `sl/firefox-ios.xliff` — pontoon-rejected (2026-11-15): rejected in Pontoon without comment; reason unclear
- `Settings.Studies.Title.v148` — `sl/firefox-ios.xliff` — pontoon-rejected (2026-11-04): rejected in Pontoon without comment; reason unclear

_One line each in `locales/sl/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (43)

- `Alerts.RestoreTabs.Message.v109` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-03, string 2112de14): "Oprostite." is the standard formal Slovenian apology equivalent to "Sorry (about that)".
- `CreditCard.Settings.Yes.v122` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-03, string ef6a551a): The quoted text "Posodobim kartico?" is not in this string; the translation "Posodobi" correctly renders "Update".
- `DefaultBrowserCard.PeaceOfMind.Description.v108` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-03, string 85acf892): Slovenian Mozilla products consistently render tracker blocking with 'zavračati/zavrniti' (cf. 'Zavračanje' in string 10), so 'zavrne' is the established term.
- `Enter passcode` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string 3ec7da51): unreliable finding: "geslo" is a plausible rendering, and nothing visible shows which passcode term the file uses.
- `FirefoxHomepage.Shortcuts.AddShortcut.URLTextFieldPlaceholder.v153` — `sl/firefox-ios.xliff` — auto-suggest (2026-12-14, string 8bce8208): unreliable finding: "Naslov spletne strani" (web page address) correctly conveys a URL for a placeholder; the change is stylistic.
- `LoginsList.NoLoginsFound.Description.v122` — `sl/firefox-ios.xliff` — auto-suggest (2026-12-14, string 674bf90a): unreliable finding: In context the passwords are the ones the user saves; the rendering conveys the same meaning and the change is stylistic.
- `MainMenu.Submenus.Tools.ReaderView.Off.Title.v131` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-03, string 48d8d948): The quoted text "Prijavi nedelujočo stran …" does not appear in this translation, which has no ellipsis.
- `Menu.EnhancedTrackingProtection.ClearData.ToastMessage.v128` — `sl/firefox-ios.xliff` — auto-suggest (2026-12-14, string 3310ad39): unreliable finding: "podatki spletnega mesta" is the standard Mozilla Slovenian term for site data; the alignment would arguably go the other way, not a confirmed defect here.
- `Menu.EnhancedTrackingProtection.Details.Trackers.Analytics.v132` — `sl/firefox-ios.xliff` — auto-suggest (2026-12-14, string 24c2cebd): unreliable finding: "Sledilna vsebina: %@" is a correct label; switching to a genitive pattern is a stylistic preference.
- `Menu.EnhancedTrackingProtection.Details.Trackers.v128` — `sl/firefox-ios.xliff` — auto-suggest (2026-12-14, string f36bddea): unreliable finding: "zavrniti" is an established rendering of block in Slovenian Mozilla localization; not clearly a mistranslation.
- `Menu.Share.v99` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string c33ddeac): "Deli" is the usual Slovenian Mozilla label for the Share command.
- `NSLocationWhenInUseUsageDescription` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string 14bbba07): unreliable finding: Omitting 'you visit' does not change the practical meaning; the translation is plausibly acceptable.
- `NativeErrorPage.BadCertDomain.AdvancedWarning2.v149` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-30, string 611e4e1a): unreliable finding: On a corporate network the support team is typically the IT department; "IT-služba" is a natural localization.
- `NativeErrorPage.Wayback.Error.Checking.v155` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-30, string c04ec25c): unreliable finding: "Iskanje po arhivu …" is a valid progress label close in meaning to the source; the claimed duplication cannot be verified.
- `Onboarding.Modern.BrandRefresh.TermsOfUse.AgreementButtonTitle.v148` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-03, string d3acda8b): Singular imperative is the standard Slovenian button form (cf. "Posodobi", "Dovoli"); the reviewer's own suggestion keeps "nadaljuj".
- `PrivacyDashboard.Fingerprinters.v155` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-30, string ce7c27ce): unreliable finding: "Sledilci prstnih odtisov" is an established, understandable rendering of fingerprinters; the claimed alternative cannot be confirmed.
- `PzSrmZ-2GqvPe` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-03, string 984e0ea4): The sl tree mostly uses straight double quotes (13 vs 2 curly), so they are the locale's convention.
- `PzSrmZ-eHmH1H` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-03, string b8f37ed5): The sl tree mostly uses straight double quotes (13 vs 2 curly), so they are the locale's convention.
- `PzSrmZ-scEmjs` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-03, string 9076ae3b): The sl tree mostly uses straight double quotes (13 vs 2 curly), so they are the locale's convention.
- `PzSrmZ-xRJbBP` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-03, string a772c74b): The sl tree mostly uses straight double quotes (13 vs 2 curly), so they are the locale's convention.
- `SentTab_TabArrivingNotification_WithDevice_title` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string 155dc453): unreliable finding: "z" + device name is a normal way to say a tab came from a device; "iz" would be a preference, not a correction.
- `Settings.AIControls.AIPoweredFeaturesSection.Title.v151` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-30, string 1b703320): unreliable finding: The genitive "MOŽNOSTI UMETNE INTELIGENCE" is a natural Slovenian way to express AI features; the change is stylistic.
- `Settings.AIControls.BlockAIEnhancementsTitle.v151` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-30, string 1bc451d1): unreliable finding: "UI" is the standard Slovenian abbreviation for AI; consistency across the screen cannot be verified here.
- `Settings.AIControls.BlockedInformation.v151` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-30, string 01387bc8): unreliable finding: The phrasing conveys the same instruction; preferring an imperative is stylistic.
- `Settings.BlockOpeningExternalApps.Title` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string 0c3b3d24): unreliable finding: Slovenian Mozilla localizations commonly render 'block' as 'zavrni/zavračanje', so this is plausibly established terminology rather than an error.
- `Settings.FxA.Title` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string f7b01f8a): unreliable finding: 'Firefox Račun' may be a deliberate product-name rendering of 'Firefox Account'; the established sl form cannot be confirmed from here.
- `Settings.NoImageModeBlockImages.Label.v99` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string 2088c97e): unreliable finding: 'Zavračaj/zavrni' is the commonly used sl Mozilla term for blocking content, so the claim that 'blokiraj' is established cannot be confirmed.
- `Settings.Rollouts.Message.v148` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-30, string e87187aa): unreliable finding: "zmogljivosti" can mean features/capabilities, "zanesljivost" corresponds to stability and "učinkovitost delovanja" to performance, so the list matches.
- `Settings.ScrollToHideTabAndAddressBar.Title.v138` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string b581f424): unreliable finding: The wording is understandable as a setting description, and in this app the tab and address bar can be a single combined bar, so changing it would be a matter of style.
- `Settings.Siri.SectionDescription` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string 24c5d52f): unreliable finding: Siri is still named in the sentence ('s Siri'), so the meaning is conveyed; the change is stylistic.
- `Settings.Studies.Message.v148` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string aa170d32): unreliable finding: Studies test new features, so "preizkušanje novosti" (testing new things) gets the meaning across; switching to "funkcij" would be a preference.
- `Settings.Tabs.CustomizeTabsSection.InactiveTabsDescription.v101` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string 6ef4e42a): unreliable finding: For tabs, 'odprli' (opened/visited) is a natural way to say 'viewed'; the meaning is preserved.
- `Settings.TechnicalData.Message.v136` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string 58f2457b): unreliable finding: "zmogljivosti, delovanje in zanesljivost" is a reasonable way to say capabilities/features, performance and stability, and "nastavitev strojne opreme" is an acceptable rendering of hardware configuration.
- `Settings.TrackingProtection.Info.BlocksTitle` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string 0a12b5e2): unreliable finding: 'Zavrnjeno' matches the 'zavrni' terminology sl uses for blocking, so this is plausibly consistent rather than wrong.
- `Summarizer.RetryButton.Accessibility.Label.v145` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string 0148e86d): unreliable finding: This accessibility label gets the action across correctly; the formal-versus-informal phrasing is a style choice, not a mistranslation.
- `Summarizer.ToS.InfoPanel.Title.Label.v143` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string d8035e69): unreliable finding: First-person prompts like "Povzamem…?" are a common, natural way to ask questions in Slovenian UI, so this cannot be confirmed as an error.
- `TabTrayOneDayAgoTitle.v140` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string 2e7846e5): unreliable finding: All three time strings use the same genitive form, which suggests they were fitted to a surrounding phrase; the suggested "1 dan" would also drop "ago", so the right fix depends on context I can't see.
- `TabTrayOneMonthAgoTitle.v140` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string 46df1983): unreliable finding: Same genitive form as the sibling strings, which suggests a surrounding phrase; "1 mesec" would lose "ago", so this can't be confirmed without context.
- `TabTrayOneWeekAgoTitle.v140` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string eb7fb2fc): unreliable finding: Same genitive form as the sibling strings, which suggests a surrounding phrase; "1 teden" would lose "ago", so this can't be confirmed without context.
- `TermsOfUse.TermsOfUseHasOpened.v142` — `sl/firefox-ios.xliff` — auto-suggest (2026-11-09, string c59b84b6): unreliable finding: "Stran" is a reasonable word for the sheet in a screen-reader announcement; dropping it would be a style choice.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/sl/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (26)

- `Onboarding.Modern.Sync.Description.v145` — `sl/firefox-ios.xliff` — fixed 2026-12-02
- `ErrorPages.CertWarning.Title` — `sl/firefox-ios.xliff` — fixed 2026-11-16
- `ScanQRCode.PermissionError.Message.v100` — `sl/firefox-ios.xliff` — fixed 2026-11-16
- `Bookmarks.Menu.SavedBookmarkToastDefaultFolderLabel.v136` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `Bookmarks.Menu.SavedBookmarkToastLabel.v136` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `CreditCard.ErrorState.CardExpirationDateSublabel.v112` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `Onboarding.Modern.BrandRefresh.Marketing.Description.v148` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `Onboarding.Modern.TermsOfService.ManageLink.v145` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `Onboarding.Modern.TermsOfService.PrivacyPreferences.SendTechnicalDataDescription.v140` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `Onboarding.TermsOfService.PrivacyPreferences.SendTechnicalDataDescription.v135` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `Onboarding.Wallpaper.Accessibility.LimitedEdition.v114` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `ScanQRCode.ConfirmOpenURL.Message.v129` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `Settings.Search.Suggest.SearchBrowsingHistory.Title.v124` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `Summarizer.Error.RateLimited.Message.v142` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `Upgrade.SyncSign.Description.v114` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `ContextMenu.GoogleLensButtonTitle.v153` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `FirefoxHome.Stories.Minutes.v140` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `FxHomepage.Wallpaper.ButtonLabel.v99` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `Menu.TrackingProtectionCrossSiteTrackers.Title` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `Menu.TrackingProtectionDescription.ContentTrackers` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `Menu.TrackingProtectionDescription.CryptominersNew` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `Search.ThirdPartyEngines.AddMessage` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `SendTo.NotSignedIn.Title` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `Settings.ClearAllWebsiteData.Clear.Button` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `You don’t have any tabs open in Firefox on your other devices.` — `sl/firefox-ios.xliff` — fixed 2026-11-05
- `ContextMenu.OpenInNewPrivateTabButtonTitle` — `sl/firefox-ios.xliff` — fixed 2026-11-05
