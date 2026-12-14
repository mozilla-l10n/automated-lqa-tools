# Firefox l10n QA — sl

| | |
|---|---|
| **Generated** | 2026-12-14 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `292f03ca723b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `a5f12639758c` |
| **Previous run** | 2026-12-07 @ `a2dc8d6e821d` |
| **Mode** | incremental |
| **Strings reviewed this run** | 284 of 17,078 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for sl: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md) · [Mozilla accounts](mozilla_accounts.md)

---

## Changes in this run

### 🆕 New findings (17)

- `browser-neterror-short-desc-net-interrupt` — `browser/browser/aboutNetError.ftl` — The translation says the connection was "destroyed" and adds a sentence about partial data transfer, instead of saying the connection was interrupted while the page was loading.
    - Current: `Povezava s stranjo { $hostAndPort } se je nepričakovano uničila. Nekaj podatkov pa se je morda vendarle preneslo.`
    - Source: `The connection to { $hostAndPort } was interrupted while the page was loading.`
    - Suggest: `Povezava s stranjo { $hostAndPort } je bila med nalaganjem strani prekinjena.`
    - The en-US says only that the connection to the host was interrupted while the page was loading. The Slovenian appears to be an older message: it drops "while the page was loading", says the connection was unexpectedly destroyed, and adds a sentence about data possibly having transferred.
- `perm-geolocation-share-with-site-unsafe-delegation` — `browser/browser/permissions.ftl` — The roles are confused: the Slovenian makes $thirdParty the one granting location access, instead of $host granting permission to $thirdParty.
    - Current: `Dovolite { $host }, da { $thirdParty } omogoči dostop do vaše lokacije?`
    - Source: `Allow { $host } to give { $thirdParty } permission to access your location?`
    - Suggest: `Dovolite strani { $host }, da strani { $thirdParty } omogoči dostop do vaše lokacije?`
    - The en-US asks whether to let $host give $thirdParty (the embedded site) permission to access the location. In the Slovenian, $thirdParty is the subject of "omogoči" (it enables access), so it reads as if the third party grants access, which hides who receives it.
- `neterror-short-desc-redirect-loop` — `toolkit/toolkit/neterror/netError.ftl` — The final sentence explaining that blocked cookies may be the cause has been left out.
    - Current: `Ni mogoče naložiti zahtevane strani.`
    - Source: `Redirection limit for this URL exceeded. Unable to load the requested page. This may be caused by cookies that are blocked.`
    - Suggest: `Ni mogoče naložiti zahtevane strani. Vzrok so lahko zavrnjeni piškotki.`
    - The en-US says 'This may be caused by cookies that are blocked.' That is the troubleshooting hint for this error, and the Slovenian drops it.
- `neterror-short-desc-net-offline` — `toolkit/toolkit/neterror/netError.ftl` — The instruction to uncheck Work Offline in the File menu has been left out.
    - Current: `Tega dokumenta ni mogoče prikazati, ko ste brez povezave`
    - Source: `This document cannot be displayed while offline. To go online, uncheck Work Offline from the File menu.`
    - Suggest: `Tega dokumenta ni mogoče prikazati, ko ste brez povezave. Za vzpostavitev povezave v meniju Datoteka počistite možnost Delo brez povezave.`
    - The en-US tells the user how to go back online. The Slovenian drops that sentence, so the user gets no way to fix the problem.
- `dom-connection-interrupted` — `dom/dom/dom.ftl` — 'Terminated' is rendered as 'uničila' (destroyed), which is the wrong verb for a connection ending.
    - Current: `se je nepričakovano uničila`
    - Source: `The connection to { $url } has terminated unexpectedly. Some data may have been transferred.`
    - Suggest: `se je nepričakovano prekinila`
    - The en-US says the connection 'has terminated unexpectedly'. 'Uničiti' means to destroy. The usual verb for an interrupted connection is 'prekiniti'.
- `memory-toolbar-label-by-tooltip` — `devtools/client/memory.ftl` — Typo: "Spremni" instead of "Spremeni".
    - Current: `Spremni način`
    - Source: `title: Change how objects are labeled`
    - Suggest: `Spremeni način`
    - The word "Spremni" is misspelled. The correct imperative is "Spremeni", which the sibling tooltips also use.
- `memory-label-display-type` — `devtools/client/memory.ftl` — "broad categories" is translated as "razširjeni kategoriji" (extended category), which is a different meaning.
    - Current: `po razširjeni kategoriji`
    - Source: `title: Label objects by the broad categories they fit in`
    - Suggest: `po širši kategoriji`
    - The en-US "broad" means general or coarse. "Razširjeni" means extended or expanded, which is not what the source says.
- `neterror-short-desc-net-interrupt` — `toolkit/toolkit/neterror/netError.ftl` — "terminated" is translated as "uničila" (was destroyed) instead of "prekinila".
    - Current: `se je nepričakovano uničila`
    - Source: `The connection to { $hostAndPort } has terminated unexpectedly. Some data may have been transferred.`
    - Suggest: `se je nepričakovano prekinila`
    - The source says the connection terminated (ended). "Uničiti" means to destroy, which is the wrong verb for a dropped connection.
- `memory-toolbar-take-snapshot-button` — `devtools/client/memory.ftl` — "Take snapshot" is translated as "Zajemi podatke" (capture data), unlike "posnetek" everywhere else.
    - Current: `Zajemi podatke`
    - Source: `title: Take snapshot`
    - Suggest: `Zajemi posnetek`
    - Every other snapshot string in this file uses "posnetek". "Podatke" means data, so the button no longer names a snapshot.
- `memory-label-display-call-stack` — `devtools/client/memory.ftl` — Wrong preposition 'od dodelitvi' instead of 'ob dodelitvi'.
    - Current: `zabeležen od dodelitvi`
    - Source: `title: Label objects by the JavaScript stack recorded when it was allocated`
    - Suggest: `zabeležen ob dodelitvi`
    - The source says the stack recorded *when* the object was allocated. The Slovenian for that is 'ob' with the locative. 'od dodelitvi' is ungrammatical.
- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — Translation says 'Saving report' but the source is 'Generating aggregate report'.
    - Current: `Shranjevanje popisa …`
    - Source: `Generating aggregate report…`
    - Suggest: `Ustvarjanje skupnega poročila …`
    - The en-US full-state string is 'Generating aggregate report…'. The translation is the short 'Saving report…' variant, so it describes a different action.
- `memory-snapshot-title-loading` — `devtools/client/memory.ftl` — Three ASCII dots with a space before them instead of the ellipsis character.
    - Current: `Obdelava ...`
    - Source: `Processing…`
    - Suggest: `Obdelava …`
    - The locale convention is the ellipsis character (420 vs 40).
- `memory-snapshot-state-importing` — `devtools/client/memory.ftl` — Three ASCII dots instead of the ellipsis character.
    - Current: `Uvoz posnetka ...`
    - Source: `Importing snapshot…`
    - Suggest: `Uvoz posnetka …`
    - The locale convention is the ellipsis character.
- `memory-diffing-state-taking-diff` — `devtools/client/memory.ftl` — Three ASCII dots instead of the ellipsis character.
    - Current: `Računanje razlike ...`
    - Source: `Computing difference…`
    - Suggest: `Računanje razlike …`
    - The locale convention is the ellipsis character.
- `memory-diffing-state-taking-diff-full` — `devtools/client/memory.ftl` — Three ASCII dots instead of the ellipsis character.
    - Current: `Računanje razlike ...`
    - Source: `Computing difference…`
    - Suggest: `Računanje razlike …`
    - The locale convention is the ellipsis character.
- `memory-individuals-state-error-full` — `devtools/client/memory.ftl` — The preposition "med" needs the instrumental case, but the noun after it is in the accusative or nominative.
    - Current: `Med pridobivanje posameznikov`
    - Source: `There was an error while fetching individuals in the group`
    - Suggest: `Med pridobivanjem posameznikov`
    - In Slovenian, "med" (meaning "during") takes the instrumental case: "med pridobivanjem". The sibling string has it right: "Med obdelavo drevesa".
- `memory-heap-field-total-count` — `devtools/client/memory.ftl` — Here "objects" is translated as "predmetov", but the matching strings use the technical term "objektov".
    - Current: `Število dosegljivih predmetov`
    - Source: `(value): Total Count title: The number of reachable objects in this group, including subgroups`
    - Suggest: `Število dosegljivih objektov`
    - The same English tooltip phrase in memory-heap-field-count, and the rest of the memory panel, use "objektov" for programming objects. "Predmetov" means physical items and doesn't fit this technical context.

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
| Files | 353 |
| Strings | 17,078 |
| Missing strings | 1,158 |
| Obsolete strings | 0 |
| Files absent from the locale | 2 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 1 |
| Plural variants (dead or missing forms) | 0 |
| Text quoting a UI label that no longer matches | 1 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 0 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 33 |

### Completeness

**1,158 strings** are not translated yet, concentrated in:

- `browser/browser/aiWindow.ftl` — 190
- `browser/browser/ipProtection.ftl` — 96
- `browser/browser/preferences/preferences.ftl` — 81
- `browser/browser/aiWindowContent.ftl` — 61
- `toolkit/toolkit/about/aboutWebauthn.ftl` — 57
- `dom/chrome/dom/dom.properties` — 56
- `browser/browser/newtab/newtab.ftl` — 55
- `browser/browser/browser.ftl` — 48
- `toolkit/toolkit/about/aboutNetworking.ftl` — 44
- `browser/browser/newtab/onboarding.ftl` — 38
- `toolkit/toolkit/about/aboutProcesses.ftl` — 36
- `browser/browser/aiFeatures.ftl` — 33

**Files absent from the locale:**

- `browser/browser/autoTabGrouping.ftl`
- `browser/browser/windowLock.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 276, `straight-double` 268, `curly-single` 50, `guillemet` 5 | _mixed_ |
| apostrophe | `typographic` 50, `straight` 51 | _mixed_ |
| ellipsis | `char` 404, `ascii` 38 | **char** |
| dash | `em` 15, `en` 125 | **en** |
| nbsp | `total` 4, `before-punctuation` 2, `space-before-punctuation` 8 | _mixed_ |
| register | `informal` 8, `formal` 564 | **formal** |

---

## 2. Systemic items (decisions, not line items)

- **typography — 33 strings** — 33 strings. These deviate from the convention the rest of the tree follows. Whether to normalize them is one decision.
    - Affected: `about-debugging-sidebar-runtime-item-waiting-for-browser`, `about-logins-menu-menuitem-export-logins2`, `browser-languages-downloading`, `browser-languages-search`, `browser-languages-searching`, `choose-other-app-window-title`, `crashreporter-button-details`, `crashreporter-resubmit-status`, `diffing.state.taking-diff`, `diffing.state.taking-diff.full`, `fxa-menu-send-tab-to-device-syncnotready`, `home-homepage-custom-url` …and 21 more

---

## 3. Open findings (38)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 16 |
| 3 | Degraded language (grammar, spelling, terminology) | 12 |
| 4 | Cosmetic (typography, spacing) | 10 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

- `browser-neterror-short-desc-net-interrupt` — `browser/browser/aboutNetError.ftl` — The translation says the connection was "destroyed" and adds a sentence about partial data transfer, instead of saying the connection was interrupted while the page was loading.
    - Current: `Povezava s stranjo { $hostAndPort } se je nepričakovano uničila. Nekaj podatkov pa se je morda vendarle preneslo.`
    - Source: `The connection to { $hostAndPort } was interrupted while the page was loading.`
    - Suggest: `Povezava s stranjo { $hostAndPort } je bila med nalaganjem strani prekinjena.`
    - The en-US says only that the connection to the host was interrupted while the page was loading. The Slovenian appears to be an older message: it drops "while the page was loading", says the connection was unexpectedly destroyed, and adds a sentence about data possibly having transferred.
- `onboarding-refresh-terms-of-use-with-links` — `browser/browser/newtab/onboarding.ftl` — The purpose clause is mistranslated so that the sentence reads "To improve the { -brand-product-name } browser" and merges the subject, changing which product is being improved and who sends the data.
    - Current: `Za izboljšanje brskalnika { -brand-product-name } { -vendor-short-name } pošilja diagnostične podatke in podatke o uporabi.`
    - Source: `By continuing, you agree to the <a data-l10n-name="terms_of_use">{ -brand-product-name } Terms of Use</a> and our <a data-l10n-name="privacy_notice">Privacy Notice</a>. To help improve the browser, { -brand-product-name…`
    - Suggest: `Za izboljšanje brskalnika { -brand-product-name } pošilja { -vendor-short-name } diagnostične podatke in podatke o uporabi.`
    - In en-US the subject is { -brand-product-name } which sends data to { -vendor-short-name }; the Slovenian makes { -vendor-short-name } the sender and attaches the brand name to "brskalnika", reversing the roles and dropping the recipient.
- `perm-geolocation-share-with-site-unsafe-delegation` — `browser/browser/permissions.ftl` — The roles are confused: the Slovenian makes $thirdParty the one granting location access, instead of $host granting permission to $thirdParty.
    - Current: `Dovolite { $host }, da { $thirdParty } omogoči dostop do vaše lokacije?`
    - Source: `Allow { $host } to give { $thirdParty } permission to access your location?`
    - Suggest: `Dovolite strani { $host }, da strani { $thirdParty } omogoči dostop do vaše lokacije?`
    - The en-US asks whether to let $host give $thirdParty (the embedded site) permission to access the location. In the Slovenian, $thirdParty is the subject of "omogoči" (it enables access), so it reads as if the third party grants access, which hides who receives it.
- `boxmodel-offset-parent-title` — `devtools/client/boxmodel.ftl` — "Offset parent" (the element the selected element is positioned relative to) is rendered as "the offset of the parent element relative to the selected one".
    - Current: `Odmik nadrejenega elementa izbranemu`
    - Source: `Offset parent of the selected element`
    - Suggest: `Nadrejeni element za odmik izbranega elementa`
    - In the en-US, "offset parent" is a single DOM term for the ancestor element that serves as the positioning reference. The translation instead describes an offset (a distance) of the parent element relative to the selected element, so the tooltip names a measurement instead of the referenced element.
- `debugger-source-tree-remove-directory-root` — `devtools/client/debugger.ftl` — "Izbriši korensko mapo" means "Delete the root folder" instead of removing the directory-root setting.
    - Current: `Izbriši korensko mapo`
    - Source: `accesskey: R label: Remove directory root`
    - Suggest: `Odstrani korensko mapo`
    - The en-US 'Remove directory root' unsets the folder chosen as the source tree root (the counterpart of 'Set directory root'). 'Izbriši' means delete and implies the folder itself is erased. The sibling label 'Odstrani preglasitev skripta' already uses 'Odstrani' for 'Remove'.
- `markup-context-menu-break-on-attribute-modification` — `devtools/client/inspector.ftl` — The breakpoint event "Attribute Modification" is translated as the imperative command "Change attribute" instead of naming the event.
    - Current: `Spremeni atribut`
    - Source: `label: Attribute Modification`
    - Suggest: `Sprememba atributa`
    - This item sits under "Break on…" and toggles a breakpoint that fires when an attribute changes. The imperative "Spremeni atribut" reads as a command to edit the attribute. It needs the noun form used by "Odstranitev vozlišča".
- `markup-context-menu-break-on-subtree-modification` — `devtools/client/inspector.ftl` — The breakpoint event "Subtree Modification" is translated as the imperative command "Change subtree" instead of naming the event.
    - Current: `Spremeni poddrevo`
    - Source: `label: Subtree Modification`
    - Suggest: `Sprememba poddrevesa`
    - This item sits under "Break on…" and toggles a DOM mutation breakpoint, so it has to name an event (a noun phrase). The imperative "Spremeni poddrevo" reads as an action that modifies the subtree. It also doesn't match the sibling item "Odstranitev vozlišča", which correctly uses a noun.
- `memory-label-display-type` — `devtools/client/memory.ftl` — "broad categories" is translated as "razširjeni kategoriji" (extended category), which is a different meaning.
    - Current: `po razširjeni kategoriji`
    - Source: `title: Label objects by the broad categories they fit in`
    - Suggest: `po širši kategoriji`
    - The en-US "broad" means general or coarse. "Razširjeni" means extended or expanded, which is not what the source says.
- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — Translation says 'Saving report' but the source is 'Generating aggregate report'.
    - Current: `Shranjevanje popisa …`
    - Source: `Generating aggregate report…`
    - Suggest: `Ustvarjanje skupnega poročila …`
    - The en-US full-state string is 'Generating aggregate report…'. The translation is the short 'Saving report…' variant, so it describes a different action.
- `a11y-action-uncheck` — `dom/dom/accessible.ftl` — "Uncheck" is rendered as "Prekliči", which means "Cancel".
    - Current: `Prekliči`
    - Source: `Uncheck`
    - Suggest: `Odznači`
    - The action removes a checkbox's check mark and pairs with "Označi" (Check). "Prekliči" is the standard word for Cancel, so a screen reader user hears the wrong action.
- `a11y-landmark-navigation` — `dom/dom/accessible.ftl` — The navigation landmark is translated as "meni" (menu).
    - Current: `meni`
    - Source: `navigation`
    - Suggest: `navigacija`
    - The ARIA navigation landmark is a navigation region, not a menu. Menus have their own role, so "meni" names a different thing.
- `a11y-role-highlight` — `dom/dom/accessible.ftl` — The role description for the HTML mark element is translated with the imperative verb "označi" ("mark!") when it should be a noun describing the element.
    - Current: `označi`
    - Source: `highlight`
    - Suggest: `poudarek`
    - The developer comment says this is the role description for the HTML mark element. Like the other role names in the file (izraz, definicija, opomba), it should name what the element is. Here, "highlight" is a noun for highlighted text, but the translation is a command that a screen reader would read aloud as "mark".
- `a11y-role-tab` — `dom/dom/accessible.ftl` — The role for a tab button is translated as "tabulator" (the Tab key or a tab stop) instead of "zavihek".
    - Current: `tabulator`
    - Source: `tab`
    - Suggest: `zavihek`
    - The developer comment says this describes a tab button, i.e. a UI tab. Slovenian, and this locale throughout, uses "zavihek" for that. "Tabulator" refers to the Tab key or a tab stop.
- `dom-connection-interrupted` — `dom/dom/dom.ftl` — 'Terminated' is rendered as 'uničila' (destroyed), which is the wrong verb for a connection ending.
    - Current: `se je nepričakovano uničila`
    - Source: `The connection to { $url } has terminated unexpectedly. Some data may have been transferred.`
    - Suggest: `se je nepričakovano prekinila`
    - The en-US says the connection 'has terminated unexpectedly'. 'Uničiti' means to destroy. The usual verb for an interrupted connection is 'prekiniti'.
- `neterror-short-desc-net-interrupt` — `toolkit/toolkit/neterror/netError.ftl` — "terminated" is translated as "uničila" (was destroyed) instead of "prekinila".
    - Current: `se je nepričakovano uničila`
    - Source: `The connection to { $hostAndPort } has terminated unexpectedly. Some data may have been transferred.`
    - Suggest: `se je nepričakovano prekinila`
    - The source says the connection terminated (ended). "Uničiti" means to destroy, which is the wrong verb for a dropped connection.
- `neterror-short-desc-net-offline` — `toolkit/toolkit/neterror/netError.ftl` — The instruction to uncheck Work Offline in the File menu has been left out.
    - Current: `Tega dokumenta ni mogoče prikazati, ko ste brez povezave`
    - Source: `This document cannot be displayed while offline. To go online, uncheck Work Offline from the File menu.`
    - Suggest: `Tega dokumenta ni mogoče prikazati, ko ste brez povezave. Za vzpostavitev povezave v meniju Datoteka počistite možnost Delo brez povezave.`
    - The en-US tells the user how to go back online. The Slovenian drops that sentence, so the user gets no way to fix the problem.
- `neterror-short-desc-redirect-loop` — `toolkit/toolkit/neterror/netError.ftl` — The final sentence explaining that blocked cookies may be the cause has been left out.
    - Current: `Ni mogoče naložiti zahtevane strani.`
    - Source: `Redirection limit for this URL exceeded. Unable to load the requested page. This may be caused by cookies that are blocked.`
    - Suggest: `Ni mogoče naložiti zahtevane strani. Vzrok so lahko zavrnjeni piškotki.`
    - The en-US says 'This may be caused by cookies that are blocked.' That is the troubleshooting hint for this error, and the Slovenian drops it.

### C. Grammar, agreement & spelling

- `debugger-editor-jump-to-generated-location` — `devtools/client/debugger.ftl` — The adjective comes after the noun ("mesto ustvarjeno"), which is unnatural and reads as ungrammatical in a Slovenian UI label.
    - Current: `Skoči na mesto ustvarjeno`
    - Source: `accesskey: m label: Jump to generated location`
    - Suggest: `Skoči na ustvarjeno mesto`
    - In Slovenian an adjective normally comes before its noun; "Jump to generated location" should read "Skoči na ustvarjeno mesto".
- `debugger-editor-jump-to-original-location` — `devtools/client/debugger.ftl` — The adjective comes after the noun ("mesto izvirno"), which is unnatural and reads as ungrammatical in a Slovenian UI label.
    - Current: `Skoči na mesto izvirno`
    - Source: `accesskey: m label: Jump to original location`
    - Suggest: `Skoči na izvirno mesto`
    - In Slovenian an adjective normally comes before its noun; "Jump to original location" should read "Skoči na izvirno mesto".
- `memory-individuals-state-error-full` — `devtools/client/memory.ftl` — The preposition "med" needs the instrumental case, but the noun after it is in the accusative or nominative.
    - Current: `Med pridobivanje posameznikov`
    - Source: `There was an error while fetching individuals in the group`
    - Suggest: `Med pridobivanjem posameznikov`
    - In Slovenian, "med" (meaning "during") takes the instrumental case: "med pridobivanjem". The sibling string has it right: "Med obdelavo drevesa".
- `memory-label-display-call-stack` — `devtools/client/memory.ftl` — Wrong preposition 'od dodelitvi' instead of 'ob dodelitvi'.
    - Current: `zabeležen od dodelitvi`
    - Source: `title: Label objects by the JavaScript stack recorded when it was allocated`
    - Suggest: `zabeležen ob dodelitvi`
    - The source says the stack recorded *when* the object was allocated. The Slovenian for that is 'ob' with the locative. 'od dodelitvi' is ungrammatical.
- `memory-toolbar-label-by-tooltip` — `devtools/client/memory.ftl` — Typo: "Spremni" instead of "Spremeni".
    - Current: `Spremni način`
    - Source: `title: Change how objects are labeled`
    - Suggest: `Spremeni način`
    - The word "Spremni" is misspelled. The correct imperative is "Spremeni", which the sibling tooltips also use.

### D. Terminology, register & consistency

- `newtab-section-block-button` — `browser/browser/newtab/newtab.ftl` — newtab "Block" verb — browser/browser/newtab/newtab.ftl — Inconsistent across the same feature: newtab-section-block-button etc. use "Prepovej/Prepovedano/Dovoli" while the topic strings (newtab-section-block-topic etc.) use "Blokiraj/Blokirano/Odblokiraj". → standardize on one verb.
    - Source: `Block`
    - Suggest: `standardize on one verb.`
- `newtab-section-block-topic` — `browser/browser/newtab/newtab.ftl` — newtab "Block" verb — browser/browser/newtab/newtab.ftl — Inconsistent across the same feature: newtab-section-block-button etc. use "Prepovej/Prepovedano/Dovoli" while the topic strings (newtab-section-block-topic etc.) use "Blokiraj/Blokirano/Odblokiraj". → standardize on one verb.
    - Source: `aria-label: Block { $topic }`
    - Suggest: `standardize on one verb.`
- `newtab-section-follow-button` — `browser/browser/newtab/newtab.ftl` — browser/browser/newtab/newtab.ftl — "slediti" (newtab-section-follow-button etc.) vs "spremljati" (newtab-section-follow-topic etc.) within the same feature. → pick one verb.
    - Source: `Follow`
    - Suggest: `pick one verb.`
- `newtab-section-follow-topic` — `browser/browser/newtab/newtab.ftl` — browser/browser/newtab/newtab.ftl — "slediti" (newtab-section-follow-button etc.) vs "spremljati" (newtab-section-follow-topic etc.) within the same feature. → pick one verb.
    - Source: `aria-label: Follow { $topic }`
    - Suggest: `pick one verb.`
- `memory-heap-field-total-count` — `devtools/client/memory.ftl` — Here "objects" is translated as "predmetov", but the matching strings use the technical term "objektov".
    - Current: `Število dosegljivih predmetov`
    - Source: `(value): Total Count title: The number of reachable objects in this group, including subgroups`
    - Suggest: `Število dosegljivih objektov`
    - The same English tooltip phrase in memory-heap-field-count, and the rest of the memory panel, use "objektov" for programming objects. "Predmetov" means physical items and doesn't fit this technical context.
- `memory-toolbar-take-snapshot-button` — `devtools/client/memory.ftl` — "Take snapshot" is translated as "Zajemi podatke" (capture data), unlike "posnetek" everywhere else.
    - Current: `Zajemi podatke`
    - Source: `title: Take snapshot`
    - Suggest: `Zajemi posnetek`
    - Every other snapshot string in this file uses "posnetek". "Podatke" means data, so the button no longer names a snapshot.

### E. Typography, punctuation & spacing

- `animation-inspector-css-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen-minus stands where the source has a dash; the locale convention is the en dash.
    - Current: `{ $name } - Animacija CSS`
    - Source: `{ $name } — CSS Animation`
    - Suggest: `{ $name } – Animacija CSS`
    - The en-US uses an em dash as a separator. The sl convention is the en dash, not a hyphen.
- `animation-inspector-css-transition-name` — `devtools/client/animation-inspector.ftl` — A hyphen-minus stands where the source has a dash; the locale convention is the en dash.
    - Current: `{ $name } - Prehod CSS`
    - Source: `{ $name } — CSS Transition`
    - Suggest: `{ $name } – Prehod CSS`
    - The en-US uses an em dash as a separator. The sl convention is the en dash, not a hyphen.
- `animation-inspector-playback-rate` — `devtools/client/animation-inspector.ftl` — The letter x is used instead of the multiplication sign ×.
    - Current: `{ $rate }x`
    - Source: `{ $rate }×`
    - Suggest: `{ $rate }×`
    - The source uses the multiplication sign for the playback-rate multiplier. The Latin letter x is a typographic substitute.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen-minus stands where the source has a dash; the locale convention is the en dash.
    - Current: `{ $name } - skriptna animacija`
    - Source: `{ $name } — Script Animation`
    - Suggest: `{ $name } – skriptna animacija`
    - The en-US uses an em dash as a separator. The sl convention is the en dash, not a hyphen.
- `memory-diffing-state-taking-diff` — `devtools/client/memory.ftl` — Three ASCII dots instead of the ellipsis character.
    - Current: `Računanje razlike ...`
    - Source: `Computing difference…`
    - Suggest: `Računanje razlike …`
    - The locale convention is the ellipsis character.
- `memory-diffing-state-taking-diff-full` — `devtools/client/memory.ftl` — Three ASCII dots instead of the ellipsis character.
    - Current: `Računanje razlike ...`
    - Source: `Computing difference…`
    - Suggest: `Računanje razlike …`
    - The locale convention is the ellipsis character.
- `memory-snapshot-state-importing` — `devtools/client/memory.ftl` — Three ASCII dots instead of the ellipsis character.
    - Current: `Uvoz posnetka ...`
    - Source: `Importing snapshot…`
    - Suggest: `Uvoz posnetka …`
    - The locale convention is the ellipsis character.
- `memory-snapshot-title-loading` — `devtools/client/memory.ftl` — Three ASCII dots with a space before them instead of the ellipsis character.
    - Current: `Obdelava ...`
    - Source: `Processing…`
    - Suggest: `Obdelava …`
    - The locale convention is the ellipsis character (420 vs 40).
- `network-request-list-start-performance-analysis` — `devtools/client/netmonitor.ftl` — The label ends with a space and three ASCII dots instead of the ellipsis character.
    - Current: `učinkovitosti ...`
    - Source: `accesskey: A label: Start Performance Analysis…`
    - Suggest: `učinkovitosti …`
    - The en-US uses the ellipsis character (…), and the locale convention is the ellipsis character (420 uses against 40 ASCII). The ASCII dots after a space differ from both.
- `btp-warning-tracker-classified` — `toolkit/toolkit/global/antiTracking.ftl` — btp-warning-tracker-classified ([two]) — toolkit/toolkit/global/antiTracking.ftl — Missing space before the variable: "v naslednjih{ $gracePeriodSeconds } sekundah" → "v naslednjih { $gracePeriodSeconds } sekundah" (the [few]/[other] variants have the space).
    - Source: `{$gracePeriodSeconds ->} [other] “{ $siteHost }” has been classified as a bounce tracker. If it does not receive user activation within the next { $gracePeriodSeconds } seconds it will have its state purged.`
    - Suggest: `[few]`

---

## 4. Appendix

### Dismissed by hand (5)

- `appmenu-fxa-sign-in-promo-heading2` — `browser/browser/appmenu.ftl` — pontoon-rejected (2026-11-04): rejected in Pontoon without comment; reason unclear
- `backup-file-moz-browser-restore-step-2-1` — `browser/browser/backupSettings.ftl` — pontoon-rejected (2026-11-03): rejected in Pontoon: vX1Hk3se1FZ1WU5PoOJOALMcZjw: <p>Sprememba na narobe. Citirani niz (backup-folder-name) je "Obnovi podatke". https://pontoon.mozilla.org/sl/firefox/browser/browser/backupSettings.ftl/?string=324818</p>
- `backup-file-other-browser-restore-step-3-1` — `browser/browser/backupSettings.ftl` — pontoon-rejected (2026-11-03): rejected in Pontoon without comment; likely reason (inferred): The quoted text is probably a button label, and this locale's convention is that short button labels use the informal singular imperative, so "Obnovi podatke" likely matches the actual button rather than the "Obnovite podatke" header the finding compared it to.
- `onboarding-focused-tabs-subtitle` — `browser/browser/newtab/onboarding.ftl` — pontoon-rejected (2026-11-03): rejected in Pontoon: vX1Hk3se1FZ1WU5PoOJOALMcZjw: <p>Ni potrebe po spreminjanju, pravilno je oboje.</p>
- `onboarding-genai-sidebar-title` — `browser/browser/newtab/onboarding.ftl` — pontoon-rejected (2026-11-03): rejected in Pontoon without comment; likely reason (inferred): The finding itself says both "preskusiti" and "preizkusiti" are valid and marks it low priority, so the reviewer probably saw a purely stylistic change that wasn't needed.

_One line each in `locales/sl/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (16)

- `about-pdf-feature-comments-heading` — `toolkit/toolkit/about/aboutPDF.ftl` — auto-suggest (2026-11-09, string ee5fb1e1): unreliable finding: 'Pišite opombe' is a natural heading for the notes feature; 'Dodajte' would be a stylistic preference.
- `about-pdf-feature-presentation-heading` — `toolkit/toolkit/about/aboutPDF.ftl` — auto-suggest (2026-11-09, string e8811c55): unreliable finding: In the about:pdf context 'dokumente' clearly means PDFs; omission is not clearly a defect.
- `newtab-recent-searches-row-remove` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-11-03, string 2aea1636): The sl tree uses straight double quotes (259) and curly double quotes (268) about equally, so straight quotes are an accepted convention.
- `newtab-stocks-search-loading` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-11-09, string 7b2ef640): Slovenian spelling rules put a space before an ellipsis that follows a whole word ('Nalaganje …'); this is the locale's standard.
- `options-experimental-label` — `devtools/client/toolbox-options.ftl` — auto-suggest (2026-11-09, string fae16250): unreliable finding: "Zmogljivosti" is used for "features" in Slovenian software localization; changing it is a matter of preference.
- `options-stylesheets-in-the-debugger-tooltip` — `devtools/client/toolbox-options.ftl` — auto-suggest (2026-11-30, string 62cd0512): unreliable finding: 'Prikaži seznam' already conveys showing the stylesheets, so the omission is minor and the change would be stylistic.
- `password-rules-email-description2` — `browser/browser/backupSettings.ftl` — auto-suggest (2026-11-09, string b5b2e01d): A predicate noun after negated 'biti' stays in the nominative ('To ni e-poštni naslov'); the genitive is only used for negated existence. The lowercase start may be on purpose.
- `policy-OverridePostUpdatePage` — `browser/browser/policies/policies-descriptions.ftl` — auto-suggest (2026-11-09, string 2fa73412): unreliable finding: The policy describes the page that opens after an update, not necessarily the menu link label, so "Kaj je novega" is plausibly acceptable.
- `refresh-reinstalled-profile-infobar-message` — `browser/browser/newtab/asrouter.ftl` — auto-suggest (2026-11-09, string 0b410d55): unreliable finding: 'nameščen na novo' still conveys a reinstall; leaving out the user as the one who did it is a style choice, not a mistranslation.
- `refresh-unused-profile-infobar-message` — `browser/browser/newtab/asrouter.ftl` — auto-suggest (2026-11-09, string ca644fff): unreliable finding: 'očistiti navlake' is an idiomatic way to say 'clean up' and matches what the refresh feature does; the change would be stylistic.
- `support-remote-experiments-title` — `toolkit/toolkit/about/aboutSupport.ftl` — auto-suggest (2026-11-09, string cd199e87): unreliable finding: 'Poskusi na daljavo' is an acceptable rendering of remotely delivered experiments; the alternative is a stylistic choice.
- `sync-engine-addresses` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-09, string c1bd1374): unreliable finding: The sibling sync labels cannot be seen here; the accusative may follow a sentence-style pattern, so the inconsistency cannot be confirmed.
- `tabbrowser-unmute-tab-audio-background-tooltip` — `browser/browser/tabbrowser.ftl` — auto-suggest (2026-11-03, string 878a0d6f): After "glasnost" the noun is in genitive, and genitive dual and plural of zavihek are both "zavihkov" (dveh/treh zavihkov), so the forms are correct.
- `tabbrowser-unmute-tab-audio-tooltip` — `browser/browser/tabbrowser.ftl` — auto-suggest (2026-11-03, string 6adb9ae8): After "glasnost" the noun is in genitive, and genitive dual and plural of zavihek are both "zavihkov" (dveh/treh zavihkov); the mute string uses accusative, hence differs.
- `toolbox-local-mode-notice` — `devtools/client/toolbox.ftl` — auto-suggest (2026-11-09, string a3c02400): The quoted UI name is "lokalnega načina", which is the correctly inflected (genitive) form of the label "Lokalni način"; "z uporabo" is not inside the quotes.
- `user-context-color-violet` — `toolkit/toolkit/global/contextual-identity.ftl` — auto-suggest (2026-11-09, string a2cdbde8): unreliable finding: The feminine 'Vijolična' may be deliberate, to tell violet apart from purple ('Vijolično'), and gray is feminine too, so changing the gender would be a stylistic choice rather than fixing a confirmed error.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/sl/dismissed.txt` brings the finding back now._

### Suppressed as false positives (2)

- **`sl-brand-case-params`** (2) — Brand terms carry a `sklon` case parameter; correct Slovenian.
    - `smartwindow-assistant-error-account-header`, `firefox-relay-must-login-to-fxa`

_Suppressions live in `locales/sl/suppressions.yaml`. Removing a rule brings its findings back._

### Withdrawn to date (2)

- `tab-group-editor-action-copy-links` — `browser/browser/tabbrowser.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `accessibility-text-label-issue-document-title` — `devtools/client/accessibility.ftl` — raised by `legacy`, withdrawn 2026-08-20

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (87)

- `mini-window-overlay-instructions` — `browser/browser/miniWindow.ftl` — fixed 2026-12-02
- `speech-recognition-model-download-message` — `browser/browser/permissions.ftl` — fixed 2026-12-02
- `tab-context-close-duplicate-tabs-alt` — `browser/browser/tabContextMenu.ftl` — fixed 2026-12-02
- `banner-check-existing` — `browser/installer/custom.ftl` — fixed 2026-12-02
- `reg-app-desc` — `browser/installer/custom.ftl` — fixed 2026-12-02
- `status-cleanup` — `browser/installer/custom.ftl` — fixed 2026-12-02
- `status-install-app` — `browser/installer/custom.ftl` — fixed 2026-12-02
- `status-uninstall-main` — `browser/installer/custom.ftl` — fixed 2026-12-02
- `warn-min-supported-osver-cpu-msg` — `browser/installer/custom.ftl` — fixed 2026-12-02
- `warn-restart-required-upgrade` — `browser/installer/custom.ftl` — fixed 2026-12-02
- `mui-untext-confirm-title` — `browser/installer/mui.ftl` — fixed 2026-12-02
- `nsis-browse-btn` — `browser/installer/override.ftl` — fixed 2026-12-02
- `nsis-file-error-no-ignore` — `browser/installer/override.ftl` — fixed 2026-12-02
- `webconsole-editor-toolbar-close-reverse-search-tooltip` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `webconsole-editor-toolbar-open-reverse-search-tooltip` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `webconsole-selfxss-message` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `dialog-button-revert` — `toolkit/toolkit/global/dialog.ftl` — fixed 2026-12-02
- `content-sharing-modal-generic-error-2` — `browser/browser/contentSharing.ftl` — fixed 2026-11-16
- `security-technical-weak-cipher` — `browser/browser/pageInfo.ftl` — fixed 2026-11-16
- `policy-DisableThirdPartyModuleBlocking2` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-11-16
- `fonts-langgroup-kannada` — `browser/browser/preferences/fonts.ftl` — fixed 2026-11-16
- `dom-manifest-id-not-same-origin` — `dom/dom/manifest.ftl` — fixed 2026-11-16
- `colorway-removal-notice-message` — `toolkit/toolkit/about/aboutAddons.ftl` — fixed 2026-11-16
- `about-pdf-feature-organize-description` — `toolkit/toolkit/about/aboutPDF.ftl` — fixed 2026-11-16
- `about-pdf-feature-organize-heading` — `toolkit/toolkit/about/aboutPDF.ftl` — fixed 2026-11-16
- `touch-warning` — `toolkit/toolkit/about/aboutSupport.ftl` — fixed 2026-11-16
- `wheel-warning` — `toolkit/toolkit/about/aboutSupport.ftl` — fixed 2026-11-16
- `certificate-viewer-certificate-authority` — `toolkit/toolkit/about/certviewer.ftl` — fixed 2026-11-16
- `contentanalysis-slow-agent-dialog-body-file-and-more` — `toolkit/toolkit/contentanalysis/contentanalysis.ftl` — fixed 2026-11-16
- `restore-from-backup-profiles-disabled-message` — `browser/browser/backupSettings.ftl` — fixed 2026-11-05
- `decoder-doctor-unsupported-libavcodec-message` — `browser/browser/browser.ftl` — fixed 2026-11-05
- `genai-settings-chat-gemini-links` — `browser/browser/genai.ftl` — fixed 2026-11-05
- `newtab-wallpaper-firefox-desert-light` — `browser/browser/newtab/newtab.ftl` — fixed 2026-11-05
- `newtab-wallpaper-your-images-folder` — `browser/browser/newtab/newtab.ftl` — fixed 2026-11-05
- `policy-PictureInPicture` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-11-05
- `privacy-metrics-cookies` — `browser/browser/protections.ftl` — fixed 2026-11-05
- `outline.placeholder.functions` — `devtools/client/debugger.properties` — fixed 2026-11-05
- `inactive-css-not-display-block-on-floated-fix` — `devtools/client/tooltips.ftl` — fixed 2026-11-05
- `network-connection-status-connecting` — `netwerk/netwerk/necko.ftl` — fixed 2026-11-05
- `pk11-bad-password` — `security/manager/security/certificates/certManager.ftl` — fixed 2026-11-05
