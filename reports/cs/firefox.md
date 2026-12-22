# Firefox l10n QA — cs

| | |
|---|---|
| **Generated** | 2026-12-22 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `2c40629392b6` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `dcdacdad551d` |
| **Previous run** | 2026-12-21 @ `5a97c93e7c1b` |
| **Mode** | incremental |
| **Strings reviewed this run** | 12 of 18,851 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for cs: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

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
| Files | 365 |
| Strings | 18,851 |
| Missing strings | 181 |
| Obsolete strings | 0 |
| Files absent from the locale | 1 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 3 |
| Plural variants (dead or missing forms) | 251 |
| Text quoting a UI label that no longer matches | 4 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 3 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

**181 strings** are not translated yet, concentrated in:

- `browser/browser/aiWindow.ftl` — 45
- `browser/browser/customWidgets.ftl` — 45
- `browser/browser/preferences/preferences.ftl` — 21
- `browser/browser/newtab/newtab.ftl` — 14
- `toolkit/toolkit/about/aboutNetworking.ftl` — 8
- `browser/browser/sidebar.ftl` — 7
- `browser/browser/ipProtection.ftl` — 6
- `devtools/client/toolbox.ftl` — 4
- `toolkit/toolkit/firefoxlabs/features.ftl` — 4
- `browser/browser/aiFeatures.ftl` — 4
- `toolkit/toolkit/about/aboutWebauthn.ftl` — 3
- `dom/dom/layout.ftl` — 2

**Files absent from the locale:**

- `browser/browser/customWidgets.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `german-double` 678, `curly-double` 243, `curly-single` 77, `straight-double` 42, `polish-double` 1 | _mixed_ |
| apostrophe | `typographic` 99, `straight` 13 | **typographic** |
| ellipsis | `char` 448 | **char** |
| dash | `em` 70, `en` 31 | _mixed_ |
| nbsp | `total` 25, `before-punctuation` 4, `space-before-punctuation` 7 | **total** |

---

## 2. Systemic items (decisions, not line items)

- **plurals — 251 strings** — 251 strings. The locale's plural variants differ from what the rest of its tree does. At this scale it is a convention to settle once, not a defect per string.
    - Affected: `about-logins-confirm-delete-all-sync-dialog-title`, `about-logins-confirm-remove-all-dialog-checkbox-label2`, `about-logins-confirm-remove-all-dialog-title2`, `about-logins-confirm-remove-all-sync-dialog-title2`, `about-logins-import-dialog-items-added2`, `about-logins-import-dialog-items-modified2`, `about-logins-import-dialog-items-no-change2`, `about-logins-import-report-added2`, `about-logins-import-report-modified2`, `about-logins-import-report-no-change2`, `about-networking-ssl-tokens-summary-certs-references`, `about-networking-ssl-tokens-summary-count` …and 239 more

---

## 3. Open findings (352)

> **Reads as a deliberate edit (1).** The translation makes the product assert something the en-US never said. Whether that was intended cannot be told from the text, which is the problem: a user cannot tell either. Read these first.

- `perm-midi-share-with-site` — `browser/browser/permissions.ftl` — The permission prompt asks for access to the user's contacts instead of their MIDI devices, and the verb "povolit" is missing.
    - Current: `Chcete { $host } přístup k vašim kontaktům?`
    - Source: `Allow { $host } to access your MIDI devices?`
    - Suggest: `Chcete serveru { $host } povolit přístup k vašim MIDI zařízením?`
    - The en-US asks to allow access to "your MIDI devices", but the Czech says "your contacts". The verb "povolit" is also missing, so the sentence is ungrammatical. The sibling strings (perm-midi-share-with-file, perm-midi-share-sysex-with-site) correctly say "MIDI zařízením". A user would think the site is asking for their contacts.

_Also listed under their own category below._

| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 23 |
| 2 | Wrong content (says something other than the English) | 192 |
| 3 | Degraded language (grammar, spelling, terminology) | 110 |
| 4 | Cosmetic (typography, spacing) | 22 |

### A. Functional, markup, variables & plurals

- `about-private-browsing-nova-info-subheader2` — `browser/browser/aboutPrivateBrowsing.ftl` — “like blocking trackers” became “like trackers”, so the sentence says trackers are a protection that is on.
    - Current: `jako třeba sledovací prvky, jsou zapnuté`
    - Source: `We’ll erase every search and sign-in when you close all your Private Windows. { -brand-short-name }’s built-in protections are on here too, like blocking trackers.`
    - Suggest: `jako třeba blokování sledovacích prvků, jsou zapnuté`
    - en-US: “…built-in protections are on here too, like blocking trackers.” The sibling string about-private-browsing-nova-info-subheader renders it correctly as “blokování sledovacích prvků”.
- `appmenuitem-new-ai-window` — `browser/browser/aiWindow.ftl` — `appmenuitem-new-ai-window` (`.value`) calls `-smart-window-brand-name` with ['capitalization'], but that term selects on ['case', 'plural-form']
    - Current: `Nové { -smart-window-brand-name }`
    - Source: `label: New { -smart-window-brand-name } value: New { -smart-window-brand-name }`
    - The term falls back to its catch-all variant, so the intended form is never selected.
- `appmenuitem-new-ai-window` — `browser/browser/aiWindow.ftl` — `appmenuitem-new-ai-window` (`.label`) calls `-smart-window-brand-name` with ['capitalization'], but that term selects on ['case', 'plural-form']
    - Current: `Nové { -smart-window-brand-name }`
    - Source: `label: New { -smart-window-brand-name } value: New { -smart-window-brand-name }`
    - The term falls back to its catch-all variant, so the intended form is never selected.
- `menu-file-new-ai-window` — `browser/browser/aiWindow.ftl` — `menu-file-new-ai-window` (`.label`) calls `-smart-window-brand-name` with ['capitalization'], but that term selects on ['case', 'plural-form']
    - Current: `Nové { -smart-window-brand-name }`
    - Source: `label: New { -smart-window-brand-name }`
    - The term falls back to its catch-all variant, so the intended form is never selected.
- `action-log-searched-web-with-exa` — `browser/browser/aiWindowContent.ftl` — The completed-action label is identical to the in-progress one, losing the past tense.
    - Current: `Vyhledávání na webu pomocí <a data-l10n-name="exa-link">Exa</a>`
    - Source: `Searched the web with <a data-l10n-name="exa-link">Exa</a>`
    - Suggest: `Vyhledáno na webu pomocí <a data-l10n-name="exa-link">Exa</a>`
    - en-US distinguishes “Searching the web with Exa” from “Searched the web with Exa”; the file keeps that distinction elsewhere (action-log-searching-web / action-log-searched-web).
- `smart-window-confirm-group-tab` — `browser/browser/aiWindowContent.ftl` — Button label translated as the noun “group” although the developer comment states “Group” is a verb.
    - Current: `Skupina`
    - Source: `Group`
    - Suggest: `Seskupit`
    - Comment: '# Button label - "Group" is a verb (action to group tabs)'. The same problem affects smart-window-confirm-group-tabs (“Skupina { $count } panelů”), which reads as a label, not an action.
- `smartwindow-nl-retry-group-tabs-message` — `browser/browser/aiWindowContent.ftl` — “which ones (tabs)” rendered as “záložky” (bookmarks) instead of “panely” (tabs).
    - Current: `vyberte, které záložky chcete seskupit`
    - Source: `If you still want to group tabs, choose <strong>Retry</strong> and select which ones in the card that opens.`
    - Suggest: `vyberte, které panely chcete seskupit`
    - en-US: “…select which ones in the card that opens”, referring to tabs; the same sentence already uses “panely” for tabs, so “záložky” names the wrong object.
- `appmenu-help-not-deceptive` — `browser/browser/appmenu.ftl` — Access key `l` of `appmenu-help-not-deceptive` is not present in its label
    - Current: `l`
    - Source: `accesskey: d label: This isn’t a deceptive site…`
    - The label is “Tato stránka není podvodná…”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `login-status-advisory-title` — `browser/browser/featureCallout.ftl` — Negation added: en-US says the user IS signed out, Czech says they are NOT signed out.
    - Current: `Nejste odhlášeni. Pro přihlášení klepněte na ikonu účtu.`
    - Source: `You’re signed out. Click the account icon to sign in.`
    - Suggest: `Jste odhlášeni. Pro přihlášení klepněte na ikonu účtu.`
    - en-US: “You’re signed out. Click the account icon to sign in.” The Czech reverses the state, contradicting the call to action in the same sentence.
- `taskbar-tabs-media-callout-subtitle` — `browser/browser/featureCallout.ftl` — The no-cases variant is a copy of the e-mail callout and talks about webmail instead of streaming sites.
    - Current: `*[no-cases] Spusťte webmail jako aplikaci v jednoduchém okně chráněném aplikací { -brand-short-name }.`
    - Source: `Launch your streaming sites like an app in a streamlined window protected by { -brand-short-name }.`
    - Suggest: `*[no-cases] Spouštějte své streamovací stránky jako aplikaci v jednoduchém okně chráněném aplikací { -brand-short-name }.`
    - en-US: “Launch your streaming sites like an app…”. The with-cases variant of the same message is correct, so only this branch is wrong.
- `menu-help-not-deceptive` — `browser/browser/menubar.ftl` — Access key `l` of `menu-help-not-deceptive` is not present in its label
    - Current: `l`
    - Source: `accesskey: D label: This Isn’t a Deceptive Site…`
    - The label is “Tato stránka není podvodná…”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `migration-wizard-progress-extensions-addons-link` — `browser/browser/migrationWizard.ftl` — "Browse extensions" rendered as "Prohledávat" (search through) instead of "Procházet" (browse).
    - Current: `Prohledávat rozšíření pro`
    - Source: `Browse extensions for { -brand-short-name }`
    - Suggest: `Procházet rozšíření pro`
    - The link opens the add-ons catalogue for browsing, not a search function.
- `fxa-adoption-addresses-backup-subtitle` — `browser/browser/newtab/asrouter.ftl` — Talks about protecting passwords, while the message and its title are about saved addresses.
    - Current: `Chraňte svá hesla synchronizací se zařízeními pomocí šifrování.`
    - Source: `Protect your saved addresses by syncing them to your devices with encryption.`
    - Suggest: `Chraňte své uložené adresy tím, že je synchronizujete se svými zařízeními pomocí šifrování.`
    - en-US: "Protect your saved addresses by syncing them to your devices with encryption." The sibling strings (credit cards, bookmarks) correctly name their own data type; only this one names the wrong one.
- `fxa-menu-message-sign-up-button` — `browser/browser/newtab/asrouter.ftl` — "Sign up" rendered as "Přihlásit se", identical to the "Sign in" button.
    - Current: `Přihlásit se`
    - Source: `Sign up`
    - Suggest: `Zaregistrovat se`
    - en-US distinguishes fxa-menu-message-sign-up-button ("Sign up") from fxa-menu-message-sign-in-button ("Sign in"); both are "Přihlásit se" in Czech, so the account-creation action is mislabelled. The locale uses "Zaregistrovat se" for Sign up in fxa-adoption-primary-button-label in the same file.
- `home-homepage-new-tabs` — `browser/browser/newtab/newtab.ftl` — "New tabs" rendered as "In a new tab", breaking the parallel with "Nová okna".
    - Current: `V novém panelu`
    - Source: `label: New tabs`
    - Suggest: `Nové panely`
    - en-US label is the plural noun phrase "New tabs", matching "New windows" ("Nová okna") in the row above; the Czech turns it into a prepositional phrase and makes it singular.
- `newtab-sports-widget-world-cup-champions` — `browser/browser/newtab/newtab.ftl` — "2026 World Cup Champions" rendered as just the tournament name, dropping "Champions".
    - Current: `Mistrovství světa ve fotbale 2026`
    - Source: `2026 World Cup Champions`
    - Suggest: `Mistři světa 2026`
    - The label is shown over the winning team on the result card; as translated it names the tournament rather than the champions, unlike the short variant newtab-sports-widget-world-cup-champions-short ("Mistři pro rok 2026").
- `mr2022-upgrade-onboarding-pin-private-window-subtitle` — `browser/browser/newtab/onboarding.ftl` — The whole sentence is duplicated in two slightly different wordings, with no space between them.
    - Current: `Žádné uložené cookies ani historie, přímo z vaší plochy. Prohlížejte, jako když se nikdo nedívá.Žádné uložené soubory cookies ani historie, přímo z vaší plochy. Prohlížejte, jako by se nikdo nedíval.`
    - Source: `No saved cookies or history, right from your desktop. Browse like no one’s watching.`
    - Suggest: `Žádné uložené soubory cookies ani historie, přímo z vaší plochy. Prohlížejte, jako by se nikdo nedíval.`
    - en-US contains a single sentence pair; the Czech leftover duplicate is displayed to the user.
- `onboarding-new-user-survey-time-based-option-3` — `browser/browser/newtab/onboarding.ftl` — "More than 1 month" translated as "Less than 1 month", duplicating the previous survey option.
    - Current: `Méně než 1 měsíc, pravidelně`
    - Source: `More than 1 month, regularly`
    - Suggest: `Více než 1 měsíc, pravidelně`
    - en-US is "More than 1 month, regularly"; the Czech says "Less than", so options 2, 3 and 4 all read "Méně než 1 měsíc" and the survey answers become indistinguishable.
- `onboarding-new-user-survey-time-based-option-4` — `browser/browser/newtab/onboarding.ftl` — "More than 1 month" translated as "Less than 1 month".
    - Current: `Méně než 1 měsíc, příležitostně`
    - Source: `More than 1 month, occasionally`
    - Suggest: `Více než 1 měsíc, příležitostně`
    - en-US is "More than 1 month, occasionally"; reversed comparison.
- `policy-PrivateBrowsingModeAvailability` — `browser/browser/policies/policies-descriptions.ftl` — Says "set availability in private browsing mode" instead of "set availability of private browsing mode".
    - Current: `Nastaví dostupnost v režimu anonymního prohlížení.`
    - Source: `Set availability of private browsing mode.`
    - Suggest: `Nastaví dostupnost režimu anonymního prohlížení.`
    - en-US: "Set availability of private browsing mode." The policy controls whether the mode itself is available, not something inside it; the extra "v" inverts what an administrator would expect.
- `autofill-address-name` — `browser/browser/preferences/formAutofill.ftl` — The person's "Name" field is labelled "Název" (name of a thing).
    - Current: `Název`
    - Source: `Name`
    - Suggest: `Jméno`
    - This is the full-name field of an address record; Czech uses "Jméno" for people (as in autofill-passport-name), while "Název" denotes a title of an object.
- `autofill-address-state` — `browser/browser/preferences/formAutofill.ftl` — "State" is translated as "Země" (country), the same word used for the Country field.
    - Current: `Země`
    - Source: `State`
    - Suggest: `Stát`
    - autofill-address-country-only is also "Země"; labelling the state/province level as "country" is a reversed level in the address hierarchy and collides with the actual country field.
- `autofill-address-townland` — `browser/browser/preferences/formAutofill.ftl` — Irish "Townland" is translated as "Město" (city), identical to the City field.
    - Current: `Město`
    - Source: `Townland`
    - Suggest: `Townland (katastrální osada)`
    - A townland is a rural land division below the locality level; using "Město" duplicates autofill-address-city and mislabels the sublocality field for Irish addresses.
- `preferences-etp-level-strict` — `browser/browser/preferences/preferences.ftl` — "may cause some sites to break" translated as damaging websites.
    - Current: `mohou způsobit poškození některých webových stránek`
    - Source: `description: Stronger protections that block more trackers, but may cause some sites to break. label: Strict`
    - Suggest: `mohou omezit fungování některých webových stránek`
    - "Poškození webových stránek" says the browser damages the sites themselves; elsewhere in the file the same source idea is correctly rendered as "může omezit fungování některých stránek".
- `preonboarding-checklist-interaction-data-description` — `browser/browser/preonboarding.ftl` — "for users everywhere" translated as "pro běžné uživatele" (for ordinary users).
    - Current: `pro běžné uživatele`
    - Source: `Data about your device, hardware configuration, and how you use { -brand-product-name } helps improve features, performance, and stability for users everywhere.`
    - Suggest: `pro uživatele na celém světě`
    - en-US says the data improves things for users everywhere, not for "ordinary" users as opposed to advanced ones.
- `present-avatar-tooltip` — `browser/browser/profiles.ftl` — "Present" (gift box) translated as "současný" (current), the meaning the developer comment explicitly rules out.
    - Current: `Použít současný avatar`
    - Source: `tooltiptext: Apply present avatar`
    - Suggest: `Použít avatar dárku`
    - The comment says "Present refers to a gift box, not the current time period"; the alt text for the same icon is correctly "Dárek".
- `fxa-avatar-sign-up` — `browser/browser/sync.ftl` — "Sign up" (create an account) rendered as "Přihlásit se" (sign in), identical to fxa-avatar-sign-in.
    - Current: `Přihlásit se`
    - Source: `Sign up`
    - Suggest: `Vytvořit účet`
    - en-US distinguishes fxa-avatar-sign-in = "Sign in" from fxa-avatar-sign-up = "Sign up"; the Czech collapses the two.
- `close-tabs-to-the-start-vertical` — `browser/browser/tabContextMenu.ftl` — Singular "panel" where the action closes all tabs above; the three sibling strings use the plural.
    - Current: `Zavřít panel výše`
    - Source: `accesskey: l label: Close Tabs Above`
    - Suggest: `Zavřít panely výše`
    - en-US "Close Tabs Above"; close-tabs-to-the-end-vertical is correctly "Zavřít panely níže".
- `midi.shareWithSite` — `browser/chrome/browser/browser.properties` — MIDI permission prompt asks about contacts instead of MIDI devices, and drops "allow".
    - Current: `Chcete %S přístup k vašim kontaktům?`
    - Source: `Allow %S to access your MIDI devices?`
    - Suggest: `Chcete serveru %S povolit přístup k vašim MIDI zařízením?`
    - en-US is "Allow %S to access your MIDI devices?"; the Czech says "your contacts" (kontaktům), naming a completely different permission, and omits the verb "povolit". The sibling string midi.shareSysexWithSite correctly uses "přístup k vašim MIDI zařízením".
- `edit-controls.tooltiptext2` — `browser/chrome/browser/customizableui/customizableWidgets.properties` — Noun phrase "Edit controls" translated as the verb phrase "will edit the controls".
    - Current: `Upraví ovládání`
    - Source: `Edit controls`
    - Suggest: `Ovládání úprav`
    - "Edit controls" names the cut/copy/paste widget group (cf. edit-controls.label = "Úpravy"), matching "Zoom controls" which is correctly rendered as the noun phrase "Ovládání přiblížení stránky". "Upraví ovládání" states that the button edits the controls.
- `errorReportFalseDeceptiveMessage` — `browser/chrome/browser/safebrowsing/safebrowsing.properties` — Extra negation reverses the meaning: "cannot not report".
    - Current: `Tuto chybu teď nelze nehlásit.`
    - Source: `It’s not possible to report this error at this time.`
    - Suggest: `Tuto chybu teď nelze nahlásit.`
    - en-US: "It’s not possible to report this error at this time." The Czech has both "nelze" and "nehlásit", a double negation that inverts/garbles the sentence; it should be "nelze nahlásit".
- `UN_SURVEY_CHECKBOX_LABEL` — `browser/installer/custom.properties` — Uninstall survey label says "why you installed" instead of "why you uninstalled".
    - Current: `Řekněte Mozille, proč jste si aplikaci $BrandShortName nainstalovali`
    - Source: `Tell Mozilla why you uninstalled $BrandShortName`
    - Suggest: `Řekněte Mozille, proč jste si aplikaci $BrandShortName odinstalovali`
    - en-US: "Tell Mozilla why you uninstalled $BrandShortName". The string appears in the uninstaller, so the Czech asks the opposite question.
- `FileError` — `browser/installer/override.properties` — The third button option is described as "Cancel to stop the installation" instead of "Ignore to skip this file".
    - Current: `nebo na Storno pro ukončení instalace.`
    - Source: `Error opening file for writing:   $0  Click Abort to stop the installation, Retry to try again, or Ignore to skip this file.`
    - Suggest: `nebo na Ignorovat pro přeskočení tohoto souboru.`
    - en-US: "Click Abort to stop the installation, Retry to try again, or Ignore to skip this file." The Czech repeats the abort meaning and never explains the Ignore button; it also duplicates the FileError_NoIgnore wording.
- `player.runningOnCompositorTooltip` — `devtools/client/animationinspector.properties` — "compositor thread" translated as "composer's (musical) thread"
    - Current: `Tato animace běží na skladatelském vlákně`
    - Source: `This animation is running on compositor thread`
    - Suggest: `Tato animace běží na vlákně kompozitoru`
    - "skladatelský" in Czech relates to a music composer; the graphics compositor thread is "kompozitor"/"vlákno kompozitoru". The current wording is meaningless in the graphics context.
- `boxmodel.offsetParent.title` — `devtools/client/boxmodel.properties` — "Offset parent of the selected element" loses "parent"
    - Current: `Offset vybraného prvku`
    - Source: `Offset parent of the selected element`
    - Suggest: `Offsetový rodič vybraného prvku`
    - The tooltip labels the previewed DOM node that is the offset *parent*; as translated it reads as the offset value of the selected element.
- `debugger-editor-ignore-line` — `devtools/client/debugger.ftl` — Access key `l` of `debugger-editor-ignore-line` is not present in its label
    - Current: `l`
    - Source: `accesskey: g label: Ignore line`
    - The label is “Ignorovat řádek”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `pauseOnDebuggerStatement` — `devtools/client/debugger.properties` — "debugger statement" translated as generic "debugging"
    - Current: `Pozastavit při odlaďování`
    - Source: `Pause on debugger statement`
    - Suggest: `Pozastavit na příkazu debugger`
    - en-US "Pause on debugger statement" refers to the JavaScript `debugger;` statement, not to debugging in general; as translated the checkbox reads "Pause during debugging", which does not describe what it toggles.
- `dropShadowPlaceholder` — `devtools/client/filterwidget.properties` — drop-shadow parameter list mistranslated ("radius color" → "color of the radius")
    - Current: `x y barva radiusu`
    - Source: `x y radius color`
    - Suggest: `x y poloměr barva`
    - en-US lists four values "x y radius color"; the Czech merges the last two into "color of the radius", so the placeholder no longer documents the expected syntax.
- `fontinspector.fontVendor` — `devtools/client/font-inspector.properties` — Font "Vendor" translated as "Author"
    - Current: `Autor:`
    - Source: `Vendor:`
    - Suggest: `Dodavatel:`
    - "Vendor" is the distributor/foundry field; "Autor" conflates it with the designer, which is a separate field already translated as "Designér".
- `inspector-color-scheme-emulation-light` — `devtools/client/inspector.ftl` — "light" dropped, making the light and dark tooltips indistinguishable
    - Current: `Přepnutí emulace barevného schématu stránky`
    - Source: `title: Toggle light color scheme emulation for the page`
    - Suggest: `Přepnutí emulace světlého barevného schématu pro tuto stránku`
    - en-US is "Toggle light color scheme emulation for the page"; the paired dark string keeps "tmavého", so omitting "světlého" leaves the two buttons with tooltips that no longer differentiate them.
- `inspector.noProperties` — `devtools/client/inspector.properties` — "CSS properties" translated as "CSS rules"
    - Current: `Žádná pravidla CSS nebyla nalezena.`
    - Source: `No CSS properties found.`
    - Suggest: `Nebyly nalezeny žádné vlastnosti CSS.`
    - en-US is "No CSS properties found." and the message is shown in the computed-properties list; rules and properties are distinct concepts in the Inspector UI.
- `inspectorShowAccessibilityProperties.label` — `devtools/client/inspector.properties` — "Accessibility Properties" translated as accessibility "settings"
    - Current: `Zobrazit nastavení přístupnosti`
    - Source: `Show Accessibility Properties`
    - Suggest: `Zobrazit vlastnosti přístupnosti`
    - The item opens the accessibility properties of the node, not any settings; the sibling item inspectorShowDOMProperties.label correctly uses "vlastnosti".
- `flexbox.noFlexboxeOnThisPage` — `devtools/client/layout.properties` — Drops "Flex container" as a selectable option
    - Current: `Pro pokračování vyberte položku Flex kontejneru.`
    - Source: `Select a Flex container or item to continue.`
    - Suggest: `Pro pokračování vyberte flex kontejner nebo položku.`
    - en-US is "Select a Flex container or item to continue."; the Czech tells the user to select an item of a flex container only, hiding the container option.
- `dominatortree.field.label` — `devtools/client/memory.properties` — Column header "Dominator" translated as "Label"
    - Current: `Označení`
    - Source: `Dominator`
    - Suggest: `Dominátor`
    - The en-US value is "Dominator" (the id merely still says .label); the dominator-tree column shows the dominating object, and "Označení" duplicates the generic "label" wording used elsewhere.
- `certmgr.certificateTransparency.label` — `devtools/client/netmonitor.properties` — Certificate Transparency rendered as physical "transparency"
    - Current: `Průhlednost:`
    - Source: `Transparency:`
    - Suggest: `Transparentnost certifikátů:`
    - The label heads the Certificate Transparency (SCT) fields in the Security tab; "Průhlednost" means see-through transparency and is also the term used for colour opacity elsewhere in DevTools, so it misidentifies the field.
- `responsive.changeDevicePixelRatio` — `devtools/client/responsive.properties` — "of the viewport" turned into "or the viewport"
    - Current: `Změní poměr pixelů zařízení nebo výřez`
    - Source: `Change device pixel ratio of the viewport`
    - Suggest: `Změní poměr pixelů zařízení pro výřez`
    - en-US is "Change device pixel ratio of the viewport"; the Czech claims the control also changes the viewport itself, which it does not.
- `storage-table-type-cache-hint` — `devtools/client/storage.ftl` — "delete the cache storage entries" translated as "edit"
    - Current: `Pro zobrazení a úpravu položek úložiště mezipaměti vyberte úložiště.`
    - Source: `View and delete the cache storage entries by selecting a storage. <a data-l10n-name="learn-more-link">Learn more</a>`
    - Suggest: `Pro zobrazení a smazání položek úložiště mezipaměti vyberte úložiště.`
    - en-US is "View and delete the cache storage entries…"; cache entries can only be deleted, not edited.
- `storage-table-type-indexeddb-hint` — `devtools/client/storage.ftl` — "delete IndexedDB entries" translated as "edit"
    - Current: `Pro zobrazení a úpravu položek v IndexedDB vyberte databázi.`
    - Source: `View and delete IndexedDB entries by selecting a database. <a data-l10n-name="learn-more-link">Learn more</a>`
    - Suggest: `Pro zobrazení a smazání položek v IndexedDB vyberte databázi.`
    - en-US is "View and delete IndexedDB entries…"; IndexedDB entries cannot be edited in the Storage Inspector, only deleted, so the hint misdescribes the available action.
- `options-show-user-agent-shadow-dom-label` — `devtools/client/toolbox-options.ftl` — "Browser Shadow DOM" mis-parsed as "shadow browser DOM"
    - Current: `Zobrazit stínový prohlížeč DOM`
    - Source: `Show Browser Shadow DOM`
    - Suggest: `Zobrazit stínový DOM prohlížeče`
    - The modifier "shadow" belongs to DOM, not to the browser; as written the label says "show the shadow browser DOM", and the matching tooltip correctly speaks of "prvky stínového DOM zpracovávané prohlížečem".
- `accessibility.text.label.issue.interactive` — `devtools/shared/accessibility.properties` — Reversed meaning: "Interactive elements" rendered as "Non-interactive elements"
    - Current: `Neaktivní prvky musí být označeny.`
    - Source: `Interactive elements must be labeled.`
    - Suggest: `Interaktivní prvky musí být označeny.`
    - en-US is "Interactive elements must be labeled."; "Neaktivní" means inactive/non-interactive, the opposite of the audit rule it describes (cf. accessibility-text-label-issue-interactive in accessibility.ftl, which correctly uses "Interaktivní prvky").
- `whypaused-debugger-statement` — `devtools/shared/debugger-paused-reasons.ftl` — "Paused on debugger statement" rendered as "paused during debugging"
    - Current: `Pozastaveno při odlaďování`
    - Source: `Paused on debugger statement`
    - Suggest: `Pozastaveno na příkazu debugger`
    - The comment states the pause is caused by a `debugger` statement in the code; the Czech loses that and states only that execution paused "while debugging", which is uninformative next to the other whypaused-* reasons.
- `flatequation` — `dom/chrome/accessibility/AccessFu.properties` — “flat equation” rendered as “equation of a surface”.
    - Current: `rovnice plochy`
    - Source: `flat equation`
    - Suggest: `plochá rovnice`
    - The role name describes an equation rendered in flat (linear) form, not the equation of a plane/surface; screen-reader users hear a wrong role.
- `banner` — `dom/chrome/accessibility/win/accessible.properties` — ARIA landmark “banner” translated as “plakát” (poster).
    - Current: `plakát`
    - Source: `banner`
    - Suggest: `banner`
    - The comment says these are ARIA landmark names; mac/accessible.properties in the same tree keeps “banner”. “Plakát” names a printed poster and is announced as the landmark role.
- `FullscreenDeniedMovedDocument` — `dom/chrome/dom/dom.properties` — “element has moved document” rendered as “the element moved the document”.
    - Current: `protože vyžadující prvek pohnul dokumentem`
    - Source: `Request for fullscreen was denied because requesting element has moved document.`
    - Suggest: `protože vyžadující prvek byl přesunut do jiného dokumentu`
    - en-US means the element changed which document it belongs to; the Czech states the element moved the document. Same defect in PointerLockDeniedMovedDocument.
- `ManifestImageUnsupportedPurposes` — `dom/chrome/dom/dom.properties` — “unsupported purpose(s)” rendered as “unused purposes”.
    - Current: `má nastavené nepoužívané účely`
    - Source: `%1$S item at index %2$S includes unsupported purpose(s): %3$S.`
    - Suggest: `obsahuje nepodporované účely`
    - en-US: “includes unsupported purpose(s)”. “Nepoužívané” (unused) states something different from unsupported.
- `MediaLoadExhaustedCandidates` — `dom/chrome/dom/dom.properties` — “Media load paused” rendered as “media loading ended with an error”.
    - Current: `Žádného z kandidátů zdroje se nepodařilo nahrát. Nahrávání média skončilo chybou.`
    - Source: `All candidate resources failed to load. Media load paused.`
    - Suggest: `Žádného z kandidátů zdroje se nepodařilo nahrát. Nahrávání média bylo pozastaveno.`
    - en-US says the media load was paused, not that it failed; the two states differ in the HTML media spec.
- `PESelectorGroupExtraCombinator` — `dom/chrome/layout/css.properties` — CSS “combinator” translated as “spojovník” (hyphen).
    - Current: `Špatně umístěný spojovník.`
    - Source: `Dangling combinator.`
    - Suggest: `Osamocený kombinátor.`
    - en-US “Dangling combinator” refers to a CSS selector combinator; “spojovník” means hyphen in Czech typography and misidentifies the error.
- `errLtGt` — `dom/chrome/layout/htmlparser.properties` — “mistyped start tag” translated as end tag.
    - Current: `Nalezeno „<>“. Jedná se pravděpodobně o neescapovaný „<“ (správně escapováno jako „&lt;“) nebo chybně zapsanou koncovou značku.`
    - Source: `Saw “<>”. Probable causes: Unescaped “<” (escape as “&lt;”) or mistyped start tag.`
    - Suggest: `Nalezeno „<>“. Jedná se pravděpodobně o neescapovaný „<“ (správně escapováno jako „&lt;“) nebo chybně zapsanou počáteční značku.`
    - en-US errLtGt says “mistyped start tag”; “koncovou značku” duplicates the neighbouring errLtSlashGt string and points the developer at the wrong construct.
- `CSPROEvalScriptViolation` — `dom/chrome/security/csp.properties` — “JavaScript eval (%2$S)” rendered as “execution of element %2$S in JavaScript”.
    - Current: `zablokuje spuštění prvku „%2$S“ v JavaScriptu`
    - Source: `(Report-Only policy) The page’s settings would block a JavaScript eval (%2$S) from being executed because it violates the following directive: “%1$S” (Missing 'unsafe-eval')`
    - Suggest: `by zablokovalo provedení eval JavaScriptu (%2$S)`
    - %2$S is the directive type (e.g. script-src), not an element; the non-RO sibling CSPEvalScriptViolation renders it correctly.
- `CSPROScriptViolation` — `dom/chrome/security/csp.properties` — Report-only message states the script will be blocked instead of would be blocked.
    - Current: `(Politika Report-Only) Tato nastavení zablokuje provedení skriptu (%3$S) na %2$S`
    - Source: `(Report-Only policy) The page’s settings would block a script (%3$S) at %2$S from being executed because it violates the following directive: “%1$S”`
    - Suggest: `(Politika Report-Only) Nastavení stránky by zablokovalo provedení skriptu (%3$S) na %2$S`
    - A report-only policy never blocks; en-US uses “would block”. The same indicative-vs-conditional shift occurs in CSPROStyleViolation, CSPROWorkerViolation, CSPROGenericViolation and CSPROEvalScriptViolation, while other RO strings in the file correctly use “by zablokovalo”.
- _…and 36 more; see `state/` for the full list._

### B. Mistranslation, reversed meaning, wrong names & brand

- `aiwindow-starter-dismiss` — `browser/browser/aiWindow.ftl` — "Dismiss" (hide the suggestion) is rendered as "Zrušit" (cancel).
    - Current: `Zrušit { $text }`
    - Source: `aria-label: Dismiss { $text } title: Dismiss { $text }`
    - Suggest: `Skrýt { $text }`
    - Per the developer comment the control dismisses a suggestion pill; "Zrušit" means cancelling an action, not dismissing a suggestion.
- `extension-classic-purple-name` — `browser/browser/appExtensionFields.ftl` — Purple is translated "Fialový", the same word used for Violet, so two themes share one name.
    - Current: `Fialový`
    - Source: `Purple`
    - Suggest: `Purpurový`
    - Violet and Purple are separate themes. Both are rendered "Fialový", so users can't tell them apart. Purple is normally "Purpurový" in Czech.
- `appmenu-homepage-controlled-message` — `browser/browser/appMenuNotifications.ftl` — The translation says the extension changed content in new tabs and windows, but the source says homepage and new windows.
    - Current: `změnilo obsah zobrazovaný v nově otevřených panelech a oknech`
    - Source: `An extension, <img data-l10n-name="addon-icon"/> { $addonName }, changed what you see when you open your homepage and new windows.`
    - Suggest: `změnilo obsah zobrazovaný při otevření domovské stránky a nových oken`
    - The en-US says the extension changed what you see when you open your homepage and new windows. The Czech replaces the homepage with new tabs, which is a different setting. New tabs are covered by the separate appmenu-new-tab-controlled-message.
- `decoder-doctor-no-pulse-audio-message` — `browser/browser/browser.ftl` — "To play audio" is translated as "to play music" (hudby).
    - Current: `Pro přehrávání hudby`
    - Source: `To play audio, you may need to install the required PulseAudio software.`
    - Suggest: `Pro přehrávání zvuku`
    - en-US says audio in general; "hudba" means music only, which narrows the meaning. Elsewhere in the batch "audio" is rendered as "audia".
- `toolbar-edit-controls` — `browser/browser/browser.ftl` — The title "Edit controls" (a noun phrase naming the edit button group) is translated as a verb phrase meaning "will edit the controls".
    - Current: `Upraví ovládání`
    - Source: `label: Edit controls title: Edit controls`
    - Suggest: `Ovládání úprav`
    - In en-US, "Edit controls" names the toolbar group holding Cut/Copy/Paste. "Upraví ovládání" reads as an action ("Edits the controls"), which says something different from the source.
- `downloads-content-analysis-invalid-agent-signature-error` — `browser/browser/downloads.ftl` — The Czech says the agent failed to verify a signature, not that the agent's own signature failed verification.
    - Current: `se agentu { $agent } nepodařilo ověřit podpis`
    - Source: `File was blocked because { $agent } failed signature verification.`
    - Suggest: `podpis agenta { $agent } neprošel ověřením`
    - The string ID (invalid-agent-signature) shows that the agent's own signature is invalid. The Czech makes the agent the one doing the verifying, so it describes a different error.
- `bookmark-properties-title-add-multiple-bookmarks` — `browser/browser/editBookmarkOverlay.ftl` — The title "New Bookmarks" is rendered as "Add all tabs to bookmarks", which says something different from the source.
    - Current: `Přidat všechny panely do záložek`
    - Source: `New Bookmarks`
    - Suggest: `Nové záložky`
    - The en-US is "New Bookmarks", and the comment says the title is used when bookmarking multiple tabs at once, not necessarily all of them. The Czech names a different action, "all tabs", which is wrong when only selected tabs are bookmarked. It looks like a stale translation of the older "Bookmark All Tabs" string.
- `newtab-recent-searches-empty-recent` — `browser/browser/newtab/newtab.ftl` — "pick them up again" (resume/reuse the searches) is rendered as "znovu obnovit" (restore again), and the number disagrees with the pronoun.
    - Current: `Nedávné vyhledávání se zobrazí zde, takže je můžete kdykoli znovu obnovit.`
    - Source: `Recent searches will show here so you can pick them up again anytime.`
    - Suggest: `Nedávná vyhledávání se zobrazí zde, takže v nich můžete kdykoli pokračovat.`
    - The en-US says recent searches appear here so the user can resume them anytime; "znovu obnovit" means restore, and singular "Nedávné vyhledávání" conflicts with the plural pronoun "je".
- `newtab-wallpaper-your-images-folder` — `browser/browser/newtab/newtab.ftl` — The appositive "Your images, wallpapers that you have saved" is turned into a coordinated list "Your images and wallpapers…", changing the meaning.
    - Current: `Vaše obrázky a tapety, které jste uložili`
    - Source: `aria-label: Your images, wallpapers that you have saved`
    - Suggest: `Vaše obrázky, tapety, které jste uložili`
    - In en-US "wallpapers that you have saved" explains what "Your images" is; the Czech "a" makes it two separate things.
- `newtab-widget-wrexhamafc-menu-view` — `browser/browser/newtab/newtab.ftl` — "View" is translated as a verb ("Zobrazit"), but the comment says it is a noun.
    - Current: `Zobrazit`
    - Source: `View`
    - Suggest: `Zobrazení`
    - The developer comment says "View" is a noun here, as in the view the widget shows. It opens a submenu for switching views. "Zobrazit" means "to show/display".
- `onboarding-minimal-tabs-description` — `browser/browser/newtab/onboarding.ftl` — "along the side of the screen" (singular side) translated as "po stranách obrazovky" (on the sides, plural).
    - Current: `jako malé ikony po stranách obrazovky`
    - Source: `aria-description: A browser window displaying tabs as small icons along the side of the screen, in a minimized sidebar.`
    - Suggest: `jako malé ikony podél okraje obrazovky`
    - The source describes tabs along one side of the screen in a minimized sidebar, not on multiple sides.
- `onboarding-minimal-tabs-tooltip` — `browser/browser/newtab/onboarding.ftl` — "along the side of the screen" (singular side) translated as "po stranách obrazovky" (on the sides, plural).
    - Current: `jako malé ikony po stranách obrazovky`
    - Source: `title: A browser window displaying tabs as small icons along the side of the screen, in a minimized sidebar.`
    - Suggest: `jako malé ikony podél okraje obrazovky`
    - The source describes tabs along one side of the screen in a minimized sidebar, not on multiple sides.
- `perm-midi-share-with-site` — `browser/browser/permissions.ftl` — The permission prompt asks for access to the user's contacts instead of their MIDI devices, and the verb "povolit" is missing.
    - Current: `Chcete { $host } přístup k vašim kontaktům?`
    - Source: `Allow { $host } to access your MIDI devices?`
    - Suggest: `Chcete serveru { $host } povolit přístup k vašim MIDI zařízením?`
    - The en-US asks to allow access to "your MIDI devices", but the Czech says "your contacts". The verb "povolit" is also missing, so the sentence is ungrammatical. The sibling strings (perm-midi-share-with-file, perm-midi-share-sysex-with-site) correctly say "MIDI zařízením". A user would think the site is asking for their contacts.
- `appearance-browser-icon-pride` — `browser/browser/preferences/browserIcon.ftl` — The Pride icon name is translated as the common noun "Hrdost".
    - Current: `Hrdost`
    - Source: `label: Pride`
    - Suggest: `Pride`
    - "Pride" here names the LGBTQ+ Pride icon variant, used untranslated in Czech; "Hrdost" reads as the abstract quality and loses the reference, unlike the neighbouring untranslated names Retro 2004, Kit, Momo.
- `preferences-etp-custom-cookie-behavior-block-cross-site-tracking-cookies` — `browser/browser/preferences/preferences.ftl` — "cross-site" is rendered as "třetích stran" (third-party), a different cookie category.
    - Current: `Blokovat sledovací cookies třetích stran`
    - Source: `label: Block cross-site tracking cookies`
    - Suggest: `Blokovat sledovací cookies mezi weby`
    - en-US says "cross-site tracking cookies"; "cookies třetích stran" means third-party cookies, which is a distinct ETP setting/term.
- `prefs-syncing-off-3` — `browser/browser/preferences/preferences.ftl` — "on this device" rendered as "na svém zařízení" (on your device), losing the reference to the current device.
    - Current: `a další data na svém zařízení`
    - Source: `description: Turn on sync to get your bookmarks, passwords, history, and more on this device. label: Syncing is OFF`
    - Suggest: `a další data na tomto zařízení`
    - The en-US says "on this device", and the developer comment makes clear the string is about the current device where sync is disabled; "na svém zařízení" is vague and loses that.
- `sync-engine-tabs2` — `browser/browser/preferences/preferences.ftl` — The tooltip translates "Open" as an imperative verb ("Otevírejte"), but it means tabs that are open.
    - Current: `Otevírejte panely z ostatních zařízení`
    - Source: `accesskey: t label: Open tabs tooltiptext: Open tabs from your other devices`
    - Suggest: `Otevřené panely z ostatních zařízení`
    - The developer comment says "Open tabs" is a modified noun (tabs that are open). The tooltip describes the synced data type, like the other engine tooltips ("Addresses you've saved"). The Czech reads as an instruction to open tabs.
- `safeb-report-false-deceptive-error-message` — `browser/browser/safebrowsing/blockedSite.ftl` — A double negative ("nelze nehlásit") reverses the meaning: the Czech says the error cannot not be reported.
    - Current: `nelze nehlásit`
    - Source: `It’s not possible to report this error at this time.`
    - Suggest: `nelze nahlásit`
    - The en-US says reporting is not possible right now. "nelze nehlásit" literally means "it is not possible to not report", which is the opposite. It should be "nahlásit".
- `menu-view-resource-monitor` — `browser/browser/sidebar.ftl` — "Resource Monitor" is rendered as "Správce procesů" (Process Manager), naming a different feature.
    - Current: `Správce procesů`
    - Source: `label: Resource Monitor`
    - Suggest: `Monitor prostředků`
    - en-US says "Resource Monitor"; "Správce procesů" is the established Czech name for the Task/Process Manager (about:processes), a different tool.
- `sidebar-menu-resource-monitor-label` — `browser/browser/sidebar.ftl` — "Resource monitor" is rendered as "Správce procesů" (Process Manager), naming a different feature.
    - Current: `Správce procesů`
    - Source: `label: Resource monitor`
    - Suggest: `Monitor prostředků`
    - en-US says "Resource monitor"; "Správce procesů" corresponds to Process Manager, not resource monitoring.
- `site-permissions-name-register-protocol-handler` — `browser/browser/sitePermissions.ftl` — The Czech label means 'Ask before opening links in applications', but the permission is whether the site may ask to open app links.
    - Current: `Ptát se před otevřením odkazů v aplikacích`
    - Source: `Ask to open app links`
    - Suggest: `Žádat o otevírání odkazů v aplikacích`
    - The developer comment says the permission controls whether the site may ask to open app links (e.g. mailto:). The Czech describes asking for confirmation before opening links inside apps, which is a different behaviour.
- `tab-context-close-duplicate-tabs-alt` — `browser/browser/tabContextMenu.ftl` — "Duplikovat panely" means "duplicate the tabs" (verb), but the item closes duplicate tabs.
    - Current: `Duplikovat panely`
    - Source: `accesskey: x label: Duplicate Tabs`
    - Suggest: `Duplicitní panely`
    - The comment says this item sits in the "Close Multiple" submenu and closes the selected tab's duplicates. "Duplicate" here is an adjective. The Czech verb tells the user it will duplicate tabs.
- `un-survey-checkbox-label` — `browser/installer/custom.ftl` — The Czech asks why the user installed the app instead of why they uninstalled it.
    - Current: `proč jste si aplikaci { $BrandShortName } nainstalovali`
    - Source: `Tell Mozilla why you uninstalled { $BrandShortName }`
    - Suggest: `proč jste aplikaci { $BrandShortName } odinstalovali`
    - The en-US says "Tell Mozilla why you uninstalled". The Czech "nainstalovali" means "installed", which reverses the survey prompt shown in the uninstaller.
- `nsis-components-text` — `browser/installer/override.ftl` — 'Uncheck' is rendered as 'nezatrhněte' ('do not check'), and the comma that should close the relative clause before 'a' is missing.
    - Current: `které chcete nainstalovat a nezatrhněte součásti`
    - Source: `Check the components you want to install and uncheck the components you don’t want to install. { $ClickInstructions }`
    - Suggest: `které chcete nainstalovat, a zrušte zatržení u součástí`
    - The English asks the user to clear checkboxes that are already ticked. 'Nezatrhněte' means 'don't tick', which doesn't help when the boxes are already checked. Czech also requires a comma to close a relative clause before 'a'.
- `nsis-file-error` — `browser/installer/override.ftl` — The third option tells the user to click Storno to stop the installation, but the English says to click Ignore to skip the file.
    - Current: `nebo na Storno pro ukončení instalace.`
    - Source: `Error opening file for writing:  { $FilePath }  Click Abort to stop the installation, Retry to try again, or Ignore to skip this file.`
    - Suggest: `nebo na Ignorovat pro přeskočení tohoto souboru.`
    - en-US: 'Ignore to skip this file'. The Czech repeats the abort instruction and names a button (Storno) that this dialog doesn't have, so the skip-file option is lost.
- `nsis-invalid-opcode` — `browser/installer/override.ftl` — 'opcode' (operation code) is mistranslated as 'kontrolní kód' (check/control code).
    - Current: `neplatný kontrolní kód`
    - Source: `Installer corrupted: invalid opcode`
    - Suggest: `neplatný operační kód`
    - An opcode is an instruction or operation code, not a checksum or control code. 'Kontrolní kód' points to a different kind of corruption than the one the source names.
- `animation-inspector-running-on-compositor` — `devtools/client/animation-inspector.ftl` — "Compositor thread" is translated with the word for a music composer.
    - Current: `skladatelském vlákně`
    - Source: `This animation is running on compositor thread`
    - Suggest: `vlákně kompozitoru`
    - In graphics, a compositor composes layers. "Skladatel" means a composer of music, so the technical meaning is lost.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — "Script Animation" is rendered as "Skript animace" (the animation's script) instead of an animation created by a script.
    - Current: `Skript animace`
    - Source: `{ $name } — Script Animation`
    - Suggest: `Skriptovaná animace`
    - The source names a kind of animation created through script. The Czech names a script instead.
- `animation-inspector-script-animation-unnamed` — `devtools/client/animation-inspector.ftl` — "Script Animation" is rendered as "Skript animace" (the animation's script) instead of an animation created by a script.
    - Current: `Skript animace`
    - Source: `Script Animation`
    - Suggest: `Skriptovaná animace`
    - The source names a kind of animation, one created through script (the Web Animations API). The Czech names a script instead.
- `animation-inspector-tooltip-end-delay` — `devtools/client/animation-inspector.ftl` — "End delay" (delay after the animation ends) is rendered as "Konec zpoždění" (end of the delay).
    - Current: `Konec zpoždění`
    - Source: `End delay: { $endDelay }`
    - Suggest: `Zpoždění na konci`
    - CSS end-delay is a delay applied at the end of the animation. "Konec zpoždění" means "the end of the delay", which is a different concept.
- `boxmodel-offset-parent-title` — `devtools/client/boxmodel.ftl` — "Offset parent" is rendered as just "Offset", so the tooltip describes the element's offset instead of its offset-parent element.
    - Current: `Offset vybraného prvku`
    - Source: `Offset parent of the selected element`
    - Suggest: `Offset parent vybraného prvku`
    - The en-US says 'Offset parent of the selected element', and the comment confirms the label sits in front of the DOM node that is the offset parent. The Czech drops 'parent' and so names a different concept.
- `colorpicker-tooltip-alpha-slider-title` — `devtools/client/colorpicker.ftl` — "Opacity" is translated as "Průhlednost" (transparency), which is the opposite property.
    - Current: `Průhlednost`
    - Source: `Opacity`
    - Suggest: `Neprůhlednost`
    - The en-US slider controls opacity (alpha), where a higher value means less transparent. "Průhlednost" means transparency, so the label reverses how users read the slider.
- `debugger-editor-remove-breakpoints-on-line` — `devtools/client/debugger.ftl` — Plural 'breakpoints' rendered as singular 'zarážku'.
    - Current: `Odebrat zarážku na řádku`
    - Source: `accesskey: X label: Remove breakpoints on line`
    - Suggest: `Odebrat zarážky na řádku`
    - en-US says 'Remove breakpoints on line' (all breakpoints on the line); the sibling enable/disable strings correctly use plural 'zarážky'.
- `font-inspector-font-vendor` — `devtools/client/font-inspector.ftl` — "Vendor" is translated as "Autor" (author) rather than vendor/supplier.
    - Current: `Autor:`
    - Source: `Vendor:`
    - Suggest: `Dodavatel:`
    - In font metadata, the vendor field is the supplier or foundry, not the author. The designer already has its own field ("Designér"), so "Autor" gives the wrong meaning and blurs the two fields.
- `markup-context-menu-show-accessibility-properties` — `devtools/client/inspector.ftl` — 'Properties' is translated as 'nastavení' (settings) instead of 'vlastnosti'.
    - Current: `Zobrazit nastavení přístupnosti`
    - Source: `accesskey: i label: Show Accessibility Properties`
    - Suggest: `Zobrazit vlastnosti přístupnosti`
    - The item shows the node's accessibility properties, not settings. The neighbouring 'Show DOM Properties' is correctly rendered 'Zobrazit vlastnosti DOM'.
- `style-inspector-context-menu-copy-image-data-url` — `devtools/client/inspector.ftl` — "Copy Image Data-URL" is rendered as "Copy image URL", dropping the Data-URL meaning.
    - Current: `Kopírovat URL obrázku`
    - Source: `accesskey: I label: Copy Image Data-URL`
    - Suggest: `Kopírovat obrázek jako data-URL`
    - The developer comment says this item copies the image as a Data-URL (the encoded image content). The Czech "Kopírovat URL obrázku" means copying the image's URL, which is what the neighbouring "Copy URL" item (Kopírovat URL) does. The two actions can't be told apart, and this label describes the wrong one.
- `memory-dominator-tree-field-label` — `devtools/client/memory.ftl` — The column name "Dominator" is rendered as "Označení" ("label"), which names a different thing.
    - Current: `Označení`
    - Source: `(value): Dominator title: The label for an object in memory`
    - Suggest: `Dominátor`
    - The en-US value is "Dominator", the object that dominates others in the dominator tree. "Označení" means "label" and looks like a leftover from an older source string.
- `memory-heap-field-shallow-size` — `devtools/client/memory.ftl` — The tooltip uses the plural "objects" where the source talks about a single object.
    - Current: `Velikost samotných objektů`
    - Source: `(value): Shallow Size (Bytes) title: The size of the object itself`
    - Suggest: `Velikost samotného objektu`
    - The source "The size of the object itself" is singular and describes one object's own size. The sibling tooltip for retained size correctly uses "samotného objektu".
- `memory-heap-no-allocation-stacks` — `devtools/client/memory.ftl` — "Call stacks" is rendered as "alokace na zásobníku" ("allocations on the stack"), and "haldy" ("heap") is added.
    - Current: `Nebyly nalezeny žádné alokace na zásobníku. Nahrávat alokace na zásobníku před pořízením snímku haldy.`
    - Source: `No call stacks found. Record call stacks before taking a snapshot.`
    - Suggest: `Nebyly nalezeny žádné zásobníky volání. Před pořízením snímku nahrávejte zásobníky volání.`
    - The source says "No call stacks found. Record call stacks before taking a snapshot." The Czech talks about allocations on the stack, which is a different thing, and seems to follow an older source string.
- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — The Czech says "Saving census…" but the source says "Generating aggregate report…".
    - Current: `Ukládání censu…`
    - Source: `Generating aggregate report…`
    - Suggest: `Generování souhrnného přehledu…`
    - The en-US now says "Generating aggregate report". The Czech is a stale translation of an older string about saving a census.
- `memory-toolbar-filter` — `devtools/client/memory.ftl` — "Obsah haldy snímků" inverts "contents of the snapshot" into "contents of a heap of snapshots".
    - Current: `Filtruje obsah haldy snímků`
    - Source: `placeholder: Filter title: Filter the contents of the snapshot`
    - Suggest: `Filtruje obsah snímku haldy`
    - The source refers to filtering one snapshot. The file elsewhere uses the correct form "snímek haldy".
- `memory-toolbar-record-call-stacks-tooltip` — `devtools/client/memory.ftl` — "Následné haldy snímků" means "subsequent heaps of snapshots" instead of "subsequent snapshots".
    - Current: `Následné haldy snímků`
    - Source: `title: Toggle the recording of the call stack of when an object was allocated. Subsequent snapshots will be able to group and label objects by call stacks, but only with those objects created after toggling this option.…`
    - Suggest: `Následné snímky haldy`
    - The source says "Subsequent snapshots", meaning heap snapshots. Swapping the two words changes what the noun refers to.
- `memory-toolbar-view-census` — `devtools/client/memory.ftl` — The view name "Aggregate" was translated as the verb "Agregovat" (to aggregate).
    - Current: `(value): Agregovat`
    - Source: `(value): Aggregate title: View a summary of the snapshot’s contents by aggregating objects into groups`
    - Suggest: `(value): Agregace`
    - The developer comment says this is the name of a view, like the sibling options "Mapa stromu" and "Dominátory". An infinitive verb doesn't work as a view name.
- `memory-toolbar-view-census` — `devtools/client/memory.ftl` — "Obsahu haldy snímků" inverts "snapshot's contents" into "contents of a heap of snapshots".
    - Current: `obsahu haldy snímků`
    - Source: `(value): Aggregate title: View a summary of the snapshot’s contents by aggregating objects into groups`
    - Suggest: `obsahu snímku haldy`
    - The source refers to the contents of one heap snapshot. The file elsewhere uses the correct form "snímek haldy".
- `memory-toolbar-view-dominators` — `devtools/client/memory.ftl` — The verb "surface" (bring to light) was translated as the adverb "povrchově" (superficially), and "the snapshot" was made plural.
    - Current: `povrchově největší struktury v snímcích haldy`
    - Source: `(value): Dominators title: View the dominator tree and surface the largest structures in the snapshot`
    - Suggest: `zvýrazní největší struktury ve snímku haldy`
    - In the source, "surface" is a verb: the view brings the largest structures to light. "Povrchově největší" means "superficially largest". The source also refers to one snapshot, not several.
- `memory-toolbar-view-tooltip` — `devtools/client/memory.ftl` — "Haldy snímků" means "heap of snapshots", not "heap snapshot".
    - Current: `haldy snímků`
    - Source: `title: Change the view of the snapshot`
    - Suggest: `snímku haldy`
    - The source means one snapshot of the heap. The file renders this correctly elsewhere as "snímek haldy".
- `memory-toolbar-viewing-individuals` — `devtools/client/memory.ftl` — "Individuals" was translated as a singular ("jednotlivce") instead of the genitive plural.
    - Current: `Zobrazování jednotlivce ve skupině`
    - Source: `⁂ Viewing individuals in group`
    - Suggest: `Zobrazování jednotlivců ve skupině`
    - The source says "individuals", plural. The Czech refers to a single individual.
- `accessibility-infobar-text-label-issue-interactive` — `devtools/shared/highlighters.ftl` — "Interactive" is translated as "Neaktivní" (inactive), reversing the meaning.
    - Current: `Neaktivní prvky`
    - Source: `Interactive elements must be labeled.`
    - Suggest: `Interaktivní prvky`
    - en-US says interactive elements must be labeled; the Czech says inactive elements, which is the opposite. Sibling strings correctly use "Interaktivní".
- `browserconsole-parent-process-title` — `devtools/shared/webconsole.ftl` — The title reads as "the parent process of the Browser Console" instead of a Browser Console limited to the parent process.
    - Current: `Nadřazený proces Konzole prohlížeče`
    - Source: `Parent process Browser Console`
    - Suggest: `Konzole prohlížeče pro nadřazený proces`
    - The en-US and the comment mean the Browser Console in parent-process mode. The Czech makes "parent process" the head noun.
- `webconsole-input-selector-tooltip` — `devtools/shared/webconsole.ftl` — "Evaluation" (code evaluation) is rendered as "hodnocení" (rating/assessment) instead of "vyhodnocování".
    - Current: `Zvolte kontext hodnocení`
    - Source: `Select evaluation context`
    - Suggest: `Zvolte kontext vyhodnocování`
    - The selector chooses the context in which console input is evaluated (executed). "Hodnocení" means rating or assessment, which is the wrong sense here. The same file translates evaluation as "vyhodnocování" (webconsole-settings-instant-evaluation).
- `webconsole-result-title` — `devtools/shared/webconsole.ftl` — "Evaluation" (of code) is rendered as "hodnocení", which means rating or assessment, instead of "vyhodnocení".
    - Current: `Výsledek hodnocení`
    - Source: `Evaluation result`
    - Suggest: `Výsledek vyhodnocení`
    - Here "evaluation" means running the code in the console, and the string next to it renders that correctly ("Vyhodnocený kód" for "Evaluated code"). "Hodnocení" means a rating or judgement, so the title reads as "result of the rating".
- `webconsole-selfxss-message` — `devtools/shared/webconsole.ftl` — "type" is rendered as "vložte" (paste), but the user has to type the text because pasting is blocked.
    - Current: `vložte prosím`
    - Source: `Scam Warning: Take care when pasting things you don’t understand. This could allow attackers to steal your identity or take control of your computer. Please type ‘{ $okString }’ below (no need to press enter) to allow p…`
    - Suggest: `napište prosím`
    - The source says to type the phrase to allow pasting. Telling the user to paste it contradicts the mechanism, since pasting is the thing being blocked.
- `ConnectionAllowlistReportOnlyRedirectBlocked` — `dom/chrome/security/security.properties` — The conditional "would block" is rendered as the future "will block", which misrepresents a report-only policy.
    - Current: `Nastavení této stránky zablokuje přesměrování`
    - Source: `Connection-Allowlist: (Report-Only policy) The page’s settings would block a redirect of %1$S.`
    - Suggest: `Nastavení této stránky by zablokovalo přesměrování`
    - A Report-Only policy does not block. The source says the settings would block the redirect, but "zablokuje" states that it will be blocked.
- `a11y-android-heading-level` — `dom/dom/accessible.ftl` — 'Heading' is translated as 'záhlaví' (header) instead of 'nadpis'.
    - Current: `záhlaví úrovně { $level }`
    - Source: `heading level { $level }`
    - Suggest: `nadpis úrovně { $level }`
    - Heading levels 1–6 are document headings (nadpis), not headers (záhlaví).
- `a11y-android-role-flatequation` — `dom/dom/accessible.ftl` — 'Flat equation' is rendered as 'equation of a plane/area'.
    - Current: `rovnice plochy`
    - Source: `flat equation`
    - Suggest: `plochá rovnice`
    - The role means a flat (linear, non-structured) equation, not an equation of a surface.
- `a11y-role-heading` — `dom/dom/accessible.ftl` — "heading" is rendered as "záhlaví" (header) instead of "nadpis" (heading).
    - Current: `záhlaví`
    - Source: `heading`
    - Suggest: `nadpis`
    - The ARIA heading role is a section title. Czech calls that "nadpis". "Záhlaví" means a page or document header, which is a different landmark.
- `a11y-role-section-header` — `dom/dom/accessible.ftl` — "section header" is rendered as "nadpis oddílu" (section heading) rather than "záhlaví oddílu" (section header).
    - Current: `nadpis oddílu`
    - Source: `section header`
    - Suggest: `záhlaví oddílu`
    - The role is a section header, the counterpart of the section footer ("zápatí oddílu"). "Nadpis" means "heading", which is a separate accessibility role. "Záhlaví" is the standard Czech term for a header and pairs with "zápatí".
- `csp-block-all-mixed-content` — `dom/dom/csp.ftl` — "insecure" is translated as "nebezpečné" (dangerous) instead of "nezabezpečené".
    - Current: `nebezpečné žádosti`
    - Source: `Content-Security-Policy: Blocking insecure request ‘{ $url }’.`
    - Suggest: `nezabezpečeného požadavku`
    - Here "insecure" means unencrypted (HTTP), not dangerous. The sibling string uses "nezabezpečených požadavků".
- `csp-hostname-might-be-keyword` — `dom/dom/csp.ftl` — The keyword example is shown in double quotes, but the text tells the user to wrap it in single quotes.
    - Current: `„{ $keyword }“ (obaleno do jednoduchých uvozovek)`
    - Source: `Content-Security-Policy: Interpreting { $hostname } as a hostname, not a keyword. If you intended this to be a keyword, use ‘{ $keyword }’ (wrapped in single quotes).`
    - Suggest: `‚{ $keyword }‘ (obaleno do jednoduchých uvozovek)`
    - The en-US shows the keyword in single quotes on purpose, because CSP keywords must be single-quoted. Showing double quotes contradicts the instruction.
- `csp-report-only-eval-violation` — `dom/dom/csp.ftl` — The eval is dropped and the directive is described as an "element in JavaScript".
    - Current: `spuštění prvku „{ $effectiveDirective }“ v JavaScriptu`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a JavaScript eval ({ $effectiveDirective }) from being executed because it violates the following directive: “{ $directive }” (Missing 'unsaf…`
    - Suggest: `spuštění eval JavaScriptu ({ $effectiveDirective })`
    - The source says a JavaScript eval would be blocked. The Czech says an element named after the directive would be blocked in JavaScript, which is wrong.
- _…and 40 more; see `state/` for the full list._

### C. Grammar, agreement & spelling

- `ai-window-delete-all-memories-message` — `browser/browser/aiFeatures.ftl` — The quoted option prefix does not match the labels of the settings it refers to.
    - Current: `zrušte zaškrtnutí u možnosti „Učit se od…“`
    - Source: `Existing memories will be deleted. If you don’t want any new memories created, uncheck the options to “Learn from…” in { -smart-window-brand-name } settings.`
    - Suggest: `zrušte zaškrtnutí u možností „Učit se z…“`
    - The developer comment says the quoted text refers to ai-window-learn-from-chat-activity and ai-window-learn-from-browsing-activity, which are localized as “Učit se z chatu…” and “Učit se z prohlížení…”, so users will not find an option starting with “Učit se od”.
- `default-browser-prompt-button-primary-set` — `browser/browser/defaultBrowserNotification.ftl` — “primary browser” rendered as “výchozí prohlížeč” here but as “hlavní prohlížeč” in the rest of the same prompt.
    - Current: `Nastavit jako výchozí prohlížeč`
    - Source: `Set as primary browser`
    - Suggest: `Nastavit jako hlavní prohlížeč`
    - en-US “Set as primary browser”; the prompt title and default-browser-prompt-button-primary-pin use “hlavní prohlížeč”, while default-browser-prompt-button-primary-alt (“Set as default browser”) already uses “výchozí prohlížeč”, so the two distinct actions become identical.
- `ip-protection-site-rule-intro` — `browser/browser/ipProtection.ftl` — There's a comma before "a poté", which Czech punctuation rules don't allow.
    - Current: `Zadejte stránku, a poté vyberte`
    - Source: `Enter a site, then select its VPN status.`
    - Suggest: `Zadejte stránku a poté vyberte`
    - Czech doesn't put a comma before a plain "a" that joins two steps in sequence. Here it links two imperative clauses with no contrast or result, so the comma is a punctuation error.
- `move-to-mini-window-alt` — `browser/browser/miniWindow.ftl` — The [other] variant uses the genitive plural "oken", which only works after a numeral, but the label shows no number.
    - Current: `[other] Mini oken`
    - Source: `accesskey: M label: {$tabCount ->} [1] Mini Window [other] Mini Windows`
    - Suggest: `[other] Mini okna`
    - The menu label shows only "Mini Windows" with no count. A standalone plural label needs the nominative "okna"; "Mini oken" reads as broken without a preceding number.
- `home-custom-homepage-replace-with-prompt` — `browser/browser/newtab/newtab.ftl` — "Nahradit s" is a calque of "Replace with"; Czech "nahradit" takes the instrumental without "s".
    - Current: `Nahradit s`
    - Source: `label: Replace with`
    - Suggest: `Nahradit čím:`
    - "Nahradit s" is ungrammatical in Czech; the verb requires a bare instrumental object.
- `newtab-label-sponsored` — `browser/browser/newtab/newtab.ftl` — "sponzrováno" is misspelled.
    - Current: `{ $sponsorOrSource } · sponzrováno`
    - Source: `{ $sponsorOrSource } · Sponsored`
    - Suggest: `{ $sponsorOrSource } · Sponzorováno`
    - Missing "o"; the parallel labels newtab-topsite-sponsored and newtab-label-sponsored-fixed use "Sponzorováno".
- `newtab-stocks-widget-open-menu-button2` — `browser/browser/newtab/newtab.ftl` — "nabídku finance" needs the genitive plural, "financí".
    - Current: `nabídku finance`
    - Source: `aria-label: Open finance menu title: Open finance menu`
    - Suggest: `nabídku financí`
    - "nabídka" takes a genitive complement, and "finance" (a plural-only noun) is "financí" in the genitive. The current form is ungrammatical, in both the aria-label and the title.
- `newtab-wallpaper-suspension-bridge` — `browser/browser/newtab/newtab.ftl` — The wallpaper description is grammatically broken and does not parse as Czech.
    - Current: `Šedivé fotografování celé visuté můstky během dne`
    - Source: `Grey full-suspension bridge photography during daytime`
    - Suggest: `Fotografie šedého visutého mostu za denního světla`
    - en-US: "Grey full-suspension bridge photography during daytime". "celé visuté můstky" has no agreement with anything in the sentence and "můstky" (small footbridges, plural) does not match "bridge".
- `newtab-widget-section-minimize` — `browser/browser/newtab/newtab.ftl` — "wigety" is a typo for "widgety".
    - Current: `Minimalizovat wigety`
    - Source: `aria-label: Collapse all widgets to compact size title: Minimize widgets`
    - Suggest: `Minimalizovat widgety`
    - Every other widget string in the file spells it "widgety".
- `hnt-card-wallpaper-body` — `browser/browser/newtab/onboarding.ftl` — Misspelled imperative "ciťte" instead of "cíťte".
    - Current: `ciťte`
    - Source: `Make this screen feel like home with a background you love.`
    - Suggest: `cíťte`
    - The imperative of "cítit" is "cíťte" with a long í.
- `onboarding-infrequent-import-title` — `browser/browser/newtab/onboarding.ftl` — "Buďte se" is ungrammatical — a stray reflexive pronoun.
    - Current: `Buďte se jako doma`
    - Source: `Make yourself at home`
    - Suggest: `Buďte jako doma`
    - The verb "být" is not reflexive; either "Buďte jako doma" or "Ciťte se jako doma" is correct.
- `onboarding-personalization-subtitle` — `browser/browser/newtab/onboarding.ftl` — "odporučíme" is not a Czech word; should be "doporučíme".
    - Current: `my vám odporučíme funkce a rozšíření`
    - Source: `Answer a few questions and we’ll recommend features and extensions to enhance your use of { -brand-short-name }.`
    - Suggest: `my vám doporučíme funkce a rozšíření`
    - Spelling error in both the with-cases and no-cases variants of the string.
- `onboarding-refresh-tou-default-unchecked` — `browser/browser/newtab/onboarding.ftl` — "Mějte vestavěnou ochranu při každém prohlížení" is an awkward literal rendering of "Keep built-in protection every time you browse".
    - Current: `Mějte vestavěnou ochranu při každém prohlížení`
    - Source: `Keep built-in protection every time you browse`
    - Suggest: `Zachovejte si vestavěnou ochranu při každém prohlížení`
    - The imperative "Mějte" is not idiomatic Czech for "keep" in the sense of retaining a protection setting.
- `onboarding-refresh-tou-pin` — `browser/browser/newtab/onboarding.ftl` — The two plural/platform variants use inconsistent verb forms (infinitive vs. imperative) and an unnatural possessive.
    - Current: `[other] Přidejte si aplikaci { -brand-short-name } na vaši lištu`
    - Source: `{$sel_1 ->} [macos] Keep { -brand-short-name } in Dock [other] Add { -brand-short-name } to your taskbar`
    - Suggest: `[other] Přidat { -brand-short-name } na lištu`
    - The macOS variant uses the infinitive checkbox label form ("Ponechat"), while the other variant switches to imperative plus a redundant "vaši"; both are the same checkbox label in en-US.
- `onboarding-sign-up-secondary-button` — `browser/browser/newtab/onboarding.ftl` — "pohlížet" instead of "prohlížet".
    - Current: `Začít pohlížet`
    - Source: `Start browsing`
    - Suggest: `Začít prohlížet`
    - Typo; every other "Start browsing" button in the file is "Začít prohlížet".
- `policy-BlockAboutSupport2` — `browser/browser/policies/policies-descriptions.ftl` — Wrong case: the verb "zablokuje" needs the accusative "přístup", not the genitive "přístupu".
    - Current: `Zablokuje přístupu ke stránce`
    - Source: `Block access to Troubleshooting Information (about:support).`
    - Suggest: `Zablokuje přístup ke stránce`
    - "Zablokovat" takes the accusative, so it has to be "přístup". The sibling strings (BlockAboutConfig2, BlockAboutProfiles2) correctly use "přístup".
- `policy-ExtensionInstallForcelist` — `browser/browser/policies/policies-descriptions.ftl` — The relative pronoun "které" doesn't agree with the neuter plural noun "rozšíření"; it should be "která".
    - Current: `ID rozšíření, které se instalují automaticky`
    - Source: `Extension IDs that are installed automatically and can’t be disabled or removed.`
    - Suggest: `ID rozšíření, která se instalují automaticky`
    - "Rozšíření" is neuter, and here it is plural (the IDs of multiple extensions), so the nominative relative pronoun must be "která". The sibling allowlist string correctly uses "na která".
- `fonts-langgroup-canadian` — `browser/browser/preferences/fonts.ftl` — "Unified Canadian Syllabary" is translated as "Kannadština" (Kannada), the same label already used for fonts-langgroup-kannada.
    - Current: `Kannadština`
    - Source: `label: Unified Canadian Syllabary`
    - Suggest: `Sjednocené kanadské slabičné písmo`
    - The Canadian Aboriginal syllabics script is named as the Kannada language; the font-group list then shows two identical "Kannadština" entries, so the user cannot pick fonts for either script correctly.
- `fonts-langgroup-odia` — `browser/browser/preferences/fonts.ftl` — "Odia" is rendered as "Udijština", which names the Udi language of the Caucasus.
    - Current: `Udijština`
    - Source: `label: Odia`
    - Suggest: `Urijština`
    - The Indic language Odia/Oriya is "urijština" (or "odijština") in Czech; "udijština" is a different, unrelated language.
- `autofill-payment-methods-save-security-codes-checkbox` — `browser/browser/preferences/preferences.ftl` — Misspelled adjective "bezpečností" instead of "bezpečnostní".
    - Current: `Ukládat bezpečností kódy`
    - Source: `accesskey: c label: Save security codes`
    - Suggest: `Ukládat bezpečnostní kódy`
    - "Security codes" is "bezpečnostní kódy"; "bezpečností" is the instrumental of the noun "bezpečnost" and is a spelling error here.
- `notifications-entry-card-header` — `browser/browser/preferences/preferences.ftl` — "strány" is a misspelling of the plural "strany".
    - Current: `které strány mohou`
    - Source: `description: Choose which websites can send notifications, and how those alerts show up. label: Notifications`
    - Suggest: `které stránky mohou`
    - The plural of "strana" is "strany" without the accent; "strány" is not a Czech word. The rest of the surface uses "stránky" for websites, so the suggestion uses that word too.
- `preferences-window-lock-macos` — `browser/browser/preferences/preferences.ftl` — The reflexive "se" is missing, so the computer is said to lock something rather than to lock itself.
    - Current: `poté, co počítač zamkne`
    - Source: `description: { -brand-short-name } will ask for your device password or passkey after your computer locks, goes to sleep, or starts the screen saver. label: Lock Private Windows automatically`
    - Suggest: `poté, co se počítač zamkne`
    - en-US "after your computer locks" is intransitive; Czech needs the reflexive "se zamkne", as the Windows variant correctly has.
- `preonboarding-terms-of-use-header-button-title-b-v2` — `browser/browser/preonboarding.ftl` — "Terms of Use" appears as "Podmínky použití" here but as "Podmínky používání" everywhere else on the same screen.
    - Current: `Podmínky použití`
    - Source: `Terms of Use`
    - Suggest: `Podmínky používání`
    - preonboarding-subtitle, -manage-and-read-header and -terms-of-use-header-button-title all use "Podmínky používání" for the same legal document.
- `paw-print-avatar-tooltip` — `browser/browser/profiles.ftl` — "potisk" (printed pattern on fabric) used for paw print instead of "otisk" as elsewhere.
    - Current: `Použít avatar s potiskem tlapky`
    - Source: `tooltiptext: Apply paw print avatar`
    - Suggest: `Použít avatar otisku tlapky`
    - paw-print-avatar and paw-print-avatar-alt in the same file use "Otisk tlapky".
- `share-panel-os-share-2` — `browser/browser/sharePanel.ftl` — Inconsistent and ungrammatical rendering of the macOS variant ("Sdílet s Mac" vs "Sdílet pomocí Windows").
    - Current: `Sdílet s Mac…`
    - Source: `label: {$sel_1 ->} [windows] Share with Windows… [macos] Share with Mac… [other] Share with…`
    - Suggest: `Sdílet pomocí Macu…`
    - The Windows and generic variants use "Sdílet pomocí…", while the macOS variant uses an undeclined "s Mac"; Czech requires declension and consistent phrasing for the same source pattern "Share with X…".
- `sidebar-history-sort-option-date-and-site` — `browser/browser/sidebar.ftl` — "site" rendered as "název" (name) although the adjacent sort option renders the same term as "Server".
    - Current: `Datum a název`
    - Source: `label: Date and site`
    - Suggest: `Datum a server`
    - sidebar-history-sort-option-site = "Server" for en-US "Site" in the same dropdown; "název" refers to something else.
- `warn-disk-space-quit` — `browser/installer/nsisstrings.ftl` — The noun after the preposition "na" has the wrong case: "na instalace" should be the accusative singular "na instalaci".
    - Current: `na instalace aplikace`
    - Source: `It looks like you don’t have enough storage on your device to install { $BrandShortName }.`
    - Suggest: `na instalaci aplikace`
    - "Na" meaning "for" takes the accusative, which is "instalaci". "Instalace" here reads as a plural or a wrong case, so the sentence is ungrammatical.
- `WARN_DISK_SPACE_QUIT2` — `browser/installer/nsisstrings.properties` — Wrong case after "na": "na instalace" should be "na instalaci".
    - Current: `dostatek úložného prostoru na instalace aplikace $BrandShortName`
    - Source: `It looks like you don’t have enough storage on your device to install $BrandShortName.`
    - Suggest: `dostatek úložného prostoru na instalaci aplikace $BrandShortName`
    - "na" with this meaning takes the accusative singular "instalaci".
- `nsis-copy-details` — `browser/installer/override.ftl` — Wrong case: 'podrobnosti' should be genitive plural 'podrobností' after 'Zkopírování'.
    - Current: `Zkopírování podrobnosti do schránky`
    - Source: `Copy Details To Clipboard`
    - Suggest: `Zkopírování podrobností do schránky`
    - The verbal noun 'zkopírování' takes a genitive object, and 'Details' is plural, so the correct form is 'podrobností'.
- `CopyDetails` — `browser/installer/override.properties` — Wrong case: "podrobnosti" should be genitive plural "podrobností".
    - Current: `Zkopírování podrobnosti do schránky`
    - Source: `Copy Details To Clipboard`
    - Suggest: `Zkopírování podrobností do schránky`
    - The verbal noun "zkopírování" governs the genitive.
- `debugger-editor-jump-to-generated-location` — `devtools/client/debugger.ftl` — Ungrammatical noun + bare participle 'umístění generováno'.
    - Current: `umístění generováno`
    - Source: `accesskey: m label: Jump to generated location`
    - Suggest: `generované umístění`
    - 'Jump to generated location' needs an attributive adjective agreeing with 'umístění'; 'umístění generováno' is not grammatical Czech.
- `debugger-editor-jump-to-original-location` — `devtools/client/debugger.ftl` — Ungrammatical juxtaposition 'umístění originál'.
    - Current: `umístění originál`
    - Source: `accesskey: m label: Jump to original location`
    - Suggest: `původní umístění`
    - 'Jump to original location' requires an adjective ('původní umístění'); appending the noun 'originál' is ungrammatical.
- `dom-panel-filter-placeholder` — `devtools/client/dom.ftl` — Placeholder uses the noun "Filtr" plus English word order and capitalization, giving an ungrammatical Czech phrase.
    - Current: `Filtr DOM Panel`
    - Source: `Filter DOM Panel`
    - Suggest: `Filtrovat panel DOM`
    - In the en-US placeholder, "Filter" is a verb ("Filter DOM Panel"). "Filtr DOM Panel" puts a noun next to English-style "DOM Panel" with a capital P, which does not form a grammatical Czech phrase.
- `markup-context-menu-create-new-node` — `devtools/client/inspector.ftl` — Menu label uses the third-person indicative 'Vytvoří' ('creates') instead of the infinitive command form used by all sibling items.
    - Current: `Vytvoří nový uzel`
    - Source: `accesskey: w label: Create New Node`
    - Suggest: `Vytvořit nový uzel`
    - en-US 'Create New Node' is a command label. Czech menu commands here use the infinitive (Duplikovat uzel, Smazat uzel), but 'Vytvoří' reads as 'Creates new node'.
- `memory-heap-field-bytes` — `devtools/client/memory.ftl` — The title uses the singular "podskupiny" where the plural "podskupin" is needed.
    - Current: `s výjimkou podskupiny`
    - Source: `(value): Bytes title: The number of bytes taken up by this group, excluding subgroups`
    - Suggest: `s výjimkou podskupin`
    - The source says "excluding subgroups" (plural), and the matching Count title uses "s výjimkou podskupin".
- `memory-heap-none-match` — `devtools/client/memory.ftl` — Wrong adjective form: "Žádná shody" should be "Žádné shody".
    - Current: `Žádná shody.`
    - Source: `No matches.`
    - Suggest: `Žádné shody.`
    - "shody" is plural here (no matches), so the adjective must be "Žádné"; "Žádná" doesn't agree with it.
- `memory-toolbar-view-tree-map` — `devtools/client/memory.ftl` — The reflexive "se zodpovídají za" is wrong here; it means "are held accountable for", not "account for".
    - Current: `větší bloky se zodpovídají za větší procento využité paměti`
    - Source: `(value): Tree Map title: Visualize memory usage: larger blocks account for a larger percent of memory usage`
    - Suggest: `větší bloky odpovídají většímu procentu využité paměti`
    - The source says larger blocks account for a larger share of memory usage. "Se zodpovídat za" means to answer for something, so the Czech is ungrammatical and the meaning is off.
- `network-har-request-bodies-not-included` — `devtools/client/netmonitor.ftl` — The participle doesn't agree with its neuter plural subject "těla".
    - Current: `Těla požadavků nejsou zahrnuty.`
    - Source: `Request bodies are not included.`
    - Suggest: `Těla požadavků nejsou zahrnuta.`
    - "Těla" is neuter plural, so the passive participle needs the neuter plural ending "-a": "zahrnuta", not "zahrnuty".
- `network-har-response-bodies-not-included` — `devtools/client/netmonitor.ftl` — The participle doesn't agree with its neuter plural subject "těla".
    - Current: `Těla odpovědí nejsou zahrnuty.`
    - Source: `Response bodies are not included.`
    - Suggest: `Těla odpovědí nejsou zahrnuta.`
    - "Těla" is neuter plural, so the passive participle needs the neuter plural ending "-a": "zahrnuta", not "zahrnuty".
- `accessibility-infobar-text-label-issue-form-visible` — `devtools/shared/highlighters.ftl` — Wrong agreement: "Prvky" (inanimate masculine plural) needs "měly", not "měli".
    - Current: `by měli mít`
    - Source: `Form elements should have a visible text label.`
    - Suggest: `by měly mít`
    - Past-tense/conditional plural ending for inanimate masculine nouns is -y; "měli" is reserved for animate masculine subjects.
- `webconsole-console-clear-prevented` — `devtools/shared/webconsole.ftl` — Typo "natvralo" instead of "natrvalo".
    - Current: `natvralo`
    - Source: `console.clear() was prevented due to “Persist Logs”`
    - Suggest: `natrvalo`
    - The Czech word for "persistently" is "natrvalo". The letters are transposed.
- `CSSContainerRuleSingleConditionWarning` — `dom/chrome/dom/dom.properties` — Do-not-translate API name CSSContainerRule.conditions rendered as CSSContainerRule.currents.
    - Current: `CSSContainerRule.currents`
    - Source: `CSSContainerRule.containerName and CSSContainerRule.containerQuery don’t support multiple conditions. Use CSSContainerRule.conditions instead.`
    - Suggest: `CSSContainerRule.conditions`
    - The developer comment says not to translate CSSContainerRule.conditions; the localized identifier does not exist in the API.
- `DrawWindowCanvasRenderingContext2DWarning` — `dom/chrome/dom/dom.properties` — Interface name CanvasRenderingContext2D split by a space.
    - Current: `CanvasRenderingContext 2D`
    - Source: `Use of drawWindow method from CanvasRenderingContext2D is deprecated. Use tabs.captureTab extensions API instead https://developer.mozilla.org/docs/Mozilla/Add-ons/WebExtensions/API/tabs/captureTab`
    - Suggest: `CanvasRenderingContext2D`
    - Developer comment says do not translate CanvasRenderingContext2D; the space breaks the identifier (the first occurrence in the same file is correct).
- `EditContextCharacterBoundsWarning` — `dom/chrome/dom/dom.properties` — Do-not-translate event name characterboundsupdate is mangled.
    - Current: `charakteruboundsupdate`
    - Source: `EditContext.updateCharacterBounds() was not called synchronously in characterboundsupdate event listener. IME interface may move around unexpectedly for some users. More information: https://developer.mozilla.org/docs/W…`
    - Suggest: `characterboundsupdate`
    - The developer comment explicitly says not to translate “characterboundsupdate”; the partial Czech spelling breaks the identifier.
- `IDBIndexMozGetAllKeysWarning` — `dom/chrome/dom/dom.properties` — API name IDBIndex.getAllKeys() misspelled with a doubled i.
    - Current: `IDBIindex.getAllKeys()`
    - Source: `IDBIndex.mozGetAllKeys() is deprecated. Use IDBIndex.getAllKeys() instead.`
    - Suggest: `IDBIndex.getAllKeys()`
    - Developer comment says do not translate “IDBIndex.getAllKeys()”.
- `IDBIndexMozGetAllWarning` — `dom/chrome/dom/dom.properties` — API name IDBIndex.getAll() misspelled with a doubled i.
    - Current: `IDBIindex.getAll()`
    - Source: `IDBIndex.mozGetAll() is deprecated. Use IDBIndex.getAll() instead.`
    - Suggest: `IDBIndex.getAll()`
    - Developer comment says do not translate “IDBIndex.getAll()”; the typo makes the suggested replacement invalid.
- `PushMessageBadEncodingHeader` — `dom/chrome/dom/dom.properties` — HTTP header name Content-Encoding written as Content-Encryption.
    - Current: `Hlavička ‘Content-Encryption’ je povolena pouze s ‘aesgcm‘`
    - Source: `The ServiceWorker for scope ‘%1$S’ failed to decrypt a push message. The ‘Content-Encoding‘ header must be ‘aesgcm‘. ‘aesgcm128‘ is allowed, but deprecated and will soon be removed. See https://tools.ietf.org/html/draft…`
    - Suggest: `Hlavička ‘Content-Encoding‘ musí být ‘aesgcm‘`
    - en-US and the developer comment name the “Content-Encoding” header; “Content-Encryption” is a non-existent header.
- `a11y-role-date-field` — `dom/dom/accessible.ftl` — "pole datum" is ungrammatical because the two nouns sit side by side with nothing linking them.
    - Current: `pole datum`
    - Source: `date field`
    - Suggest: `pole pro datum`
    - Czech needs a preposition or a genitive or adjective form here ("pole pro datum" or "datumové pole"). The bare nominative "datum" after "pole" is incorrect.
- `csp-ignoring-duplicate-source` — `dom/dom/csp.ftl` — The string names one source but the Czech uses the plural 'zdroje … byly ignorovány'.
    - Current: `Duplicitní zdroje { $source } byly ignorovány`
    - Source: `Content-Security-Policy: Ignoring duplicate source { $source }`
    - Suggest: `Duplicitní zdroj { $source } byl ignorován`
    - The en-US says 'duplicate source' in the singular, and the variable holds a single source.
- `csp-report-only-eval-violation` — `dom/dom/csp.ftl` — The plural subject "Tato nastavení" takes a singular verb, and "would block" is rendered as "will block".
    - Current: `Tato nastavení stránky zablokuje`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a JavaScript eval ({ $effectiveDirective }) from being executed because it violates the following directive: “{ $directive }” (Missing 'unsaf…`
    - Suggest: `Nastavení stránky by zablokovalo`
    - This is an agreement error. A report-only policy does not block, so the message needs the conditional, as the other report-only strings use.
- `csp-report-only-generic-violation` — `dom/dom/csp.ftl` — The plural subject takes a singular verb, and the conditional "would" is lost.
    - Current: `Tato nastavení stránky zablokuje`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block the loading of a resource ({ $effectiveDirective }) at { $source } because it violates the following directive: “{ $directive }”`
    - Suggest: `Nastavení stránky by zablokovalo`
    - This is an agreement error, and "would block" was turned into "will block".
- `csp-report-only-script-violation` — `dom/dom/csp.ftl` — The plural subject takes a singular verb, and the conditional "would" is lost.
    - Current: `Tato nastavení zablokuje`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `Nastavení stránky by zablokovalo`
    - This is an agreement error, and "would block" was turned into "will block".
- `csp-report-only-style-violation` — `dom/dom/csp.ftl` — The plural subject takes a singular verb, and the conditional "would" is lost.
    - Current: `Tato nastavení stránky zablokuje`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a style ({ $effectiveDirective }) at { $source } from being applied because it violates the following directive: “{ $directive }”`
    - Suggest: `Nastavení stránky by zablokovalo`
    - "Tato nastavení" is plural, so "zablokuje" does not agree with it. The report-only policy only would block.
- `csp-report-only-worker-violation` — `dom/dom/csp.ftl` — The plural subject takes a singular verb, and the conditional "would" is lost.
    - Current: `Tato nastavení zablokuje`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a worker script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `Nastavení stránky by zablokovalo`
    - This is an agreement error, and "would block" was turned into "will block".
- `dom-deprecated-draw-window` — `dom/dom/deprecations.ftl` — 'Na místo toho' is a spelling error and should be written as one word, 'Namísto toho'.
    - Current: `Na místo toho`
    - Source: `Use of drawWindow method from CanvasRenderingContext2D is deprecated. Use tabs.captureTab extensions API instead { $url }`
    - Suggest: `Namísto toho`
    - In the sense of 'instead', Czech writes 'namísto' as one word.
- `dom-deprecated-import-xul-into-content` — `dom/dom/deprecations.ftl` — The predicate adjective doesn't agree with the masculine subject "Import".
    - Current: `je zastaralé`
    - Source: `Importing XUL nodes into a content document is deprecated. This functionality may be removed soon.`
    - Suggest: `je zastaralý`
    - "Import" is masculine, so the adjective must be "zastaralý".
- `dom-deprecated-mathml-mover-non-explicit-accent` — `dom/dom/deprecations.ftl` — 'operátora' uses the animate genitive, but this noun is inanimate and needs 'operátoru'.
    - Current: `z operátora core`
    - Source: `Inferring the accent property from the core operator is deprecated. Consider adding an explicit accent attribute to “{ $element }”.`
    - Suggest: `z operátoru core`
    - A mathematical operator is inanimate, so the genitive is 'operátoru'. The sibling string uses 'operátoru' correctly.
- `dom-deprecated-testing-method` — `dom/dom/deprecations.ftl` — The possessive pronoun doesn't agree with the feminine noun "metoda".
    - Current: `zpráva o jeho zastarání`
    - Source: `TestingDeprecatedInterface.deprecatedMethod() is a testing-only method and this is its testing deprecation message.`
    - Suggest: `zpráva o jejím zastarání`
    - "metoda" is feminine, so the possessive must be "jejím". "jeho" was carried over from the interface/attribute strings.
- `dom-slow-addon-script-dialog-message` — `dom/dom/dialogs.ftl` — A comma is missing before "nebo" in the "buď … nebo" construction.
    - Current: `buď zaneprázdněn nebo přestal`
    - Source: `A script from the extension “{ $extensionName }” is running on this page, and making { -brand-short-name } unresponsive.  It may be busy, or it may have stopped responding permanently. You can stop the script now, or yo…`
    - Suggest: `buď zaneprázdněn, nebo přestal`
    - Czech punctuation rules require a comma before the second part of the paired conjunction "buď – nebo".
- `html-parser-error-quirky-doctype-verbose` — `dom/dom/htmlparser.ftl` — "Režimu" is capitalized mid-sentence, which is wrong in Czech.
    - Current: `v Režimu zpětné kompatibility`
    - Source: `This page is in Quirks Mode. Page layout may be impacted. For Standards Mode use “<!DOCTYPE html>”.`
    - Suggest: `v režimu zpětné kompatibility`
    - Czech does not capitalize common nouns mid-sentence. The English capital comes from its title-cased mode name.
- _…and 16 more; see `state/` for the full list._

### D. Terminology, register & consistency

- `about-logins-confirm-remove-all-dialog-message2` — `browser/browser/aboutLogins.ftl` — Wrong case after the preposition “v”: “v aplikace” instead of “v aplikaci”.
    - Current: `Tímto odstraníte hesla uložená v aplikace { -brand-short-name }`
    - Source: `{$count ->} [1] This will remove the password saved to { -brand-short-name } and any breach alerts. You cannot undo this action. [other] This will remove the passwords saved to { -brand-short-name } and any breach alert…`
    - Suggest: `Tímto odstraníte hesla uložená v aplikaci { -brand-short-name }`
    - “v” requires the locative “aplikaci”; every other no-cases variant in this file uses “v aplikaci”.
- `about-logins-import-dialog-items-modified2` — `browser/browser/aboutLogins.ftl` — Adjective does not agree with neuter plural “hesla” in the [few]/[many] branches.
    - Current: `[few] <span>Aktualizované hesla:</span>`
    - Source: `{$count ->} [other] <span>Existing entries updated:</span> <span data-l10n-name="count">{ $count }</span>`
    - Suggest: `[few] <span>Aktualizovaná hesla:</span>`
    - “heslo” is neuter; the nominative plural adjective is “aktualizovaná”. The [many] branch additionally needs a genitive phrasing (“Aktualizovaných hesel”).
- `about-logins-import-report-added2` — `browser/browser/aboutLogins.ftl` — Adjective agreement error in the [few] branch: “nové přidané hesla”.
    - Current: `[few] <div data-l10n-name="count">{ $count }</div><div data-l10n-name="details">nové přidané hesla</div>`
    - Source: `{$count ->} [other] <div data-l10n-name="count">{ $count }</div> <div data-l10n-name="details">New passwords added</div>`
    - Suggest: `[few] <div data-l10n-name="count">{ $count }</div><div data-l10n-name="details">nová přidaná hesla</div>`
    - Neuter plural “hesla” requires “nová přidaná”.
- `about-logins-import-report-modified2` — `browser/browser/aboutLogins.ftl` — Number mismatch in the [few] branch: plural adjective with singular noun.
    - Current: `[few] <div data-l10n-name="count">{ $count }</div><div data-l10n-name="details">aktualizované položka</div>`
    - Source: `{$count ->} [other] <div data-l10n-name="count">{ $count }</div> <div data-l10n-name="details">Existing entries updated</div>`
    - Suggest: `[few] <div data-l10n-name="count">{ $count }</div><div data-l10n-name="details">aktualizované položky</div>`
    - For counts 2–4 the noun must be nominative plural “položky”; the singular “položka” is left over from the [one] branch.
- `about-private-browsing-hide-activity-1` — `browser/browser/aboutPrivateBrowsing.ftl` — Wrong case after “o”: instrumental “prohlížením” instead of locative “prohlížení”.
    - Current: `Skryjte informace o svém prohlížením s { -mozilla-vpn-brand-name(case: "ins") }.`
    - Source: `Hide browsing activity and location with { -mozilla-vpn-brand-name }. One click creates a secure connection, even on public Wi-Fi.`
    - Suggest: `Skryjte informace o svém prohlížení s { -mozilla-vpn-brand-name(case: "ins") }.`
    - The preposition “o” with the meaning “about” governs the locative case.
- `addon-confirm-install-some-unsigned-message` — `browser/browser/addonNotifications.ftl` — Typo “nověřený” instead of “neověřený” (unverified) in the [one] branch.
    - Current: `nainstalovat nověřený doplněk`
    - Source: `{$addonCount ->} [other] Caution: This site would like to install { $addonCount } add-ons in { -brand-short-name }, some of which are unverified. Proceed at your own risk.`
    - Suggest: `nainstalovat neověřený doplněk`
    - Both branches of the [one] variant misspell the word; the same term is spelled “neověřený” everywhere else in the file.
- `aiwindow-memories-callout-description` — `browser/browser/aiWindowContent.ftl` — Past-participle agreement: inanimate feminine plural requires “pomohly”, not “pomohli”.
    - Current: `Vzpomínky pomohli přizpůsobit tuto odpověď.`
    - Source: `Memories helped personalize this response.`
    - Suggest: `Vzpomínky pomohly přizpůsobit tuto odpověď.`
    - “vzpomínky” is feminine inanimate plural, so the participle ends in -y.
- `identity-etsi` — `browser/browser/browser.ftl` — Slovak abbreviation “EÚ” used instead of Czech “EU”.
    - Current: `Klasifikovaný podle nařízení (EÚ) 2024/1183.`
    - Source: `Qualified as specified in Regulation (EU) 2024/1183.`
    - Suggest: `Kvalifikovaný podle nařízení (EU) 2024/1183.`
    - Czech spells the European Union as EU; EÚ is Slovak. (“Qualified” here also refers to a qualified certificate, i.e. “kvalifikovaný”, not “klasifikovaný”.)
- `trustpanel-list-label-tracking-cookies` — `browser/browser/browser.ftl` — Singular branch reads “třetí stran”, mixing singular and plural.
    - Current: `[one] { $count } sledovací cookie třetí stran`
    - Source: `{$count ->} [one] { $count } Cross-site tracking cookie [other] { $count } Cross-site tracking cookies`
    - Suggest: `[one] { $count } sledovací cookie třetí strany`
    - Later strings in the same panel (trustpanel-tracking-cookies-blocking-tab-header) correctly use “sledovací cookie třetí strany”.
- `requested-crash-reports-message-new` — `browser/browser/contentCrash.ftl` — The [few]/[many] branches keep the singular “toto hlášení bude ignorováno”.
    - Current: `[few] Máte { $reportCount } neodeslaná hlášení o pádech týkající se pádu, který řešíme. Jejich odeslání nám pomůže { -brand-product-name } zlepšit. Zavřením tohoto oznámení bude toto hlášení ignorováno.`
    - Source: `{$reportCount ->} [one] You have an unsent crash report related to crashes being investigated, sending it will help us improve { -brand-product-name }. Closing this notification will ignore this report. [other] You have…`
    - Suggest: `[few] Máte { $reportCount } neodeslaná hlášení o pádech týkající se pádu, který řešíme. Jejich odeslání nám pomůže { -brand-product-name } zlepšit. Zavřením tohoto oznámení budou tato hlášení ignorována.`
    - en-US plural: “Closing this notification will ignore these reports.” The parallel string requested-crash-reports-message handles the plural branches correctly.
- `contextual-manager-passwords-import-success-message-2` — `browser/browser/contextual-manager.ftl` — Typo “aktualizováné” instead of “aktualizované”.
    - Current: `aktualizováné: { $modified }`
    - Source: `New: { $added }, Updated: { $modified }, Duplicates: { $no_change }, Errors: { $error }`
    - Suggest: `aktualizované: { $modified }`
    - The v1 string contextual-manager-passwords-import-success-message spells it correctly as “aktualizované”.
- `pin-tabs-callout-2-subtitle` — `browser/browser/featureCallout.ftl` — Pronoun does not agree with masculine “panel”.
    - Current: `Chcete-li připnout libovolný panel, přetáhněte ji na začátek lišty panelů.`
    - Source: `To pin any tab, drag it to the start of the tab strip. Or right-click and choose Pin Tab.`
    - Suggest: `Chcete-li připnout libovolný panel, přetáhněte jej na začátek lišty panelů.`
    - “panel” is masculine inanimate, so the accusative pronoun is “jej/ho”, not the feminine “ji”.
- `windows-10-eos-sync-urgency-title-1` — `browser/browser/featureCallout.ftl` — Misspelled imperative “Nepřijďe” and a trailing comma instead of a period.
    - Current: `Nepřijďe při přechodu na Windows 11 o vše, co jste si uložili,`
    - Source: `Don’t lose everything you’ve saved when you move to Windows 11.`
    - Suggest: `Nepřijďte při přechodu na Windows 11 o vše, co jste si uložili.`
    - The 2nd person plural imperative is “nepřijďte”; “nepřijďe” is not a Czech word form, and the sentence ends with a stray comma.
- `firefoxview-dont-remember-history-empty-description-2` — `browser/browser/firefoxView.ftl` — Gender agreement: “Tuto nastavení” instead of “Toto nastavení”.
    - Current: `Tuto nastavení můžete kdykoli změnit`
    - Source: `{ -brand-short-name } isn’t saving your history right now. Change that any time in <a data-l10n-name="history-settings-url-two">settings</a>.`
    - Suggest: `Toto nastavení můžete kdykoli změnit`
    - “nastavení” is neuter, so the demonstrative must be “toto”.
- `identity-credential-policy-description` — `browser/browser/identityCredentialNotification.ftl` — “podléhá” takes the dative, but the objects are in the instrumental case.
    - Current: `podléhá jejich <label data-l10n-name="privacy-url">Zásadami ochrany osobních údajů</label> a <label data-l10n-name="tos-url">Podmínkami poskytování služby</label>`
    - Source: `Logging in to { $host } with a { $provider } account is subject to their <label data-l10n-name="privacy-url">Privacy Policy</label> and <label data-l10n-name="tos-url">Terms of Service</label>.`
    - Suggest: `podléhá jejich <label data-l10n-name="privacy-url">Zásadám ochrany osobních údajů</label> a <label data-l10n-name="tos-url">Podmínkám poskytování služby</label>`
    - “podléhat něčemu” requires the dative (Zásadám, Podmínkám); the current forms are instrumental.
- `ipp-activator-breakage-sign-in-warning` — `browser/browser/ipProtection.ftl` — Gender agreement error: “Tento stránka” instead of “Tato stránka”.
    - Current: `<strong>Tento stránka nemusí fungovat s VPN.</strong>`
    - Source: `<strong>This website may not work with a VPN.</strong> Try signing in or turning VPN off while you use this website.`
    - Suggest: `<strong>Tato stránka nemusí fungovat s VPN.</strong>`
    - “stránka” is feminine; the parallel string ipp-activator-breakage-turn-off-warning correctly uses “Tato stránka”.
- `ipprotection-feature-introduction-description-summer-promo` — `browser/browser/ipProtection.ftl` — Case mismatch: “vestavěnou služby VPN” (accusative adjective + genitive noun).
    - Current: `Využijte vestavěnou služby VPN`
    - Source: `Go farther with { -brand-product-name }’s built-in VPN: more locations, unlimited bandwidth. Now until August 31.`
    - Suggest: `Využijte vestavěnou službu VPN`
    - “využijte” governs the accusative; the adjective and noun must agree (“vestavěnou službu”). Both branches of the message contain the error.
- `migration-no-permissions-instructions` — `browser/browser/migrationWizard.ftl` — Fallback variant uses nominative "aplikace" where the dative "aplikaci" is required.
    - Current: `udělte aplikace { -brand-short-name } přístup`
    - Source: `To continue importing data from another browser, grant { -brand-short-name } access to its profile folder.`
    - Suggest: `udělte aplikaci { -brand-short-name } přístup`
    - "udělit" requires the dative object; all parallel no-cases fallbacks in the tree write "aplikaci".
- `newtab-privacy-widget-open-menu-button` — `browser/browser/newtab/newtab.ftl` — Button label rendered in 3rd person ("Otevře") instead of the infinitive used for the parallel strings.
    - Current: `aria-label: Otevře nabídku ochrany soukromí`
    - Source: `aria-label: Open privacy menu title: Open privacy menu`
    - Suggest: `aria-label: Otevřít nabídku ochrany soukromí`
    - The parallel string newtab-picture-widget-open-menu-button uses "Otevřít nabídku…"; "Open … menu" is an action label, so the inconsistent 3rd-person form is wrong here.
- `desktop-to-mobile-subtitle` — `browser/browser/newtab/onboarding.ftl` — `desktop-to-mobile-subtitle` quotes “Synchronizovat s mobilním telefonem” but the string it names, `sync-to-mobile-button-label`, reads “Synchronizace s mobilem”
    - Current: `{$sel_1 ->} [with-cases] Naskenujte QR kód a stáhněte si { -brand-product-name } pro mobily. Po instalaci vyberte možnost "Synchronizovat s mobilním telefonem" a získejte přístup ke svým heslům, záložkám a dalším údajům…`
    - Source: `Scan the QR code to download { -brand-product-name } for mobile. Once installed, select “Sync to mobile” to access your passwords, bookmarks, and more on the go.`
    - Suggest: `Synchronizace s mobilem`
    - In the source this string quotes “Sync to mobile”, which is exactly the value of `sync-to-mobile-button-label` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `onboarding-refresh-tou-pin-unchecked` — `browser/browser/newtab/onboarding.ftl` — "a click away" rendered as "na jedno klepnutí" using outdated terminology inconsistent with current Firefox cs usage ("kliknutí").
    - Current: `na jedno klepnutí`
    - Source: `Keep the only major independent browser a click away`
    - Suggest: `na jedno kliknutí`
    - Czech Firefox uses "kliknutí" for mouse clicks; "klepnutí" is the legacy/tap term.
- `security-visits-number` — `browser/browser/pageInfo.ftl` — "krát" written as a separate word after a numeral; Czech orthography joins it to the number.
    - Current: `Ano, { $visits } krát`
    - Source: `{$visits ->} [0] No [one] Yes, once [other] Yes, { $visits } times`
    - Suggest: `Ano, { $visits }krát`
    - Numeral + krát is written as one word in Czech (e.g. "5krát").
- `appearance-browser-icon-pin-button` — `browser/browser/preferences/browserIcon.ftl` — The Windows taskbar is called "lišta" here but "hlavní panel" in the same feature.
    - Current: `Připnout na lištu`
    - Source: `label: Pin to taskbar`
    - Suggest: `Připnout na hlavní panel`
    - appearance-browser-icon-entry-group uses the official Windows term "hlavní panel" for taskbar; "lišta" in the button on the same page names a different UI element.
- `addressbar-locbar-suggest-all-option-2` — `browser/browser/preferences/preferences.ftl` — Case/agreement error: "z webu souvisejícím".
    - Current: `Získat návrhy z webu souvisejícím s vaším vyhledáváním.`
    - Source: `description: Get suggestions from the web related to your search. label: Suggestions from { -brand-short-name }`
    - Suggest: `Získat návrhy z webu související s vaším vyhledáváním.`
    - The participle is meant to modify "návrhy" (accusative plural) but is inflected as instrumental singular, agreeing with nothing in the sentence. Same text in addressbar-locbar-suggest-nonsponsored-desc.
- `certs-devices2` — `browser/browser/preferences/preferences.ftl` — "bezpečností" should be the adjective "bezpečnostní".
    - Current: `Spravovat bezpečností zařízení`
    - Source: `accesskey: D label: Manage security devices`
    - Suggest: `Spravovat bezpečnostní zařízení`
    - "bezpečností" is the instrumental of the noun "bezpečnost"; the phrase needs the adjective, as used correctly in certs-devices ("Bezpečnostní zařízení…").
- `content-blocking-cross-site-cookies-in-all-windows2` — `browser/browser/preferences/preferences.ftl` — "Cross-site cookies" rendered as "Cookies třetích stran" (third-party cookies) while neighbouring items keep "cross-site cookies".
    - Current: `Cookies třetích stran ve všech oknech`
    - Source: `Cross-site cookies in all windows`
    - Suggest: `Cross-site cookies ve všech oknech`
    - In the same blocked-items list content-blocking-all-cross-site-cookies uses "cross-site cookies"; third-party and cross-site are distinct concepts, so one of the two renderings is wrong on the same surface.
- `home-custom-homepage-header` — `browser/browser/preferences/preferences.ftl` — Heading uses the accusative "Vlastní domovskou stránku" instead of the nominative.
    - Current: `Vlastní domovskou stránku`
    - Source: `Custom Homepage`
    - Suggest: `Vlastní domovská stránka`
    - "Custom Homepage" is a page title, which in Czech takes the nominative; the accusative reads as a sentence fragment. The same string is used for home-custom-homepage-subpage.
- `home-custom-homepage-replace-with-prompt` — `browser/browser/preferences/preferences.ftl` — "Nahradit s" uses the wrong preposition/case for "Replace with".
    - Current: `Nahradit s`
    - Source: `label: Replace with`
    - Suggest: `Nahradit:`
    - In Czech "nahradit" takes a bare instrumental (nahradit něčím); "nahradit s" is a calque from English and is ungrammatical before the buttons that follow.
- `home-homepage-new-tabs` — `browser/browser/preferences/preferences.ftl` — Label "V novém panelu" (prepositional phrase, singular) does not match its sibling "Nová okna".
    - Current: `V novém panelu`
    - Source: `label: New tabs`
    - Suggest: `Nové panely`
    - home-homepage-new-windows/new-tabs are a parallel pair of field labels ("New windows"/"New tabs"); one is a plural noun phrase and the other a locative phrase copied from the dropdown label home-newtabs-mode-label.
- `preferences-doh-enabled-detailed-desc-2` — `browser/browser/preferences/preferences.ftl` — Verb form "se použijte" (imperative) instead of "se použije" (3rd person singular).
    - Current: `Výchozí překladač DNS se použijte jen v případě problému se zabezpečeným DNS`
    - Source: `Only use your default DNS resolver if there is a problem with secure DNS`
    - Suggest: `Výchozí překladač DNS se použije jen v případě problému se zabezpečeným DNS`
    - The subject is "překladač DNS", so the verb must be 3rd person singular; the imperative makes the descriptive bullet ungrammatical.
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — `preferences-etp-level-warning-message` quotes “Opravit problém s webem” but the string it names, `trustpanel-fix-site-issue-button`, reads “Opravit problém se stránkou”
    - Current: `heading: Pozor! Některé stránky nemusí fungovat podle očekávání. message: Některé webové stránky zabudovávají sledovače do svých funkcí nebo obsahu. Když je { -brand-short-name } zablokuje, web vypadá nefunkčně. Zkuste…`
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `Opravit problém se stránkou`
    - In the source this string quotes “Fix site issue”, which is exactly the value of `trustpanel-fix-site-issue-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `search-suggestions-cant-show-2` — `browser/browser/preferences/preferences.ftl` — Missing preposition "v" before "adresním řádku".
    - Current: `se nebudou adresním řádku zobrazovat`
    - Source: `message: Search suggestions will not be shown in location bar results because you have configured { -brand-short-name } to never remember history.`
    - Suggest: `se nebudou v adresním řádku zobrazovat`
    - "adresním řádku" is locative and requires "v"; without it the sentence is ungrammatical. The same defect is in search-suggestions-cant-show.
- `security-privacy-issue-warning-third-party-cookies` — `browser/browser/preferences/preferences.ftl` — Verb "sledovali" (masculine animate) does not agree with the subject "cookies".
    - Current: `aby vás sledovali na různých webových stránkách`
    - Source: `description: Third-party cookies are used to track you across websites. label: Third-party cookies are enabled`
    - Suggest: `aby vás sledovaly na různých webových stránkách`
    - The subject of the subordinate clause is "cookies třetích stran"; the participle must be inanimate plural "sledovaly".
- `hammer-avatar-tooltip` — `browser/browser/profiles.ftl` — Wrong case: "Použít avataru" instead of "Použít avatar".
    - Current: `Použít avataru s kladívkem`
    - Source: `tooltiptext: Apply hammer avatar`
    - Suggest: `Použít avatar kladiva`
    - "Použít" takes the accusative; all sibling tooltips use "Použít avatar …".
- `monitor-breaches-tooltip` — `browser/browser/protections.ftl` — Missing diacritic: "uniky" instead of "úniky".
    - Current: `Zobrazit uniky dat známé`
    - Source: `title: View known data breaches on { -monitor-brand-short-name }`
    - Suggest: `Zobrazit úniky dat známé`
    - Every other occurrence in the file uses "úniky dat".
- `protections-panel-cookie-banner-blocker-view-turn-off-for-site` — `browser/browser/protectionsPanel.ftl` — Wrong genitive plural "lišť" for "lišta"; correct form is "lišt" (also used in the same panel).
    - Current: `Vypnout blokování lišť cookie`
    - Source: `Turn off Cookie Banner Blocker for { $host }?`
    - Suggest: `Vypnout blokování lišt cookie`
    - protections-panel-cookie-banner-blocker-header uses the correct "Blokování lišt cookie"; the same error is in the turn-on-for-site string.
- `safeb-blocked-phishing-page-learn-more` — `browser/browser/safebrowsing/blockedSite.ftl` — Missing preposition "o" before "ochraně".
    - Current: `Zjistěte více ochraně proti phishingu a malwaru`
    - Source: `Learn more about deceptive sites and phishing at <a data-l10n-name='learn_more_link'>www.antiphishing.org</a>. Learn more about { -brand-short-name }’s Phishing and Malware Protection at <a data-l10n-name='firefox_suppo…`
    - Suggest: `Zjistěte více o ochraně proti phishingu a malwaru`
    - "Zjistit více" requires the preposition "o" with the locative ("o ochraně"). The parallel string safeb-blocked-malware-page-learn-more-sumo in the same file correctly reads "Zjistěte více o ochraně proti phishingu a malwaru", confirming this is an omission, not a variant. Affects both the with-cases and no-cases variants.
- `safeb-blocked-unwanted-page-learn-more` — `browser/browser/safebrowsing/blockedSite.ftl` — Missing preposition "o" before "ochraně".
    - Current: `Zjistěte více ochraně proti phishingu a malwaru`
    - Source: `Learn more about harmful and unwanted software at <a data-l10n-name='learn_more_link'>Unwanted Software Policy</a>. Learn more about { -brand-short-name }’s Phishing and Malware Protection at <a data-l10n-name='firefox_…`
    - Suggest: `Zjistěte více o ochraně proti phishingu a malwaru`
    - Same omission as in safeb-blocked-phishing-page-learn-more; "Zjistěte více" needs "o" + locative. Both the with-cases and no-cases variants are affected.
- `add-engine-no-url` — `browser/browser/search.ftl` — Slovak verb form "Zadajte" instead of Czech "Zadejte".
    - Current: `Zadajte adresu URL.`
    - Source: `Please enter a URL.`
    - Suggest: `Zadejte adresu URL.`
    - "Zadajte" is Slovak; the neighbouring string add-engine-no-name uses the Czech "Zadejte".
- `sidebar-resize-splitter` — `browser/browser/sidebar.ftl` — Wrong case/number: "velikosti" instead of accusative singular "velikost".
    - Current: `Změnit velikosti postranní lišty`
    - Source: `aria-label: Resize sidebar`
    - Suggest: `Změnit velikost postranní lišty`
    - en-US "Resize sidebar" is singular; tabbrowser.ftl uses "Změnit velikost panelů".
- `protections-blocking-cryptominers` — `browser/browser/siteProtections.ftl` — Misspelling "kryproměn" instead of "kryptoměn".
    - Current: `Blokována těžba kryproměn`
    - Source: `title: Cryptominers Blocked`
    - Suggest: `Blokována těžba kryptoměn`
    - Everywhere else in the same surface the term is "těžba kryptoměn".
- `protections-not-blocking-cookies-third-party` — `browser/browser/siteProtections.ftl` — Misspelling "stan" instead of "stran".
    - Current: `Cookies třetích stan neblokovány`
    - Source: `title: Not Blocking Third-Party Cookies`
    - Suggest: `Cookies třetích stran neblokovány`
    - Same file uses the correct "Cookies třetích stran" in the blocking variant.
- `tab-group-editor-color-selector2-gray` — `browser/browser/tabbrowser.ftl` — Gray is given in masculine form while all other colour names in the list are feminine.
    - Current: `Šedivý`
    - Source: `(value): Gray title: Gray`
    - Suggest: `Šedá`
    - The surrounding colour labels are Modrá, Fialová, Azurová, Oranžová, Žlutá, Růžová, Zelená, Červená; profiles.ftl also uses "Šedá".
- `toolbar-drop-on-home-msg` — `browser/browser/toolbarDropHandler.ftl` — Misspelling "stánku" instead of "stránku".
    - Current: `novou domovskou stánku`
    - Source: `Do you want this document to be your new home page?`
    - Suggest: `novou domovskou stránku`
    - The plural variant in the same file correctly uses "domovské stránky".
- `webrtc-allow-share-camera-and-microphone` — `browser/browser/webrtcIndicator.ftl` — "vaší webkameru" uses the genitive/dative pronoun where the accusative "vaši" is required.
    - Current: `používat vaší webkameru a mikrofon`
    - Source: `Allow { $origin } to use your camera and microphone?`
    - Suggest: `používat vaši webkameru a mikrofon`
    - Neighbouring strings correctly write "používat vaši kameru"; the same error recurs in the -audio-capture and -unsafe-delegation variants.
- `boxmodel-properties-label` — `devtools/client/boxmodel.ftl` — "Box Model" is rendered as "box modelu" here but as "Model boxu" in the section header of the same panel.
    - Current: `Vlastnosti box modelu`
    - Source: `Box Model Properties`
    - Suggest: `Vlastnosti modelu boxu`
    - boxmodel-title translates 'Box Model' as 'Model boxu'. The properties header directly below it uses a half-English 'box modelu', which is inconsistent within the same surface.
- `dom.filterDOMPanel` — `devtools/client/dom.properties` — Untinflected noun stack "Filtr DOM Panel"
    - Current: `Filtr DOM Panel`
    - Source: `Filter DOM Panel`
    - Suggest: `Filtrovat DOM panel`
    - Three nominatives in a row is not valid Czech; other filter placeholders in the same surface use either a verb ("Filtrovat styly") or a genitive ("Filtr vlastností").
- `har.requestBodyNotIncluded` — `devtools/client/har.properties` — Participle does not agree with neuter plural "těla"
    - Current: `Těla požadavků nejsou zahrnuty.`
    - Source: `Request bodies are not included.`
    - Suggest: `Těla požadavků nejsou zahrnuta.`
    - Same agreement error as har.responseBodyNotIncluded: neuter plural subject requires "zahrnuta".
- `har.responseBodyNotIncluded` — `devtools/client/har.properties` — Participle does not agree with neuter plural "těla"
    - Current: `Těla odpovědí nejsou zahrnuty.`
    - Source: `Response bodies are not included.`
    - Suggest: `Těla odpovědí nejsou zahrnuta.`
    - "tělo/těla" is neuter, so the passive participle must be "zahrnuta", not the feminine/masculine-inanimate "zahrnuty".
- `flexbox.togglesFlexboxHighlighter2` — `devtools/client/layout.properties` — Ungrammatical tooltip: adjective used where the noun "zvýrazňovač" is needed
    - Current: `Přepnout zvýrazněný Flexboxu`
    - Source: `Toggle Flexbox Highlighter`
    - Suggest: `Přepnout zvýrazňovač flexboxu`
    - "zvýrazněný Flexboxu" is not a valid Czech phrase (adjective + genitive noun with no head noun); the parallel string layout.toggleGridHighlighter correctly uses "Přepnout zvýrazňovač mřížky".
- `memory-dominator-tree-state-fetching-full` — `devtools/client/memory.ftl` — The English term "retained sizes" is left untranslated inside the Czech sentence.
    - Current: `Výpočet retained sizes…`
    - Source: `Computing dominator’s retained sizes…`
    - Suggest: `Výpočet zadržených velikostí dominátoru…`
    - The sentence is half Czech, half English, and it also drops "dominator's" from the source "Computing dominator's retained sizes…".
- `heapview.none-match` — `devtools/client/memory.properties` — Number/gender disagreement in "Žádná shody"
    - Current: `Žádná shody.`
    - Source: `No matches.`
    - Suggest: `Žádné shody.`
    - "shody" is nominative plural feminine, so the determiner must be "žádné"; "žádná" is singular.
- `styleeditor-stylesheet-all-filtered` — `devtools/client/styleeditor.ftl` — Determiner/adjective disagreement in the no-results message
    - Current: `Nebyly nalezeny žádná odpovídající kaskádové styly.`
    - Source: `No matching style sheet has been found.`
    - Suggest: `Nebyly nalezeny žádné odpovídající kaskádové styly.`
    - "styly" is masculine inanimate plural, requiring "žádné"; "žádná" does not agree with the rest of the sentence.
- `options-netmonitor-body-limit-set` — `devtools/client/toolbox-options.ftl` — Verbal noun used with an accusative object
    - Current: `Nastavení aktuální vstupní hodnotu jako maximální velikost těla požadavku/odpovědi.`
    - Source: `title: Set the current input value as maximum request/response body size.`
    - Suggest: `Nastaví aktuální vstupní hodnotu jako maximální velikost těla požadavku/odpovědi.`
    - "Nastavení" (a noun) cannot govern the accusative "hodnotu"; the neighbouring tooltips use finite verbs ("Upravit", "Obnovit").
- `toolbox-local-mode-notice` — `devtools/client/toolbox.ftl` — `toolbox-local-mode-notice` quotes “lokálního režimu” but the string it names, `options-local-mode-label`, reads “Lokální režim”
    - Current: `Tento dokument lze také načíst z adresy „{ $url }“ pomocí „lokálního režimu“ v Nástrojích pro vývojáře, který lze aktivovat v panelu nastavení.`
    - Source: `This document could also be loaded from “{ $url }” using DevTools “Local Mode”, which can be enabled in the settings panel.`
    - Suggest: `Lokální režim`
    - In the source this string quotes “Local Mode”, which is exactly the value of `options-local-mode-label` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `toolbox.frames.disabled.tooltip` — `devtools/client/toolbox.properties` — Missing space produces the non-word "nastánkách"
    - Current: `jen nastánkách s několika iframy`
    - Source: `This button is only available on pages with several iframes`
    - Suggest: `jen na stránkách s několika iframy`
    - "na stránkách" was run together and mistyped; "nastánkách" is not a Czech word.
- `accessibility.text.label.issue.form.visible` — `devtools/shared/accessibility.properties` — Animate verb ending used with inanimate subject "prvky"
    - Current: `Prvky formuláře by měli mít viditelný textový štítek.`
    - Source: `Form elements should have a visible text label.`
    - Suggest: `Prvky formuláře by měly mít viditelný textový popisek.`
    - "prvky" is masculine inanimate, so the conditional participle is "měly"; the parallel Fluent string accessibility-text-label-issue-form-visible uses "by měly mít".
- `preventedConsoleClear` — `devtools/shared/webconsole.properties` — `preventedConsoleClear` quotes “Protokol natvralo” but the string it names, `webconsole.console.settings.menu.item.enablePersistentLogs.label`, reads “Protokol natrvalo”
    - Current: `Volání console.clear() bylo znemožněno kvůli zapnuté funkci “Protokol natvralo”`
    - Source: `console.clear() was prevented due to “Persist Logs”`
    - Suggest: `Protokol natrvalo`
    - In the source this string quotes “Persist Logs”, which is exactly the value of `webconsole.console.settings.menu.item.enablePersistentLogs.label` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `InvalidFormControlUnfocusable` — `dom/chrome/dom/dom.properties` — Case mismatch: nominative subject with a verb requiring the genitive.
    - Current: `Neplatný ovládací prvek formuláře není možné dosáhnout klávesnicí.`
    - Source: `An invalid form control is not focusable.`
    - Suggest: `Na neplatný ovládací prvek formuláře se nelze přepnout klávesnicí.`
    - “není možné dosáhnout” requires a genitive object; the sentence as written is ungrammatical. The sibling InvalidNamedFormControlUnfocusable is phrased correctly.
- `PushMessageBadRecordSize` — `dom/chrome/dom/dom.properties` — Misspelling “Paramter” for “Parametr”.
    - Current: `Paramter ‘rs‘`
    - Source: `The ServiceWorker for scope ‘%1$S’ failed to decrypt a push message. The ‘rs‘ parameter of the ‘Encryption‘ header must be between %2$S and 2^36-31, or omitted entirely. See https://tools.ietf.org/html/draft-ietf-httpbi…`
    - Suggest: `Parametr ‘rs‘`
    - Plain spelling error; sibling strings use “Parametr”.
- _…and 11 more; see `state/` for the full list._

### E. Typography, punctuation & spacing

- `animation-inspector-css-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen replaces the source's em dash, and the noun is capitalized mid-phrase.
    - Current: `- CSS Animace`
    - Source: `{ $name } — CSS Animation`
    - Suggest: `— CSS animace`
    - The locale's house dash is the em dash, which the source also uses. Czech does not capitalize a common noun in the middle of a phrase.
- `animation-inspector-css-transition-name` — `devtools/client/animation-inspector.ftl` — A hyphen replaces the source's em dash, and the noun is capitalized mid-phrase.
    - Current: `- CSS Přechod`
    - Source: `{ $name } — CSS Transition`
    - Suggest: `— CSS přechod`
    - The locale's house dash is the em dash, which the source also uses. Czech does not capitalize a common noun in the middle of a phrase.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen replaces the source's em dash.
    - Current: `- Skript animace`
    - Source: `{ $name } — Script Animation`
    - Suggest: `— Skript animace`
    - The locale's house dash is the em dash, which the source also uses.
- `csp-ignoring-invalid-token` — `dom/dom/csp.ftl` — The quotes close with an opening quote mark (‘…‘) where the en-US uses ’.
    - Current: `‘{ $directive }‘`
    - Source: `Content-Security-Policy: Ignoring directive ‘{ $directive }’ because the token contains invalid characters ‘{ $token }’`
    - Suggest: `‘{ $directive }’`
    - The en-US uses ‘…’. In the Czech both quotes use the opening mark, so the pairing is wrong.
- `dom-deprecated-offscreen-canvas-to-blob` — `dom/dom/deprecations.ftl` — There is a stray space before the final period.
    - Current: `OffscreenCanvas.convertToBlob() .`
    - Source: `OffscreenCanvas.toBlob() is deprecated. Use OffscreenCanvas.convertToBlob() instead.`
    - Suggest: `OffscreenCanvas.convertToBlob().`
    - The en-US has no space before the period, and Czech typography doesn't put one there either.
- `layout-compositor-animation-warning-has-current-color` — `dom/dom/layout.ftl` — The quotes use ’ as the opening mark.
    - Current: `’background-color’`
    - Source: `Animations of ‘background-color’ cannot be run on the compositor with ‘current-color’ keyframe.`
    - Suggest: `„background-color“`
    - ’…’ is a broken pair that uses the right quote mark at both ends. The file's Czech convention is „…“. The same problem affects ’current-color’ later in the string.
- `layout-compositor-animation-warning-transform-blocked-by-important-rules` — `dom/dom/layout.ftl` — The quotes around 'transform' are wrong: ‘ is used as both the opening and the closing mark.
    - Current: `‘transform‘`
    - Source: `Transform animation cannot be run on the compositor because transform-related properties are overridden by !important rules`
    - Suggest: `„transform“`
    - ‘transform‘ uses the same left quote mark at both ends, which is a broken pair. The sibling strings use „transform“.
- `layout-principal-writing-mode-propagation-warning` — `dom/dom/layout.ftl` — Quotes use ” as the opening mark instead of Czech „…“.
    - Current: `”writing-mode”, ”direction” a ”text-orientation”`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `„writing-mode“, „direction“ a „text-orientation“`
    - Czech quotes are „…“, and the rest of the file uses them. ”…” is wrong on both sides. The same problem affects ”The Principal Writing Mode” later in the string.
- `profile-selection-list-item` — `toolkit/toolkit/global/profileSelection.ftl` — A hyphen is used where the source has an em dash, and the em dash is the locale's house dash.
    - Current: `“ - Cesta`
    - Source: `tooltiptext: Profile: ‘{ $name }’ — Path: ‘{ $path }’`
    - Suggest: `“ — Cesta`
    - The en-US uses an em dash between the two parts of the tooltip, and the em dash is the established dash convention for cs.

---

## 4. Appendix

### Dismissed by hand (0)

_Nothing dismissed._

_One line each in `locales/cs/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (2)

- `fxa-menu-signed-out-description` — `browser/browser/sync.ftl` — auto-suggest (2026-11-30, string bc58fe78): unreliable finding: A final period on a short status sentence is acceptable and not clearly a defect.
- `more-from-moz-mozilla-monitor-card` — `browser/browser/preferences/moreFromMozilla.ftl` — auto-suggest (2026-11-30, string d115b593): unreliable finding: Czech orthography permits both capitalized and lowercase "internet"; this is a stylistic choice.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/cs/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (35)

- `smart-window-opened-tabs-summary-group` — `browser/browser/aiWindowContent.ftl` — fixed 2026-12-02
- `backup-file-moz-browser-restore-step-2-1` — `browser/browser/backupSettings.ftl` — fixed 2026-12-02
- `popup-trigger-redirect-menuitem` — `browser/browser/browser.ftl` — fixed 2026-12-02
- `urlbar-result-explanation-last-visited-months` — `browser/browser/browser.ftl` — fixed 2026-12-02
- `main-context-menu-audio-save-as` — `browser/browser/browserContext.ftl` — fixed 2026-12-02
- `customkeys-conflict-unusable-body` — `browser/browser/customkeys.ftl` — fixed 2026-12-02
- `launch-on-login-infobar-final-message` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-12-02
- `windows-10-eos-global-infobar-title` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-12-02
- `newtab-privacy-message-info-13` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-02
- `newtab-stocks-search-no-results` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-02
- `newtab-weather-sponsored` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-02
- `places-add-bookmark` — `browser/browser/places.ftl` — fixed 2026-12-02
- `content-blocking-rfp-incompatibility-warning` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-02
- `sync-button-switch-profile` — `browser/browser/sync.ftl` — fixed 2026-12-02
- `serviceworker-empty-suggestions2` — `devtools/client/application.ftl` — fixed 2026-12-02
- `netmonitor.context.perfTools` — `devtools/client/netmonitor.properties` — fixed 2026-12-02
- `styleeditor-stylesheet-rule-count` — `devtools/client/styleeditor.ftl` — fixed 2026-12-02
- `crashreporter-submit-waiting-hardware-tests` — `toolkit/crashreporter/crashreporter.ftl` — fixed 2026-12-02
- `gpu-vendor-id` — `toolkit/toolkit/about/aboutSupport.ftl` — fixed 2026-12-02
- `webgl2-renderer` — `toolkit/toolkit/about/aboutSupport.ftl` — fixed 2026-12-02
- `about-telemetry-keyed-scalar-section` — `toolkit/toolkit/about/aboutTelemetry.ftl` — fixed 2026-12-02
- `about-webrtc-ice-pair-bytes-received` — `toolkit/toolkit/about/aboutWebrtc.ftl` — fixed 2026-12-02
- `contentanalysis-block-dialog-body-download-file` — `toolkit/toolkit/contentanalysis/contentanalysis.ftl` — fixed 2026-12-02
- `contentanalysis-slow-agent-notification` — `toolkit/toolkit/contentanalysis/contentanalysis.ftl` — fixed 2026-12-02
- `download-ui-confirm-offline-title` — `toolkit/toolkit/downloads/downloadUI.ftl` — fixed 2026-12-02
- `neterror-search-cta-hint-search-query` — `toolkit/toolkit/neterror/netError.ftl` — fixed 2026-12-02
- `pdfjs-free-text2` — `toolkit/toolkit/pdfviewer/viewer.ftl` — fixed 2026-12-02
- `backup-file-moz-browser-restore-step-2-1` — `browser/browser/backupSettings.ftl` — fixed 2026-11-23
- `backup-file-other-browser-restore-step-3-1` — `browser/browser/backupSettings.ftl` — fixed 2026-11-23
- `newtab-clock-widget-menu-switch-to-24h` — `browser/browser/newtab/newtab.ftl` — fixed 2026-11-23
- `colorway-removal-notice-message` — `toolkit/toolkit/about/aboutAddons.ftl` — fixed 2026-11-23
- `urlbar-result-menu-remove-top-site` — `browser/browser/browser.ftl` — fixed 2026-10-12
- `main-context-menu-reveal-password` — `browser/browser/browserContext.ftl` — fixed 2026-09-14
- `webext-perms-update-list-intro-with-data-collection` — `toolkit/toolkit/global/extensions.ftl` — fixed 2026-09-02
- `protections-panel-cookie-banner-blocker-view-turn-on-for-site` — `browser/browser/protectionsPanel.ftl` — fixed 2026-09-01
