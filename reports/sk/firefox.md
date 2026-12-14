# Firefox l10n QA — sk

| | |
|---|---|
| **Generated** | 2026-12-14 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `292f03ca723b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `a5f12639758c` |
| **Previous run** | 2026-12-07 @ `a2dc8d6e821d` |
| **Mode** | incremental |
| **Strings reviewed this run** | 769 of 18,236 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for sk: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (30)

- `sidebar-syncedtabs-context-copy-tab-group-links` — `browser/browser/sidebar.ftl` — The singular variants say "copy link into the group" instead of "copy the link in the group".
    - Current: `Kopírovať odkaz do skupiny`
    - Source: `label: {$linkCount ->} [1] Copy link in group [other] Copy { $linkCount } links in group`
    - Suggest: `Kopírovať odkaz v skupine`
    - The en-US "Copy link in group" copies the link that belongs to the tab group. "do skupiny" means "into the group", which describes the opposite direction. The few/other variants correctly use "v skupine".
- `a11y-android-role-whitespace` — `dom/dom/accessible.ftl` — The role name "white space" is translated as "pevná medzera", which means a non-breaking space.
    - Current: `pevná medzera`
    - Source: `white space`
    - Suggest: `prázdne miesto`
    - The en-US role means generic white space. "Pevná medzera" means a non-breaking space, a specific typographic character, so screen readers would announce the wrong concept.
- `a11y-android-role-flatequation` — `dom/dom/accessible.ftl` — "Flat equation" is translated as "monotónna rovnica" (monotonous/monotonic equation).
    - Current: `monotónna rovnica`
    - Source: `flat equation`
    - Suggest: `lineárna rovnica`
    - Here "flat" means an equation written on one line, without nesting. "Monotónna" means monotonous or monotonic, which is a different meaning, so screen-reader users hear the wrong role name.
- `neterror-short-desc-redirect-loop` — `toolkit/toolkit/neterror/netError.ftl` — "Exceeded" is translated as "vypršal" (expired), which is the wrong word for a limit.
    - Current: `Limit počtu presmerovaní pre túto adresu URL vypršal`
    - Source: `Redirection limit for this URL exceeded. Unable to load the requested page. This may be caused by cookies that are blocked.`
    - Suggest: `Limit počtu presmerovaní pre túto adresu URL bol prekročený`
    - The source says the redirect limit was exceeded. "Vypršal" means expired, which doesn't fit with a count limit. "Bol prekročený" is the correct wording.
- `neterror-short-desc-malware-blocked` — `toolkit/toolkit/neterror/netError.ftl` — "Attack site" is translated as "podvodná" (deceptive), the same wording as the deceptive-site warning.
    - Current: `bola označená ako podvodná`
    - Source: `The site at { $hostname } has been reported as an attack site and has been blocked based on your security preferences.`
    - Suggest: `bola nahlásená ako útočná stránka`
    - The en-US says the site was reported as an attack (malware) site. "Podvodná" means deceptive or fraudulent, which is the separate phishing category used in neterror-short-desc-deceptive-blocked. As a result the two warnings read identically.
- `neterror-short-desc-unsafe-content-type` — `toolkit/toolkit/neterror/netError.ftl` — "A file type that may not be safe to open" is translated as "an archive file".
    - Current: `sa nachádza v archívnom súbore`
    - Source: `The page you are trying to view cannot be shown because it is contained in a file type that may not be safe to open. Please contact the website owners to inform them of this problem.`
    - Suggest: `sa nachádza v type súboru`
    - The en-US refers to a file type that may be unsafe, not specifically to an archive file. "Archívny súbor" adds a meaning the source does not have.
- `memory-toolbar-view-census` — `devtools/client/memory.ftl` — The Aggregate view name is translated as the verb "Agregovať" (to aggregate) instead of a name for the view.
    - Current: `Agregovať`
    - Source: `(value): Aggregate title: View a summary of the snapshot’s contents by aggregating objects into groups`
    - Suggest: `Agregované`
    - The developer comment says this is the name of one of the views (Tree Map, Aggregate, Dominators) offered in a selector. The verb form turns the view name into an action.
- `memory-toolbar-view-dominators` — `devtools/client/memory.ftl` — "Surface" (a verb meaning show) is translated as the adverb "povrchovo" (superficially).
    - Current: `povrchovo najväčšie štruktúry`
    - Source: `(value): Dominators title: View the dominator tree and surface the largest structures in the snapshot`
    - Suggest: `zobrazí najväčšie štruktúry`
    - The en-US means the view brings the largest structures to the top. The sk says "superficially largest structures", which makes no sense.
- `memory-toolbar-record-call-stacks` — `devtools/client/memory.ftl` — "Record call stacks" is translated as "record allocations on the stack".
    - Current: `Zaznamenávať alokácie na zásobníku`
    - Source: `Record call stacks`
    - Suggest: `Zaznamenávať zásobníky volaní`
    - The source is about recording the call stack at the moment an object is allocated. "alokácie na zásobníku" means stack allocations, which is a different concept.
- `memory-diffing-prompt-select-comparison` — `devtools/client/memory.ftl` — Wrong preposition "zo" (from) instead of "so" (with) for comparing with the baseline.
    - Current: `zo základným`
    - Source: `Select the snapshot to compare to the baseline`
    - Suggest: `so základným`
    - "porovnať s(o) niečím" requires the instrumental preposition "so"; "zo" takes the genitive and means "from", making the phrase ungrammatical.
- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — Translation says "Saving census…" while source says "Generating aggregate report…".
    - Current: `Ukladanie súpisu…`
    - Source: `Generating aggregate report…`
    - Suggest: `Generovanie súhrnnej správy…`
    - The en-US was changed to "Generating aggregate report…"; the Slovak still describes saving a census, which is a different action.
- `memory-label-display-type` — `devtools/client/memory.ftl` — "broad categories" rendered as "rozšírenej kategórie" (extended/widespread category).
    - Current: `rozšírenej kategórie`
    - Source: `title: Label objects by the broad categories they fit in`
    - Suggest: `všeobecnej kategórie`
    - "Broad" here means general/coarse; "rozšírená" means extended or widespread, which does not convey the meaning.
- `memory-heap-field-bytes` — `devtools/client/memory.ftl` — Wrong number: "s výnimkou podskupiny" should be the plural genitive "podskupín".
    - Current: `s výnimkou podskupiny`
    - Source: `(value): Bytes title: The number of bytes taken up by this group, excluding subgroups`
    - Suggest: `s výnimkou podskupín`
    - en-US says "excluding subgroups", which is plural. The sibling strings use "podskupín" correctly.
- `memory-heap-field-name` — `devtools/client/memory.ftl` — Column label "Group" is translated as "Názov" ("Name").
    - Current: `Názov`
    - Source: `(value): Group title: The name of this group`
    - Suggest: `Skupina`
    - en-US header is "Group". "Názov" means "Name", which is a different label.
- `memory-dominator-tree-field-label` — `devtools/client/memory.ftl` — Column label "Dominator" is translated as "Označenie" ("Label").
    - Current: `Označenie`
    - Source: `(value): Dominator title: The label for an object in memory`
    - Suggest: `Dominátor`
    - en-US header is "Dominator". "Označenie" means "Label", probably left over from an older English label. Other strings already use "dominátor".
- `restart-required-single-instance-answer-2` — `browser/browser/aboutRestartRequired.ftl` — The reflexive “sa aktualizuje” followed by an object makes the clause ungrammatical, and the second sentence has mismatched clauses.
    - Current: `keď sa váš operačný systém aktualizuje { -brand-short-name }. Reštartovanie udrží { -brand-short-name } v bezpečí a bude fungovať normálne.`
    - Source: `This can happen during a long browsing session, or when your operating system updates { -brand-short-name }. Restarting keeps { -brand-short-name } secure and working normally.`
    - Suggest: `keď váš operačný systém aktualizuje { -brand-short-name }. Reštartovanie zaistí, že { -brand-short-name } zostane v bezpečí a bude fungovať normálne.`
    - The source means the OS updates Firefox. With “sa”, the verb reads as the OS updating itself, but it still takes { -brand-short-name } as an object, which is ungrammatical. In the second sentence, “bude fungovať” has no proper subject after “udrží … v bezpečí”.
- `fxa-signout-dialog-body-aiwindow` — `browser/browser/aiWindow.ftl` — “Open { -smart-window-brand-name }” (meaning any Smart Windows that are open) became “by opening Smart Window”, and the verb has no clear subject.
    - Current: `Otvorením { -smart-window-brand-name } sa prepnú na klasické okná.`
    - Source: `Synced data will remain in your account. Open { -smart-window-brand-name } will switch to Classic Windows.`
    - Suggest: `Otvorené okná { -smart-window-brand-name } sa prepnú na klasické okná.`
    - The source says that Smart Windows that are currently open will switch to Classic Windows when the user signs out. The translation instead says that opening a Smart Window causes some unstated things to switch.
- `other-backup-files-founds` — `browser/browser/backupSettings.ftl` — Singular variant uses the plural noun "súbory" with singular verb and adjective.
    - Current: `bol nájdený { $numberOfOtherBackupsFound } ďalší súbory zálohy`
    - Source: `{$numberOfOtherBackupsFound ->} [one] <b>Note:</b> { $numberOfOtherBackupsFound } other backup file found [other] <b>Note:</b> { $numberOfOtherBackupsFound } other backup files found`
    - Suggest: `bol nájdený { $numberOfOtherBackupsFound } ďalší súbor zálohy`
    - In the [one] variant, "bol nájdený … ďalší" is singular but "súbory" is plural. The noun does not agree, and the source says "1 other backup file".
- `popup-warning-exceeded-with-redirect-message` — `browser/browser/browser.ftl` — The [one] variant leaves out "viac ako" (more than), so it states the wrong number of blocked pop-ups.
    - Current: `[one] { -brand-short-name } zabránil tejto stránke v otvorení { $popupCount } vyskakovacieho okna a presmerovania.`
    - Source: `{$popupCount ->} [other] { -brand-short-name } prevented this site from opening more than { $popupCount } pop-up windows and redirecting.`
    - Suggest: `[one] { -brand-short-name } zabránil tejto stránke v otvorení viac ako { $popupCount } vyskakovacieho okna a presmerovania.`
    - The source says the site was prevented from opening "more than { $popupCount }" pop-ups. The [few] and [other] variants keep "viac ako", but the [one] variant drops it and says exactly that many.
- `ipprotection-summer-promo-offramp-generic-description-default-browser-users-no-upgrade` — `browser/browser/ipProtection.ftl` — "more than 20 locations" is rendered as "až 20 ďalších lokalít" (up to 20 additional locations).
    - Current: `až 20 ďalších lokalít`
    - Source: `Use your { $maxUsage } GB and more than 20 locations for extra privacy to make your browsing harder to trace back to you.`
    - Suggest: `viac ako 20 lokalít`
    - The en-US says the user gets more than 20 locations. The Slovak says "up to 20 additional locations", which gives a different number: an upper limit of 20, or 20 on top of some other set, instead of more than 20 in total.
- `newtab-sports-widget-follow-teams-title` — `browser/browser/newtab/newtab.ftl` — The translation drops "up to": it tells users to follow exactly N teams, not at most N.
    - Current: `Sledujte { $number } tímov`
    - Source: `{$number ->} [other] Follow up to { $number } teams`
    - Suggest: `Sledujte až { $number } tímov`
    - The source says "Follow up to { $number } teams", and the developer comment confirms $number is the maximum number of teams the user can follow. The Slovak reads as "Follow N teams". The same fix (add "až" or "najviac") applies to the one and few variants.
- `update-setting-write-failure-message2` — `browser/browser/preferences/preferences.ftl` — "Full control to this file" is weakened to "correct permissions", the file is no longer mentioned, and the sentence ends with a stray comma.
    - Current: `udelením správnych oprávnení pre skupinu Používatelia,`
    - Source: `{ -brand-short-name } encountered an error and didn’t save this change. Note that changing this update setting requires permission to write to the file below. You or a system administrator may be able to resolve the err…`
    - Suggest: `udelením úplného prístupu k tomuto súboru skupine Používatelia.`
    - The en-US gives a specific instruction: grant the Users group full control of this file. The Slovak only says to grant "correct permissions" to the group, which is vague and drops the file. The sentence also ends with a comma where it should end with a period.
- `EditorFileDropFailed` — `dom/chrome/dom/dom.properties` — The identifier "contenteditable" was translated even though the developer comment says not to translate it.
    - Current: `do prvku s upraviteľným obsahom`
    - Source: `Dropping a file into a contenteditable element failed: %S.`
    - Suggest: `do prvku contenteditable`
    - The developer comment says: "Do not translate contenteditable". It is an HTML attribute name, and developers need to see it as-is in the console.
- `CORSAllowHeaderFromPreflightDeprecation` — `dom/chrome/security/security.properties` — The opening backtick before the second Access-Control-Allow-Headers is missing, so the code quoting is unbalanced.
    - Current: `` v hlavičke CORS Access-Control-Allow-Headers` ``
    - Source: ``Cross-Origin Request Warning: The Same Origin Policy will disallow reading the remote resource at %1$S soon. (Reason: When the `Access-Control-Allow-Headers` is `*`, the `Authorization` header is not covered. To include…``
    - Suggest: `` v hlavičke CORS `Access-Control-Allow-Headers` ``
    - The en-US wraps the header name in backticks on both sides (`Access-Control-Allow-Headers`). The translation drops the opening one.
- `ignoreSrcForDirective` — `dom/chrome/security/csp.properties` — Straight apostrophes are used around the directive name instead of the curly single quotes used in the source and in the neighbouring sk strings.
    - Current: `'%1$S'`
    - Source: `Ignoring srcs for directive ‘%1$S’`
    - Suggest: `‘%1$S’`
    - The en-US uses ‘%1$S’, and the other sk CSP strings in this batch keep curly single quotes. The straight quotes here are inconsistent.
- `about-service-workers-title` — `toolkit/toolkit/about/aboutServiceWorkers.ftl` — Page title "About Service Workers" is rendered as the question "What is a Service Worker".
    - Current: `Čo je Service Worker`
    - Source: `About Service Workers`
    - Suggest: `O Service Workeroch`
    - The en-US is the title of the about:serviceworkers page, which lists the registered service workers. It is not an explanation of what a Service Worker is, so "Čo je…" changes what the title says.
- `about-webauthn-results-pin-invalid-error` — `toolkit/toolkit/about/aboutWebauthn.ftl` — The [0] variant adds a sentence saying the user has 0 attempts left, which the source does not contain.
    - Current: `Chyba: Nesprávny kód PIN. Skúste to znova. Zostáva vám { $retriesLeft } pokusov.`
    - Source: `{$retriesLeft ->} [0] Error: Incorrect PIN. Try again. [one] Error: Incorrect PIN. Try again. You have one attempt left. [other] Error: Incorrect PIN. Try again. You have { $retriesLeft } attempts left.`
    - Suggest: `Chyba: Nesprávny kód PIN. Skúste to znova.`
    - For the 0 case the en-US only says "Error: Incorrect PIN. Try again." and leaves out the remaining-attempts count. The translation adds "you have 0 attempts left", which contradicts "try again".
- `btp-warning-tracker-classified` — `toolkit/toolkit/global/antiTracking.ftl` — The term "bounce tracker" was translated as "sledovač odchodov" even though the developer comment says not to translate it.
    - Current: `klasifikovaný ako sledovač odchodov`
    - Source: `{$gracePeriodSeconds ->} [other] “{ $siteHost }” has been classified as a bounce tracker. If it does not receive user activation within the next { $gracePeriodSeconds } seconds it will have its state purged.`
    - Suggest: `klasifikovaný ako bounce tracker`
    - The developer comment says: Do not translate "bounce tracker". The fix applies to all three plural variants.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — A plain hyphen is used where the source has a dash between the name and the label.
    - Current: `{ $name } - skriptová animácia`
    - Source: `{ $name } — Script Animation`
    - Suggest: `{ $name } – skriptová animácia`
    - The en-US uses a dash (—) as a separator. A hyphen surrounded by spaces is the wrong character for this, and the locale otherwise uses en and em dashes.
- `about-debugging-browser-version-too-recent` — `devtools/client/aboutdebugging.ftl` — "DevTools" is rendered as "ladenie" (debugging) instead of the developer tools term used in the sibling string.
    - Current: `môže spôsobiť, že ladenie prestane fungovať`
    - Source: `The connected browser is more recent ({ $runtimeVersion }, buildID { $runtimeID }) than your { -brand-shorter-name } ({ $localVersion }, buildID { $localID }). This is an unsupported setup and may cause DevTools to fail…`
    - Suggest: `môže spôsobiť nefunkčnosť nástrojov pre vývojárov`
    - The en-US says the setup may cause DevTools to fail. The parallel string about-debugging-browser-version-too-old renders this as "nástrojov pre vývojárov". "ladenie" names the activity (debugging), not the tool set, which makes the two messages inconsistent.

### ✅ Fixed since the last run (134)

- `about-logins-confirm-remove-all-sync-dialog-message3` — `browser/browser/aboutLogins.ftl` — Plural variants use the singular verb “odstráni” with a plural noun.
    - Current: `Týmto sa odstráni heslá uložené vo`
    - Source: `{$count ->} [1] This will remove the password saved to { -brand-short-name } on all your synced devices. This will also remove any breach alerts that appear here. You cannot undo this action. [other] This will remove al…`
    - Suggest: `Týmto sa odstránia heslá uložené vo { -brand-short-name(case: "loc") }…`
    - In the [few]/[many]/[other] variants the verb stayed singular (“sa odstráni”) while the noun is plural (“heslá”); the non-sync sibling message correctly uses “sa odstránia”.
- `about-logins-import-dialog-items-modified2` — `browser/browser/aboutLogins.ftl` — “Existing entries updated” rendered as “Updated passwords”.
    - Current: `Aktualizované heslá:`
    - Source: `{$count ->} [other] <span>Existing entries updated:</span> <span data-l10n-name="count">{ $count }</span>`
    - Suggest: `Aktualizované existujúce záznamy:`
    - The parallel report string about-logins-import-report-modified2 correctly uses “záznam/záznamy”; the dialog and the report now name the same count differently.
- `restart-required-single-instance-answer-2` — `browser/browser/aboutRestartRequired.ftl` — The reflexive “sa aktualizuje” followed by an object makes the clause ungrammatical, and the second sentence has mismatched clauses.
    - Current: `keď sa váš operačný systém aktualizuje { -brand-short-name }. Reštartovanie udrží { -brand-short-name } v bezpečí a bude fungovať normálne.`
    - Source: `This can happen during a long browsing session, or when your operating system updates { -brand-short-name }. Restarting keeps { -brand-short-name } secure and working normally.`
    - Suggest: `keď váš operačný systém aktualizuje { -brand-short-name }. Reštartovanie zaistí, že { -brand-short-name } zostane v bezpečí a bude fungovať normálne.`
    - The source means the OS updates Firefox. With “sa”, the verb reads as the OS updating itself, but it still takes { -brand-short-name } as an object, which is ungrammatical. In the second sentence, “bude fungovať” has no proper subject after “udrží … v bezpečí”.
- `addon-confirm-install-unsigned-message` — `browser/browser/addonNotifications.ftl` — The [one] variant uses the indicative “Pokračujete” instead of the imperative.
    - Current: `Pokračujete na vlastné riziko.`
    - Source: `{$addonCount ->} [1] Caution: This site would like to install an unverified add-on in { -brand-short-name }. Proceed at your own risk. [other] Caution: This site would like to install { $addonCount } unverified add-ons…`
    - Suggest: `Pokračujte na vlastné riziko.`
    - en-US “Proceed at your own risk.” is an imperative, and the other variants of this message (and addon-confirm-install-some-unsigned-message, which has the same slip in [one]) use “Pokračujte”.
- `aiwindow-firstrun-default-title` — `browser/browser/aiWindow.ftl` — Wrong case form “svojim” instead of instrumental “svojím”.
    - Current: `svojim obľúbeným nástrojom`
    - Source: `Make { -smart-window-brand-name } your go-to`
    - Suggest: `svojím obľúbeným nástrojom`
    - The instrumental singular of “svoj” is “svojím”; “svojim” is the dative plural.
- `fxa-signout-dialog-body-aiwindow` — `browser/browser/aiWindow.ftl` — “Open Smart Windows” (adjective) was read as a verb, so the sk says opening them causes the switch.
    - Current: `prepnete na klasické okná`
    - Source: `Synced data will remain in your account. Open { -smart-window-brand-name } will switch to Classic Windows.`
    - Suggest: `Otvorené { -smart-window-brand-name(plural-form: "true") } sa prepnú na klasické okná.`
    - en-US states that currently open Smart Windows will switch to Classic Windows; the sk tells the user that by opening Smart Windows they will switch to Classic Windows, which is a different behaviour.
- `main-context-menu-open-link-new-smart-window-2` — `browser/browser/aiWindow.ftl` — The menu action "Open in New…" is translated with the past participle "Otvorené" ("Opened") instead of the imperative "Otvoriť".
    - Current: `Otvorené v novom`
    - Source: `accesskey: S label: Open in New { -smart-window-brand-name }`
    - Suggest: `Otvoriť v novom`
    - The en-US label is a command to open a link. "Otvorené" is a participle meaning "opened", so the label describes a state instead of naming the action, unlike other Slovak menu items such as "Otvoriť v novej karte".
- `smart-window-ungroup-success-summary` — `browser/browser/aiWindowContent.ftl` — The [one] variant uses the plural/genitive “karty” with singular participles.
    - Current: `{ $count } karty zoskupená a potom oddelená zo skupiny.`
    - Source: `{$count ->} [one] { $count } tab grouped, then ungrouped. [other] { $count } tabs grouped, then ungrouped.`
    - Suggest: `{ $count } karta zoskupená a potom oddelená zo skupiny.`
    - For count 1 the noun must be nominative singular “karta” to agree with “zoskupená… oddelená”.
- `smartwindow-nl-thinking` — `browser/browser/aiWindowContent.ftl` — Missing reflexive “sa” makes the status read “They search matching tabs”.
    - Current: `Hľadajú zodpovedajúce karty…`
    - Source: `Looking for matching tabs…`
    - Suggest: `Hľadajú sa zodpovedajúce karty…`
    - en-US “Looking for matching tabs…” is impersonal; without “sa” the sk sentence has an unexpressed third-person plural subject.
- `other-backup-files-founds` — `browser/browser/backupSettings.ftl` — Singular variant uses the plural noun "súbory" with singular verb and adjective.
    - Current: `bol nájdený { $numberOfOtherBackupsFound } ďalší súbory zálohy`
    - Source: `{$numberOfOtherBackupsFound ->} [one] <b>Note:</b> { $numberOfOtherBackupsFound } other backup file found [other] <b>Note:</b> { $numberOfOtherBackupsFound } other backup files found`
    - Suggest: `bol nájdený { $numberOfOtherBackupsFound } ďalší súbor zálohy`
    - In the [one] variant, "bol nájdený … ďalší" is singular but "súbory" is plural. The noun does not agree, and the source says "1 other backup file".
- `decoder-doctor-no-pulse-audio-message` — `browser/browser/browser.ftl` — "audio" is translated as "hudby" (music), which narrows the meaning to music only.
    - Current: `Na prehrávanie hudby`
    - Source: `To play audio, you may need to install the required PulseAudio software.`
    - Suggest: `Na prehrávanie zvuku`
    - The en-US says "To play audio", meaning any sound. PulseAudio is needed for all audio, not just music, and the sibling DRM strings translate audio as "zvuk".
- `sharing-warning-window` — `browser/browser/browser.ftl` — Warning claims others will see the content of every tab, not that they can see when you switch tabs.
    - Current: `uvidia obsah každej karty, ktorú otvoríte`
    - Source: `You are sharing { -brand-short-name }. Other people can see when you switch to a new tab.`
    - Suggest: `uvidia, keď prepnete na novú kartu`
    - en-US: “Other people can see when you switch to a new tab.” The same wording is also used in sharing-warning-screen; the sk asserts a broader disclosure than the source states.
- `trustpanel-etp-description-disabled` — `browser/browser/browser.ftl` — “trackers” rendered as “sledovacích zariadení” (tracking devices).
    - Current: `zablokujeme čo najviac sledovacích zariadení`
    - Source: `{ -brand-product-name } thinks companies should follow you less. We block as many trackers as we can when you turn on protections.`
    - Suggest: `zablokujeme čo najviac sledovacích prvkov`
    - Throughout browser.ftl the term “tracker” is “sledovací prvok”; “zariadenie” means a physical device.
- `unsigned-addons-disabled-message` — `browser/browser/browser.ftl` — A comma is missing before "a preto".
    - Current: `overiť a preto boli`
    - Source: `One or more installed add-ons cannot be verified and have been disabled.`
    - Suggest: `overiť, a preto boli`
    - Slovak punctuation rules require a comma before "a" when it introduces a consequence clause with "preto".
- `urlbar-microphone-blocked` — `browser/browser/browser.ftl` — Typo “v vášmu” instead of “k vášmu”.
    - Current: `prístup v vášmu mikrofónu`
    - Source: `tooltiptext: You have blocked your microphone for this website.`
    - Suggest: `prístup k vášmu mikrofónu`
    - The parallel strings (camera, canvas, MIDI) all read “prístup k…”; “v vášmu” is not a valid preposition/case pairing.
- `urlbar-trending-dismissal-acknowledgment` — `browser/browser/browser.ftl` — First-person singular “Ďakujem” where the product elsewhere speaks as “we”.
    - Current: `Ďakujem za spätnú väzbu.`
    - Source: `Thanks for your feedback. You won’t see trending searches anymore.`
    - Suggest: `Ďakujeme za vašu spätnú väzbu.`
    - All sibling acknowledgment strings in the same surface (urlbar-feedback-acknowledgment, urlbar-result-dismissal-acknowledgment-*) use “Ďakujeme”.
- `customkeys-conflict-unusable-body` — `browser/browser/customkeys.ftl` — Sentence has no subject and uses “kľúč” (key as in lock/crypto) instead of “kláves”.
    - Current: `Tento kľúč už používa pre akciu`
    - Source: `This key is already used by “{ $conflict }” and cannot be used.`
    - Suggest: `Tento kláves už používa skratka pre „{ $conflict }“ a nemožno ho použiť.`
    - en-US: “This key is already used by “{ $conflict }” and cannot be used.” The sk reads “This key already uses for the action…”, and the rest of the file consistently calls a keyboard key “kláves”.
- `customkeys-conflict-unusable-title` — `browser/browser/customkeys.ftl` — “Key” translated as “kľúč” instead of “kláves” for a keyboard key.
    - Current: `Kľúč nie je možné použiť`
    - Source: `Key cannot be used`
    - Suggest: `Kláves nie je možné použiť`
    - The rest of the file uses “kláves” for keyboard keys (customkeys-new-key, customkeys-conflict-confirm); “kľúč” means a physical/crypto key.
- `firefoxview-syncedtabs-adddevice-header-3` — `browser/browser/firefoxView.ftl` — Informal second person (tykanie) used where the locale consistently addresses the user formally.
    - Current: `Volajú tvoje karty. Sú v tvojom telefóne.`
    - Source: `Your tabs called. They’re on your phone.`
    - Suggest: `Volajú vaše karty. Sú vo vašom telefóne.`
    - Every other string in this file and the surrounding tree uses the formal “vy/vaše” form (e.g. the adjacent firefoxview-syncedtabs-adddevice-description-3 uses “Naskenujte… vaše”).
- `genai-chatbot-summarize-footer-generic-subtitle` — `browser/browser/genai.ftl` — Missing conjunction between two adverbs.
    - Current: `rýchlo jednoducho vytvárať súhrny stránok`
    - Source: `Add an AI chatbot to the { -brand-short-name } sidebar to quickly summarize pages.`
    - Suggest: `rýchlo a jednoducho vytvárať súhrny stránok`
    - Two coordinated adverbs need “a”; as written the phrase is ungrammatical.
- `genai-settings-chat-gemini-links` — `browser/browser/genai.ftl` — Third list item is in the nominative instead of the instrumental required by “súhlas so”.
    - Current: `a <a data-l10n-name="link3">Upozornenie o ochrane osobných údajov v aplikáciách Gemini</a>`
    - Source: `By choosing Google Gemini, you agree to the <a data-l10n-name="link1">Google Terms of Service</a>, <a data-l10n-name="link2">Generative AI Prohibited Use Policy</a>, and <a data-l10n-name="link3">Gemini Apps Privacy Not…`
    - Suggest: `a <a data-l10n-name="link3">Upozornením o ochrane osobných údajov v aplikáciách Gemini</a>`
    - The sentence “vyjadrujete súhlas so Zmluvnými podmienkami…, Pravidlami… a Upozornenie…” requires “Upozornením”, as the two preceding items show.
- `ip-protection-bandwidth-left-mb-1` — `browser/browser/ipProtection.ftl` — The monthly quota unit was changed from GB to MB.
    - Current: `z { $maxUsage } MB`
    - Source: `<span data-l10n-name="usage">{ $usageLeft } MB</span> of { $maxUsage } GB left`
    - Suggest: `z { $maxUsage } GB`
    - The comment says $maxUsage is in GB and en-US reads “of { $maxUsage } GB left”; the sibling strings ip-protection-bandwidth-left-mb and -this-month-mb correctly use GB.
- `ip-protection-bandwidth-warning-infobar-message-90` — `browser/browser/ipProtection.ftl` — “minulé” (past) is written where “minuté” (used up) is meant, making the sentence nonsense.
    - Current: `Takmer máte minulé dáta VPN.`
    - Source: `<strong>You’re almost out of VPN data.</strong> You have { $usageLeft } GB left. Once you use it all, your VPN will pause until your data resets on the first of next month.`
    - Suggest: `Takmer ste minuli dáta VPN.`
    - en-US is “You’re almost out of VPN data.”; “máte minulé dáta” literally reads “you have past data” and does not convey running out.
- `ip-protection-bandwidth-warning-infobar-message-90-mb` — `browser/browser/ipProtection.ftl` — The remaining-data amount is labelled GB although the variable is in MB.
    - Current: `<strong>Blížite sa k vášmu limitu pre dáta VPN.</strong> Zostáva vám { $usageLeft } GB.`
    - Source: `<strong>You’re almost out of VPN data.</strong> You have { $usageLeft } MB left. Once you use it all, your VPN will pause until your data resets on the first of next month.`
    - Suggest: `<strong>Takmer ste minuli dáta VPN.</strong> Zostáva vám { $usageLeft } MB.`
    - The developer comment states $usageLeft is in MB and en-US reads “You have { $usageLeft } MB left”; showing MB values as GB misstates how much data is left.
- `ipprotection-location-selection-callout-description-1` — `browser/browser/ipProtection.ftl` — Duplicated pronoun “vám … pre vás”.
    - Current: `Alebo vám vyberieme pre vás tú najrýchlejšiu.`
    - Source: `<a data-l10n-name="learn-more-vpn">{ -brand-product-name }’s built-in VPN</a> lets you choose from several browsing locations, or let us pick the fastest one for you.`
    - Suggest: `Alebo vám vyberieme tú najrýchlejšiu.`
    - en-US “or let us pick the fastest one for you” has one beneficiary; the sk repeats it twice, which is ungrammatical.
- `ipprotection-summer-promo-offramp-generic-description` — `browser/browser/ipProtection.ftl` — Wrong case “pri prehliadanie” and misplaced pronoun.
    - Current: `aby bolo pri prehliadanie webu vás ťažšie vysledovať`
    - Source: `Use your { $maxUsage } GB and 6 locations for extra privacy to make your browsing harder to trace back to you.`
    - Suggest: `aby vás bolo pri prehliadaní webu ťažšie vysledovať`
    - “pri” requires the locative “prehliadaní”; the same broken phrase also appears in ipprotection-summer-promo-offramp-generic-description-default-browser-users-no-upgrade.
- `migration-no-permissions-instructions-step2-2` — `browser/browser/migrationWizard.ftl` — The macOS variant tells the user to choose “Vybrať” (Select) when the source says “Open”.
    - Current: `V dialógovom okne na výber súborov zvoľte “Vybrať”`
    - Source: `{$sel_1 ->} [macos] In the file picker, choose “Open” [other] In the file picker, navigate to <code>{ $permissionsPath }</code> and choose “Select”`
    - Suggest: `V dialógovom okne na výber súborov zvoľte “Otvoriť”`
    - On macOS the en-US says to choose “Open”. Only the other variant says “Select”. With the wrong button name, the instruction points to a label that doesn't match the macOS picker.
- `annotations-default-pdf-handler-body` — `browser/browser/newtab/asrouter.ftl` — Ungrammatical phrase: the adverb "nabudúce" is used to modify a noun.
    - Current: `na nabudúce použitie`
    - Source: `Draw, type, or upload your signature, then place it exactly where you want. Save your go-to signatures for next time.`
    - Suggest: `na budúce použitie`
    - "nabudúce" is an adverb and cannot premodify "použitie"; the correct form is "na budúce použitie" (or "na nabudúce").
- `root-certificate-windows-background-notification-subtitle` — `browser/browser/newtab/asrouter.ftl` — Agreement error between possessive and noun.
    - Current: `naše najnovšiu ochranu a funkcie`
    - Source: `Parts of the browser will stop working soon if you don’t update. Now is a great time to get our latest protections and features.`
    - Suggest: `našu najnovšiu ochranu a funkcie`
    - "ochranu" is feminine accusative singular, so the possessive must be "našu", not the neuter/plural "naše".
- `newtab-clock-city-br-brasilia` — `browser/browser/newtab/newtab.ftl` — The Brazilian capital Brasília is rendered with the Slovak name of the country Brazil.
    - Current: `Brazília`
    - Source: `Brasília`
    - Suggest: `Brasília`
    - Slovak distinguishes the country (Brazília) from the capital city (Brasília). In a list of world-clock cities this names a country instead of the city the clock is for.
- `newtab-clock-city-ec-guayaquil` — `browser/browser/newtab/newtab.ftl` — Guayaquil is given its full ceremonial name, which clashes with the neighbouring "Santiago" (Chile) entry.
    - Current: `Santiago de Guayaquil`
    - Source: `Guayaquil`
    - Suggest: `Guayaquil`
    - The comment asks for the locale's usual spelling of the city; the usual Slovak name is simply "Guayaquil", and the added "Santiago de" duplicates the Chilean capital listed nearby.
- `newtab-download-mobile-highlight-body-variant-b` — `browser/browser/newtab/newtab.ftl` — Indicative "Synchronizujete" used where an imperative is required.
    - Current: `Synchronizujete svoje karty, heslá a ďalšie položky.`
    - Source: `Pick up where you left off when you sync your tabs, passwords, and more.`
    - Suggest: `Synchronizujte svoje karty, heslá a ďalšie položky.`
    - As written the sentence states "you are syncing your tabs" rather than inviting the user to sync; the surrounding highlight strings all use the imperative.
- `newtab-empty-section-topstories-generic` — `browser/browser/newtab/newtab.ftl` — "Už ste prečítali." is missing an object, so the sentence reads as cut off.
    - Current: `Už ste prečítali.`
    - Source: `You’ve caught up. Check back later for more stories. Can’t wait? Select a popular topic to find more great stories from around the web.`
    - Suggest: `Už ste prečítali všetko.`
    - The en-US "You've caught up" means the user has seen everything. The transitive verb "prečítať" ("to read") needs an object, so "Už ste prečítali." is incomplete Slovak.
- `newtab-stocks-watchlist-full` — `browser/browser/newtab/newtab.ftl` — Typo in the [one] variant: "obstrániť" instead of "odstrániť".
    - Current: `musíte jednu obstrániť`
    - Source: `{$limit ->} [one] You can add up to { $limit } stock. Remove one to add another. [other] You can add up to { $limit } stocks. Remove one to add another.`
    - Suggest: `musíte jednu odstrániť`
    - "obstrániť" is not a Slovak word; the other plural variants of the same message correctly use "odstrániť".
- `mr2-onboarding-default-theme-label` — `browser/browser/newtab/onboarding.ftl` — Missing preposition after "Pozrite sa".
    - Current: `Pozrite sa predvolené témy vzhľadu`
    - Source: `Explore default themes.`
    - Suggest: `Pozrite sa na predvolené témy vzhľadu`
    - "pozrieť sa" requires the preposition "na" with its object; as written the sentence is ungrammatical.
- `mr2022-language-mismatch-subtitle` — `browser/browser/newtab/onboarding.ftl` — "zatiaľ čo" written as one word.
    - Current: `zatiaľčo`
    - Source: `Thanks to our community, { -brand-short-name } is translated in over 90 languages. It looks like your system is using { $systemLanguage }, and { -brand-short-name } is using { $appLanguage }.`
    - Suggest: `zatiaľ čo`
    - The Slovak conjunction is spelled as two words, "zatiaľ čo".
- `onboarding-refresh-fro-tab-layout-title` — `browser/browser/newtab/onboarding.ftl` — "New tab layout" (layout of the New Tab page) is rendered as "a new layout of tabs".
    - Current: `Vyberte si nové rozloženie kariet`
    - Source: `Choose a new tab layout`
    - Suggest: `Vyberte si rozloženie novej karty`
    - In en-US "new tab" modifies "layout": this is the layout of the New Tab page. "nové rozloženie kariet" means a new arrangement of tabs, which is a different thing.
- `smartwindow-onboarding-title` — `browser/browser/newtab/onboarding.ftl` — Wrong case form of the possessive: dative plural "svojim" where instrumental singular "svojím" is required.
    - Current: `svojim obľúbeným nástrojom`
    - Source: `Make { -smart-window-brand-name } your go-to`
    - Suggest: `svojím obľúbeným nástrojom`
    - "Urobiť si niečo svojím obľúbeným nástrojom" takes the instrumental singular, which is written with a long í.
- `connection-proxy-autologin-checkbox` — `browser/browser/preferences/connection.ftl` — Tooltip has “prihlasovanie údaje” instead of “prihlasovacie údaje”.
    - Current: `ak má preň uložené prihlasovanie údaje`
    - Source: `accesskey: i label: Do not prompt for authentication if password is saved tooltiptext: This option silently authenticates you to proxies when you have saved credentials for them. You will be prompted if authentication f…`
    - Suggest: `ak má preň uložené prihlasovacie údaje`
    - “prihlasovanie” is a noun; the attribute of “údaje” must be the adjective “prihlasovacie”. The same phrase is spelled correctly elsewhere in the tree (e.g. pane-privacy-passwords-header searchkeywords).
- `fonts-langgroup-malayalam` — `browser/browser/preferences/fonts.ftl` — Malayalam misspelled as “Malajamské”.
    - Current: `Malajamské`
    - Source: `label: Malayalam`
    - Suggest: `Malajálamske`
    - The Slovak name of the Malayalam language/script is malajálamčina / malajálamske; “Malajamské” drops a syllable and is not a word.
- `more-from-moz-solo-card-1` — `browser/browser/preferences/moreFromMozilla.ftl` — Ungrammatical “V priebehu chvíľku”.
    - Current: `V priebehu chvíľku si vytvorte`
    - Source: `description: Create your website instantly and connect your own custom domain for free. label: { -solo-ai-brand-name }`
    - Suggest: `Za chvíľku si vytvorte`
    - “v priebehu” requires the genitive (“chvíľky”); “chvíľku” is accusative, so the phrase is ungrammatical as written.
- `content-blocking-etp-standard-tcp-rollout-description` — `browser/browser/preferences/preferences.ftl` — Nonstandard plural “sledovači” for trackers.
    - Current: `takže sledovači ich nemôžu použiť`
    - Source: `Total Cookie Protection contains cookies to the site you’re on, so trackers can’t use them to follow you between sites.`
    - Suggest: `takže sledovacie prvky ich nemôžu použiť`
    - The rest of the file consistently uses “sledovacie prvky”; “sledovači” is an animate-masculine plural form that is neither standard nor used elsewhere in this surface.
- `extension-controlled-enable` — `browser/browser/preferences/preferences.ftl` — Wrong case: “v ponuku” instead of locative “v ponuke”.
    - Current: `Doplnky v ponuku`
    - Source: `To enable the extension go to <img data-l10n-name="addons-icon"/> Add-ons in the <img data-l10n-name="menu-icon"/> menu.`
    - Suggest: `Doplnky v ponuke`
    - The preposition “v” with a static location takes the locative (“v ponuke”); “v ponuku” is accusative and ungrammatical.
- `preferences-copy-profile-header` — `browser/browser/preferences/preferences.ftl` — Case mismatch in the coordinated subject list: “históriu” among nominatives.
    - Current: `skopírujú vaše nastavenia, doplnky, históriu a uložené údaje`
    - Source: `description: The new profile will copy your settings, add-ons, history, and saved data like bookmarks and passwords — but not your account or sync info. label: Copy an existing profile`
    - Suggest: `skopírujú vaše nastavenia, doplnky, história a uložené údaje`
    - With the reflexive passive “sa skopírujú”, the listed items are the grammatical subject and must be nominative (nastavenia, doplnky, história, údaje); “históriu” is accusative and breaks agreement.
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — `preferences-etp-level-warning-message` quotes “Opraviť problém so stránkou” but the string it names, `trustpanel-fix-site-issue-button`, reads “Vyriešiť problém so stránkou”
    - Current: `heading: Pozor! Niektoré stránky nemusia fungovať podľa očakávaní. message: Niektoré stránky zabudovávajú sledovacie prvky do svojich funkcií alebo obsahu. Keď ich { -brand-short-name } blokuje, stránka vyzerá nefunkčne…`
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `Vyriešiť problém so stránkou`
    - In the source this string quotes “Fix site issue”, which is exactly the value of `trustpanel-fix-site-issue-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `security-privacy-status-pending-trackers-label` — `browser/browser/preferences/preferences.ftl` — Wrong case/number: “sledovacích prvok” instead of “sledovacích prvkov”.
    - Current: `koľko sledovacích prvok`
    - Source: `Looking up how many trackers { -brand-short-name } blocked over the last month`
    - Suggest: `koľko sledovacích prvkov`
    - Genitive plural after “koľko” requires “prvkov”; “prvok” is nominative singular and does not agree with the adjective “sledovacích”.
- `update-history-2` — `browser/browser/preferences/preferences.ftl` — Genitive plural misspelled: “aktualizácii” should be “aktualizácií”.
    - Current: `Zobraziť históriu aktualizácii`
    - Source: `accesskey: p label: Show update history`
    - Suggest: `Zobraziť históriu aktualizácií`
    - “história” governs the genitive plural “aktualizácií” (long í); “aktualizácii” is the singular locative/dative form.
- `update-setting-write-failure-message2` — `browser/browser/preferences/preferences.ftl` — Wrong demonstrative form “toho nastavenia” instead of “tohto nastavenia”.
    - Current: `upravenie toho nastavenia vyžaduje`
    - Source: `{ -brand-short-name } encountered an error and didn’t save this change. Note that changing this update setting requires permission to write to the file below. You or a system administrator may be able to resolve the err…`
    - Suggest: `upravenie tohto nastavenia vyžaduje`
    - Genitive singular neuter of “tento” is “tohto”; “toho” is the form of “ten” and is ungrammatical here.
- `preonboarding-subtitle` — `browser/browser/preonboarding.ftl` — Wrong form of the preposition "s" before a word beginning with z-.
    - Current: `súhlas s Zmluvnými podmienkami`
    - Source: `By continuing, you agree to the { -brand-product-name } Terms of Use and our Privacy Notice. To help improve the browser, { -brand-product-name } sends diagnostic and interaction data to { -vendor-short-name }.`
    - Suggest: `súhlas so Zmluvnými podmienkami`
    - Slovak vocalizes "s" to "so" before words starting with s, z, š, ž; "s Zmluvnými" is ungrammatical.
- `screenshots-too-large-error-details` — `browser/browser/screenshots.ftl` — Missing "ako" in the comparative, leaving the sentence ungrammatical.
    - Current: `jej celková plocha je menej 124 900 000 pixelov`
    - Source: `Try selecting a region that’s smaller than 32,700 pixels on its longest side or 124,900,000 pixels total area.`
    - Suggest: `jej celková plocha je menej ako 124 900 000 pixelov`
    - Slovak comparison requires "menej ako"; without "ako" the clause is broken. The first half of the same sentence uses "menšia ako" correctly.
- `opensearch-error-download-desc` — `browser/browser/search.ftl` — Misspelling of "stiahnuť".
    - Current: `sťiahnuť`
    - Source: `{ -brand-short-name } could not download the search plugin from: { $location-url }`
    - Suggest: `stiahnuť`
    - "sťiahnuť" is not a Slovak word; the infinitive is "stiahnuť" (no caron on t, as used correctly elsewhere in the tree).
- `show-sidebars` — `browser/browser/sidebar.ftl` — Missing accent in the adjective: "bočne" instead of "bočné".
    - Current: `Zobrazí bočne panely`
    - Source: `label: Sidebars tooltiptext: Show sidebars`
    - Suggest: `Zobrazí bočné panely`
    - The plural accusative adjective is "bočné"; "bočne" is an adverb and does not agree with "panely". The same message's .label correctly reads "Bočné panely".
- `sync-disconnect-dialog-body` — `browser/browser/sync.ftl` — Wrong instrumental form of the possessive, and a missing comma before the contrastive "ale".
    - Current: `ukončí synchronizáciu s vašim účtom ale neodstráni`
    - Source: `{ -brand-product-name } will stop syncing your account but won’t delete any of your browsing data on this device.`
    - Suggest: `ukončí synchronizáciu s vaším účtom, ale neodstráni`
    - The instrumental singular of "váš" is "vaším" ("vašim" is the dative plural), and Slovak requires a comma before the coordinating conjunction "ale".
- `sidebar-button.tooltiptext2` — `browser/chrome/browser/customizableui/customizableWidgets.properties` — Missing accent: "bočne" instead of the adjective "bočné"
    - Current: `Zobrazí bočne panely`
    - Source: `Show sidebars`
    - Suggest: `Zobrazí bočné panely`
    - "bočne" is the adverb; the plural accusative adjective agreeing with "panely" is "bočné" (as in sidebar-button.label "Bočné panely").
- `permission.speaker.label` — `browser/chrome/browser/sitePermissions.properties` — Permission label rendered as an imperative verb instead of a noun phrase
    - Current: `Vyberte reproduktory`
    - Source: `Select speakers`
    - Suggest: `Výber reproduktorov`
    - Every other permission label in this file is a verbal noun ("Použitie kamery", "Prístup k sériovým portom"); the imperative "Vyberte" addresses the user and reads as a command rather than as the name of a permission.
- `basicHttpAuthDisabled` — `browser/chrome/overrides/appstrings.properties` — Case mismatch in the coordinated list: nominative items followed by an accusative one
    - Current: `ako je vaše používateľské meno, heslo alebo e‑mailovú adresu`
    - Source: `Someone pretending to be the site could try to steal things like your username, password, or email.`
    - Suggest: `ako je vaše používateľské meno, heslo alebo e‑mailová adresa`
    - The list after "ako je" is nominative ("meno, heslo"), so "e‑mailovú adresu" in the accusative does not agree with the other coordinated members.
- `mui-text-startmenu-title` — `browser/installer/mui.ftl` — The title says 'shortcut' (odkazu) where the source says 'folder'.
    - Current: `Výber odkazu v ponuke Štart`
    - Source: `Choose Start Menu Folder`
    - Suggest: `Výber priečinka v ponuke Štart`
    - en-US 'Choose Start Menu Folder' is about choosing a folder; the subtitle and body correctly use 'priečinok', but the title says 'choose a shortcut in the Start Menu'.
- `nsis-invalid-opcode` — `browser/installer/override.ftl` — "Opcode" is translated as "kontrolný kód", which means a check code, not an operation code.
    - Current: `nesprávny kontrolný kód`
    - Source: `Installer corrupted: invalid opcode`
    - Suggest: `neplatný operačný kód`
    - en-US "invalid opcode" refers to an invalid instruction (operation code). "Kontrolný kód" suggests a checksum or control code, which is a different thing.
- `accessibility.checks.empty2` — `devtools/client/accessibility.properties` — Wrong genitive form “uzlu” instead of “uzla”.
    - Current: `Žiadne kontroly tohto uzlu.`
    - Source: `No checks for this node.`
    - Suggest: `Žiadne kontroly tohto uzla.`
    - The genitive singular of “uzol” is “uzla”; the rest of the tree consistently uses “uzla”.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — "Script Animation" is rendered as "skript animácie" (the script of an animation) instead of an animation driven by a script.
    - Current: `skript animácie`
    - Source: `{ $name } — Script Animation`
    - Suggest: `skriptová animácia`
    - en-US "Script Animation" is a kind of animation (one created by a script), parallel to "CSS Animation". "skript animácie" names a script, not an animation.
- _…and 74 more._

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
| Files | 355 |
| Strings | 18,236 |
| Missing strings | 0 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 0 |
| Text quoting a UI label that no longer matches | 1 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 0 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 37 |

### Completeness

The locale is complete against the en-US source.

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 552, `curly-single` 82, `straight-double` 69, `german-double` 10 | **curly-double** |
| apostrophe | `typographic` 92, `straight` 53 | _mixed_ |
| ellipsis | `char` 450 | **char** |
| dash | `em` 31, `en` 73 | _mixed_ |
| nbsp | `total` 153, `before-punctuation` 11, `space-before-punctuation` 7 | **total** |

---

## 2. Systemic items (decisions, not line items)

- **typography — 37 strings** — 37 strings. These deviate from the convention the rest of the tree follows. Whether to normalize them is one decision.
    - Affected: `ImageMapPolyWrongNumberOfCoords`, `ImageMapRectBoundsError`, `LenientThisWarning`, `MediaLoadSourceMissingSrc`, `MediaLoadUnsupportedMimeType`, `MediaLoadUnsupportedTypeAttribute`, `MimeNotCss`, `MimeNotCssWarn`, `about-httpsonly-explanation-continue`, `about-httpsonly-explanation-unavailable2`, `about-httpsonly-title-alert`, `badApp` …and 25 more

---

## 3. Open findings (126)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 51 |
| 2 | Wrong content (says something other than the English) | 64 |
| 3 | Degraded language (grammar, spelling, terminology) | 8 |
| 4 | Cosmetic (typography, spacing) | 3 |

### A. Functional, markup, variables & plurals

- `ipp-activator-breakage-turn-off-warning` — `browser/browser/ipProtection.ftl` — The “turn off” warning was translated as the “sign in” variant, adding an instruction the source does not give.
    - Current: `Skúste sa prihlásiť alebo vypnúť VPN počas používania tejto webovej stránky.`
    - Source: `<strong>This website may not work with a VPN.</strong> Try turning VPN off while you use this website.`
    - Suggest: `Skúste vypnúť VPN počas používania tejto webovej stránky.`
    - en-US for this id is only “Try turning VPN off while you use this website.”; the sign-in suggestion belongs to ipp-activator-breakage-sign-in-warning, so both sk strings are now identical.
- `cfr-doorhanger-doh-body` — `browser/browser/newtab/asrouter.ftl` — The hedge "whenever possible" is dropped, turning a conditional routing claim into an unconditional one.
    - Current: `teraz posiela vaše požiadavky DNS na partnerskú službu v záujme vašej ochrany zabezpečene`
    - Source: `Your privacy matters. { -brand-short-name } now securely routes your DNS requests whenever possible to a partner service to protect you while you browse.`
    - Suggest: `teraz vždy, keď je to možné, bezpečne posiela vaše požiadavky DNS partnerskej službe, aby vás chránil pri prehliadaní`
    - The en-US says requests are routed securely "whenever possible"; without that limit the sk asserts that all DNS requests always go to the partner service.
- `home-prefs-support-firefox-header-srd` — `browser/browser/newtab/newtab.ftl` — "Support Firefox" (a call to support the product) is rendered as "Support for Firefox", i.e. technical assistance.
    - Current: `Podpora pre { -brand-product-name(case: "acc") }`
    - Source: `label: Support { -brand-product-name }`
    - Suggest: `Podporiť { -brand-product-name }`
    - The section carries the sponsors/mission message, so "Support" is a verb; the matching newtab-promo-card-title in the same file correctly uses "Podporiť".
- `newtab-custom-close-menu-button` — `browser/browser/newtab/newtab.ftl` — The screen-reader label for "Close menu" reads as "the menu named Close".
    - Current: `Ponuka Zavrieť`
    - Source: `aria-label: Close menu title: Close`
    - Suggest: `Zavrieť ponuku`
    - In the en-US the .aria-label is the action "Close menu" (verb + object); the sk inverts it into a noun phrase naming a menu called "Close".
- `newtab-sports-widget-world-cup-champions` — `browser/browser/newtab/newtab.ftl` — "2026 World Cup Champions" is rendered as just the name of the tournament, dropping "Champions".
    - Current: `Majstrovstvá sveta vo futbale 2026`
    - Source: `2026 World Cup Champions`
    - Suggest: `Majstri sveta vo futbale 2026`
    - The string labels the winning team on a result card; the sk says only "2026 FIFA World Cup". The sibling short label is correctly "Šampióni 2026".
- `newtab-widget-lists-celebration-subhead` — `browser/browser/newtab/newtab.ftl` — "All clear" (a celebration that nothing is left to do) is rendered as the command "Clear everything".
    - Current: `Vymazať všetko`
    - Source: `All clear`
    - Suggest: `Všetko hotovo`
    - The string is a celebration subhead shown under "Dobrá práca" after the list is finished, not an action; "Vymazať všetko" reads as a button that deletes the list.
- `onboarding-focused-tabs-subtitle` — `browser/browser/newtab/onboarding.ftl` — "tabs on the top" is translated as "bookmarks on the top".
    - Current: `Alebo to ponechajte klasické so záložkami navrchu.`
    - Source: `For a streamlined view that can help you stay focused, try your tabs on the side. Or keep it classic with tabs on the top. Switch anytime.`
    - Suggest: `Alebo to ponechajte klasické s kartami navrchu.`
    - Same defect as in onboarding-many-tabs-subtitle: the tab-layout choice is described with "záložky" (bookmarks) instead of "karty" (tabs).
- `onboarding-many-tabs-subtitle` — `browser/browser/newtab/onboarding.ftl` — "tabs on the top" is translated as "bookmarks on the top".
    - Current: `Alebo to ponechajte klasické so záložkami navrchu.`
    - Source: `Keep a lot of tabs open? Try your tabs on the side for a more streamlined view. Or keep it classic with tabs on the top. Switch anytime.`
    - Suggest: `Alebo to ponechajte klasické s kartami navrchu.`
    - The screen chooses between tabs on the side and tabs on top; "záložky" means bookmarks. The adjacent label onboarding-new-horizontal-tabs-label correctly uses "Karty v hornej časti".
- `panic-button-delete-history` — `browser/browser/panicButton.ftl` — "Delete Recent History" drops "recent", claiming the browsing history is cleared.
    - Current: `vymažete <strong>históriu</strong> prehliadania`
    - Source: `Delete Recent <strong>History</strong>`
    - Suggest: `vymažete nedávnu <strong>históriu</strong> prehliadania`
    - The parallel item panic-button-delete-cookies keeps "nedávno vytvorené"; here the time-limited scope is dropped, so the line states the whole browsing history will be deleted.
- `fonts-langgroup-canadian` — `browser/browser/preferences/fonts.ftl` — “Unified Canadian Syllabary” rendered as a bare adjective with the noun dropped.
    - Current: `Jednotné kanadské`
    - Source: `label: Unified Canadian Syllabary`
    - Suggest: `Jednotné kanadské slabičné písmo`
    - Other entries in the list are self-standing script names; “Jednotné kanadské” leaves a dangling adjective and the user cannot tell what script is meant.
- `fonts-langgroup-other` — `browser/browser/preferences/fonts.ftl` — “Other Writing Systems” rendered as “Other font types”, naming the wrong thing in a list of scripts/languages.
    - Current: `Iné typy písma`
    - Source: `label: Other Writing Systems`
    - Suggest: `Iné systémy písma`
    - This entry is the last item of the language/script group list (Arabic, Armenian, … Tibetan, Unified Canadian Syllabary). “Iné typy písma” means “other font types”, which is a different category from a writing system, and conflicts with the purpose of the dropdown (choosing fonts *for* a script).
- `autofill-address-neighborhood` — `browser/browser/preferences/formAutofill.ftl` — “Neighborhood” as an administrative sublocality rendered as “Susedstvo”.
    - Current: `Susedstvo`
    - Source: `Neighborhood`
    - Suggest: `Štvrť`
    - The developer comment says this is a sublocality (civil entity below a locality) used in Iran and Mexico; Slovak “susedstvo” denotes neighbourliness/vicinity, not a named city district, which is “štvrť”.
- `more-from-moz-mozilla-monitor-card` — `browser/browser/preferences/moreFromMozilla.ftl` — “Find out where your personal info has been exposed online” becomes “find out whether your data was in a breach”.
    - Current: `zistite, či boli vaše osobné údaje súčasťou úniku údajov`
    - Source: `description: Find out where your personal info has been exposed online with a free scan. label: { -mozmonitor-brand-name }`
    - Suggest: `zistite, kde boli vaše osobné údaje zverejnené online`
    - The source promises to show *where* the data was exposed; the Slovak reduces it to a yes/no answer about a breach, describing a different service output.
- `more-from-moz-thunderbird-card` — `browser/browser/preferences/moreFromMozilla.ftl` — Card description adds a sentence about filtering and organizing that the source does not contain.
    - Current: `Filtrujte a usporiadajte ich tak, ako chcete.`
    - Source: `description: Access your email, calendars, and contacts in one fast app. label: { -thunderbird-brand-name }`
    - Suggest: `(odstrániť – zdroj uvádza len „Access your email, calendars, and contacts in one fast app.“)`
    - en-US description is a single sentence; the extra sentence asserts a product capability that the string does not claim.
- `home-prefs-highlights-option-most-recent-download` — `browser/browser/preferences/preferences.ftl` — Singular “Most recent download” rendered as a plural “Recent downloads”.
    - Current: `Nedávne sťahovania`
    - Source: `label: Most recent download`
    - Suggest: `Posledné stiahnutie`
    - The option shows only the single most recent download; the plural changes what the row claims to display.
- `preferences-doh-overview-custom` — `browser/browser/preferences/preferences.ftl` — Custom DoH description asserts the DNS is not controlled by your provider instead of saying you control the provider and fallback.
    - Current: `Vždy sa použije zabezpečené DNS, ktoré nie je kontrolované vaším poskytovateľom.`
    - Source: `description: Always use secure DNS with control over your provider and fallback behavior. label: Custom`
    - Suggest: `Vždy sa použije zabezpečené DNS s možnosťou zvoliť si poskytovateľa a záložné správanie.`
    - en-US: “Always use secure DNS with control over your provider and fallback behavior.” The Slovak drops the user-control point and instead makes a claim about who does not control the resolver, which is a different statement about how the mode behaves.
- `preferences-doh-radio-custom` — `browser/browser/preferences/preferences.ftl` — Same wrong description on the Custom DoH radio option.
    - Current: `Vždy sa použije zabezpečené DNS, ktoré nie je kontrolované vaším poskytovateľom`
    - Source: `description: Always use secure DNS with control over your provider and fallback behavior label: Custom`
    - Suggest: `Vždy sa použije zabezpečené DNS s možnosťou zvoliť si poskytovateľa a záložné správanie`
    - en-US: “Always use secure DNS with control over your provider and fallback behavior”. The Slovak states the provider does not control the DNS, which is not what the source says and misdescribes the setting.
- `preferences-web-appearance-link` — `browser/browser/preferences/preferences.ftl` — Points users to the Add-ons Manager window instead of “Extensions & Themes”.
    - Current: `môžete spravovať v okne Správcu doplnkov`
    - Source: `label: Manage { -brand-short-name } themes in Extensions & Themes`
    - Suggest: `môžete spravovať v časti Rozšírenia a témy`
    - en-US says “Manage { -brand-short-name } themes in Extensions & Themes”, which is the name used elsewhere in this file (addons-button-label2 = Rozšírenia a témy vzhľadu); naming a different UI surface misdirects the user.
- `protection-report-page-summary` — `browser/browser/protections.ftl` — The hedged "can protect" is rendered as a flat assertion that Firefox is protecting the user, even though this string is shown only when all protections are off.
    - Current: `{ -brand-short-name } chráni vaše súkromie počas prehliadania.`
    - Source: `{ -brand-short-name } can protect your privacy behind the scenes while you browse. This is a personalized summary of those protections, including tools to take control of your online security.`
    - Suggest: `{ -brand-short-name } dokáže chrániť vaše súkromie počas prehliadania.`
    - The developer comment states explicitly: "This message shows when all privacy protections are turned off, which is why we use the word 'can'". The sk text is word-for-word identical to protection-report-page-summary-default, so the deliberate distinction between "can protect" (nothing on) and "protects" (actively protecting) is lost and the product claims protection it is not performing.
- `protections-panel-smartblock-desc-label` — `browser/browser/protectionsPanel.ftl` — "blocks tracking content" is rendered as "blocks the tracking of content".
    - Current: `blokuje sledovanie obsahu`
    - Source: `{ -brand-short-name } blocks tracking content while you’re on this site unless you allow it.`
    - Suggest: `blokuje sledovací obsah`
    - "sledovanie obsahu" reverses the head of the phrase (tracking of content) instead of naming the blocked object, tracking content, which the same file renders as "Sledovací obsah".
- `protections-blocking-cookies-trackers` — `browser/browser/siteProtections.ftl` — "Cross-Site Tracking Cookies Blocked" is rendered as "third-party trackers blocked", dropping "cookies".
    - Current: `Sledovacie prvky tretích strán boli zablokované`
    - Source: `title: Cross-Site Tracking Cookies Blocked`
    - Suggest: `Sledovacie cookies tretích strán boli zablokované`
    - This is the heading of the cookies sub-view; the same file renders the identical en term correctly as "Sledovacie cookies tretích strán" (content-blocking-cookies-blocking-trackers-label). As written it names trackers in general and is indistinguishable from the tracking-content category. The same loss affects protections-not-blocking-cross-site-tracking-cookies.
- `protections-blocking-tracking-content` — `browser/browser/siteProtections.ftl` — "Tracking Content Blocked" is rendered as "trackers blocked" rather than "tracking content".
    - Current: `Sledovacie prvky boli zablokované`
    - Source: `title: Tracking Content Blocked`
    - Suggest: `Sledovací obsah bol zablokovaný`
    - "Tracking Content" is consistently "Sledovací obsah" in this surface (protections-panel-content-blocking-tracking-protection, tracker-tab-title); rendering it as the generic "sledovacie prvky" collides with the other categories in the same panel. protections-not-blocking-tracking-content has the same problem.
- `tabbrowser-tab-label-tab-split-view-right` — `browser/browser/tabbrowser.ftl` — The noun phrase "Split view right" is rendered with the verb "Rozdeliť" (to split).
    - Current: `Rozdeliť zobrazenie vpravo`
    - Source: `{ $label }, Split view right`
    - Suggest: `Rozdelené zobrazenie vpravo`
    - This tooltip labels the right tab of a split view, exactly parallel to tabbrowser-tab-label-tab-split-view-left, which correctly reads "Rozdelené zobrazenie vľavo". As written it reads as a command to split the view.
- `webrtc-share-screen-warning` — `browser/browser/webrtcIndicator.ftl` — "browse as you" is rendered as "track your browsing", changing what a deceptive site is said to be able to do.
    - Current: `Zdieľanie môže umožniť klamlivým stránkam sledovať vaše prehliadanie a ukradnúť vaše osobné údaje.`
    - Source: `Only share screens with sites you trust. Sharing can allow deceptive sites to browse as you and steal your private data.`
    - Suggest: `Zdieľanie môže umožniť klamlivým stránkam prehliadať web vo vašom mene a ukradnúť vaše osobné údaje.`
    - "browse as you" means impersonating the user in their session, not observing their browsing; the sk understates the described risk. webrtc-share-browser-warning repeats the same clause.
- `safebrowsing.reportedAttackSite` — `browser/chrome/browser/browser.properties` — "Reported Attack Site!" and "Reported Harmful Site!" both rendered identically
    - Current: `Nahlásená škodlivá stránka!`
    - Source: `Reported Attack Site!`
    - Suggest: `Nahlásená útočiaca stránka!`
    - safebrowsing.reportedAttackSite and safebrowsing.reportedHarmfulSite are two distinct en-US warnings but have exactly the same sk text, so the attack-site warning no longer says what the source says (cf. the same confusion in safebrowsing.notAnAttackButton.label).
- `unblockTypeMalware` — `browser/chrome/browser/downloads/downloads.properties` — "will harm your computer" weakened to "may harm your computer"
    - Current: `ktorý môže poškodiť váš počítač`
    - Source: `This file contains a virus or other malware that will harm your computer.`
    - Suggest: `ktorý poškodí váš počítač`
    - The en-US states the malware will harm the computer; the sk only says it may, which also erases the deliberate contrast with blockedPotentiallyUnwanted ("may harm your computer" / "môže poškodiť váš počítač").
- `malwareBlocked` — `browser/chrome/overrides/appstrings.properties` — "attack site" rendered as "deceptive site", making it identical to deceptiveBlocked
    - Current: `Stránka %S bola označená ako podvodná a na základe nastavení zabezpečenia bola zablokovaná.`
    - Source: `The site at %S has been reported as an attack site and has been blocked based on your security preferences.`
    - Suggest: `Stránka %S bola nahlásená ako útočiaca stránka a na základe nastavení zabezpečenia bola zablokovaná.`
    - en-US distinguishes "reported as an attack site" (malwareBlocked) from "reported as a deceptive site" (deceptiveBlocked); the sk text for both is word-for-word the same, so the malware/attack warning tells the user something different from what the source says.
- `unsafeContentType` — `browser/chrome/overrides/appstrings.properties` — "a file type that may not be safe to open" narrowed to "an archive file"
    - Current: `pretože sa nachádza v archívnom súbore, ktorého otvorenie nemusí byť bezpečné`
    - Source: `The page you are trying to view cannot be shown because it is contained in a file type that may not be safe to open. Please contact the website owners to inform them of this problem.`
    - Suggest: `pretože je obsiahnutá v type súboru, ktorého otvorenie nemusí byť bezpečné`
    - The en-US makes a general statement about an unsafe file type; the sk asserts specifically that the content is inside an archive, which is a different (and often untrue) fact about why the page was blocked.
- `accessibility-keyboard-issue-focusable` — `devtools/client/accessibility.ftl` — “Interactive elements must be focusable” narrowed to form elements.
    - Current: `Prvky formulára musia byť dosiahnuteľné klávesnicou.`
    - Source: `Interactive elements must be focusable. <a>Learn more</a>`
    - Suggest: `Interaktívne prvky musia byť dosiahnuteľné klávesnicou.`
    - The en-US says “Interactive elements”; the same string in devtools/shared/accessibility.properties is correctly “Interaktívne prvky”, so this one states a narrower, wrong rule.
- `accessibility-text-label-issue-figure` — `devtools/client/accessibility.ftl` — “Figures” (HTML <figure> elements) rendered as “Čísla” (numbers).
    - Current: `Čísla s voliteľnými titulkami by mali byť označené štítkom.`
    - Source: `Figures with optional captions should be labeled. <a>Learn more</a>`
    - Suggest: `Obrázky (figure) s voliteľnými popismi by mali byť označené štítkom.`
    - The en-US refers to <figure> elements; “Čísla” means numerals, so the accessibility check names the wrong thing entirely.
- `accessibility.role` — `devtools/client/accessibility.properties` — Accessibility “Role” column header rendered as “Postavenie” (status/standing).
    - Current: `Postavenie`
    - Source: `Role`
    - Suggest: `Rola`
    - The comment says the column represents the accessible element role (ARIA role); “Postavenie” means position/standing and does not convey the role concept.
- `timeline.scriptanimation.nameLabel` — `devtools/client/animationinspector.properties` — “Script Animation” rendered as “animation's script” (reversed head noun).
    - Current: `%S - skript animácie`
    - Source: `%S — Script Animation`
    - Suggest: `%S – skriptová animácia`
    - The label names an animation generated by a script; “skript animácie” names the script of an animation, labelling the wrong object in the timeline tooltip (same in timeline.scriptanimation.unnamedLabel).
- `boxmodel.offsetParent.title` — `devtools/client/boxmodel.properties` — “Offset parent of the selected element” rendered as “offset of the parent”.
    - Current: `Posunutie rodiča vybratého prvku`
    - Source: `Offset parent of the selected element`
    - Suggest: `Posunutý rodič (offsetParent) vybratého prvku`
    - The tooltip labels a DOM node that *is* the offset parent; the sk reads as the offset belonging to the parent, inverting what the previewed node is.
- `scopes.block` — `devtools/client/debugger.properties` — “Block” (a block of code) translated as the verb “to block”.
    - Current: `Blokovať`
    - Source: `Block`
    - Suggest: `Blok`
    - The developer comment says it refers to a block of code in the Scopes pane; “Blokovať” is the imperative verb “block (something)”, which reads as an action in a scope list.
- `labelDragTooltipText` — `devtools/client/filterwidget.properties` — Drag directions and increase/decrease pairing reversed.
    - Current: `Hodnotu zväčšíte/zmenšíte posúvaním doľava/doprava`
    - Source: `Drag left or right to decrease or increase the value`
    - Suggest: `Hodnotu zmenšíte/zväčšíte posúvaním doľava/doprava`
    - en-US: drag left to decrease, right to increase. The sk pairs left with increase and right with decrease, so the instruction tells the user the wrong direction.
- `colorpicker-tooltip-alpha-slider-title` — `devtools/client/inspector.ftl` — “Opacity” rendered as “Priehľadnosť” (transparency), the inverse quantity.
    - Current: `Priehľadnosť`
    - Source: `Opacity`
    - Suggest: `Nepriehľadnosť`
    - The alpha slider shows opacity; transparency is its inverse, so the slider's higher values are described backwards.
- `inspector-emulation-panel-reduced-motion-no-preference` — `devtools/client/inspector.ftl` — Added negation: “Enable no preference …” became “Do not enable …”.
    - Current: `Nepovoliť žiadnu preferenciu pre emuláciu redukovaného pohybu`
    - Source: `(value): No preference aria-label: Enable no preference for reduced motion emulation`
    - Suggest: `Povoliť emuláciu možnosti „žiadna preferencia“ pre redukovaný pohyb`
    - This aria-label is for the radio button that enables the “no preference” emulation value; the sk says the option does not enable anything, reversing what the control does.
- `inspector.breadcrumbs.label` — `devtools/client/inspector.properties` — “Breadcrumbs” rendered as “consistent navigation”.
    - Current: `Konzistentná navigácia`
    - Source: `Breadcrumbs`
    - Suggest: `Navigačná cesta (drobčeková navigácia)`
    - This aria-label names the breadcrumb trail container; “Konzistentná navigácia” means “consistent navigation” and does not identify the widget for screen-reader users.
- `charts.cacheDisabled` — `devtools/client/netmonitor.properties` — “Empty cache” rendered as “saved to cache”.
    - Current: `Uložené do vyrovnávacej pamäte`
    - Source: `Empty cache`
    - Suggest: `Prázdna vyrovnávacia pamäť`
    - In the performance-analysis chart this label marks the empty-cache case; rendering it as “stored to cache” makes both chart labels claim caching and mislabels the measurement.
- `netmonitor.search.toolbar.inputPlaceholder` — `devtools/client/netmonitor.properties` — “Find in resources…” rendered as “search in addresses”.
    - Current: `Hľadať v adresách…`
    - Source: `Find in resources…`
    - Suggest: `Hľadať v zdrojoch…`
    - The search panel searches request/response resource contents, not URLs; the placeholder tells the user it only matches addresses.
- `storage-table-empty-text` — `devtools/client/storage.ftl` — “for selected host” rendered as “for the current page”.
    - Current: `Pre aktuálnu stránku nie sú dostupné žiadne údaje`
    - Source: `No data present for selected host`
    - Suggest: `Pre vybraný server nie sú dostupné žiadne údaje`
    - The hint concerns the host selected in the storage tree (rendered as “server” in the neighbouring hints), not the current page.
- `accessibility.text.label.issue.figure` — `devtools/shared/accessibility.properties` — “Figures” rendered as “Čísla” (numbers) in the shared audit string too.
    - Current: `Čísla s voliteľnými titulkami by mali byť označené štítkom.`
    - Source: `Figures with optional captions should be labeled.`
    - Suggest: `Obrázky (figure) s voliteľnými popismi by mali byť označené štítkom.`
    - Same defect as in accessibility.ftl: a <figure> element is not a number, so the audit message points at the wrong element type.
- `whypaused-assert` — `devtools/shared/debugger-paused-reasons.ftl` — “Paused on assertion” rendered as “paused on an expression”.
    - Current: `Pozastavené na výraze`
    - Source: `Paused on assertion`
    - Suggest: `Pozastavené na aserciu`
    - An assertion is a specific pause reason; “výraz” (expression) names a different, much broader construct, and “expression” is used elsewhere in the debugger strings for watch expressions.
- `heading` — `dom/chrome/accessibility/mac/accessible.properties` — The ARIA "heading" role is spoken as "hlavička" (header/head area).
    - Current: `heading = hlavička`
    - Source: `heading`
    - Suggest: `heading = nadpis`
    - The comment identifies this as the spoken role description for the WAI-ARIA heading role; "hlavička" means a header/head section (used for <head> in htmlparser.properties), while AccessFu.properties correctly uses "nadpis" for heading. Screen-reader users hear the wrong role.
- `malwareBlocked` — `dom/chrome/appstrings.properties` — "attack site" rendered as "deceptive site", duplicating deceptiveBlocked.
    - Current: `Stránka %S bola označená ako podvodná a na základe nastavení zabezpečenia bola zablokovaná.`
    - Source: `The site at %S has been reported as an attack site and has been blocked based on your security preferences.`
    - Suggest: `Stránka %S bola nahlásená ako útočiaca stránka a na základe nastavení zabezpečenia bola zablokovaná.`
    - en-US distinguishes "an attack site" (malwareBlocked) from "a deceptive site" (deceptiveBlocked); the sk uses "podvodná" for both, so the two different blocking reasons become indistinguishable and malware is reported as fraud.
- `FullscreenExitWindowFocus` — `dom/chrome/dom/dom.properties` — Causality reversed: "preto" (therefore) used instead of "pretože" (because).
    - Current: `Režim Na celú obrazovku bol ukončený, preto v popredí je práve okno.`
    - Source: `Exited fullscreen because a window was focused.`
    - Suggest: `Režim Na celú obrazovku bol ukončený, pretože okno získalo zameranie.`
    - en-US: "Exited fullscreen because a window was focused." The sk reverses cause and effect, claiming the window is in the foreground as a result of leaving fullscreen.
- `ManifestStartURLOutsideScope` — `dom/chrome/dom/dom.properties` — Says the start URL is invalid, where en-US says the scope is invalid.
    - Current: `Začiatok URL adresy je mimo rozsah, a tým je neplatný.`
    - Source: `The start URL is outside the scope, so the scope is invalid.`
    - Suggest: `Úvodná adresa URL je mimo rozsahu, takže rozsah je neplatný.`
    - en-US: "The start URL is outside the scope, so the scope is invalid." The sk attributes the invalidity to the start URL instead of the scope, and renders "start URL" (the start_url member) as "the beginning of the URL".
- `WebExtensionUncheckedLastError` — `dom/chrome/dom/dom.properties` — "was not checked" rendered as "was not ticked (checkbox)".
    - Current: `Hodnota browser.runtime.lastError nebola začiarknutá: %S`
    - Source: `browser.runtime.lastError value was not checked: %S`
    - Suggest: `Hodnota browser.runtime.lastError nebola skontrolovaná: %S`
    - "začiarknuť" means to tick a checkbox; here the en-US means the value was not examined by the code.
- `PESelectorGroupExtraCombinator` — `dom/chrome/layout/css.properties` — CSS "combinator" rendered as "hyphen".
    - Current: `Nesprávne umiestnený spojovník.`
    - Source: `Dangling combinator.`
    - Suggest: `Nesprávne umiestnený kombinátor.`
    - "spojovník" means hyphen; the en-US "Dangling combinator" refers to a CSS selector combinator (>, +, ~), so the message points the author at the wrong construct.
- `errNotSemicolonTerminated` — `dom/chrome/layout/htmlparser.properties` — "semicolon" translated as "colon".
    - Current: `Menná referencia znaku nebola ukončená dvojbodkou`
    - Source: `Named character reference was not terminated by a semicolon. (Or “&” should have been escaped as “&amp;”.)`
    - Suggest: `Menná referencia znaku nebola ukončená bodkočiarkou`
    - "dvojbodka" is a colon; the en-US says semicolon, and the sibling string errCharRefLacksSemicolon correctly uses "bodkočiarkou". The message tells the author to add the wrong character.
- `couldNotParseReportURI` — `dom/chrome/security/csp.properties` — Says the report could not be processed, not the report URI parsed.
    - Current: `Nebolo možné spracovať správu: %1$S`
    - Source: `couldn’t parse report URI: %1$S`
    - Suggest: `Nebolo možné spracovať adresu URI správy: %1$S`
    - The placeholder is the report URI (see the developer comment); the sk drops "URI" so the message blames the report itself.
- `xpath-bad-bang` — `dom/dom/xslt.ftl` — "negation is not()" rendered as the broken phrase "negation is not ()".
    - Current: `neočakávaný '!', negácia nie je ():`
    - Source: `XPath parse failure: ‘!’ unexpected, negation is not():`
    - Suggest: `neočakávaný '!', negácia sa zapisuje ako not():`
    - The en-US names the XPath function not(); the sk reads as "negation is not ()", which states nothing and loses the hint about which function to use.
- `xslt-call-to-key-not-allowed` — `dom/dom/xslt.ftl` — The XSLT key() function is rendered as "the key (important) function".
    - Current: `Volanie kľúčovej funkcie nie je povolené.`
    - Source: `Call to the key function not allowed.`
    - Suggest: `Volanie funkcie key() nie je povolené.`
    - en-US "Call to the key function not allowed" refers to the XSLT key() function; "kľúčová funkcia" reads as "a crucial function", naming something that does not exist.
- `SEC_ERROR_CRL_NOT_YET_VALID` — `security/manager/chrome/pipnss/nsserrors.properties` — Certificate revocation list rendered as key revocation list.
    - Current: `Zoznam odvolania kľúčov tohto certifikátu zatiaľ nie je platný.`
    - Source: `The certificate revocation list for this certificate is not yet valid.`
    - Suggest: `Zoznam odvolania certifikátov tohto certifikátu zatiaľ nie je platný.`
    - en-US is "The certificate revocation list…"; the sk says "key revocation list", making this string identical to SEC_ERROR_KRL_NOT_YET_VALID and naming the wrong object. Elsewhere in the file CRL is correctly "zoznam odvolania certifikátov".
- `SEC_ERROR_INCOMPATIBLE_PKCS11` — `security/manager/chrome/pipnss/nsserrors.properties` — "the spec" rendered as "parameter".
    - Current: `Ovládač PKCS #11 porušuje nekompatibilným spôsobom parameter.`
    - Source: `PKCS #11 driver violates the spec in an incompatible way.`
    - Suggest: `Ovládač PKCS #11 porušuje nekompatibilným spôsobom špecifikáciu.`
    - en-US: "violates the spec in an incompatible way". The sk says it violates a parameter, which is a different claim.
- `SEC_ERROR_OLD_CRL` — `security/manager/chrome/pipnss/nsserrors.properties` — Reversed comparison: "not later than" rendered as "not older than".
    - Current: `Nové CRL nie je staršie než aktuálne.`
    - Source: `New CRL is not later than the current one.`
    - Suggest: `Nové CRL nie je novšie než aktuálne.`
    - en-US says the new CRL is not later (i.e. not newer) than the current one; the sk says it is not older, which asserts the opposite relation and makes the error message nonsensical.
- `SEC_ERROR_OLD_KRL` — `security/manager/chrome/pipnss/nsserrors.properties` — Reversed comparison: "not later than" rendered as "not older than".
    - Current: `Nové KRL nie je staršie než aktuálne.`
    - Source: `New KRL is not later than the current one.`
    - Suggest: `Nové KRL nie je novšie než aktuálne.`
    - Same reversal as SEC_ERROR_OLD_CRL: en-US "New KRL is not later than the current one" becomes "is not older".
- `SSL_ERROR_NEXT_PROTOCOL_NO_CALLBACK` — `security/manager/chrome/pipnss/nsserrors.properties` — "callback" rendered as "queue".
    - Current: `fronta bola vyčistená ešte predtým než bola potrebná`
    - Source: `The next protocol negotiation extension was enabled, but the callback was cleared prior to being needed.`
    - Suggest: `spätné volanie (callback) bolo zrušené ešte predtým, než bolo potrebné`
    - en-US says the callback was cleared; "fronta" means queue, naming a different object than the source.
- `SSL_ERROR_UNKNOWN_CA_ALERT` — `security/manager/chrome/pipnss/nsserrors.properties` — Negation dropped on the second verb, so the sentence says the peer trusts the CA.
    - Current: `Partner nerozpoznáva a dôveruje CA, ktorý vydal váš certifikát.`
    - Source: `Peer does not recognize and trust the CA that issued your certificate.`
    - Suggest: `Partner nerozpoznáva ani nedôveruje CA, ktorá vydala váš certifikát.`
    - Slovak requires the negation to be repeated ("ani nedôveruje"); as written the sentence states the peer does trust the CA, contradicting the en-US "does not recognize and trust".
- `add-exception-unverified-or-bad-signature-long` — `security/manager/security/certificates/certManager.ftl` — States as fact that the certificate was not issued by a trusted authority, where en-US says only that this has not been verified.
    - Current: `Certifikát servera nie je dôveryhodný, pretože nebol vydaný dôveryhodnou autoritou použitím bezpečného algoritmu.`
    - Source: `The certificate is not trusted because it hasn’t been verified as issued by a trusted authority using a secure signature.`
    - Suggest: `Certifikát servera nie je dôveryhodný, pretože sa nepodarilo overiť, že ho vydala dôveryhodná autorita s použitím bezpečného podpisu.`
    - en-US: "it hasn’t been verified as issued by a trusted authority using a secure signature". The sk turns an unverified status into a positive assertion about the certificate's origin, and renders "signature" as "algorithm".
- _…and 31 more; see `state/` for the full list._

### B. Mistranslation, reversed meaning, wrong names & brand

- `fxa-signout-dialog-body-aiwindow` — `browser/browser/aiWindow.ftl` — “Open { -smart-window-brand-name }” (meaning any Smart Windows that are open) became “by opening Smart Window”, and the verb has no clear subject.
    - Current: `Otvorením { -smart-window-brand-name } sa prepnú na klasické okná.`
    - Source: `Synced data will remain in your account. Open { -smart-window-brand-name } will switch to Classic Windows.`
    - Suggest: `Otvorené okná { -smart-window-brand-name } sa prepnú na klasické okná.`
    - The source says that Smart Windows that are currently open will switch to Classic Windows when the user signs out. The translation instead says that opening a Smart Window causes some unstated things to switch.
- `popup-warning-exceeded-with-redirect-message` — `browser/browser/browser.ftl` — The [one] variant leaves out "viac ako" (more than), so it states the wrong number of blocked pop-ups.
    - Current: `[one] { -brand-short-name } zabránil tejto stránke v otvorení { $popupCount } vyskakovacieho okna a presmerovania.`
    - Source: `{$popupCount ->} [other] { -brand-short-name } prevented this site from opening more than { $popupCount } pop-up windows and redirecting.`
    - Suggest: `[one] { -brand-short-name } zabránil tejto stránke v otvorení viac ako { $popupCount } vyskakovacieho okna a presmerovania.`
    - The source says the site was prevented from opening "more than { $popupCount }" pop-ups. The [few] and [other] variants keep "viac ako", but the [one] variant drops it and says exactly that many.
- `ipprotection-summer-promo-offramp-generic-description-default-browser-users-no-upgrade` — `browser/browser/ipProtection.ftl` — "more than 20 locations" is rendered as "až 20 ďalších lokalít" (up to 20 additional locations).
    - Current: `až 20 ďalších lokalít`
    - Source: `Use your { $maxUsage } GB and more than 20 locations for extra privacy to make your browsing harder to trace back to you.`
    - Suggest: `viac ako 20 lokalít`
    - The en-US says the user gets more than 20 locations. The Slovak says "up to 20 additional locations", which gives a different number: an upper limit of 20, or 20 on top of some other set, instead of more than 20 in total.
- `newtab-sports-widget-follow-teams-title` — `browser/browser/newtab/newtab.ftl` — The translation drops "up to": it tells users to follow exactly N teams, not at most N.
    - Current: `Sledujte { $number } tímov`
    - Source: `{$number ->} [other] Follow up to { $number } teams`
    - Suggest: `Sledujte až { $number } tímov`
    - The source says "Follow up to { $number } teams", and the developer comment confirms $number is the maximum number of teams the user can follow. The Slovak reads as "Follow N teams". The same fix (add "až" or "najviac") applies to the one and few variants.
- `update-setting-write-failure-message2` — `browser/browser/preferences/preferences.ftl` — "Full control to this file" is weakened to "correct permissions", the file is no longer mentioned, and the sentence ends with a stray comma.
    - Current: `udelením správnych oprávnení pre skupinu Používatelia,`
    - Source: `{ -brand-short-name } encountered an error and didn’t save this change. Note that changing this update setting requires permission to write to the file below. You or a system administrator may be able to resolve the err…`
    - Suggest: `udelením úplného prístupu k tomuto súboru skupine Používatelia.`
    - The en-US gives a specific instruction: grant the Users group full control of this file. The Slovak only says to grant "correct permissions" to the group, which is vague and drops the file. The sentence also ends with a comma where it should end with a period.
- `sidebar-syncedtabs-context-copy-tab-group-links` — `browser/browser/sidebar.ftl` — The singular variants say "copy link into the group" instead of "copy the link in the group".
    - Current: `Kopírovať odkaz do skupiny`
    - Source: `label: {$linkCount ->} [1] Copy link in group [other] Copy { $linkCount } links in group`
    - Suggest: `Kopírovať odkaz v skupine`
    - The en-US "Copy link in group" copies the link that belongs to the tab group. "do skupiny" means "into the group", which describes the opposite direction. The few/other variants correctly use "v skupine".
- `animation-inspector-script-animation-unnamed` — `devtools/client/animation-inspector.ftl` — "Script Animation" is rendered as "Skript animácie" (the script of an animation) instead of an animation driven by a script.
    - Current: `Skript animácie`
    - Source: `Script Animation`
    - Suggest: `Skriptová animácia`
    - en-US labels an animation created by a script. The Slovak names a script belonging to an animation, which is the wrong head noun.
- `memory-dominator-tree-field-label` — `devtools/client/memory.ftl` — Column label "Dominator" is translated as "Označenie" ("Label").
    - Current: `Označenie`
    - Source: `(value): Dominator title: The label for an object in memory`
    - Suggest: `Dominátor`
    - en-US header is "Dominator". "Označenie" means "Label", probably left over from an older English label. Other strings already use "dominátor".
- `memory-heap-field-name` — `devtools/client/memory.ftl` — Column label "Group" is translated as "Názov" ("Name").
    - Current: `Názov`
    - Source: `(value): Group title: The name of this group`
    - Suggest: `Skupina`
    - en-US header is "Group". "Názov" means "Name", which is a different label.
- `memory-label-display-type` — `devtools/client/memory.ftl` — "broad categories" rendered as "rozšírenej kategórie" (extended/widespread category).
    - Current: `rozšírenej kategórie`
    - Source: `title: Label objects by the broad categories they fit in`
    - Suggest: `všeobecnej kategórie`
    - "Broad" here means general/coarse; "rozšírená" means extended or widespread, which does not convey the meaning.
- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — Translation says "Saving census…" while source says "Generating aggregate report…".
    - Current: `Ukladanie súpisu…`
    - Source: `Generating aggregate report…`
    - Suggest: `Generovanie súhrnnej správy…`
    - The en-US was changed to "Generating aggregate report…"; the Slovak still describes saving a census, which is a different action.
- `memory-toolbar-record-call-stacks` — `devtools/client/memory.ftl` — "Record call stacks" is translated as "record allocations on the stack".
    - Current: `Zaznamenávať alokácie na zásobníku`
    - Source: `Record call stacks`
    - Suggest: `Zaznamenávať zásobníky volaní`
    - The source is about recording the call stack at the moment an object is allocated. "alokácie na zásobníku" means stack allocations, which is a different concept.
- `memory-toolbar-view-census` — `devtools/client/memory.ftl` — The Aggregate view name is translated as the verb "Agregovať" (to aggregate) instead of a name for the view.
    - Current: `Agregovať`
    - Source: `(value): Aggregate title: View a summary of the snapshot’s contents by aggregating objects into groups`
    - Suggest: `Agregované`
    - The developer comment says this is the name of one of the views (Tree Map, Aggregate, Dominators) offered in a selector. The verb form turns the view name into an action.
- `memory-toolbar-view-dominators` — `devtools/client/memory.ftl` — "Surface" (a verb meaning show) is translated as the adverb "povrchovo" (superficially).
    - Current: `povrchovo najväčšie štruktúry`
    - Source: `(value): Dominators title: View the dominator tree and surface the largest structures in the snapshot`
    - Suggest: `zobrazí najväčšie štruktúry`
    - The en-US means the view brings the largest structures to the top. The sk says "superficially largest structures", which makes no sense.
- `EditorFileDropFailed` — `dom/chrome/dom/dom.properties` — The identifier "contenteditable" was translated even though the developer comment says not to translate it.
    - Current: `do prvku s upraviteľným obsahom`
    - Source: `Dropping a file into a contenteditable element failed: %S.`
    - Suggest: `do prvku contenteditable`
    - The developer comment says: "Do not translate contenteditable". It is an HTML attribute name, and developers need to see it as-is in the console.
- `a11y-android-role-flatequation` — `dom/dom/accessible.ftl` — "Flat equation" is translated as "monotónna rovnica" (monotonous/monotonic equation).
    - Current: `monotónna rovnica`
    - Source: `flat equation`
    - Suggest: `lineárna rovnica`
    - Here "flat" means an equation written on one line, without nesting. "Monotónna" means monotonous or monotonic, which is a different meaning, so screen-reader users hear the wrong role name.
- `a11y-android-role-whitespace` — `dom/dom/accessible.ftl` — The role name "white space" is translated as "pevná medzera", which means a non-breaking space.
    - Current: `pevná medzera`
    - Source: `white space`
    - Suggest: `prázdne miesto`
    - The en-US role means generic white space. "Pevná medzera" means a non-breaking space, a specific typographic character, so screen readers would announce the wrong concept.
- `about-service-workers-title` — `toolkit/toolkit/about/aboutServiceWorkers.ftl` — Page title "About Service Workers" is rendered as the question "What is a Service Worker".
    - Current: `Čo je Service Worker`
    - Source: `About Service Workers`
    - Suggest: `O Service Workeroch`
    - The en-US is the title of the about:serviceworkers page, which lists the registered service workers. It is not an explanation of what a Service Worker is, so "Čo je…" changes what the title says.
- `about-webauthn-results-pin-invalid-error` — `toolkit/toolkit/about/aboutWebauthn.ftl` — The [0] variant adds a sentence saying the user has 0 attempts left, which the source does not contain.
    - Current: `Chyba: Nesprávny kód PIN. Skúste to znova. Zostáva vám { $retriesLeft } pokusov.`
    - Source: `{$retriesLeft ->} [0] Error: Incorrect PIN. Try again. [one] Error: Incorrect PIN. Try again. You have one attempt left. [other] Error: Incorrect PIN. Try again. You have { $retriesLeft } attempts left.`
    - Suggest: `Chyba: Nesprávny kód PIN. Skúste to znova.`
    - For the 0 case the en-US only says "Error: Incorrect PIN. Try again." and leaves out the remaining-attempts count. The translation adds "you have 0 attempts left", which contradicts "try again".
- `btp-warning-tracker-classified` — `toolkit/toolkit/global/antiTracking.ftl` — The term "bounce tracker" was translated as "sledovač odchodov" even though the developer comment says not to translate it.
    - Current: `klasifikovaný ako sledovač odchodov`
    - Source: `{$gracePeriodSeconds ->} [other] “{ $siteHost }” has been classified as a bounce tracker. If it does not receive user activation within the next { $gracePeriodSeconds } seconds it will have its state purged.`
    - Suggest: `klasifikovaný ako bounce tracker`
    - The developer comment says: Do not translate "bounce tracker". The fix applies to all three plural variants.
- `neterror-short-desc-malware-blocked` — `toolkit/toolkit/neterror/netError.ftl` — "Attack site" is translated as "podvodná" (deceptive), the same wording as the deceptive-site warning.
    - Current: `bola označená ako podvodná`
    - Source: `The site at { $hostname } has been reported as an attack site and has been blocked based on your security preferences.`
    - Suggest: `bola nahlásená ako útočná stránka`
    - The en-US says the site was reported as an attack (malware) site. "Podvodná" means deceptive or fraudulent, which is the separate phishing category used in neterror-short-desc-deceptive-blocked. As a result the two warnings read identically.
- `neterror-short-desc-redirect-loop` — `toolkit/toolkit/neterror/netError.ftl` — "Exceeded" is translated as "vypršal" (expired), which is the wrong word for a limit.
    - Current: `Limit počtu presmerovaní pre túto adresu URL vypršal`
    - Source: `Redirection limit for this URL exceeded. Unable to load the requested page. This may be caused by cookies that are blocked.`
    - Suggest: `Limit počtu presmerovaní pre túto adresu URL bol prekročený`
    - The source says the redirect limit was exceeded. "Vypršal" means expired, which doesn't fit with a count limit. "Bol prekročený" is the correct wording.
- `neterror-short-desc-unsafe-content-type` — `toolkit/toolkit/neterror/netError.ftl` — "A file type that may not be safe to open" is translated as "an archive file".
    - Current: `sa nachádza v archívnom súbore`
    - Source: `The page you are trying to view cannot be shown because it is contained in a file type that may not be safe to open. Please contact the website owners to inform them of this problem.`
    - Suggest: `sa nachádza v type súboru`
    - The en-US refers to a file type that may be unsafe, not specifically to an archive file. "Archívny súbor" adds a meaning the source does not have.

### C. Grammar, agreement & spelling

- `toolbar-button-mini-window` — `browser/browser/miniWindow.ftl` — "Miniatúrne" is wrongly capitalized mid-phrase, and every other Mini Window string uses lowercase.
    - Current: `Použiť Miniatúrne okno`
    - Source: `label: Mini Window tooltiptext: Use Mini Window`
    - Suggest: `Použiť miniatúrne okno`
    - Slovak doesn't capitalize common nouns or adjectives in the middle of a phrase. The rest of the file uses lowercase "miniatúrne okno".
- `memory-diffing-prompt-select-comparison` — `devtools/client/memory.ftl` — Wrong preposition "zo" (from) instead of "so" (with) for comparing with the baseline.
    - Current: `zo základným`
    - Source: `Select the snapshot to compare to the baseline`
    - Suggest: `so základným`
    - "porovnať s(o) niečím" requires the instrumental preposition "so"; "zo" takes the genitive and means "from", making the phrase ungrammatical.
- `memory-heap-field-bytes` — `devtools/client/memory.ftl` — Wrong number: "s výnimkou podskupiny" should be the plural genitive "podskupín".
    - Current: `s výnimkou podskupiny`
    - Source: `(value): Bytes title: The number of bytes taken up by this group, excluding subgroups`
    - Suggest: `s výnimkou podskupín`
    - en-US says "excluding subgroups", which is plural. The sibling strings use "podskupín" correctly.

### D. Terminology, register & consistency

- `STATUS_UNINSTALL_MAIN` — `browser/installer/custom.properties` — Non-standard verb form "Odinštalováva sa".
    - Current: `Odinštalováva sa $BrandShortName…`
    - Source: `Uninstalling $BrandShortName…`
    - Suggest: `Odinštalúva sa $BrandShortName…`
    - The Slovak imperfective of "odinštalovať" is "odinštalúvať" (odinštalúva sa); "odinštalováva" follows the Czech pattern.
- `about-debugging-browser-version-too-recent` — `devtools/client/aboutdebugging.ftl` — "DevTools" is rendered as "ladenie" (debugging) instead of the developer tools term used in the sibling string.
    - Current: `môže spôsobiť, že ladenie prestane fungovať`
    - Source: `The connected browser is more recent ({ $runtimeVersion }, buildID { $runtimeID }) than your { -brand-shorter-name } ({ $localVersion }, buildID { $localID }). This is an unsupported setup and may cause DevTools to fail…`
    - Suggest: `môže spôsobiť nefunkčnosť nástrojov pre vývojárov`
    - The en-US says the setup may cause DevTools to fail. The parallel string about-debugging-browser-version-too-old renders this as "nástrojov pre vývojárov". "ladenie" names the activity (debugging), not the tool set, which makes the two messages inconsistent.
- `toolbox-local-mode-notice` — `devtools/client/toolbox.ftl` — `toolbox-local-mode-notice` quotes “Lokálneho režimu” but the string it names, `options-local-mode-label`, reads “Lokálny režim”
    - Current: `Tento dokument je možné načítať aj z “{ $url }” pomocou “Lokálneho režimu” vo Vývojárskych nástrojoch, ktorý je možné povoliť v paneli nastavení.`
    - Source: `This document could also be loaded from “{ $url }” using DevTools “Local Mode”, which can be enabled in the settings panel.`
    - Suggest: `Lokálny režim`
    - In the source this string quotes “Local Mode”, which is exactly the value of `options-local-mode-label` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.

### E. Typography, punctuation & spacing

- `contextMenuSearch` — `browser/chrome/browser/browser.properties` — Straight ASCII quotes where the rest of the file uses typographic quotes
    - Current: `Vyhľadať "%2$S" na webe pomocou %1$S`
    - Source: `Search %1$S for “%2$S”`
    - Suggest: `Vyhľadať „%2$S“ na webe pomocou %1$S`
    - The parallel string gnomeSearchProviderSearchWeb in the same file uses “%S”, and the en-US source uses curly quotes here too.
- `dialogTitleEdit` — `browser/chrome/browser/places/bookmarkProperties.properties` — Straight ASCII quotes where the file and locale use typographic quotes
    - Current: `Vlastnosti "%S"`
    - Source: `Properties for “%S”`
    - Suggest: `Vlastnosti „%S“`
    - The adjacent dialogTitleEditBookmark uses curly quotes (“%S”), as does the en-US source here; the straight quotes in this string are inconsistent within the same dialog family.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — A plain hyphen is used where the source has a dash between the name and the label.
    - Current: `{ $name } - skriptová animácia`
    - Source: `{ $name } — Script Animation`
    - Suggest: `{ $name } – skriptová animácia`
    - The en-US uses a dash (—) as a separator. A hyphen surrounded by spaces is the wrong character for this, and the locale otherwise uses en and em dashes.
- `storage-table-type-localstorage-hint` — `devtools/client/storage.ftl` — “local storage” rendered as “Miestne úložisko” while the tree label uses “Lokálne úložisko”.
    - Current: `Miestne úložisko môžete zobraziť a upraviť zvolením servera.`
    - Source: `View and edit the local storage by selecting a host. <a data-l10n-name="learn-more-link">Learn more</a>`
    - Suggest: `Lokálne úložisko môžete zobraziť a upraviť zvolením servera.`
    - storage-tree-labels-local-storage and startup.properties use “Lokálne úložisko”; the hint for the same storage type uses a different term in the same panel.
- `ignoreSrcForDirective` — `dom/chrome/security/csp.properties` — Straight apostrophes are used around the directive name instead of the curly single quotes used in the source and in the neighbouring sk strings.
    - Current: `'%1$S'`
    - Source: `Ignoring srcs for directive ‘%1$S’`
    - Suggest: `‘%1$S’`
    - The en-US uses ‘%1$S’, and the other sk CSP strings in this batch keep curly single quotes. The straight quotes here are inconsistent.
- `CORSAllowHeaderFromPreflightDeprecation` — `dom/chrome/security/security.properties` — The opening backtick before the second Access-Control-Allow-Headers is missing, so the code quoting is unbalanced.
    - Current: `` v hlavičke CORS Access-Control-Allow-Headers` ``
    - Source: ``Cross-Origin Request Warning: The Same Origin Policy will disallow reading the remote resource at %1$S soon. (Reason: When the `Access-Control-Allow-Headers` is `*`, the `Authorization` header is not covered. To include…``
    - Suggest: `` v hlavičke CORS `Access-Control-Allow-Headers` ``
    - The en-US wraps the header name in backticks on both sides (`Access-Control-Allow-Headers`). The translation drops the opening one.

---

## 4. Appendix

### Dismissed by hand (0)

_Nothing dismissed._

_One line each in `locales/sk/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (3)

- `about-webauthn-auth-info-remaining-discoverable-credentials` — `toolkit/toolkit/about/aboutWebauthn.ftl` — auto-suggest (2026-11-30, string 7868ff01): unreliable finding: Both “poverenia” and “prihlasovacie údaje” are valid renderings and are already mixed on the page; choosing one is a terminology decision, not a clear defect in this string.
- `about-webrtc-aec-logging-unavailable-sandbox` — `toolkit/toolkit/about/aboutWebrtc.ftl` — auto-suggest (2026-11-30, string 1b17daf6): unreliable finding: “denník” is a standard Slovak term for a log; the page already mixes several terms, so this is a stylistic consistency choice.
- `preferences-doh-radio-off` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-30, string c9ffe2b7): unreliable finding: "DNS resolver" is a widely used technical term in Slovak, so changing it is a terminology preference rather than a clear error.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/sk/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (157)

- `about-logins-confirm-remove-all-dialog-confirm-button-label` — `browser/browser/aboutLogins.ftl` — fixed 2026-12-14
- `about-logins-confirm-remove-all-sync-dialog-message3` — `browser/browser/aboutLogins.ftl` — fixed 2026-12-14
- `about-logins-import-dialog-items-modified2` — `browser/browser/aboutLogins.ftl` — fixed 2026-12-14
- `restart-required-single-instance-answer-2` — `browser/browser/aboutRestartRequired.ftl` — fixed 2026-12-14
- `addon-confirm-install-unsigned-message` — `browser/browser/addonNotifications.ftl` — fixed 2026-12-14
- `aiwindow-firstrun-default-title` — `browser/browser/aiWindow.ftl` — fixed 2026-12-14
- `fxa-signout-dialog-body-aiwindow` — `browser/browser/aiWindow.ftl` — fixed 2026-12-14
- `main-context-menu-open-link-new-smart-window-2` — `browser/browser/aiWindow.ftl` — fixed 2026-12-14
- `smart-window-ungroup-success-summary` — `browser/browser/aiWindowContent.ftl` — fixed 2026-12-14
- `smartwindow-nl-thinking` — `browser/browser/aiWindowContent.ftl` — fixed 2026-12-14
- `other-backup-files-founds` — `browser/browser/backupSettings.ftl` — fixed 2026-12-14
- `decoder-doctor-no-pulse-audio-message` — `browser/browser/browser.ftl` — fixed 2026-12-14
- `sharing-warning-window` — `browser/browser/browser.ftl` — fixed 2026-12-14
- `trustpanel-etp-description-disabled` — `browser/browser/browser.ftl` — fixed 2026-12-14
- `unsigned-addons-disabled-message` — `browser/browser/browser.ftl` — fixed 2026-12-14
- `urlbar-microphone-blocked` — `browser/browser/browser.ftl` — fixed 2026-12-14
- `urlbar-trending-dismissal-acknowledgment` — `browser/browser/browser.ftl` — fixed 2026-12-14
- `contextual-manager-passwords-remove-all-confirm-button` — `browser/browser/contextual-manager.ftl` — fixed 2026-12-14
- `customkeys-conflict-unusable-body` — `browser/browser/customkeys.ftl` — fixed 2026-12-14
- `customkeys-conflict-unusable-title` — `browser/browser/customkeys.ftl` — fixed 2026-12-14
- `firefoxview-syncedtabs-adddevice-header-3` — `browser/browser/firefoxView.ftl` — fixed 2026-12-14
- `genai-chatbot-summarize-footer-generic-subtitle` — `browser/browser/genai.ftl` — fixed 2026-12-14
- `genai-settings-chat-gemini-links` — `browser/browser/genai.ftl` — fixed 2026-12-14
- `ip-protection-bandwidth-left-mb-1` — `browser/browser/ipProtection.ftl` — fixed 2026-12-14
- `ip-protection-bandwidth-warning-infobar-message-90` — `browser/browser/ipProtection.ftl` — fixed 2026-12-14
- `ip-protection-bandwidth-warning-infobar-message-90-mb` — `browser/browser/ipProtection.ftl` — fixed 2026-12-14
- `ipprotection-location-selection-callout-description-1` — `browser/browser/ipProtection.ftl` — fixed 2026-12-14
- `ipprotection-summer-promo-offramp-generic-description` — `browser/browser/ipProtection.ftl` — fixed 2026-12-14
- `migration-no-permissions-instructions-step2-2` — `browser/browser/migrationWizard.ftl` — fixed 2026-12-14
- `annotations-default-pdf-handler-body` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-12-14
- `root-certificate-windows-background-notification-subtitle` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-12-14
- `newtab-clock-city-br-brasilia` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `newtab-clock-city-ec-guayaquil` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `newtab-download-mobile-highlight-body-variant-b` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `newtab-empty-section-topstories-generic` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `newtab-stocks-watchlist-full` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `mr2-onboarding-default-theme-label` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-14
- `mr2022-language-mismatch-subtitle` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-14
- `onboarding-refresh-fro-tab-layout-title` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-14
- `smartwindow-onboarding-title` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-14
