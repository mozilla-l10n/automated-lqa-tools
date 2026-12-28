# Firefox l10n QA — nl

| | |
|---|---|
| **Generated** | 2026-12-28 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `118010a06852` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `4997043ee311` |
| **Previous run** | 2026-12-22 @ `2c40629392b6` |
| **Mode** | incremental |
| **Strings reviewed this run** | 35 of 19,022 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for nl: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (1)

- `places-mobile-bookmarks-folder-title` — `toolkit/toolkit/places/places.ftl` — 'Mobiel-bladwijzers' is not correct Dutch: the adjective needs the -e ending and no hyphen.
    - Current: `Mobiel-bladwijzers`
    - Source: `Mobile Bookmarks`
    - Suggest: `Mobiele bladwijzers`
    - In the en-US 'Mobile Bookmarks', 'Mobile' is an adjective. In Dutch it must agree with the noun and become 'Mobiele bladwijzers'. A hyphenated compound like 'Mobiel-bladwijzers' isn't a valid Dutch form.

### ✅ Fixed since the last run (17)

- `smartwindow-tasks-form-error-max-urls` — `browser/browser/aiWindow.ftl` — Here "watch" (monitor a page) is translated as "bekijken" (view), but the other task strings use "volgen".
    - Current: `U kunt maximaal { $maxUrls } pagina bekijken`
    - Source: `{$maxUrls ->} [one] You can watch up to { $maxUrls } page. Delete it to add another. [other] You can watch up to { $maxUrls } pages. Delete one to add another.`
    - Suggest: `U kunt maximaal { $maxUrls } pagina volgen`
    - In this feature, "watch" means monitoring pages for changes. The rest of the feature uses "volgen" for this ("Voeg ten minste één pagina toe om te volgen", "prijzen en inhoud volgen"). "Bekijken" means "look at / view", which suggests a limit on how many pages you can view. The same fix applies to the [other] variant ("pagina’s volgen").
- `smartwindow-tasks-notification-match-body` — `browser/browser/aiWindow.ftl` — 'Watching' (monitoring) is translated as 'bekijkt' (looking at) instead of the feature's term 'volgen'.
    - Current: `op een pagina die u bekijkt`
    - Source: `{$pageCount ->} [1] { -smart-window-brand-name } found a match on a page you’re watching. [other] { -smart-window-brand-name } found a match on pages you’re watching.`
    - Suggest: `op een pagina die u volgt`
    - The developer comment defines a monitor as a task that watches a page. The rest of the feature renders this as 'volgen' (e.g. 'wordt nu gevolgd', 'Te volgen pagina’s'). 'bekijkt' suggests the user is looking at the page right now. The same fix applies to the [one] and [other] variants ('die u volgt').
- `smartwindow-group-tabs-empty` — `browser/browser/autoTabGrouping.ftl` — “Tab groups” is rendered as “tabbladengroepen” here but as “Tabbladgroepen” everywhere else in the same panel.
    - Current: `tabbladengroepen`
    - Source: `No tab groups to suggest right now. Check again later.`
    - Suggest: `tabbladgroepen`
    - The same en-US term “tab groups” is translated as “Tabbladgroepen” in smartwindow-group-tabs-view-tab-groups, smartwindow-group-tabs-groups-list and confirmation-hint-tab-group-saved. This string uses a different compound form, which is inconsistent within the same surface.
- `main-context-menu-open-link-new-private-window-2` — `browser/browser/browserContext.ftl` — ‘Privévenster’ is capitalized mid-sentence, inconsistent with ‘privévenster’ used for the same command in places.ftl.
    - Current: `nieuw Privévenster`
    - Source: `accesskey: P label: Open in New Private Window`
    - Suggest: `nieuw privévenster`
    - Sentence-case label; the identical en-US label in places.ftl is rendered ‘Openen in nieuw privévenster’ in lowercase.
- `policy-DisableProfileRefresh2` — `browser/browser/policies/policies-descriptions.ftl` — The Refresh feature is called 'opfrissen' for the button and 'verversen' for the prompt in the same sentence.
    - Current: `{ -brand-short-name } te verversen`
    - Source: `Disable the Refresh { -brand-short-name } button in Troubleshooting Information (about:support) and on support.mozilla.org, as well as the prompt offering to refresh { -brand-short-name } when it hasn’t been used for a…`
    - Suggest: `{ -brand-short-name } op te frissen`
    - The en-US uses the same term 'Refresh { -brand-short-name }' for both the button and the prompt. The Dutch names the feature 'opfrissen' in the button label, so switching to 'verversen' in the same sentence is inconsistent terminology.
- `ipprotection-summer-promo-offramp-default-browser-incentive-description` — `browser/browser/ipProtection.ftl` — "plaatsen" while the file uses "locaties".
    - Source: `Make { -brand-product-name } your go-to browser and get more than 20 extra places to browse from after August 31.`
- `menu-application-show-all` — `browser/browser/menubar.ftl` — "Toon alles" while pocket-panel-button-show-all and about-config-show-all use "Alles tonen".
    - Source: `label: Show All`
    - Suggest: `.label`
- `newtab-sports-widget-suspended` — `browser/browser/newtab/newtab.ftl` — newtab-sports-widget-suspended vs newtab-sports-widget-match-aria-label-upcoming-suspended (.aria-label) — "Onderbroken" vs "opgeschort".
    - Source: `Suspended`
- `places-untag-bookmark` — `browser/browser/places.ftl` — "Tag verwijderen" while places-view-sort-col-tags, places-view-sortby-tags use "Labels".
    - Source: `accesskey: R label: Remove Tag`
- `policy-AutoLaunchProtocolsFromOrigins` — `browser/browser/policies/policies-descriptions.ftl` — policy-AllowedDomainsForApps, policy-AutoLaunchProtocolsFromOrigins — imperative "Definieer …" while all other ~130 entries in the file use the infinitive.
    - Source: `Define a list of external protocols that can be used from listed origins without prompting the user.`
- `policy-DisableBuiltinPDFViewer` — `browser/browser/policies/policies-descriptions.ftl` — policy-DisableBuiltinPDFViewer vs policy-PDFjs — "PDF-viewer" vs "PDF-lezer" in adjacent policies.
    - Source: `Disable PDF.js, the built-in PDF viewer in { -brand-short-name }.`
- `permissions-exceptions-popup-window3` — `browser/browser/preferences/permissions.ftl` — permissions-exceptions-popup-window3 (.title) vs permissions-exceptions-popup-window2 — preferences/permissions.ftl — "Allowed Websites" as "Toegestane websites" vs "Websites met toestemming"; and -window3 uses "doorleidingen" where the whole tree otherwise uses "omleidingen" for third-party redirects (site-permissions-unblock-redirect, browser.ftl pop-up strings).
    - Source: `style: { permissions-window2.style } title: Allowed Websites - Pop-ups and Third-Party Redirects`
    - Suggest: `.title`
- `preferences-doh-enabled-detailed-desc-1` — `browser/browser/preferences/preferences.ftl` — "aanbieder" where all sibling DoH strings use "provider".
    - Source: `Use the provider you select`
- `preferences-doh-overview-custom` — `browser/browser/preferences/preferences.ftl` — preferences-doh-overview-default, preferences-doh-overview-custom, preferences-doh-radio-default (.description), preferences-doh-radio-custom — preferences/preferences.ftl — "secure DNS" as "Veilige DNS" while preferences-doh-default-desc, -strict-desc, permissions-exceptions-manage-doh-desc, preferences-doh-fallback-label and preferences-doh-default-detailed-desc-1 use "Beveiligde DNS".
    - Source: `description: Always use secure DNS with control over your provider and fallback behavior. label: Custom`
- `preferences-doh-overview-default` — `browser/browser/preferences/preferences.ftl` — preferences-doh-setting-default (.label), preferences-doh-overview-default (.label) — preferences/preferences.ftl — Current: "Standaard bescherming" → Suggest: "Standaardbescherming"
    - Source: `description: Use secure DNS in regions where it’s available. label: Default protection`
    - Suggest: `"Standaardbescherming"`
- `preferences-doh-overview-default` — `browser/browser/preferences/preferences.ftl` — preferences-doh-overview-default, preferences-doh-overview-custom, preferences-doh-radio-default (.description), preferences-doh-radio-custom — preferences/preferences.ftl — "secure DNS" as "Veilige DNS" while preferences-doh-default-desc, -strict-desc, permissions-exceptions-manage-doh-desc, preferences-doh-fallback-label and preferences-doh-default-detailed-desc-1 use "Beveiligde DNS".
    - Source: `description: Use secure DNS in regions where it’s available. label: Default protection`
- `preferences-doh-radio-custom` — `browser/browser/preferences/preferences.ftl` — preferences-doh-overview-default, preferences-doh-overview-custom, preferences-doh-radio-default (.description), preferences-doh-radio-custom — preferences/preferences.ftl — "secure DNS" as "Veilige DNS" while preferences-doh-default-desc, -strict-desc, permissions-exceptions-manage-doh-desc, preferences-doh-fallback-label and preferences-doh-default-detailed-desc-1 use "Beveiligde DNS".
    - Source: `description: Always use secure DNS with control over your provider and fallback behavior label: Custom`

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
| Files | 367 |
| Strings | 19,022 |
| Missing strings | 33 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 0 |
| Text quoting a UI label that no longer matches | 0 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 1 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

**33 strings** are not translated yet, concentrated in:

- `browser/browser/customWidgets.ftl` — 21
- `devtools/client/toolbox.ftl` — 3
- `toolkit/toolkit/places/places.ftl` — 2
- `devtools/client/debugger.ftl` — 1
- `toolkit/toolkit/firefoxlabs/features.ftl` — 1
- `browser/browser/aiFeatures.ftl` — 1
- `browser/browser/browser.ftl` — 1
- `browser/browser/genai.ftl` — 1
- `browser/browser/ipProtection.ftl` — 1
- `browser/browser/newtab/newtab.ftl` — 1

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-single` 1107, `straight-double` 25, `curly-double` 10 | **curly-single** |
| apostrophe | `typographic` 1364 | **typographic** |
| ellipsis | `char` 455 | **char** |
| dash | `en` 125 | **en** |
| nbsp | `total` 4, `before-punctuation` 2, `space-before-punctuation` 6 | _mixed_ |
| register | `formal` 3070 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (311)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 9 |
| 2 | Wrong content (says something other than the English) | 131 |
| 3 | Degraded language (grammar, spelling, terminology) | 170 |
| 4 | Cosmetic (typography, spacing) | 1 |

### A. Functional, markup, variables & plurals

- `about-logins-copy-password-os-auth-dialog-message-macosx` — `browser/browser/aboutLogins.ftl` — about-logins-edit-login-os-auth-dialog-message-macosx, about-logins-reveal-password-os-auth-dialog-message-macosx, about-logins-copy-password-os-auth-dialog-message-macosx — browser/browser/aboutLogins.ftl — the comment says to supply only the reason, which macOS prefixes with "Firefox is trying to …". These are imperatives, so the resulting sentence breaks. Current: "bewerk de opgeslagen aanmeld…
    - Source: `copy the saved password`
    - Suggest: `…message2-macosx`
- `about-logins-intro-import3` — `browser/browser/aboutLogins.ftl` — double space before the second link (… of <a data-l10n-name="import-file-link">).
    - Source: `Select the plus sign button above to add a password now. You can also <a data-l10n-name="import-browser-link">import passwords from another browser</a> or <a data-l10n-name="import-file-link">from a file</a>.`
- `about-logins-reveal-password-os-auth-dialog-message-macosx` — `browser/browser/aboutLogins.ftl` — about-logins-edit-login-os-auth-dialog-message-macosx, about-logins-reveal-password-os-auth-dialog-message-macosx, about-logins-copy-password-os-auth-dialog-message-macosx — browser/browser/aboutLogins.ftl — the comment says to supply only the reason, which macOS prefixes with "Firefox is trying to …". These are imperatives, so the resulting sentence breaks. Current: "bewerk de opgeslagen aanmeld…
    - Source: `reveal the saved password`
    - Suggest: `…message2-macosx`
- `xpinstall-prompt-never-allow-and-report` — `browser/browser/addonNotifications.ftl` — Access key `m` of `xpinstall-prompt-never-allow-and-report` is not present in its label
    - Current: `m`
    - Source: `accesskey: R label: Report Suspicious Site`
    - The label is “Verdachte website rapporteren”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `contextual-manager-passwords-copy-password-os-auth-dialog-message-macosx` — `browser/browser/contextual-manager.ftl` — contextual-manager-passwords-reveal-password-os-auth-dialog-message-macosx, contextual-manager-passwords-copy-password-os-auth-dialog-message-macosx — browser/browser/contextual-manager.ftl — same defect; …edit-password-os-auth-dialog-message-macosx in the same file is correct.
    - Source: `copy the saved password`
- `contextual-manager-passwords-reveal-password-os-auth-dialog-message-macosx` — `browser/browser/contextual-manager.ftl` — contextual-manager-passwords-reveal-password-os-auth-dialog-message-macosx, contextual-manager-passwords-copy-password-os-auth-dialog-message-macosx — browser/browser/contextual-manager.ftl — same defect; …edit-password-os-auth-dialog-message-macosx in the same file is correct.
    - Source: `reveal the saved password`
- `tab-groups-2026-onboarding-cta-button` — `browser/browser/featureCallout.ftl` — the comment asks for "under ~15 characters so it fits in the callout UI"; "Een groep starten" is 17. Soft limit, worth a shorter form (e.g. "Groep starten").
    - Source: `Start a group`
- `return-to-amo-addon-title` — `browser/browser/newtab/onboarding.ftl` — double space around <img data-l10n-name="icon"/>.
    - Source: `Now let’s get you <img data-l10n-name="icon"/> <b>{ $addon-name }</b>.`
- `about-glean-profiler-explanation` — `toolkit/toolkit/about/aboutGlean.ftl` — both <q> items are literal Profiler UI labels; "Marker Chart" was kept but "Telemetry" was translated. Suggest: <q>Telemetry</q>
    - Current: `<q>`
    - Source: `To see a full view of all recorded metrics, you can use the { -profiler-brand-name }. First you must <a data-l10n-name="firefox-profiler-link">capture a performance profile</a>. Once you capture the profile, select <q>M…`
- `btp-warning-tracker-purged` — `toolkit/toolkit/global/antiTracking.ftl` — the dev comment says not to translate "bounce tracker"; nl closes it into one word here but keeps two in btp-warning-tracker-classified. Suggest: "bounce tracker" in both.
    - Source: `The state of “{ $siteHost }” was recently purged because it was detected as a bounce tracker.`

### B. Mistranslation, reversed meaning, wrong names & brand

- `profiler-popup-presets-ml-description` — `browser/browser/appmenu.ftl` — perftools-presets-ml-description2, profiler-popup-presets-ml-description — client/perftools.ftl, browser/browser/appmenu.ftl — "machine learning" became "machine translation". Suggest: "…bugs in machinaal leren…"
    - Source: `Preset for investigating machine learning bugs in { -brand-shorter-name }.`
- `other-backup-files-founds` — `browser/browser/backupSettings.ftl` — en-US "Note:". Current: "<b>Noot:</b>" → Suggest: "<b>Opmerking:</b>"
    - Source: `{$numberOfOtherBackupsFound ->} [one] <b>Note:</b> { $numberOfOtherBackupsFound } other backup file found [other] <b>Note:</b> { $numberOfOtherBackupsFound } other backup files found`
    - Suggest: `<b>`
- `urlbar-result-sports-status-final` — `browser/browser/browser.ftl` — ‘Finale’ means a tournament final, not the status ‘game ended’.
    - Current: `Finale`
    - Source: `Final`
    - Suggest: `Afgelopen`
    - In this sports status string, en-US ‘Final’ means the game has finished (final score). Dutch ‘Finale’ names a championship final match, so users would read it as the match type, not that the game is over.
- `widget-placeholder-building` — `browser/browser/customWidgets.ftl` — The progress label "Creating your widget" is rendered as a command ("Create your widget") instead of a status.
    - Current: `Uw widget maken`
    - Source: `aria-label: Creating your widget`
    - Suggest: `Uw widget wordt gemaakt`
    - The developer comment says this labels the placeholder of a widget being made, which is a status. The infinitive "Uw widget maken" reads like an action label in this UI (compare "Een widget maken" on the create button), so screen-reader users hear a command instead of progress.
- `customkeys-conflict-unusable-body` — `browser/browser/customkeys.ftl` — customkeys-conflict-unusable-title, customkeys-conflict-unusable-body — customkeys.ftl — "key" is a keyboard key, not a cryptographic key. Current: "Sleutel kan niet worden gebruikt" / "Deze sleutel wordt al gebruikt door…" → Suggest: "Toets kan niet worden gebruikt" / "Deze toets wordt al gebruikt door…" (cf. customkeys-conflict-confirm, which correctly uses "toets")
    - Source: `This key is already used by “{ $conflict }” and cannot be used.`
- `customkeys-conflict-unusable-title` — `browser/browser/customkeys.ftl` — customkeys-conflict-unusable-title, customkeys-conflict-unusable-body — customkeys.ftl — "key" is a keyboard key, not a cryptographic key. Current: "Sleutel kan niet worden gebruikt" / "Deze sleutel wordt al gebruikt door…" → Suggest: "Toets kan niet worden gebruikt" / "Deze toets wordt al gebruikt door…" (cf. customkeys-conflict-confirm, which correctly uses "toets")
    - Source: `Key cannot be used`
- `windows-10-eos-sync-general-title-1` — `browser/browser/featureCallout.ftl` — en-US "the { -brand-short-name } you've made yours". Current: "…die u van u hebt gemaakt." → Suggest: "…die u zich eigen hebt gemaakt."
    - Current: `{ -brand-short-name }`
    - Source: `Protect the { -brand-short-name } you’ve made yours.`
    - Suggest: `"…die u zich eigen hebt gemaakt."`
- `genai-prompts-summarize` — `browser/browser/genai.ftl` — "concise" became "descriptive", nearly reversing the instruction. Current: "…in exacte en beschrijvende woorden." → Suggest: "…in precieze en beknopte woorden."
    - Source: `label: Summarize value: Please summarize the selection using precise and concise language. Use headers and bulleted lists in the summary, to make it scannable. Maintain the meaning and factual accuracy.`
    - Suggest: `"…in precieze en beknopte woorden."`
- `ipprotection-message-default-browser-confirmation` — `browser/browser/ipProtection.ftl` — ‘locations you can browse’ is rendered as locations you can flip through, not as VPN locations to browse the web from.
    - Current: `waar u doorheen kunt bladeren`
    - Source: `heading: {$additionalLocationsCount ->} [one] You’ve got { $additionalLocationsCount } more VPN location [other] You’ve got { $additionalLocationsCount } more VPN locations message: Thanks for making { -brand-short-name…`
    - Suggest: `van waaruit u kunt surfen`
    - The en-US means extra VPN locations that you can browse the web from. ‘ergens doorheen bladeren’ means paging through something, which is a different meaning.
- `fxa-menu-message-sync-devices-secondary-text` — `browser/browser/newtab/asrouter.ftl` — firefoxview-cfr-body-v2, set-default-menu-message-row-layout-subtitle, set-default-menu-message-split-layout-subtitle ([other]), fxa-menu-message-sync-devices-secondary-text, fxa-menu-message-sync-devices-secondary-text2 — newtab/asrouter.ftl — "Get" rendered as "Ontvang" (= receive), not idiomatic for these objects. Suggest: "Haal … terug", "Geniet van …", "Surf sneller met …", "Beschik direct o…
    - Source: `Instantly get your info — like bookmarks and passwords — everywhere you use { -brand-short-name }.`
- `fxa-menu-message-sync-devices-secondary-text2` — `browser/browser/newtab/asrouter.ftl` — firefoxview-cfr-body-v2, set-default-menu-message-row-layout-subtitle, set-default-menu-message-split-layout-subtitle ([other]), fxa-menu-message-sync-devices-secondary-text, fxa-menu-message-sync-devices-secondary-text2 — newtab/asrouter.ftl — "Get" rendered as "Ontvang" (= receive), not idiomatic for these objects. Suggest: "Haal … terug", "Geniet van …", "Surf sneller met …", "Beschik direct o…
    - Source: `Instantly get your bookmarks, passwords, and more — everywhere you’re signed in to { -brand-short-name }.`
- `set-default-menu-message-row-layout-subtitle` — `browser/browser/newtab/asrouter.ftl` — firefoxview-cfr-body-v2, set-default-menu-message-row-layout-subtitle, set-default-menu-message-split-layout-subtitle ([other]), fxa-menu-message-sync-devices-secondary-text, fxa-menu-message-sync-devices-secondary-text2 — newtab/asrouter.ftl — "Get" rendered as "Ontvang" (= receive), not idiomatic for these objects. Suggest: "Haal … terug", "Geniet van …", "Surf sneller met …", "Beschik direct o…
    - Source: `Get speed, safety and privacy every time you browse.`
- `set-default-menu-message-split-layout-subtitle` — `browser/browser/newtab/asrouter.ftl` — firefoxview-cfr-body-v2, set-default-menu-message-row-layout-subtitle, set-default-menu-message-split-layout-subtitle ([other]), fxa-menu-message-sync-devices-secondary-text, fxa-menu-message-sync-devices-secondary-text2 — newtab/asrouter.ftl — "Get" rendered as "Ontvang" (= receive), not idiomatic for these objects. Suggest: "Haal … terug", "Geniet van …", "Surf sneller met …", "Beschik direct o…
    - Source: `{$sel_1 ->} [macos] Make it your default and keep it in your Dock. [other] Get faster browsing and automatic privacy protection.`
- `windows-10-eos-sync-callout-privacy-screen-2-subtitle` — `browser/browser/newtab/asrouter.ftl` — "data and privacy settings" became "data settings and privacy settings". Suggest: "…om uw gegevens en privacyinstellingen mee te nemen."
    - Source: `Backing up { -brand-shorter-name } makes it easy to bring your data and privacy settings with you.`
- `home-prefs-highlights-option-most-recent-download-srd` — `browser/browser/newtab/newtab.ftl` — home-prefs-highlights-option-most-recent-download, home-prefs-highlights-option-most-recent-download-srd — preferences/preferences.ftl, newtab/newtab.ftl — noun phrase rendered as a participle. Current: "Meest recent gedownload" → Suggest: "Meest recente download"
    - Source: `label: Most recent download`
    - Suggest: `"Meest recente download"`
- `newtab-nova-customization-callout-message` — `browser/browser/newtab/newtab.ftl` — "make the new Firefox feel more like yours" is rendered as "meer van u lijkt" (appears to be more yours), dropping the "feel" and creating an odd claim.
    - Current: `waardoor de nieuwe { -brand-product-name } meer van u lijkt`
    - Source: `Explore light or dark themes and wallpapers that make the new { -brand-product-name } feel more like yours.`
    - Suggest: `waardoor de nieuwe { -brand-product-name } meer als van uzelf aanvoelt`
    - The en-US says themes and wallpapers make the browser *feel* more like yours; the Dutch 'meer van u lijkt' means it seems to belong to you more, a different statement and ungrammatical-sounding without 'aanvoelt'.
- `newtab-section-following-button` — `browser/browser/newtab/newtab.ftl` — newtab-section-following-button, newtab-section-unfollow-button-label (.aria-label) — newtab/newtab.ftl — "Volgend" means next. Current: "Volgend" → Suggest: "Gevolgd" (matches newtab-section-mangage-topics-followed-topics)
    - Source: `Following`
- `newtab-section-unfollow-button-label` — `browser/browser/newtab/newtab.ftl` — newtab-section-following-button, newtab-section-unfollow-button-label (.aria-label) — newtab/newtab.ftl — "Volgend" means next. Current: "Volgend" → Suggest: "Gevolgd" (matches newtab-section-mangage-topics-followed-topics)
    - Source: `aria-label: Following: Unfollow { $topic }`
- `newtab-wallpaper-your-images-folder` — `browser/browser/newtab/newtab.ftl` — The accessible name drops the "Your images" folder label and turns one description into two categories of items.
    - Current: `aria-label: Uw opgeslagen afbeeldingen en achtergronden`
    - Source: `aria-label: Your images, wallpapers that you have saved`
    - Suggest: `aria-label: Uw afbeeldingen, achtergronden die u hebt opgeslagen`
    - en-US is "Your images, wallpapers that you have saved": the folder name "Your images" followed by an apposition. The Dutch reads as "your saved images and wallpapers", listing two separate things and losing the folder name a screen reader needs.
- `newtab-widget-message-copy` — `browser/browser/newtab/newtab.ftl` — "stretch breaks" became "long breaks". Suggest: "…tot pauzes om te bewegen"
    - Source: `From quick reminders to daily to-dos, focus sessions to stretch breaks — stay on task and on time.`
- `newtab-widget-timer-label-play` — `browser/browser/newtab/newtab.ftl` — timer control, not media playback. Current: "Afspelen" → Suggest: "Starten"
    - Source: `label: Play`
    - Suggest: `"Starten"`
- `newtab-widget-wrexhamafc-menu-view` — `browser/browser/newtab/newtab.ftl` — “View” is a noun per the developer comment but was translated as the verb “Weergeven”.
    - Current: `Weergeven`
    - Source: `View`
    - Suggest: `Weergave`
    - The developer comment says “View” is a noun meaning the view the widget shows; “Weergeven” is the infinitive “to show”, so the noun “Weergave” is required.
- `create-backup-screen-2-easy-label` — `browser/browser/newtab/onboarding.ftl` — create-backup-screen-2-easy-label, mr2022-onboarding-import-header — newtab/onboarding.ftl — "setup" is configuration, not software installation. Current: "Eenvoudige instellingen" / "Razendsnelle installatie" → Suggest: "Eenvoudig instellen" / "Razendsnel instellen"
    - Source: `Easy setup`
- `onboarding-refresh-tou-default-unchecked` — `browser/browser/newtab/onboarding.ftl` — "every time you browse" is rendered as "tijdens het navigeren", and "Keep" is dropped, turning the line into a claim rather than the retained-protection statement.
    - Current: `Altijd ingebouwde bescherming tijdens het navigeren`
    - Source: `Keep built-in protection every time you browse`
    - Suggest: `Behoud ingebouwde bescherming telkens wanneer u surft`
    - The source describes keeping built-in protection every time the user browses; the Dutch omits 'Keep' and uses 'navigeren' (navigating) instead of browsing.
- `onboarding-sign-up-description` — `browser/browser/newtab/onboarding.ftl` — "any device" weakened to "a device". Suggest: "…op een willekeurig apparaat…"
    - Source: `Sign up for an account and all of your important info — passwords, bookmarks, and more — will be securely stored and available when you sign in to any device.`
- `restored-from-backup-success-title` — `browser/browser/newtab/onboarding.ftl` — possessive dropped. Suggest: "We zijn terug! Uw { -brand-short-name }-gegevens zijn hersteld."
    - Source: `We’re back! Your { -brand-short-name } data has been restored.`
- `perm-fullscreen-exited` — `browser/browser/permissions.ftl` — “issued” is translated as “toegekend” (granted), not as making a request.
    - Current: `mogen niet worden toegekend terwijl`
    - Source: `Exited DOM fullscreen: permission requests should not be issued while in DOM fullscreen.`
    - Suggest: `mogen niet worden gedaan terwijl`
    - The en-US says permission requests should not be issued (made) while in DOM fullscreen. “Toegekend” means granted, so the Dutch describes a different action.
- `perm-fullscreen-prompt-canceled` — `browser/browser/permissions.ftl` — “issued” is translated as “toegekend” (granted), which reverses who acts: the page should not make requests, not have them granted.
    - Current: `mogen niet worden toegekend`
    - Source: `Canceled pending permission requests: permission requests should not be issued before entering DOM fullscreen.`
    - Suggest: `mogen niet worden gedaan`
    - The en-US says the page should not issue (make) permission requests before entering DOM fullscreen. “Toegekend” means the requests are granted, which is a different action.
- `policy-DisableRemoteImprovements` — `browser/browser/policies/policies-descriptions.ftl` — "changes" dropped. Suggest: "…wijzigingen aan prestaties, stabiliteit en functies toepast…"
    - Source: `Prevent { -brand-short-name } from applying performance, stability, and feature changes between updates.`
- `policy-DisableSecurityBypass` — `browser/browser/policies/policies-descriptions.ftl` — "security warnings" became "security settings". Suggest: "…bepaalde beveiligingswaarschuwingen omzeilt."
    - Source: `Prevent the user from bypassing certain security warnings.`
- `policy-GoToIntranetSiteForSingleWordEntryInAddressBar` — `browser/browser/policies/policies-descriptions.ftl` — "single word entries" read as "a few words". Suggest: "…bij invoer van één woord in de adresbalk."
    - Source: `Force direct intranet site navigation instead of searching when typing single word entries in the address bar.`
- `permissions-searchbox` — `browser/browser/preferences/permissions.ftl` — the box filters the website list. Current: "Website doorzoeken" → Suggest: "Websites zoeken"
    - Source: `placeholder: Search Website`
    - Suggest: `"Websites zoeken"`
- `permissions-site-notification-closed-delivery-label` — `browser/browser/preferences/permissions.ftl` — 'wordt gesloten' means 'is being closed' (the act of closing), not 'is closed' (the state).
    - Current: `wanneer { -brand-short-name } wordt gesloten`
    - Source: `label: Allow website notifications when { -brand-short-name } is closed`
    - Suggest: `wanneer { -brand-short-name } gesloten is`
    - The setting is about delivering notifications while the browser is closed, as the developer comment confirms. The passive 'wordt gesloten' describes the moment the browser is closed instead.
- `appearance-group2` — `browser/browser/preferences/preferences.ftl` — appearance-group2 (.label), preferences-web-appearance-header, web-appearance-group (.aria-label) — preferences/preferences.ftl — definite singular implies one specific site. Current: "Uiterlijk van de website" → Suggest: "Uiterlijk van websites"
    - Source: `description: Some websites change their colors to match your preferences. Choose your color scheme. label: Website appearance`
    - Suggest: `"Uiterlijk van websites"`
- `appearance-window-density-touch` — `browser/browser/preferences/preferences.ftl` — "and" became "such as". Current: "Grotere vensterelementen zoals klikdoelen" → Suggest: "Grotere vensterelementen en klikdoelen"
    - Source: `description: Larger window elements and click targets, optimized for touch screens label: Touch`
    - Suggest: `"Grotere vensterelementen en klikdoelen"`
- `home-prefs-highlights-option-most-recent-download` — `browser/browser/preferences/preferences.ftl` — home-prefs-highlights-option-most-recent-download, home-prefs-highlights-option-most-recent-download-srd — preferences/preferences.ftl, newtab/newtab.ftl — noun phrase rendered as a participle. Current: "Meest recent gedownload" → Suggest: "Meest recente download"
    - Source: `label: Most recent download`
    - Suggest: `"Meest recente download"`
- `pane-experimental-description4` — `browser/browser/preferences/preferences.ftl` — "evolving" became "in de groei"; the parallel -description3 uses "worden steeds beter".
    - Source: `Give our experimental features a try! They’re in development and evolving, which could impact how { -brand-short-name } works. We only receive data about your use of these features if you have <a data-l10n-name="data-co…`
- `permissions-header3` — `browser/browser/preferences/preferences.ftl` — en-US "Manage what websites can access…". Current: "Beheren welke websites kunnen benaderen, aansturen of starten." → Suggest: "Beheren wat websites kunnen benaderen, aansturen of starten."
    - Source: `description: Manage what websites can access, control, or trigger. label: Permissions`
    - Suggest: `"Beheren wat websites kunnen benaderen, aansturen of starten."`
- `preferences-etp-advanced-settings-group` — `browser/browser/preferences/preferences.ftl` — en-US "blocking most trackers automatically"; the qualifier is dropped. Suggest: "…waarbij de meeste trackers automatisch worden geblokkeerd"
    - Source: `description: Sites use trackers to follow you online and show creepy ads. { -brand-short-name } shields you as you browse, blocking most trackers automatically so you’re in control of your digital trail. label: Advanced…`
    - Suggest: `.description`
- `preferences-etp-level-standard` — `browser/browser/preferences/preferences.ftl` — the word is repeated, so the parenthesis conveys nothing. Current: "Standaard (standaard)" → Suggest: "Standaard (standaardinstelling)"
    - Source: `description: Strong, reliable protections that work smoothly with most websites. label: Standard (default)`
    - Suggest: `"Standaard`
- `web-appearance-group` — `browser/browser/preferences/preferences.ftl` — appearance-group2 (.label), preferences-web-appearance-header, web-appearance-group (.aria-label) — preferences/preferences.ftl — definite singular implies one specific site. Current: "Uiterlijk van de website" → Suggest: "Uiterlijk van websites"
    - Source: `aria-label: Website appearance`
    - Suggest: `"Uiterlijk van websites"`
- `report-broken-site-panel-reason-adblocker-moz-box-button` — `browser/browser/reportBrokenSite.ftl` — report-broken-site-panel-reason-adblocker2 (.label), report-broken-site-panel-reason-adblocker-moz-box-button (.label) — reportBrokenSite.ftl — missing determiner. Current: "Website vroeg om adblocker uit te schakelen" → Suggest: "…om de adblocker uit te schakelen"
    - Source: `label: Site asked to turn off ad blocker`
    - Suggest: `"…om de adblocker uit te schakelen"`
- `safeb-blocked-malware-page-error-desc-no-override-sumo` — `browser/browser/safebrowsing/blockedSite.ftl` — safeb-blocked-malware-page-short-desc, safeb-blocked-malware-page-error-desc-override-sumo, safeb-blocked-malware-page-error-desc-no-override-sumo — safebrowsing/blockedSite.ftl — kwaadwillend describes persons with ill intent, not software. Current: "kwaadwillende software" → Suggest: "kwaadaardige software"
    - Source: `<span data-l10n-name='sitename'>{ $sitename }</span> has been <a data-l10n-name='error_desc_link'>reported as containing malicious software</a>.`
    - Suggest: `"kwaadaardige software"`
- `safeb-blocked-malware-page-error-desc-override-sumo` — `browser/browser/safebrowsing/blockedSite.ftl` — safeb-blocked-malware-page-short-desc, safeb-blocked-malware-page-error-desc-override-sumo, safeb-blocked-malware-page-error-desc-no-override-sumo — safebrowsing/blockedSite.ftl — kwaadwillend describes persons with ill intent, not software. Current: "kwaadwillende software" → Suggest: "kwaadaardige software"
    - Source: `<span data-l10n-name='sitename'>{ $sitename }</span> has been <a data-l10n-name='error_desc_link'>reported as containing malicious software</a>. You can <a data-l10n-name='ignore_warning_link'>ignore the risk</a> and go…`
    - Suggest: `"kwaadaardige software"`
- `safeb-blocked-malware-page-short-desc` — `browser/browser/safebrowsing/blockedSite.ftl` — safeb-blocked-malware-page-short-desc, safeb-blocked-malware-page-error-desc-override-sumo, safeb-blocked-malware-page-error-desc-no-override-sumo — safebrowsing/blockedSite.ftl — kwaadwillend describes persons with ill intent, not software. Current: "kwaadwillende software" → Suggest: "kwaadaardige software"
    - Source: `{ -brand-short-name } blocked this page because it might attempt to install malicious software that may steal or delete personal information on your computer.`
    - Suggest: `"kwaadaardige software"`
- `sidebar-syncedtabs-context-copy-tab-group-links` — `browser/browser/sidebar.ftl` — “naar groep” (links to the group) is used where the source says links in the group.
    - Current: `Koppeling naar groep kopiëren`
    - Source: `label: {$linkCount ->} [1] Copy link in group [other] Copy { $linkCount } links in group`
    - Suggest: `Koppeling in groep kopiëren`
    - The en-US “Copy link in group” / “Copy { $linkCount } links in group” means copying the links that are in the tab group. “Koppeling(en) naar groep” reads as a link pointing to the group. The same wording appears in the other variants, which should become “{ $linkCount } koppelingen in groep kopiëren”.
- `webrtc-sharing-menu` — `browser/browser/webrtcIndicator.ftl` — subject and object swapped. en-US "Tabs sharing devices". Current: "Apparaten die tabbladen delen" → Suggest: "Tabbladen die apparaten delen"
    - Source: `accesskey: d label: Tabs sharing devices`
    - Suggest: `"Tabbladen die apparaten delen"`
- `options-page-subtitle` — `browser/installer/custom.ftl` — 'Choose setup options' is rendered as 'choose installation components'.
    - Current: `Installatieonderdelen kiezen`
    - Source: `Choose setup options`
    - Suggest: `Installatieopties kiezen`
    - The en-US subtitle is about choosing setup options on the Setup Type page (standard or custom). 'Installatieonderdelen' means installation components, which is a different thing.
- `accessibility-best-practices` — `devtools/client/accessibility.ftl` — Current: "Goede voorbeelden" → Suggest: "Best practices"
    - Source: `alt: Best Practices`
    - Suggest: `"Best practices"`
- `accessibility-text-label-issue-heading` — `devtools/client/accessibility.ftl` — accessibility-text-label-issue-heading, -heading-content — client/accessibility.ftl — HTML headings are koppen, not kopteksten. Suggest: "Koppen moeten worden gelabeld."
    - Source: `Headings must be labeled. <a>Learn more</a>`
    - Suggest: `-heading-content`
- `session-history-entry-info-button-title` — `devtools/client/application.ftl` — "data" dropped. Suggest: "Sessiegeschiedenisgegevens tonen"
    - Source: `title: Show session history data`
    - Suggest: `.title`
- `changes-inline-stylesheet-label` — `devtools/client/changes.ftl` — ‘Inline’ (meaning an inline stylesheet in a <style> element) is translated as ‘In het bericht’, which means ‘in the message’.
    - Current: `In het bericht`
    - Source: `Inline`
    - Suggest: `Inline`
    - The developer comment says this label replaces a stylesheet file name for changes made to an inline <style> element. ‘In het bericht’ means ‘in the message’, so it reads like an email or message context and doesn't mean an inline stylesheet. ‘Inline’ (or ‘Inline stijlblad’) gives the intended meaning.
- `perftools-presets-ml-description2` — `devtools/client/perftools.ftl` — perftools-presets-ml-description2, profiler-popup-presets-ml-description — client/perftools.ftl, browser/browser/appmenu.ftl — "machine learning" became "machine translation". Suggest: "…bugs in machinaal leren…"
    - Source: `Preset for investigating machine learning bugs in { -brand-shorter-name }.`
- `perftools-thread-compositor` — `devtools/client/perftools.ftl` — English word left mid-sentence. Current: "verschillende painted elementen" → Suggest: "verschillende getekende elementen"
    - Source: `title: Composites together different painted elements on the page`
    - Suggest: `"verschillende getekende elementen"`
- `perftools-thread-img-decoder` — `devtools/client/perftools.ftl` — decoding as decryption. Current: "Afbeeldingsontsleutelingsthreads" → Suggest: "Afbeeldingsdecoderingsthreads"
    - Source: `title: Image decoding threads`
    - Suggest: `"Afbeeldingsdecoderingsthreads"`
- `perftools-thread-jxl-img-decode` — `devtools/client/perftools.ftl` — "image decoding" is rendered as "afbeeldingsontsleuteling" (image decryption) instead of "afbeeldingsdecodering".
    - Current: `JPEG XL-afbeeldingsontsleutelingsthreads`
    - Source: `title: JPEG XL image decoding threads`
    - Suggest: `JPEG XL-afbeeldingsdecoderingsthreads`
    - "Ontsleuteling" means decryption, not decoding of an image format.
- `perftools-thread-timer` — `devtools/client/perftools.ftl` — subject/object swapped. en-US "The thread handling timers". Current: "De timers voor het afhandelen van threads…" → Suggest: "De thread die timers afhandelt…"
    - Source: `title: The thread handling timers (setTimeout, setInterval, nsITimer)`
    - Suggest: `"De thread die timers afhandelt…"`
- `styleeditor-pretty-print-button` — `devtools/client/styleeditor.ftl` — English left as an inverted noun phrase. Current: "Stylesheet Pretty Print" → Suggest: "Stijlblad opmaken"
    - Source: `title: Pretty print style sheet`
    - Suggest: `"Stijlblad opmaken"`
- `styleeditor-pretty-print-button-disabled` — `devtools/client/styleeditor.ftl` — styleeditor-pretty-print-button-disabled, -disabled-read-only — client/styleeditor.ftl — "pretty print" as mooi afdrukken (print nicely on paper). Suggest: "Kan alleen CSS-bestanden opmaken" / "Kan een alleen-lezen-stijlblad niet opmaken."
    - Source: `title: Can only pretty print CSS files`
    - Suggest: `-disabled-read-only`
- `options-enable-custom-formatters-label` — `devtools/client/toolbox-options.ftl` — options-enable-custom-formatters-label, options-enable-custom-formatters-tooltip — client/toolbox-options.ftl — formatters are functions, not elements. Current: "Aangepaste opmaakelementen" → Suggest: "Aangepaste formatters"
    - Source: `Enable custom formatters`
    - Suggest: `"Aangepaste formatters"`
- _…and 80 more; see `state/` for the full list._

### C. Grammar, agreement & spelling

- `restart-required-multiple-instances-answer` — `browser/browser/aboutRestartRequired.ftl` — "the open one" mistranslated as "de open versie", and "can be left on an older version" rendered as "op een oudere versie worden gehouden".
    - Current: `kan de open versie op een oudere versie worden gehouden`
    - Source: `If one profile or instance updates while another is still open, the open one can be left on an older version. Restarting keeps everything on the same version.`
    - Suggest: `kan het geopende exemplaar op een oudere versie blijven staan`
    - The en-US refers to the still-open profile/instance remaining on an older version, not to "the open version" being held on an older version; the Dutch sentence says "the open version ... on an older version", which is confused.
- `ai-window-learn-from-browsing-activity` — `browser/browser/aiFeatures.ftl` — "in de klassieke en Slimme Vensters" mixes a lone adjective with a plural brand term; en-US "in Classic and Smart Windows". Worth rewording.
    - Source: `label: Learn from browsing in Classic and { -smart-window-brand-name }`
    - Suggest: `.label`
- `aiwindow-ai-chat-grid-list-view` — `browser/browser/aiWindow.ftl` — "Modus wisselen: Lijstweergave" → lowercase (cf. -grid-view)
    - Source: `aria-label: Switch mode: List View tooltiptext: List View`
    - Suggest: `-grid-view`
- `smartwindow-tasks-notification-created-body` — `browser/browser/aiWindow.ftl` — The singular verb 'wordt' doesn't agree with the compound subject '{ $site } en … andere pagina'.
    - Current: `{ $site } en { $extraCount } andere pagina wordt nu gevolgd`
    - Source: `{$extraCount ->} [one] Now watching { $site } and { $extraCount } other page. You’ll get a notification like this one when there’s a match. [other] Now watching { $site } and { $extraCount } other pages. You’ll get a no…`
    - Suggest: `{ $site } en { $extraCount } andere pagina worden nu gevolgd`
    - Two subjects joined by 'en' need the plural verb 'worden' in Dutch, just as the [other] variant already has it.
- `aiwindow-manage-memories` — `browser/browser/aiWindowContent.ftl` — no hyphen between these two Dutch nouns. Current: "Herinnering-instellingen" → Suggest: "Herinneringsinstellingen"
    - Source: `label: Memory settings`
    - Suggest: `"Herinneringsinstellingen"`
- `smart-window-ungroup-success-summary` — `browser/browser/aiWindowContent.ftl` — smart-window-ungroup-success-summary, smart-window-ungrouped-row-label — aiWindowContent.ftl — "degroeperen" is not a Dutch verb. Current: "gedegroepeerd" → Suggest: "Groepering van { $count } tabbladen opgeheven" (cf. smart-window-grouped-and-ungrouped-label, which correctly uses "Groepering … ongedaan gemaakt")
    - Source: `{$count ->} [one] { $count } tab grouped, then ungrouped. [other] { $count } tabs grouped, then ungrouped.`
    - Suggest: `{ $count }`
- `smart-window-ungrouped-row-label` — `browser/browser/aiWindowContent.ftl` — smart-window-ungroup-success-summary, smart-window-ungrouped-row-label — aiWindowContent.ftl — "degroeperen" is not a Dutch verb. Current: "gedegroepeerd" → Suggest: "Groepering van { $count } tabbladen opgeheven" (cf. smart-window-grouped-and-ungrouped-label, which correctly uses "Groepering … ongedaan gemaakt")
    - Source: `{$count ->} [one] Ungrouped { $count } tab [other] Ungrouped { $count } tabs`
    - Suggest: `{ $count }`
- `fxa-menu-sync-status-off` — `browser/browser/appmenu.ftl` — fxa-menu-sync-status-on, fxa-menu-sync-status-off — appmenu.ftl — "Synchronisatie is Aan" / "is Uit" → lowercase
    - Source: `Sync is Off`
    - Suggest: `lowercase`
- `fxa-menu-sync-status-on` — `browser/browser/appmenu.ftl` — fxa-menu-sync-status-on, fxa-menu-sync-status-off — appmenu.ftl — "Synchronisatie is Aan" / "is Uit" → lowercase
    - Source: `Sync is On`
    - Suggest: `lowercase`
- `urlbar-result-explanation-last-visited-relative` — `browser/browser/browser.ftl` — $date is relative ("vandaag"). Current: "Uw laatste bezoek was op { $date }" → Suggest: drop "op" (keep it in …-last-visited-absolute)
    - Current: `{ $date }`
    - Source: `You last visited { $date }`
    - Suggest: `…-last-visited-absolute`
- `main-context-menu-back-without-shortcut` — `browser/browser/browserContext.ftl` — The separable compound verb 'teruggaan' is wrongly split into two words.
    - Current: `Een pagina terug gaan`
    - Source: `aria-label: Back tooltiptext: Go back one page`
    - Suggest: `Een pagina teruggaan`
    - The Woordenlijst spells 'teruggaan' as one word. Writing it as two words is a spelling error.
- `main-context-menu-forward-without-shortcut` — `browser/browser/browserContext.ftl` — The separable compound verb 'vooruitgaan' is wrongly split into two words.
    - Current: `Een pagina vooruit gaan`
    - Source: `aria-label: Forward tooltiptext: Go forward one page`
    - Suggest: `Een pagina vooruitgaan`
    - The Woordenlijst spells 'vooruitgaan' as one word. Writing it as two words is a spelling error.
- `main-context-menu-link-send-to-mobile` — `browser/browser/browserContext.ftl` — main-context-menu-send-to-mobile-2, main-context-menu-link-send-to-mobile — browserContext.ftl; fxviewtabrow-send-to-mobile — fxviewTabList.ftl; tab-context-send-to-mobile ([1] variant) — tabContextMenu.ftl — "Naar Mobiel verzenden" → "Naar mobiel verzenden"; note tab-context-send-to-mobile is inconsistent within itself (only the [1] variant capitalises).
    - Source: `accesskey: n label: Send Link to Mobile`
- `main-context-menu-send-to-mobile-2` — `browser/browser/browserContext.ftl` — main-context-menu-send-to-mobile-2, main-context-menu-link-send-to-mobile — browserContext.ftl; fxviewtabrow-send-to-mobile — fxviewTabList.ftl; tab-context-send-to-mobile ([1] variant) — tabContextMenu.ftl — "Naar Mobiel verzenden" → "Naar mobiel verzenden"; note tab-context-send-to-mobile is inconsistent within itself (only the [1] variant capitalises).
    - Source: `accesskey: n label: Send to Mobile`
- `navbar-tooltip-back-without-shortcut` — `browser/browser/browserContext.ftl` — The separable compound verb 'teruggaan' is wrongly split into two words.
    - Current: `Een pagina terug gaan`
    - Source: `value: Go back one page`
    - Suggest: `Een pagina teruggaan`
    - The Woordenlijst spells 'teruggaan' as one word. Writing it as two words is a spelling error.
- `navbar-tooltip-forward-without-shortcut` — `browser/browser/browserContext.ftl` — The separable compound verb 'vooruitgaan' is wrongly split into two words.
    - Current: `Een pagina vooruit gaan`
    - Source: `value: Go forward one page`
    - Suggest: `Een pagina vooruitgaan`
    - The Woordenlijst spells 'vooruitgaan' as one word. Writing it as two words is a spelling error.
- `contextual-manager-passwords-no-passwords-message` — `browser/browser/contextual-manager.ftl` — calque of "watch out for". Suggest: "…en we letten op datalekken en waarschuwen u als u wordt getroffen."
    - Source: `All passwords are encrypted and we’ll watch out for breaches and alerts if you’re affected.`
- `default-browser-guidance-notification-body-instruction-win10` — `browser/browser/defaultBrowserNotification.ftl` — defaultBrowserNotification.ftl — step sentences inconsistently capitalised after the colon, both between and within the two variants.
    - Source: `Step 1: Go to Settings > Default apps Step 2: Scroll down to “Web browser” Step 3: Select and choose { -brand-short-name }`
- `webext-quarantine-confirmation-line-2` — `browser/browser/extensionsUI.ftl` — missing second "te" in a coordinated infinitive. Suggest: "…te lezen en te wijzigen."
    - Source: `Allow this extension if you trust it to read and change your data on sites restricted by { -vendor-short-name }.`
- `fxviewtabrow-move-tab-end` — `browser/browser/fxviewTabList.ftl` — fxviewtabrow-move-tab-start, fxviewtabrow-move-tab-end — fxviewTabList.ftl — "Verplaatsen naar Start" / "naar Einde" → "naar begin" / "naar einde" (cf. move-to-start / move-to-end in tabContextMenu.ftl, and fxviewtabrow-move-tab-window)
    - Source: `(value): Move to End accesskey: E`
- `fxviewtabrow-move-tab-start` — `browser/browser/fxviewTabList.ftl` — fxviewtabrow-move-tab-start, fxviewtabrow-move-tab-end — fxviewTabList.ftl — "Verplaatsen naar Start" / "naar Einde" → "naar begin" / "naar einde" (cf. move-to-start / move-to-end in tabContextMenu.ftl, and fxviewtabrow-move-tab-window)
    - Source: `(value): Move to Start accesskey: S`
- `genai-settings-chat-claude-links` — `browser/browser/genai.ftl` — "gebruiksbeleid" lowercased while the two other document names in the same sentence are capitalised.
    - Source: `By choosing Anthropic Claude, you agree to the Anthropic <a data-l10n-name="link1">Consumer Terms of Service</a>, <a data-l10n-name="link2">Usage Policy</a>, and <a data-l10n-name="link3">Privacy Policy</a>.`
- `menu-tools-extensions-and-themes` — `browser/browser/menubar.ftl` — "Extensies en Thema's" → "Extensies en thema's". (See also S-2.)
    - Source: `accesskey: E label: Extensions and Themes`
    - Suggest: `"Extensies en thema's".`
- `mini-window-overlay-instructions` — `browser/browser/miniWindow.ftl` — The pronoun 'Hij' has the wrong gender: it refers to the neuter noun 'minivenster' (or 'gebied'), so it should be 'Het'.
    - Current: `Hij blijft tijdens het surfen bovenaan staan.`
    - Source: `Drag or click to select an area to move to a Mini Window. It’ll stay on top while you browse.`
    - Suggest: `Het blijft tijdens het surfen bovenaan staan.`
    - 'It' in the en-US means the Mini Window. 'Minivenster' is a neuter de/het noun ('het venster'), and so is 'gebied', so the pronoun must be 'het', not the common-gender 'hij'.
- `launch-on-login-infobar-final-message` — `browser/browser/newtab/asrouter.ftl` — launch-on-login-infobar-message, launch-on-login-infobar-final-message — newtab/asrouter.ftl — "telkens dat" is not standard Dutch. Suggest: "telkens wanneer" (as in launch-options-spotlight-title-launch-on-login)
    - Source: `<strong>Open { -brand-short-name } every time you restart your computer?</strong> To manage your Startup preferences, search “startup” in settings.`
- `launch-on-login-infobar-message` — `browser/browser/newtab/asrouter.ftl` — launch-on-login-infobar-message, launch-on-login-infobar-final-message — newtab/asrouter.ftl — "telkens dat" is not standard Dutch. Suggest: "telkens wanneer" (as in launch-options-spotlight-title-launch-on-login)
    - Source: `<strong>Open { -brand-short-name } every time you restart your computer?</strong> Now you can set { -brand-short-name } to open automatically when you restart your device.`
- `newtab-picture-widget-open-menu-button` — `browser/browser/newtab/newtab.ftl` — Wrong article/agreement in the compound: “Afbeelding van het dag-menu” should be “Afbeelding van de dag”.
    - Current: `Afbeelding van het dag-menu openen`
    - Source: `aria-label: Open picture of the day menu title: Open picture of the day menu`
    - Suggest: `Menu Afbeelding van de dag openen`
    - en-US “Open picture of the day menu”: the widget is “picture of the day” (afbeelding van de dag); “het dag” is ungrammatical and misparses the compound.
- `newtab-privacy-message-daily-cap` — `browser/browser/newtab/newtab.ftl` — newtab-privacy-message-info-5, newtab-privacy-message-daily-cap — newtab/newtab.ftl — plural subject with singular verb. Current: "…betekent…" → Suggest: "…betekenen…" (and -info-5: "across sites" → "op verschillende websites")
    - Source: `(100+ trackers blocked today.) Fewer trackers means more privacy.`
    - Suggest: `-info-5`
- `newtab-privacy-message-info-5` — `browser/browser/newtab/newtab.ftl` — newtab-privacy-message-info-5, newtab-privacy-message-daily-cap — newtab/newtab.ftl — plural subject with singular verb. Current: "…betekent…" → Suggest: "…betekenen…" (and -info-5: "across sites" → "op verschillende websites")
    - Source: `Blocked trackers means fewer companies can follow you across sites.`
    - Suggest: `-info-5`
- `newtab-privacy-message-promo-vpn-1` — `browser/browser/newtab/newtab.ftl` — newtab-privacy-message-promo-vpn-1, -vpn-2 — newtab/newtab.ftl — missing article. Suggest: "Schakel de ingebouwde VPN in…" (cf. -vpn-3)
    - Source: `Shopping on public Wi-Fi? Turn on built-in VPN for extra protection.`
    - Suggest: `-vpn-2`
- `newtab-privacy-message-streak` — `browser/browser/newtab/newtab.ftl` — newtab-privacy-message-streak ([one]) — newtab/newtab.ftl — "in a row" dropped, "inmiddels" added. Suggest: "U bent { $count } dag op rij beschermd."
    - Source: `{$count ->} [one] You’ve been protected { $count } day in a row. [other] You’ve been protected { $count } days in a row.`
    - Suggest: `[one]`
- `newtab-privacy-trackers-blocked-today` — `browser/browser/newtab/newtab.ftl` — newtab-privacy-trackers-blocked-today ([one]) — newtab/newtab.ftl — the singular variant uses the plural noun, so the distinction is lost. Current: "Trackers vandaag geblokkeerd" → Suggest: "Tracker vandaag geblokkeerd"
    - Source: `{$count ->} [one] Tracker blocked today [other] Trackers blocked today`
    - Suggest: `"Tracker vandaag geblokkeerd"`
- `newtab-wallpaper-suspension-bridge` — `browser/browser/newtab/newtab.ftl` — plural noun for a single image, and "full-suspension" mistranslated. Suggest: "Foto van een grijze hangbrug bij daglicht"
    - Source: `Grey full-suspension bridge photography during daytime`
- `places-forward-button` — `browser/browser/places.ftl` — Current: "Vooruit gaan" → Suggest: "Vooruitgaan" (cf. sibling "Teruggaan")
    - Source: `tooltiptext: Go forward`
    - Suggest: `"Vooruitgaan"`
- `places-view-sortby-name` — `browser/browser/places.ftl` — places-view-sortby-name, -url, -date, -visit-count, -date-added, -last-modified — places.ftl — "Sorteren op Naam / Locatie / Meest recente bezoek / Bezoekteller / Toegevoegd / Laatst gewijzigd" → lowercase after "op" (cf. places-sortby-name)
    - Source: `accesskey: N label: Sort by Name`
- `policy-Handlers` — `browser/browser/policies/policies-descriptions.ftl` — The compound is missing the linking 's': it should be 'toepassingshandlers'.
    - Current: `toepassinghandlers`
    - Source: `Configure default application handlers.`
    - Suggest: `toepassingshandlers`
    - Compounds built on 'toepassing' take the linking s in Dutch, as in 'toepassingsprogramma'.
- `policy-SkipTermsOfUse2` — `browser/browser/policies/policies-descriptions.ftl` — "(Ge)bruiksvoorwaarden" capitalised differently in its two sentences.
    - Source: `Do not display the Terms of Use and Privacy Notice upon startup. You represent that you accept and have the authority to accept the Terms of Use on behalf of all individuals to whom you provide access to this browser.`
- `connection-proxy-option-wpad` — `browser/browser/preferences/connection.ftl` — "…voor Automatische detectie van webproxy…" → lowercase "automatische"
    - Source: `accesskey: g label: Use system Web Proxy Auto-Discovery setting`
    - Suggest: `lowercase "automatische"`
- `browsing-media-control` — `browser/browser/preferences/preferences.ftl` — browsing-use-full-keyboard-navigation (.label), browsing-media-control (.label) — browser/browser/preferences/preferences.ftl — imperative among infinitive checkbox labels. Suggest: "De tab-toets gebruiken om…" / "Media beheren via toetsenbord…"
    - Source: `accesskey: v label: Control media via keyboard, headset, or virtual interface`
    - Suggest: `.label`
- `browsing-use-full-keyboard-navigation` — `browser/browser/preferences/preferences.ftl` — browsing-use-full-keyboard-navigation (.label), browsing-media-control (.label) — browser/browser/preferences/preferences.ftl — imperative among infinitive checkbox labels. Suggest: "De tab-toets gebruiken om…" / "Media beheren via toetsenbord…"
    - Source: `accesskey: t label: Use the tab key to move focus between form controls and links`
    - Suggest: `.label`
- `content-blocking-all-cross-site-cookies` — `browser/browser/preferences/preferences.ftl` — sitedata-option-block-cross-site-trackers, sitedata-option-block-cross-site-tracking-cookies, content-blocking-cross-site-cookies-in-all-windows2 vs sitedata-option-block-cross-site-cookies2, content-blocking-isolate-cross-site-cookies, content-blocking-all-cross-site-cookies — preferences/preferences.ftl — the same compound is hyphenated three different ways ("Cross-site-cookies", "Cross-site-tr…
    - Source: `All cross-site cookies`
- `content-blocking-cross-site-cookies-in-all-windows2` — `browser/browser/preferences/preferences.ftl` — sitedata-option-block-cross-site-trackers, sitedata-option-block-cross-site-tracking-cookies, content-blocking-cross-site-cookies-in-all-windows2 vs sitedata-option-block-cross-site-cookies2, content-blocking-isolate-cross-site-cookies, content-blocking-all-cross-site-cookies — preferences/preferences.ftl — the same compound is hyphenated three different ways ("Cross-site-cookies", "Cross-site-tr…
    - Source: `Cross-site cookies in all windows`
- `content-blocking-isolate-cross-site-cookies` — `browser/browser/preferences/preferences.ftl` — sitedata-option-block-cross-site-trackers, sitedata-option-block-cross-site-tracking-cookies, content-blocking-cross-site-cookies-in-all-windows2 vs sitedata-option-block-cross-site-cookies2, content-blocking-isolate-cross-site-cookies, content-blocking-all-cross-site-cookies — preferences/preferences.ftl — the same compound is hyphenated three different ways ("Cross-site-cookies", "Cross-site-tr…
    - Source: `Isolate cross-site cookies`
- `preferences-default-zoom-label` — `browser/browser/preferences/preferences.ftl` — preferences-default-zoom-label, preferences-default-zoom, preferences-default-zoom-select (.aria-label) — preferences/preferences.ftl — Current: "Standaard zoom" → Suggest: "Standaardzoom" (the warning strings already write it closed)
    - Source: `accesskey: z label: Default zoom`
    - Suggest: `"Standaardzoom"`
- `preferences-default-zoom-select` — `browser/browser/preferences/preferences.ftl` — preferences-default-zoom-label, preferences-default-zoom, preferences-default-zoom-select (.aria-label) — preferences/preferences.ftl — Current: "Standaard zoom" → Suggest: "Standaardzoom" (the warning strings already write it closed)
    - Source: `aria-label: Default zoom`
    - Suggest: `"Standaardzoom"`
- `preferences-doh-setting-default` — `browser/browser/preferences/preferences.ftl` — preferences-doh-setting-default (.label), preferences-doh-overview-default (.label) — preferences/preferences.ftl — Current: "Standaard bescherming" → Suggest: "Standaardbescherming"
    - Source: `accesskey: D label: Default Protection`
    - Suggest: `"Standaardbescherming"`
- `preferences-text-zoom-override-warning2` — `browser/browser/preferences/preferences.ftl` — the verb must close the subordinate clause. Current: "…en uw standaardzoom is niet 100%, geven…" → Suggest: "…en uw standaardzoom niet 100% is, geven…" (the older -warning is correct)
    - Source: `message: If “Zoom text only” is on and your default zoom isn’t 100%, some sites might not display content correctly.`
    - Suggest: `-warning`
- `sitedata-heading` — `browser/browser/preferences/preferences.ftl` — doubled conjunction. Suggest: "Uw cookies, geschiedenis, buffer, websitegegevens en meer beheren."
    - Source: `description: Manage your cookies, history, cache, website data, and more. label: Browsing data`
    - Suggest: `.description`
- `sitedata-option-block-cross-site-cookies2` — `browser/browser/preferences/preferences.ftl` — sitedata-option-block-cross-site-trackers, sitedata-option-block-cross-site-tracking-cookies, content-blocking-cross-site-cookies-in-all-windows2 vs sitedata-option-block-cross-site-cookies2, content-blocking-isolate-cross-site-cookies, content-blocking-all-cross-site-cookies — preferences/preferences.ftl — the same compound is hyphenated three different ways ("Cross-site-cookies", "Cross-site-tr…
    - Source: `label: Isolate cross-site cookies`
- `sitedata-option-block-cross-site-trackers` — `browser/browser/preferences/preferences.ftl` — sitedata-option-block-cross-site-trackers, sitedata-option-block-cross-site-tracking-cookies, content-blocking-cross-site-cookies-in-all-windows2 vs sitedata-option-block-cross-site-cookies2, content-blocking-isolate-cross-site-cookies, content-blocking-all-cross-site-cookies — preferences/preferences.ftl — the same compound is hyphenated three different ways ("Cross-site-cookies", "Cross-site-tr…
    - Source: `label: Cross-site trackers`
- `sitedata-option-block-cross-site-tracking-cookies` — `browser/browser/preferences/preferences.ftl` — sitedata-option-block-cross-site-trackers, sitedata-option-block-cross-site-tracking-cookies, content-blocking-cross-site-cookies-in-all-windows2 vs sitedata-option-block-cross-site-cookies2, content-blocking-isolate-cross-site-cookies, content-blocking-all-cross-site-cookies — preferences/preferences.ftl — the same compound is hyphenated three different ways ("Cross-site-cookies", "Cross-site-tr…
    - Source: `label: Cross-site tracking cookies`
- `sync-engine-addresses2` — `browser/browser/preferences/preferences.ftl` — Superfluous article “de” before the brand name.
    - Current: `die u in de { -brand-short-name } hebt opgeslagen`
    - Source: `accesskey: e label: Addresses tooltiptext: Addresses you’ve saved in { -brand-short-name }`
    - Suggest: `die u in { -brand-short-name } hebt opgeslagen`
    - Dutch does not use an article before the product name; the sibling tooltips use the brand without one, so “in de Firefox” is ungrammatical.
- `preonboarding-manage-and-read-header-v2` — `browser/browser/preonboarding.ftl` — "Gebruiksvoorwaarden en privacyverklaring" — "Privacyverklaring" is capitalised as a document title everywhere else in the file.
    - Source: `Read Terms of Use and Privacy Notice. Manage additional settings.`
- `present-avatar-alt` — `browser/browser/profiles.ftl` — nonstandard spelling. Current: "Kado" → Suggest: "Cadeau" (also check cadeau-avatar siblings for consistency)
    - Source: `alt: Present`
- `recently-closed-window-panel-tooltip` — `browser/browser/recentlyClosed.ftl` — the value renders as date and time, so "om" (which only introduces a clock time) is wrong. Suggest: "…, gesloten op { DATETIME(…) })"
    - Source: `{$tabCount ->} [0] { $winTitle } [one] { $winTitle } ({ $tabCount } tab, closed at { $closedAt }) [other] { $winTitle } ({ $tabCount } tabs, closed at { $closedAt })`
- `add-engine-suggest-url` — `browser/browser/search.ftl` — missing articles; add-engine-url2 in the same file has them. Suggest: "…met %s op de plaats van de zoekterm (optioneel)"
    - Source: `Suggestions URL with %s in place of search term (optional)`
- `protections-not-blocking-cookies-all` — `browser/browser/siteProtections.ftl` — protections-not-blocking-cookies-third-party (.title), protections-not-blocking-cookies-all (.title) — siteProtections.ftl — active phrasing where all "not blocking" siblings use the passive. Current: "Blokkeert cookies van derden niet" → Suggest: "Cookies van derden worden niet geblokkeerd" (cf. protections-not-blocking-fingerprinters, -cryptominers, -tracking-content, -social-media-trackers)
    - Source: `title: Not Blocking Cookies`
- `protections-not-blocking-cookies-third-party` — `browser/browser/siteProtections.ftl` — protections-not-blocking-cookies-third-party (.title), protections-not-blocking-cookies-all (.title) — siteProtections.ftl — active phrasing where all "not blocking" siblings use the passive. Current: "Blokkeert cookies van derden niet" → Suggest: "Cookies van derden worden niet geblokkeerd" (cf. protections-not-blocking-fingerprinters, -cryptominers, -tracking-content, -social-media-trackers)
    - Source: `title: Not Blocking Third-Party Cookies`
- `tab-context-separate-split-view` — `browser/browser/tabbrowser.ftl` — two verbs for the same "Separate" action in one file. Current: "Gesplitste weergave afzonderen" → Suggest: "Gesplitste weergave scheiden" (cf. split-view-menuitem-separate-tabs)
    - Source: `accesskey: t label: Separate Split View`
- `tabbrowser-manager-current-window-tab-group-collapsed` — `browser/browser/tabbrowser.ftl` — Wrong adjective inflection: 'Huidige venster' should be 'Huidig venster'.
    - Current: `Huidige venster`
    - Source: `aria-description: { $tabGroupName } — Collapsed Tab Group label: { $tabGroupName } tooltiptext: { $tabGroupName } — Current window`
    - Suggest: `Huidig venster`
    - 'Venster' is neuter (het venster). With no article in front, the adjective takes no -e, so it must be 'Huidig venster'. That is also how the sibling string tabbrowser-manager-current-window-tab-group-expanded renders it.
- _…and 47 more; see `state/` for the full list._

### D. Terminology, register & consistency

- `about-logins-import-report-row-description-no-change2` — `browser/browser/aboutLogins.ftl` — about-logins-import-report-row-description-no-change2, -modified2, about-logins-import-report-no-change2 — aboutLogins.ftl — "entry" rendered three ways in one file: "invoer" (= data input, wrong), "vermelding", "item".
    - Source: `Duplicate: Exact match of existing entry`
    - Suggest: `-modified2`
- `content-blocking-and-isolating-etp-warning-description-4` — `browser/browser/preferences/preferences.ftl` — preferences-etp-level-warning-message (.message), content-blocking-and-isolating-etp-warning-description-4 — preferences/preferences.ftl — the quoted "Fix site issues" reference appears in three forms and matches neither real label (content-blocking-baseline-exceptions-3 "Grote problemen met de website verhelpen", content-blocking-convenience-exceptions-3 "Kleine problemen met de website oplossen…
    - Source: `{ -brand-short-name } recommends using the “Fix site issues” settings to reduce broken site features and content. If a site seems broken, try turning off tracking protection for that site to load all content.`
    - Suggest: `.message`
- `preferences-etp-custom-control-group` — `browser/browser/preferences/preferences.ftl` — preferences-etp-level-custom (.description) vs preferences-etp-custom-control-group (.description) — "beschermingsmaatregelen" vs "beschermingsinstellingen" for the same en-US string.
    - Source: `description: Choose which protections to turn on or off. label: Tracking protection`
    - Suggest: `.description`
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — preferences-etp-level-warning-message (.message), content-blocking-and-isolating-etp-warning-description-4 — preferences/preferences.ftl — the quoted "Fix site issues" reference appears in three forms and matches neither real label (content-blocking-baseline-exceptions-3 "Grote problemen met de website verhelpen", content-blocking-convenience-exceptions-3 "Kleine problemen met de website oplossen…
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `.message`
- `related-settings-tabs-browsing-link` — `browser/browser/preferences/preferences.ftl` — points at a setting named "Browserindeling" (browser-layout-header2) but says "Browseropmaak aanpassen".
    - Source: `label: Customize browser layout`
    - Suggest: `.label`
- `security-privacy-issue-warning-safe-browsing` — `browser/browser/preferences/preferences.ftl` — English "scams" left untranslated; security-safe-browsing-warning uses "oplichting".
    - Source: `description: Your exposure to scams and malware from websites is increased. label: Dangerous and deceptive content is not blocked`
    - Suggest: `.description`
- `barbell-avatar-tooltip` — `browser/browser/profiles.ftl` — briefcase-avatar-tooltip, craft-avatar-tooltip, barbell-avatar-tooltip, video-game-controller-avatar-tooltip (.tooltiptext) — profiles.ftl — each tooltip names the avatar differently from its own -avatar / -avatar-alt pair ("Aktetas" vs "Werkmap", "Handwerk" vs "Knutselen", "Barbell" vs "Halter", "Gamecontroller" vs "Videogamecontroller").
    - Source: `tooltiptext: Apply barbell avatar`
- `briefcase-avatar-tooltip` — `browser/browser/profiles.ftl` — briefcase-avatar-tooltip, craft-avatar-tooltip, barbell-avatar-tooltip, video-game-controller-avatar-tooltip (.tooltiptext) — profiles.ftl — each tooltip names the avatar differently from its own -avatar / -avatar-alt pair ("Aktetas" vs "Werkmap", "Handwerk" vs "Knutselen", "Barbell" vs "Halter", "Gamecontroller" vs "Videogamecontroller").
    - Source: `tooltiptext: Apply briefcase avatar`
- `craft-avatar-tooltip` — `browser/browser/profiles.ftl` — briefcase-avatar-tooltip, craft-avatar-tooltip, barbell-avatar-tooltip, video-game-controller-avatar-tooltip (.tooltiptext) — profiles.ftl — each tooltip names the avatar differently from its own -avatar / -avatar-alt pair ("Aktetas" vs "Werkmap", "Handwerk" vs "Knutselen", "Barbell" vs "Halter", "Gamecontroller" vs "Videogamecontroller").
    - Source: `tooltiptext: Apply craft avatar`
- `protections-panel-cross-site-tracking-cookies` — `browser/browser/protectionsPanel.ftl` — "advertentiebureaus" (ad agencies) where the identical paragraph cookie-tab-content in protections.ftl says "adverteerders".
    - Source: `These cookies follow you from site to site to gather data about what you do online. They are set by third parties such as advertisers and analytics companies.`
- `un-refresh-button` — `browser/installer/custom.ftl` — The Refresh button uses 'verversen' while the rest of the refresh dialog says 'opfrissen'.
    - Current: `{ $BrandShortName } verversen`
    - Source: `(value): Refresh { $BrandShortName } accesskey: R`
    - Suggest: `{ $BrandShortName } opfrissen`
    - The same feature (Refresh Firefox) is called 'opfrissen' in un-refresh-page-title, un-refresh-page-explanation and warn-manually-close-app-refresh. 'Verversen' normally means reloading a page, so the button does not match the action named on the same page.
- `about-debugging-setup-usb-disabled` — `devtools/client/aboutdebugging.ftl` — about-debugging-setup-usb-disabled, about-debugging-setup-usb-step-enable-debug2, about-debugging-sidebar — "debugging" vs "foutopsporing" for the same concept in one file.
    - Source: `Enabling this will download and add the required Android USB debugging components to { -brand-shorter-name }.`
- `inspector-emulation-panel-reduced-motion-no-preference` — `devtools/client/inspector.ftl` — inspector-emulation-panel-reduced-motion-no-preference (.aria-label) — "verminderde bewegingsemulatie" vs "Beperkte-bewegingsemulatie" in -reduced-motion-reduce / -reduced-motion-none.
    - Source: `(value): No preference aria-label: Enable no preference for reduced motion emulation`
    - Suggest: `.aria-label`
- `network-menu-summary-transferred` — `devtools/client/netmonitor.ftl` — network-menu-summary-transferred vs network-menu-summary-tooltip-transferred — "overgebracht" vs "overgedragen".
    - Source: `{ $formattedContentSize } / { $formattedTransferredSize } transferred`
- `styleeditor-visibility-toggle-system` — `devtools/client/styleeditor.ftl` — styleeditor-visibility-toggle-system (.tooltiptext) — "Systeemstylesheets" while the file uses "stijlblad(en)".
    - Source: `tooltiptext: System style sheets can’t be disabled`
    - Suggest: `.tooltiptext`
- `options-show-user-agent-shadow-dom-tooltip` — `devtools/client/toolbox-options.ftl` — options-show-user-agent-shadow-dom-tooltip (.title) — "schaduw-DOM-elementen" while its own label keeps "Shadow DOM".
    - Source: `title: Turning this on will show Shadow DOM elements handled by the browser.`
    - Suggest: `.title`
- `css-compatibility-deprecated-supported-message` — `devtools/client/tooltips.ftl` — "W3C-normen" vs "W3C-standaarden" in all sibling css-compatibility- strings.
    - Source: `<strong>{ $property }</strong> is deprecated by W3C standards.`
- `inactive-css-no-size-containment-fix` — `devtools/client/tooltips.ftl` — inactive-css-no-size-containment-fix, inactive-css-not-for-internal-table-elements-fix, -except-table-cells-fix (and their -fix-1 variants) — "de property" vs "de eigenschap" in inactive-css-not-floated-fix, inactive-css-position-property-on-unpositioned-box-fix, inactive-css-border-image-fix.
    - Source: `Try setting its <strong>display</strong> property to something else than <strong>none</strong>, <strong>contents</strong>, <strong>table</strong>, or <strong>inline-table</strong> and make sure it’s not within a table o…`
- `inactive-css-not-for-internal-table-elements-fix` — `devtools/client/tooltips.ftl` — inactive-css-no-size-containment-fix, inactive-css-not-for-internal-table-elements-fix, -except-table-cells-fix (and their -fix-1 variants) — "de property" vs "de eigenschap" in inactive-css-not-floated-fix, inactive-css-position-property-on-unpositioned-box-fix, inactive-css-border-image-fix.
    - Source: `Try setting its <strong>display</strong> property to something else than <strong>table-cell</strong>, <strong>table-column</strong>, <strong>table-row</strong>, <strong>table-column-group</strong>, <strong>table-row-gro…`
- `inactive-css-not-grid-or-flex-container-or-multicol-container` — `devtools/client/tooltips.ftl` — inactive-css-not-grid-or-flex-container-or-multicol-container, inactive-css-only-non-grid-or-flex-item, inactive-css-not-inline-or-tablecell, flextype-dual, gridtype-dual — hyphenated "flex-container / grid-container / flex-items" vs the closed "flexcontainer / gridcontainer / flexitem" used in the neighbouring strings.
    - Source: `<strong>{ $property }</strong> has no effect on this element since it’s not a flex container, a grid container, or a multi-column container.`
- `inactive-css-only-non-grid-or-flex-item` — `devtools/client/tooltips.ftl` — inactive-css-not-grid-or-flex-container-or-multicol-container, inactive-css-only-non-grid-or-flex-item, inactive-css-not-inline-or-tablecell, flextype-dual, gridtype-dual — hyphenated "flex-container / grid-container / flex-items" vs the closed "flexcontainer / gridcontainer / flexitem" used in the neighbouring strings.
    - Source: `<strong>{ $property }</strong> has no effect because it cannot be used on grid or flex items.`
- `flextype-dual` — `devtools/shared/highlighters.ftl` — inactive-css-not-grid-or-flex-container-or-multicol-container, inactive-css-only-non-grid-or-flex-item, inactive-css-not-inline-or-tablecell, flextype-dual, gridtype-dual — hyphenated "flex-container / grid-container / flex-items" vs the closed "flexcontainer / gridcontainer / flexitem" used in the neighbouring strings.
    - Source: `Flex Container/Item`
- `gridtype-dual` — `devtools/shared/highlighters.ftl` — inactive-css-not-grid-or-flex-container-or-multicol-container, inactive-css-only-non-grid-or-flex-item, inactive-css-not-inline-or-tablecell, flextype-dual, gridtype-dual — hyphenated "flex-container / grid-container / flex-items" vs the closed "flexcontainer / gridcontainer / flexitem" used in the neighbouring strings.
    - Source: `Grid Container/Item`
- `csp-report-only-trusted-types-policy-violation` — `dom/dom/csp.ftl` — "Report-Only policy" is rendered as "Alleen-rapportagebeleid", while every sibling string uses "Report-Only-beleid".
    - Current: `(Alleen-rapportagebeleid)`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block creating a Trusted Types policy because it violates the following directive: “{ $directive }“`
    - Suggest: `(Report-Only-beleid)`
    - Report-Only is the CSP policy mode name and is kept as "Report-Only-beleid" in all the other strings in this file.
- `about-glean-adhoc-explanation2` — `toolkit/toolkit/about/aboutGlean.ftl` — about-glean-adhoc-note, about-glean-adhoc-explanation2 — "metrische …"/"metriek" vs "statistiek" throughout the file.
    - Source: `For more <i>ad hoc</i> testing, you can also determine the current value of a particular piece of instrumentation by opening a devtools console here on <code>about:glean</code> and using the <code>testGetValue()</code>…`
- `about-glean-adhoc-note` — `toolkit/toolkit/about/aboutGlean.ftl` — about-glean-adhoc-note, about-glean-adhoc-explanation2 — "metrische …"/"metriek" vs "statistiek" throughout the file.
    - Source: `Please note that you are using the Glean JS API by using the devtools console. This means the metric category and metric name are formatted in <code>camelCase</code> unlike in the Rust and C++ APIs.`
- `about-logging-current-log-file` — `toolkit/toolkit/about/aboutLogging.ftl` — "logboekbestand" vs "logbestand"; about-logging-set-log-modules uses "Logmodules" while the rest of the file uses "logboekmodules".
    - Source: `Current log file:`
- `about-logging-new-log-file` — `toolkit/toolkit/about/aboutLogging.ftl` — "logboekbestand" vs "logbestand"; about-logging-set-log-modules uses "Logmodules" while the rest of the file uses "logboekmodules".
    - Source: `New log file:`
- `about-networking-flags` — `toolkit/toolkit/about/aboutNetworking.ftl` — about-networking-flags vs url-classifier-debug- — see B.
    - Source: `Extra flags`
    - Suggest: `url-classifier-debug-`
- `about-pdf-feature-details-description` — `toolkit/toolkit/about/aboutPDF.ftl` — “outlines” (PDF document outline / bookmarks) translated as “contouren”, a graphical term.
    - Current: `Gebruik contouren, bijlagen en eigenschappen`
    - Source: `Use outlines, attachments, and properties to move through PDFs.`
    - Suggest: `Gebruik overzichten, bijlagen en eigenschappen`
    - In PDF viewers “outline” is the document structure/bookmark panel; “contouren” means visual outlines and is the wrong terminology.
- `about-reader-layout-header` — `toolkit/toolkit/about/aboutReader.ftl` — "Vormgeving" vs "opmaak" in about-reader-toolbar-text-layout-controls.
    - Source: `Layout`
- `about-reader-word-spacing-label` — `toolkit/toolkit/about/aboutReader.ftl` — "-spatiëring" vs "-afstand" in the sibling about-reader-character-spacing-label.
    - Source: `label: Word spacing`
    - Suggest: `.label`
- `about-telemetry-keyed-histogram-section` — `toolkit/toolkit/about/aboutTelemetry.ftl` — about-telemetry-keyed-histogram-section vs about-telemetry-keyed-scalar-section — "Sleutelhistogrammen" (= key histograms) vs untranslated "Keyed Scalars".
    - Source: `Keyed Histograms`
- `about-telemetry-keyed-scalar-section` — `toolkit/toolkit/about/aboutTelemetry.ftl` — about-telemetry-keyed-histogram-section vs about-telemetry-keyed-scalar-section — "Sleutelhistogrammen" (= key histograms) vs untranslated "Keyed Scalars".
    - Source: `Keyed Scalars`
- `third-party-blocking-requires-restart` — `toolkit/toolkit/about/aboutThirdParty.ftl` — "externe module" vs "module van derden" everywhere else in the file.
    - Source: `To block a third-party module, { -brand-short-name } must restart.`
- `about-webrtc-remote-send-ssrc` — `toolkit/toolkit/about/aboutWebrtc.ftl` — "Op afstand verzendende SSRC" vs "Extern" in about-webrtc-type-remote, about-webrtc-remote-candidate.
    - Source: `Remote Sending SSRC`
- `autofill-delete-payment-method-os-prompt-macos` — `toolkit/toolkit/formautofill/formAutofill.ftl` — "betalingsmethode" is inconsistent with "betalingsgegevens"/"Betaalmethode" used elsewhere for payment method information.
    - Current: `opgeslagen betalingsmethode verwijderen`
    - Source: `delete stored payment method information`
    - Suggest: `opgeslagen betalingsgegevens verwijderen`
    - The en-US "stored payment method information" is rendered as "opgeslagen betalingsgegevens" in the sibling Windows string; the macOS string uses a different term for the same concept.
- `webext-perms-header-required-perms` — `toolkit/toolkit/global/extensions.ftl` — webext-perms-header-required-perms, webext-perms-header-update-required-perms — see S-3.
    - Source: `Required permissions:`
- `cert-error-key-pinning-failure` — `toolkit/toolkit/neterror/certError.ftl` — "publieke sleutel" vs "openbare sleutel" everywhere else.
    - Source: `{ -brand-short-name } blocked your visit to this site because the certificate provided for { $hostname } uses a different public key than expected.`
- `fp-certerror-unknown-issuer-why-dangerous-body` — `toolkit/toolkit/neterror/certError.ftl` — "intermediaire certificaten" vs "tussencertificaten" in cert-error-trust-unknown-issuer, cert-error-path-len-constraint-invalid.
    - Source: `There’s an issue with the site’s certificate. It’s possible that a bad actor is trying to impersonate the site. Sites use certificates issued by a certificate authority to prove they’re really who they say they are. { -…`
- `psmerr-ssl2-disabled` — `toolkit/toolkit/neterror/nsserrors.ftl` — "pagina" where every other "site" in the file is "website".
    - Source: `Can’t connect securely because the site uses an older, insecure version of the SSL protocol.`
- `pdfjs-current-outline-item-button` — `toolkit/toolkit/pdfviewer/viewer.ftl` — pdfjs-current-outline-item-button (.title), pdfjs-current-outline-item-button-label — pdfviewer/viewer.ftl — "inhoudsopgave" vs "Documentoverzicht" in pdfjs-document-outline-button, pdfjs-views-manager-outlines-title1.
    - Source: `title: Find Current Outline Item`
    - Suggest: `.title`
- `pdfjs-current-outline-item-button-label` — `toolkit/toolkit/pdfviewer/viewer.ftl` — pdfjs-current-outline-item-button (.title), pdfjs-current-outline-item-button-label — pdfviewer/viewer.ftl — "inhoudsopgave" vs "Documentoverzicht" in pdfjs-document-outline-button, pdfjs-views-manager-outlines-title1.
    - Source: `Current Outline Item`
    - Suggest: `.title`
- `pdfjs-digital-signature-properties-sub-signatures` — `toolkit/toolkit/pdfviewer/viewer.ftl` — the "Sub-" prefix is lost and "ondertekening" is used where the file otherwise says "handtekening". Suggest: "Subhandtekening(en)".
    - Source: `{$count ->} [one] Sub-signature ({ $count }) [other] Sub-signatures ({ $count })`
- `pdfjs-editor-add-saved-signature-button` — `toolkit/toolkit/pdfviewer/viewer.ftl` — pdfjs-editor-signature-editor1 (.aria-description), pdfjs-editor-add-signature-container (.aria-label), pdfjs-editor-add-saved-signature-button (.title), pdfjs-editor-delete-signature-button1 (.title), pdfjs-editor-delete-signature-button-label1, pdfjs-editor-add-signature-dialog-label — pdfviewer/viewer.ftl — "ondertekening" (the act) where the file's own term is "handtekening" (the signature),…
    - Source: `title: Saved signature: { $description }`
    - Suggest: `.aria-description`
- `pdfjs-editor-add-signature-container` — `toolkit/toolkit/pdfviewer/viewer.ftl` — pdfjs-editor-signature-editor1 (.aria-description), pdfjs-editor-add-signature-container (.aria-label), pdfjs-editor-add-saved-signature-button (.title), pdfjs-editor-delete-signature-button1 (.title), pdfjs-editor-delete-signature-button-label1, pdfjs-editor-add-signature-dialog-label — pdfviewer/viewer.ftl — "ondertekening" (the act) where the file's own term is "handtekening" (the signature),…
    - Source: `aria-label: Signature controls and saved signatures`
    - Suggest: `.aria-description`
- `pdfjs-editor-add-signature-dialog-label` — `toolkit/toolkit/pdfviewer/viewer.ftl` — pdfjs-editor-signature-editor1 (.aria-description), pdfjs-editor-add-signature-container (.aria-label), pdfjs-editor-add-saved-signature-button (.title), pdfjs-editor-delete-signature-button1 (.title), pdfjs-editor-delete-signature-button-label1, pdfjs-editor-add-signature-dialog-label — pdfviewer/viewer.ftl — "ondertekening" (the act) where the file's own term is "handtekening" (the signature),…
    - Source: `This modal allows the user to create a signature to add to a PDF document. The user can edit the name (which also serves as the alt text), and optionally save the signature for repeated use.`
    - Suggest: `.aria-description`
- `pdfjs-editor-delete-signature-button-label1` — `toolkit/toolkit/pdfviewer/viewer.ftl` — pdfjs-editor-signature-editor1 (.aria-description), pdfjs-editor-add-signature-container (.aria-label), pdfjs-editor-add-saved-signature-button (.title), pdfjs-editor-delete-signature-button1 (.title), pdfjs-editor-delete-signature-button-label1, pdfjs-editor-add-signature-dialog-label — pdfviewer/viewer.ftl — "ondertekening" (the act) where the file's own term is "handtekening" (the signature),…
    - Source: `Remove saved signature`
    - Suggest: `.aria-description`
- `pdfjs-editor-delete-signature-button1` — `toolkit/toolkit/pdfviewer/viewer.ftl` — pdfjs-editor-signature-editor1 (.aria-description), pdfjs-editor-add-signature-container (.aria-label), pdfjs-editor-add-saved-signature-button (.title), pdfjs-editor-delete-signature-button1 (.title), pdfjs-editor-delete-signature-button-label1, pdfjs-editor-add-signature-dialog-label — pdfviewer/viewer.ftl — "ondertekening" (the act) where the file's own term is "handtekening" (the signature),…
    - Source: `title: Remove saved signature`
    - Suggest: `.aria-description`
- `pdfjs-editor-free-highlight-thickness-title` — `toolkit/toolkit/pdfviewer/viewer.ftl` — "accentuering" where the file uses "markeren/markering".
    - Source: `title: Change thickness when highlighting items other than text`
    - Suggest: `.title`
- `pdfjs-editor-signature-editor1` — `toolkit/toolkit/pdfviewer/viewer.ftl` — pdfjs-editor-signature-editor1 (.aria-description), pdfjs-editor-add-signature-container (.aria-label), pdfjs-editor-add-saved-signature-button (.title), pdfjs-editor-delete-signature-button1 (.title), pdfjs-editor-delete-signature-button-label1, pdfjs-editor-add-signature-dialog-label — pdfviewer/viewer.ftl — "ondertekening" (the act) where the file's own term is "handtekening" (the signature),…
    - Source: `aria-description: Signature editor: { $description }`
    - Suggest: `.aria-description`
- `pdfjs-free-text2` — `toolkit/toolkit/pdfviewer/viewer.ftl` — pdfjs-free-text2 (.default-content) vs pdfjs-editor-edit-comment-dialog-text-input (.placeholder) — "Start met typen…" vs "Begin met typen…" for the same en-US string.
    - Source: `aria-label: Text Editor default-content: Start typing…`
    - Suggest: `.default-content`
- `printui-paper-size-label` — `toolkit/toolkit/printing/printUI.ftl` — "Papierafmeting" vs "Papierformaat" in printui-error-invalid-margin and printDialogs.ftl.
    - Source: `Paper size`

### E. Typography, punctuation & spacing

- `about-processes-total-memory-size-no-change` — `toolkit/toolkit/about/aboutProcesses.ftl` — a space between the number and its unit in two of the three, none in the third. (The space is correct Dutch; the third should match.)
    - Source: `{ $total }{ $totalUnit }`

---

## 4. Appendix

### Dismissed by hand (7)

- `closed-browser-notifications-callout-title` — `browser/browser/featureCallout.ftl` — pontoon-rejected (2026-12-23): rejected in Pontoon without comment; reason unclear
- `link-preview-first-time-setup-message` — `browser/browser/genai.ftl` — pontoon-rejected (2026-12-23): rejected in Pontoon without comment; reason unclear
- `newtab-picture-header` — `browser/browser/newtab/newtab.ftl` — pontoon-rejected (2026-12-23): rejected in Pontoon without comment; reason unclear
- `newtab-picture-image-alt` — `browser/browser/newtab/newtab.ftl` — pontoon-rejected (2026-12-23): rejected in Pontoon without comment; reason unclear
- `newtab-sports-widget-match-aria-label-upcoming-suspended` — `browser/browser/newtab/newtab.ftl` — pontoon-rejected (2026-12-23): rejected in Pontoon without comment; reason unclear
- `origin-controls-toolbar-button-permission-needed` — `browser/browser/originControls.ftl` — pontoon-rejected (2026-12-23): rejected in Pontoon without comment; likely reason (inferred): The suggestion is identical to the original label and never changes the tooltip wording that the finding is about, so it fixed nothing.
- `policy-AllowedDomainsForApps` — `browser/browser/policies/policies-descriptions.ftl` — pontoon-rejected (2026-12-23): rejected in Pontoon without comment; reason unclear

_One line each in `locales/nl/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (40)

- `about-debugging-setup-usb-step-enable-debug2` — `devtools/client/aboutdebugging.ftl` — auto-suggest (2026-12-23, string 03ff6ece): This string already uses 'foutopsporing', the term used in most of the file; the only odd one out is about-debugging-setup-usb-disabled.
- `about-debugging-sidebar` — `devtools/client/aboutdebugging.ftl` — auto-suggest (2026-12-23, string 9891dd3c): This heading already uses 'Foutopsporing', the term used in most of the file; the only odd one out is about-debugging-setup-usb-disabled.
- `about-logging-set-log-file` — `toolkit/toolkit/about/aboutLogging.ftl` — auto-suggest (2026-12-23, string a258470d): unreliable finding: This string already uses 'logbestand', the term used by most of its siblings.
- `about-logins-import-report-no-change2` — `browser/browser/aboutLogins.ftl` — auto-suggest (2026-12-23, string 16a35942): unreliable finding: This string already uses 'vermelding' for 'entry'; the inconsistency the finding names lies in another string.
- `about-processes-total-memory-size-changed` — `toolkit/toolkit/about/aboutProcesses.ftl` — auto-suggest (2026-11-30, string 3afcab4c): This string already has the space between number and unit that the finding calls correct Dutch.
- `addon-permissions-managed-by-policy` — `toolkit/toolkit/about/aboutAddons.ftl` — auto-suggest (2026-12-23, string f15df424): unreliable finding: The finding only refers to 'S-3' and names no defect, and the translation reads correctly.
- `create-backup-screen-2-all-list-2` — `browser/browser/newtab/onboarding.ftl` — auto-suggest (2026-12-23, string 03c5f1f7): unreliable finding: 'betaalmethoden' and 'betalingsmethoden' are both standard Dutch; this is a stylistic choice.
- `create-backup-screen-2-easy-list-2` — `browser/browser/newtab/onboarding.ftl` — auto-suggest (2026-12-23, string 29eb7fd5): unreliable finding: 'betaalmethoden' and 'betalingsmethoden' are both standard Dutch; this is a stylistic choice.
- `customkeys-dev-inspector` — `browser/browser/customkeys.ftl` — auto-suggest (2026-12-23, string c1858463): unreliable finding: 'DOM- en stijlcontrole' is a valid rendering, and a single comparison does not show that a fixed tool name is required here.
- `download-utils-time-pair` — `toolkit/toolkit/downloads/downloadUtils.ftl` — auto-suggest (2026-11-30, string 1f101b9b): This string already has the space between number and unit that the finding calls correct Dutch.
- `firefoxview-opentabs-pinned-tab` — `browser/browser/firefoxView.ftl` — auto-suggest (2026-12-23, string c7d2ae60): unreliable finding: "Wisselen naar" is the normal Dutch for switching to a tab; the other strings cited are different contexts (language switching), so variation there is not clearly an error.
- `fx-backup-confirmation-screen-easy-setup-item-text-3` — `browser/browser/newtab/onboarding.ftl` — auto-suggest (2026-12-23, string 0228f2e8): unreliable finding: 'betaalmethoden' and 'betalingsmethoden' are both standard Dutch; this is a stylistic choice.
- `fx100-thank-you-subtitle` — `browser/browser/newtab/onboarding.ftl` — auto-suggest (2026-11-30, string b38e1731): unreliable finding: '100ste' and '100e' are both standard Dutch ordinal spellings; choosing one is stylistic.
- `fx100-upgrade-thank-you-body` — `browser/browser/newtab/onboarding.ftl` — auto-suggest (2026-11-30, string 0546ce59): unreliable finding: '100e' and '100ste' are both standard Dutch ordinal spellings; choosing one is stylistic.
- `inactive-css-not-inline-or-tablecell` — `devtools/client/tooltips.ftl` — auto-suggest (2026-12-23, string 3acb67a3): unreliable finding: This string contains no flex/grid compounds; "table-cell-element" keeps the CSS value "table-cell" literally, so the hyphenation is justified.
- `ip-protection-vpn-upgrade-link-1` — `browser/browser/ipProtection.ftl` — auto-suggest (2026-11-30, string 1d66bc85): The en-US description also ends with a period, so the Dutch period mirrors the source.
- `july-jam-body` — `browser/browser/newtab/asrouter.ftl` — auto-suggest (2026-11-30, string 85c07a1b): unreliable finding: Both '3.000' and '3000' are correct Dutch for four-digit numbers; harmonising is a stylistic choice.
- `menu-view-enter-full-screen` — `browser/browser/menubar.ftl` — auto-suggest (2026-12-23, string 97ee4071): unreliable finding: "Schermvullende weergave" is a correct label for this menu item; aligning it would need new wording and possibly a new access key, which is a stylistic choice.
- `mr2-onboarding-start-browsing-button-label` — `browser/browser/newtab/onboarding.ftl` — auto-suggest (2026-12-23, string a11307fc): unreliable finding: 'surfen' and 'browsen' are both common Dutch for browsing; the choice is stylistic.
- `mr2022-onboarding-live-language-switch-to` — `browser/browser/newtab/onboarding.ftl` — auto-suggest (2026-12-23, string d0ff4a6c): unreliable finding: 'Overschakelen naar' is a correct, common rendering of 'Switch to'; varied verbs across unrelated contexts are not a defect.
- `narrate-toggle-label` — `toolkit/toolkit/global/narrate.ftl` — auto-suggest (2026-12-23, string b33466bd): unreliable finding: 'Hardop lezen' is a correct rendering of 'Read aloud'; the header wording cannot be verified here and the change is stylistic.
- `network-menu-summary-tooltip-transferred` — `devtools/client/netmonitor.ftl` — auto-suggest (2026-12-23, string 0158f288): "overgedragen" is the appropriate term; the inconsistency is resolved by changing "overgebracht" in network-menu-summary-transferred instead.
- `newtab-custom-weather-toggle` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-11-30, string 598d61ad): The Dutch description has no final period, matching en-US.
- `newtab-menu-section-unfollow-topic` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-12-23, string 37f4a471): unreliable finding: "Ontvolgen" is an accepted Dutch word, and the short form suits a button; it is not clearly an error.
- `newtab-section-unfollow-button` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-12-23, string 37f4a471): unreliable finding: "Ontvolgen" is an accepted Dutch word, and the short form suits a button; it is not clearly an error.
- `newtab-topsites-hover-card-header` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-12-23, string c4515597): unreliable finding: 'Meldingen' is the standard Dutch Firefox term for notifications; any inconsistency lies in the other string, not this one.
- `newtab-weather-opt-in-headline` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-12-23, string 466de273): unreliable finding: 'weersvoorspelling' and 'weersverwachting' are both correct Dutch; choosing one is stylistic.
- `newtab-widget-message-focus-forecasts-title` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-12-23, string 6496c49b): unreliable finding: 'weersvoorspellingen' is correct Dutch; preferring 'weersverwachting' is stylistic.
- `newtab-widget-timer-decrease-min` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-12-23, string d05ee81e): unreliable finding: 'Met 1 minuut verminderen' is understandable and correct; 'verkorten' would be a stylistic preference.
- `onboarding-genai-sidebar-secondary-button` — `browser/browser/newtab/onboarding.ftl` — auto-suggest (2026-12-23, string a11307fc): unreliable finding: "Beginnen met surfen" is idiomatic Dutch and the other onboarding string cited appears to use the same wording; choosing surfen vs browsen is a stylistic preference.
- `pdfjs-editor-edit-comment-dialog-text-input` — `toolkit/toolkit/pdfviewer/viewer.ftl` — auto-suggest (2026-12-23, string 0b6ba348): "Begin met typen…" is correct idiomatic Dutch; the inconsistency is resolved by aligning pdfjs-free-text2 to this wording.
- `policy-PDFjs` — `browser/browser/policies/policies-descriptions.ftl` — auto-suggest (2026-12-23, string 3b62e985): "PDF-lezer" is kept as the term here; the inconsistency is resolved by aligning policy-DisableBuiltinPDFViewer to it.
- `popup-trigger-redirect-menuitem` — `browser/browser/browser.ftl` — auto-suggest (2026-11-30, string 8acef860): Curly single quotes ‘…’ are the nl tree's majority quote convention (839 vs 9 curly-double), so this is not a defect.
- `preferences-etp-level-custom` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-12-23, string c630b84a): unreliable finding: This string's wording is kept; the inconsistency is resolved by aligning preferences-etp-custom-control-group to it.
- `restored-from-backup-success-no-checklist-subtitle` — `browser/browser/newtab/onboarding.ftl` — auto-suggest (2026-12-23, string 1c4038f4): unreliable finding: "back-ups" is standard Dutch for backups, and nothing shown establishes "reservekopie" as the mandated term for this feature.
- `spotlight-peace-mind-body` — `browser/browser/newtab/asrouter.ftl` — auto-suggest (2026-11-30, string f8326fc6): unreliable finding: Both '3000' and '3.000' are correct Dutch for four-digit numbers; harmonising is a stylistic choice.
- `turn-on-scheduled-backups-error-default-dir-denied` — `browser/browser/backupSettings.ftl` — auto-suggest (2026-12-23, string f5cad935): unreliable finding: 'back-upmap' is standard Dutch, and the claim that the file otherwise uses 'reservekopie' has no supporting evidence.
- `urlbar-result-action-switch-to-tabgroup` — `browser/browser/browser.ftl` — auto-suggest (2026-12-23, string df5d89ea): unreliable finding: 'Omschakelen naar' is correct Dutch; making one verb consistent across unrelated features is a style choice.
- `video-game-controller-avatar-tooltip` — `browser/browser/profiles.ftl` — auto-suggest (2026-12-23, string 54556974): unreliable finding: 'Gamecontroller' is a normal short form of 'videogamecontroller' and names the same object, so the difference is stylistic.
- `webext-perms-header-update-required-perms` — `toolkit/toolkit/global/extensions.ftl` — auto-suggest (2026-12-23, string e6163bce): unreliable finding: The finding only points to another note (S-3) and names no defect; the translation is a correct rendering of the source.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/nl/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (33)

- `about-logins-import-dialog-items-no-change2` — `browser/browser/aboutLogins.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `genai-settings-chat-gemini-links` — `browser/browser/genai.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `menu-help-share-ideas` — `browser/browser/menubar.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `cfr-doorhanger-milestone-heading2` — `browser/browser/newtab/asrouter.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `inactive-css-not-grid-or-flex-container-or-multicol-container-fix` — `devtools/client/tooltips.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `inactive-css-not-grid-or-flex-container-or-multicol-container-fix` — `devtools/client/tooltips.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `inactive-css-ruby-element-fix` — `devtools/client/tooltips.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `inactive-css-ruby-element-fix` — `devtools/client/tooltips.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `inactive-css-ruby-element-fix-1` — `devtools/client/tooltips.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `webconsole-commands-usage-block` — `devtools/shared/webconsole-commands.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `addon-install-error-incorrect-hash` — `browser/browser/addonNotifications.ftl` — raised by `legacy`, withdrawn 2026-08-20
- `addon-local-install-error-incorrect-hash` — `browser/browser/addonNotifications.ftl` — raised by `legacy`, withdrawn 2026-08-20
- `smart-window-opened-tabs-summary-group` — `browser/browser/aiWindowContent.ftl` — raised by `legacy`, withdrawn 2026-08-20
- `smart-window-switched-tab-summary` — `browser/browser/aiWindowContent.ftl` — raised by `legacy`, withdrawn 2026-08-20
- `onboarding-aw-finish-setup-button` — `browser/browser/browser.ftl` — raised by `legacy`, withdrawn 2026-08-20
- `firefoxview-closed-tabs-dismiss-tab` — `browser/browser/firefoxView.ftl` — raised by `legacy`, withdrawn 2026-08-20
- `fxviewtabrow-dismiss-tab-button` — `browser/browser/fxviewTabList.ftl` — raised by `legacy`, withdrawn 2026-08-20
- `newtab-search-box-handoff-input` — `browser/browser/newtab/newtab.ftl` — raised by `legacy`, withdrawn 2026-08-20
- `newtab-search-box-handoff-text` — `browser/browser/newtab/newtab.ftl` — raised by `legacy`, withdrawn 2026-08-20
- `newtab-section-unblock-topic` — `browser/browser/newtab/newtab.ftl` — raised by `legacy`, withdrawn 2026-08-20

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (176)

- `smartwindow-tasks-form-error-max-urls` — `browser/browser/aiWindow.ftl` — fixed 2026-12-28
- `smartwindow-tasks-notification-match-body` — `browser/browser/aiWindow.ftl` — fixed 2026-12-28
- `smartwindow-group-tabs-empty` — `browser/browser/autoTabGrouping.ftl` — fixed 2026-12-28
- `main-context-menu-open-link-new-private-window-2` — `browser/browser/browserContext.ftl` — fixed 2026-12-28
- `ipprotection-summer-promo-offramp-default-browser-incentive-description` — `browser/browser/ipProtection.ftl` — fixed 2026-12-28
- `menu-application-show-all` — `browser/browser/menubar.ftl` — fixed 2026-12-28
- `newtab-sports-widget-suspended` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-28
- `places-untag-bookmark` — `browser/browser/places.ftl` — fixed 2026-12-28
- `policy-AutoLaunchProtocolsFromOrigins` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-28
- `policy-DisableBuiltinPDFViewer` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-28
- `policy-DisableProfileRefresh2` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-28
- `permissions-exceptions-popup-window3` — `browser/browser/preferences/permissions.ftl` — fixed 2026-12-28
- `preferences-doh-enabled-detailed-desc-1` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-28
- `preferences-doh-overview-custom` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-28
- `preferences-doh-overview-default` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-28
- `preferences-doh-overview-default` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-28
- `preferences-doh-radio-custom` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-28
- `certificate-viewer-directory-name` — `toolkit/toolkit/about/certviewer.ftl` — fixed 2026-12-21
- `urlbar-menuitem-paste-and-go` — `browser/browser/browser.ftl` — fixed 2026-12-14
- `newtab-custom-web-notifications-toggle` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-07
- `ipprotection-locations-subview-promo` — `browser/browser/ipProtection.ftl` — fixed 2026-12-02
- `ipprotection-locations-subview-promo` — `browser/browser/ipProtection.ftl` — fixed 2026-12-02
- `create-backup-screen-1-title` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-02
- `mr2022-onboarding-no-mobile-download-cta-text` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-02
- `preferences-doh-radio-default` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-02
- `preferences-doh-radio-default` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-02
- `preferences-doh-radio-off` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-02
- `download-ui-confirm-quit-title` — `toolkit/toolkit/downloads/downloadUI.ftl` — fixed 2026-12-02
- `fp-certerror-not-yet-valid-why-dangerous-body` — `toolkit/toolkit/neterror/certError.ftl` — fixed 2026-12-02
- `ipprotection-message-bandwidth-warning` — `browser/browser/ipProtection.ftl` — fixed 2026-11-23
- `pippki-failed-pw-change` — `security/manager/security/pippki/pippki.ftl` — fixed 2026-11-23
- `pippki-incorrect-pw` — `security/manager/security/pippki/pippki.ftl` — fixed 2026-11-23
- `pippki-pw-change2empty-in-fips-mode` — `security/manager/security/pippki/pippki.ftl` — fixed 2026-11-23
- `pippki-pw-erased-ok` — `security/manager/security/pippki/pippki.ftl` — fixed 2026-11-23
- `pippki-pw-not-wanted` — `security/manager/security/pippki/pippki.ftl` — fixed 2026-11-23
- `addon-badge-line4` — `toolkit/toolkit/about/aboutAddons.ftl` — fixed 2026-11-23
- `restart-required-single-instance-answer-2` — `browser/browser/aboutRestartRequired.ftl` — fixed 2026-11-09
- `genai-more-actions-all-off-notice` — `browser/browser/genai.ftl` — fixed 2026-11-09
- `policy-DisableThirdPartyModuleBlocking` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-11-05
- `policy-Handlers` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-11-05
