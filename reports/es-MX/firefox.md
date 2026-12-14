# Firefox l10n QA — es-MX

| | |
|---|---|
| **Generated** | 2026-12-14 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `292f03ca723b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `a5f12639758c` |
| **Previous run** | 2026-12-07 @ `a2dc8d6e821d` |
| **Mode** | incremental |
| **Strings reviewed this run** | 281 of 17,234 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for es-MX: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (29)

- `browser-neterror-short-desc-unknown-protocol-found` — `browser/browser/aboutNetError.ftl` — Interrogative "cómo" is missing its accent.
    - Current: `no sabe como abrir`
    - Source: `{ -brand-short-name } doesn’t know how to open this address, because one of the following protocols ({ $protocols }) isn’t associated with any program or is not allowed in this context.`
    - Suggest: `no sabe cómo abrir`
    - "cómo" introduces an indirect question here ("doesn't know how to open"), so it needs the written accent.
- `downloads-cmd-show-description-3` — `browser/browser/downloads.ftl` — "Carpeta" is capitalized in the middle of the label, which Spanish doesn't do.
    - Current: `Mostrar en Carpeta`
    - Source: `{$sel_1 ->} [macos] Show in Finder [other] Show in Folder`
    - Suggest: `Mostrar en carpeta`
    - Spanish UI labels use sentence case. "carpeta" is a common noun, not a proper name like Finder, so it shouldn't take a capital letter.
- `perm-fullscreen-prompt-canceled` — `browser/browser/permissions.ftl` — Word order puts "DOM" in the wrong place, so the phrase reads as "entering into the DOM in fullscreen".
    - Current: `antes de entrar en DOM a pantalla completa`
    - Source: `Canceled pending permission requests: permission requests should not be issued before entering DOM fullscreen.`
    - Suggest: `antes de entrar en pantalla completa DOM`
    - en-US means entering "DOM fullscreen" mode. The sibling string perm-fullscreen-exited renders this correctly as "pantalla completa DOM", but this phrasing makes "DOM" the place being entered.
- `a11y-android-role-combobox` — `dom/dom/accessible.ftl` — Spelling error: "deplegable" is missing an "s" and should be "desplegable".
    - Current: `caja deplegable`
    - Source: `combo box`
    - Suggest: `caja desplegable`
    - "Desplegable" is the correct spelling. The same file uses it in "lista desplegable" and "opción de caja desplegable".
- `neterror-short-desc-basic-http-auth-disabled` — `toolkit/toolkit/neterror/netError.ftl` — The string addresses the user formally (su/Su), but the locale convention is informal tú.
    - Current: `podría intentar robar su información. Su configuración de conexión`
    - Source: `Someone pretending to be the site could try to steal your info. Your connection settings could also be set up incorrectly.`
    - Suggest: `podría intentar robar tu información. Tu configuración de conexión`
    - es-MX consistently uses the informal register (1359 vs 237), and the other neterror strings in this batch use tú (revisa, vuelve a intentarlo).
- `neterror-short-desc-deceptive-blocked` — `toolkit/toolkit/neterror/netError.ftl` — "Deceptive site" is translated as "peligroso" (dangerous), which drops the deception meaning.
    - Current: `como peligroso`
    - Source: `This web page at { $hostname } has been reported as a deceptive site and has been blocked based on your security preferences.`
    - Suggest: `como sitio engañoso`
    - The en-US says the page was reported as a deceptive (phishing) site, not a dangerous one. The rendering is copied from the malware string.
- `neterror-short-desc-unwanted-blocked` — `toolkit/toolkit/neterror/netError.ftl` — "Unwanted software" is translated as "software peligroso" (dangerous software).
    - Current: `contenedor de software peligroso`
    - Source: `The site at { $hostname } has been reported as serving unwanted software and has been blocked based on your security preferences.`
    - Suggest: `distribuidor de software no deseado`
    - The en-US category is unwanted software, which is a different classification from dangerous software or malware.
- `neterror-short-desc-malware-blocked` — `toolkit/toolkit/neterror/netError.ftl` — "Sitio" is wrongly capitalised mid-sentence, and the hostname is misplaced so the site seems to have been reported "at" the host.
    - Current: `Este Sitio web fue reportado en { $hostname } como peligroso`
    - Source: `The site at { $hostname } has been reported as an attack site and has been blocked based on your security preferences.`
    - Suggest: `El sitio en { $hostname } fue reportado como sitio de ataque`
    - Spanish does not capitalise common nouns mid-sentence. The source says the site at the hostname was reported as an attack site.
- `memory-toolbar-clear-snapshots-button` — `devtools/client/memory.ftl` — Heap snapshots are translated as "capturas de pantalla" (screenshots).
    - Current: `Borrar todas las capturas de pantalla`
    - Source: `title: Delete all snapshots`
    - Suggest: `Borrar todas las instantáneas`
    - In the memory tool, snapshots are memory heap snapshots, not screenshots. The sibling string "Take snapshot" uses "instantánea".
- `memory-toolbar-record-call-stacks` — `devtools/client/memory.ftl` — "Record call stacks" is rendered as "Grabar ubicaciones" (record locations).
    - Current: `Grabar ubicaciones`
    - Source: `Record call stacks`
    - Suggest: `Grabar pilas de llamadas`
    - The en-US label is about recording call stacks, not locations.
- `memory-toolbar-view-census` — `devtools/client/memory.ftl` — The Aggregate view name is translated as the verb "Agregar" (to add).
    - Current: `(value): Agregar`
    - Source: `(value): Aggregate title: View a summary of the snapshot’s contents by aggregating objects into groups`
    - Suggest: `(value): Agregado`
    - The developer comment says Aggregate is a view name that groups objects together. "Agregar" means "add".
- `memory-toolbar-view-dominators` — `devtools/client/memory.ftl` — "Dominator tree" is rendered as "árbol denominador" (denominator tree).
    - Current: `árbol denominador`
    - Source: `(value): Dominators title: View the dominator tree and surface the largest structures in the snapshot`
    - Suggest: `árbol dominador`
    - The source and the developer comment refer to the dominator tree. "Denominador" is a different word.
- `memory-toolbar-group-by-tooltip` — `devtools/client/memory.ftl` — The interrogative "cómo" is missing its accent.
    - Current: `Cambiar como los objetos`
    - Source: `title: Change how objects are grouped`
    - Suggest: `Cambiar cómo los objetos`
    - In an indirect question meaning "how", the word takes an accent: "cómo".
- `memory-toolbar-label-by-tooltip` — `devtools/client/memory.ftl` — The interrogative "cómo" is missing its accent.
    - Current: `Cambiar como los objetos`
    - Source: `title: Change how objects are labeled`
    - Suggest: `Cambiar cómo los objetos`
    - In an indirect question meaning "how", the word takes an accent: "cómo".
- `memory-dominator-tree-state-error-full` — `devtools/client/memory.ftl` — The singular article "un" is paired with the plural noun "errores".
    - Current: `Hubo un errores`
    - Source: `There was an error while processing the dominator tree`
    - Suggest: `Hubo un error`
    - The source says "There was an error", which is singular, and "un errores" is ungrammatical.
- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — The translation says "Saving census" where the source says "Generating aggregate report".
    - Current: `Guardando censo…`
    - Source: `Generating aggregate report…`
    - Suggest: `Generando informe agregado…`
    - The en-US now reads "Generating aggregate report…". The translation still describes a save action rather than generating a report.
- `memory-snapshot-state-importing` — `devtools/client/memory.ftl` — Three periods are used instead of the ellipsis character.
    - Current: `capturas...`
    - Source: `Importing snapshot…`
    - Suggest: `capturas…`
    - The locale convention is the single ellipsis character (…), and the source uses it too.
- `memory-diffing-state-taking-diff` — `devtools/client/memory.ftl` — Three periods are used instead of the ellipsis character.
    - Current: `diferencias...`
    - Source: `Computing difference…`
    - Suggest: `diferencias…`
    - The locale convention is the single ellipsis character (…).
- `memory-diffing-state-taking-diff-full` — `devtools/client/memory.ftl` — Three periods are used instead of the ellipsis character.
    - Current: `diferencias...`
    - Source: `Computing difference…`
    - Suggest: `diferencias…`
    - The locale convention is the single ellipsis character (…).
- `memory-heap-field-shallow-size` — `devtools/client/memory.ftl` — "Shallow Size" is translated as "Permitir tamaño" ("Allow size").
    - Current: `Permitir tamaño (Bytes)`
    - Source: `(value): Shallow Size (Bytes) title: The size of the object itself`
    - Suggest: `Tamaño superficial (Bytes)`
    - The source and the developer comment describe the shallow size of an object. "Permitir" means "allow", which has nothing to do with that.
- `memory-tree-item-load-more` — `devtools/client/memory.ftl` — "Load more…" is translated as "Saber más…" ("Learn more…").
    - Current: `Saber más…`
    - Source: `Load more…`
    - Suggest: `Cargar más…`
    - The action loads more items. "Saber más" is the usual wording for a "Learn more" link.
- `memory-heap-field-name` — `devtools/client/memory.ftl` — The column label "Group" is translated as "Nombre" ("Name").
    - Current: `(value): Nombre`
    - Source: `(value): Group title: The name of this group`
    - Suggest: `(value): Grupo`
    - The en-US label is "Group". Only the tooltip talks about the group's name.
- `memory-dominator-tree-field-label` — `devtools/client/memory.ftl` — The column label "Dominator" is translated as "Etiqueta" ("Label").
    - Current: `(value): Etiqueta`
    - Source: `(value): Dominator title: The label for an object in memory`
    - Suggest: `(value): Dominador`
    - The en-US column name is "Dominator" (dominator tree). "Etiqueta" is a translation of the tooltip's wording instead.
- `memory-dominator-tree-field-label` — `devtools/client/memory.ftl` — The tooltip says "en la pila" ("in the heap/stack") where the source says "in memory".
    - Current: `un objeto en la pila`
    - Source: `(value): Dominator title: The label for an object in memory`
    - Suggest: `un objeto en memoria`
    - The en-US says "The label for an object in memory", not in the heap or stack.
- `memory-heap-field-count` — `devtools/client/memory.ftl` — The column header "Count" (a noun) is translated with the verb "Contar".
    - Current: `(value): Contar`
    - Source: `(value): Count title: The number of reachable objects in this group, excluding subgroups`
    - Suggest: `(value): Conteo`
    - The header is the noun for the number of objects, not an instruction to count.
- `memory-heap-field-total-count` — `devtools/client/memory.ftl` — "Total Count" is translated as "Total de la cuenta" ("total of the account").
    - Current: `Total de la cuenta`
    - Source: `(value): Total Count title: The number of reachable objects in this group, including subgroups`
    - Suggest: `Conteo total`
    - Here "Count" means the number of objects. "Cuenta" reads as an account or a bill.
- `memory-tree-item-gc-roots` — `devtools/client/memory.ftl` — "GC Raíces" keeps the English word order, which is ungrammatical in Spanish.
    - Current: `GC Raíces`
    - Source: `GC Roots`
    - Suggest: `Raíces del GC`
    - In Spanish the modifier follows the noun: "Raíces del GC". The header of the same panel already uses "raíces del GC".
- `network-har-request-bodies-not-included` — `devtools/client/netmonitor.ftl` — "Request" is translated as the verb "Solicitar", giving "Request bodies not included" as a command.
    - Current: `Solicitar cuerpos no incluidos.`
    - Source: `Request bodies are not included.`
    - Suggest: `Cuerpos de solicitud no incluidos.`
    - The source states that request bodies are not included. The sibling string uses "Cuerpos de respuesta no incluidos".
- `memory-heap-no-allocation-stacks` — `devtools/client/memory.ftl` — "call stacks" is translated in this message as "ubicaciones de pilas" ("stack locations").
    - Current: `No se encontraron ubicaciones de pilas. Graba la ubicación de las pilas`
    - Source: `No call stacks found. Record call stacks before taking a snapshot.`
    - Suggest: `No se encontraron pilas de llamadas. Graba las pilas de llamadas`
    - The source talks about call stacks, not locations of stacks.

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
| Files | 351 |
| Strings | 17,234 |
| Missing strings | 1,002 |
| Obsolete strings | 0 |
| Files absent from the locale | 4 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 0 |
| Text quoting a UI label that no longer matches | 2 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 151 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 119 |

### Completeness

**1,002 strings** are not translated yet, concentrated in:

- `browser/browser/newtab/newtab.ftl` — 139
- `browser/browser/preferences/preferences.ftl` — 92
- `browser/browser/browser.ftl` — 71
- `browser/browser/newtab/onboarding.ftl` — 66
- `toolkit/toolkit/about/aboutNetworking.ftl` — 41
- `browser/browser/aiWindow.ftl` — 38
- `toolkit/toolkit/about/aboutProcesses.ftl` — 28
- `toolkit/services/aboutSyncLog.ftl` — 25
- `toolkit/toolkit/pdfviewer/viewer.ftl` — 23
- `toolkit/toolkit/neterror/netError.ftl` — 22
- `browser/browser/sidebar.ftl` — 21
- `toolkit/toolkit/formautofill/formAutofill.ftl` — 19

**Files absent from the locale:**

- `browser/browser/sharePanel.ftl`
- `browser/browser/windowLock.ftl`
- `toolkit/toolkit/about/pdfFeaturesNotification.ftl`
- `toolkit/toolkit/global/rosettaNotification.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 476, `straight-double` 137, `curly-single` 79, `guillemet` 1 | **curly-double** |
| apostrophe | `typographic` 91, `straight` 37 | _mixed_ |
| ellipsis | `char` 410, `ascii` 23 | **char** |
| dash | `em` 54, `en` 1 | **em** |
| nbsp | `total` 16, `narrow` 10, `before-punctuation` 12, `space-before-punctuation` 6 | _mixed_ |
| inverted marks | `open-question` 361, `open-exclamation` 79 | **open-question** |
| register | `informal` 1299, `formal` 222 | **informal** |

---

## 2. Systemic items (decisions, not line items)

- **accesskey — 151 strings** — 151 strings. The locale kept en-US access keys rather than remapping them to its own labels. Remapping is a single decision for the locale team; it is not tracked as individual defects.
    - Affected: `addressbar-locbar-clipboard-option`, `addressbar-locbar-openpage-option`, `addressbar-locbar-quickactions-option`, `appmenu-addon-post-install-pin-toolbarbutton-checkbox`, `appmenu-help-more-troubleshooting-info`, `appmenu-help-not-deceptive`, `appmenu-homepage-controlled-changes`, `appmenu-new-tab-controlled-changes`, `appmenu-tab-hide-controlled`, `appmenu-theme-installed`, `appmenu-update-available2`, `appmenu-update-manual2` …and 138 more
- **typography — 119 strings** — 119 strings. These deviate from the convention the rest of the tree follows. Whether to normalize them is one decision.
    - Affected: `BlockMixedActiveContent`, `BlockMixedDisplayContent`, `CORSPreflightDidNotSucceed3`, `CookieRejectedByPermissionManager`, `CookieRejectedInvalidCharName`, `CookieSameSiteValueInvalid2`, `FullscreenDeniedContainerNotAllowed`, `ImageMapCircleNegativeRadius`, `ImageMapCircleWrongNumberOfCoords`, `ImageMapPolyOddNumberOfCoords`, `ImageMapPolyWrongNumberOfCoords`, `ImageMapRectBoundsError` …and 107 more

---

## 3. Open findings (182)

> **Reads as a deliberate edit (1).** The translation makes the product assert something the en-US never said. Whether that was intended cannot be told from the text, which is the problem: a user cannot tell either. Read these first.

- `toolbar-button-forget` — `browser/browser/browser.ftl` — Tooltip drops "some", claiming the button forgets the browsing history as a whole.
    - Current: `Olvidar el historial de navegación`
    - Source: `label: Forget tooltiptext: Forget about some browsing history`
    - Suggest: `Olvidar parte del historial de navegación`
    - en-US says "Forget about some browsing history". The Forget button only clears a chosen recent time range, so the Spanish claims a wider deletion than the product performs.

_Also listed under their own category below._

| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 74 |
| 3 | Degraded language (grammar, spelling, terminology) | 83 |
| 4 | Cosmetic (typography, spacing) | 25 |

### A. Functional, markup, variables & plurals

- `animation-inspector-tooltip-iteration-start` — `devtools/client/animation-inspector.ftl` — An extra "s" is appended after $time, which already carries its unit, producing output like "0.5ss".
    - Current: `({ $time }s)`
    - Source: `Iteration start: { $iterationStart } ({ $time })`
    - Suggest: `({ $time })`
    - The developer comment says $time is already formatted with animation-inspector-time-seconds (e.g. 0.5s) or is the infinity string, so adding "s" doubles the unit.

### B. Mistranslation, reversed meaning, wrong names & brand

- `restart-required-multiple-instances-answer` — `browser/browser/aboutRestartRequired.ftl` — "Restarting" is rendered as restarting the system, but the source means restarting the browser.
    - Current: `Reiniciar el sistema`
    - Source: `If one profile or instance updates while another is still open, the open one can be left on an older version. Restarting keeps everything on the same version.`
    - Suggest: `Reiniciar`
    - The page is about restarting Firefox. Telling users to restart the operating system is wrong.
- `restart-required-single-instance-answer-2` — `browser/browser/aboutRestartRequired.ftl` — "Restarting" is rendered as restarting the device, but the source means restarting the browser.
    - Current: `Reiniciar el dispositivo`
    - Source: `This can happen during a long browsing session, or when your operating system updates { -brand-short-name }. Restarting keeps { -brand-short-name } secure and working normally.`
    - Suggest: `Reiniciar`
    - The en-US refers to restarting Firefox, not the device.
- `aiwindow-starter-scroll-start` — `browser/browser/aiWindow.ftl` — "Scroll back" is rendered as "Volver atrás" (go back), which suggests navigating back rather than scrolling.
    - Current: `Volver atrás`
    - Source: `aria-label: Scroll back tooltiptext: Scroll back`
    - Suggest: `Desplázate hacia atrás`
    - The control scrolls the list, and the paired string "Scroll forward" is rendered as "Desplázate hacia adelante".
- `smartwindow-group-tabs-loading` — `browser/browser/autoTabGrouping.ftl` — Translation says it is searching for tabs that have useful groups, rather than checking tabs to form groups.
    - Current: `Buscando pestañas con grupos útiles…`
    - Source: `Checking tabs for useful groups…`
    - Suggest: `Revisando las pestañas para formar grupos útiles…`
    - The developer comment says the model forms new groups from the open tabs and is not searching for existing tab groups. The Spanish suggests it is searching for tabs that already have groups.
- `safebrowsing-reported-attack-site-message` — `browser/browser/browser.ftl` — "Reported Attack Site!" is rendered as "This website is dangerous!", which drops that the site was reported as an attack site.
    - Current: `¡Este sitio web es peligroso!`
    - Source: `Reported Attack Site!`
    - Suggest: `¡Sitio de ataque reportado!`
    - The source says the site was reported as an attack site. The translation drops both "reported" and "attack", which breaks consistency with the sibling strings (e.g. "¡Sitio peligroso reportado!").
- `safebrowsing-reported-unwanted-site-message` — `browser/browser/browser.ftl` — "Unwanted software" is translated as "software malicioso" (malware).
    - Current: `software malicioso`
    - Source: `Reported Unwanted Software Site!`
    - Suggest: `software no deseado`
    - Safe Browsing keeps unwanted software as a separate category from malware, which has its own warning. "Malicioso" mislabels the category.
- `toolbar-button-forget` — `browser/browser/browser.ftl` — Tooltip drops "some", claiming the button forgets the browsing history as a whole.
    - Current: `Olvidar el historial de navegación`
    - Source: `label: Forget tooltiptext: Forget about some browsing history`
    - Suggest: `Olvidar parte del historial de navegación`
    - en-US says "Forget about some browsing history". The Forget button only clears a chosen recent time range, so the Spanish claims a wider deletion than the product performs.
- `toolbar-edit-controls` — `browser/browser/browser.ftl` — "Editar controles" means "edit the controls"; the source names the group of editing controls (cut/copy/paste).
    - Current: `Editar controles`
    - Source: `label: Edit controls title: Edit controls`
    - Suggest: `Controles de edición`
    - This is the toolbar item that holds the Cut/Copy/Paste buttons, parallel to "Zoom Controls". "Edit" is a modifier here, not a verb.
- `ip-protection-autostart-checkbox` — `browser/browser/ipProtection.ftl` — "When I open" is translated as "Cuando visito" ("When I visit").
    - Current: `Cuando visito { -brand-short-name }`
    - Source: `label: When I open { -brand-short-name }`
    - Suggest: `Cuando abro { -brand-short-name }`
    - The en-US means launching the browser; "visitar" is the word for visiting a site, not opening an application.
- `ip-protection-delete-all-site-rules-message` — `browser/browser/ipProtection.ftl` — "todas las reglas del sitio web" reads as the rules of one website, not all website rules.
    - Current: `¿Eliminar todas las reglas del sitio web?`
    - Source: `Delete all website rules?`
    - Suggest: `¿Eliminar todas las reglas de sitios web?`
    - The source deletes every per-website rule, across all sites. The singular "del sitio web" points to a single site.
- `ipprotection-message-default-browser-confirmation` — `browser/browser/ipProtection.ftl` — The message says 'thanks for always using' instead of 'thanks for making it your default'.
    - Current: `Gracias por usar siempre { -brand-short-name }`
    - Source: `heading: {$additionalLocationsCount ->} [one] You’ve got { $additionalLocationsCount } more VPN location [other] You’ve got { $additionalLocationsCount } more VPN locations message: Thanks for making { -brand-short-name…`
    - Suggest: `Gracias por establecer { -brand-short-name } como tu navegador predeterminado`
    - The en-US thanks the user for setting Firefox as the default browser, which is the action that unlocked the extra locations. The translation thanks them for always using it and drops the 'default browser' meaning.
- `ipprotection-site-inclusions-callout-secondary-button-lapsed-users` — `browser/browser/ipProtection.ftl` — "Dismiss" translated as "Ahora no" (Not now), duplicating the other button's label.
    - Current: `No ahora`
    - Source: `Dismiss`
    - Suggest: `Descartar`
    - The en-US is "Dismiss", not "Not now"; the sibling string "Not now" is already rendered "Ahora no". Also the word order "No ahora" is not idiomatic.
- `migration-safari-password-import-post-sequoia-step2` — `browser/browser/migrationWizard.ftl` — The menu path "Export All Passwords to File…" lost the "to File" part.
    - Current: `Exportar todas las contraseñas…`
    - Source: `From the menu bar at the top of the screen, choose File > Export All Passwords to File…`
    - Suggest: `Exportar todas las contraseñas a un archivo…`
    - The source names the actual macOS menu item "Export All Passwords to File…"; omitting "to File" makes the instruction not match the UI the user must find.
- `refresh-reinstalled-profile-infobar-message` — `browser/browser/newtab/asrouter.ftl` — "you’ve reinstalled" turned into an impersonal passive, dropping the second person.
    - Current: `Parece que se ha reinstalado { -brand-short-name }.`
    - Source: `Looks like you’ve reinstalled { -brand-short-name }. Want us to clean it up for a fresh, like-new experience?`
    - Suggest: `Parece que has reinstalado { -brand-short-name }.`
    - The en-US addresses the user directly ("you've reinstalled"); the Spanish removes the agent.
- `newtab-privacy-message-info-9` — `browser/browser/newtab/newtab.ftl` — "go-to browser for built-in privacy" rendered as making Firefox the default browser, changing the meaning.
    - Current: `Utiliza { -brand-short-name } como navegador predeterminado para una protección de privacidad integrada.`
    - Source: `Make { -brand-short-name } your go-to browser for built-in privacy.`
    - Suggest: `Haz de { -brand-short-name } tu navegador de referencia por su privacidad integrada.`
    - The en-US says to make Firefox your go-to browser thanks to its built-in privacy, not to set it as the system default browser (though the CTA is "Make default", the message itself does not say "predeterminado"); the Spanish also reverses the causal relation, stating the purpose is to get privacy protection.
- `newtab-weather-menu-weather-display` — `browser/browser/newtab/newtab.ftl` — "Mostrar el clima" ("Show the weather") mistranslates the label for the weather display-mode submenu.
    - Current: `Mostrar el clima`
    - Source: `Weather Display`
    - Suggest: `Vista del clima`
    - In English, "Weather Display" is the label of a submenu for choosing a view (Simple or Detailed). "Mostrar el clima" reads as a command to show the weather, which is a different action.
- `smartwindow-onboarding-title` — `browser/browser/newtab/onboarding.ftl` — "Make it your go-to" mistranslated as "use it as a starting point".
    - Current: `Utiliza { -smart-window-brand-name } como punto de partida`
    - Source: `Make { -smart-window-brand-name } your go-to`
    - Suggest: `Haz de { -smart-window-brand-name } tu opción preferida`
    - en-US "your go-to" means the preferred/default choice, not a "punto de partida" (starting point).
- `smartwindow-sidebar-auto-open-callout-body` — `browser/browser/newtab/onboarding.ftl` — Present-tense "You can still open it" rendered as future, dropping "still".
    - Current: `Podrás abrirlo cuando lo necesites.`
    - Source: `You can still open it whenever you need it.`
    - Suggest: `Aún puedes abrirlo cuando lo necesites.`
    - en-US says "You can still open it whenever you need it" — present ability with "still"; the Spanish states a future capability and omits "still".
- `security-technical-ct-compliant` — `browser/browser/pageInfo.ftl` — The policy's name is mistranslated as "certificado de transparencia" ("transparency certificate").
    - Current: `política de certificado de transparencia`
    - Source: `This website complies with the Certificate Transparency policy.`
    - Suggest: `política de Transparencia de certificados`
    - Certificate Transparency is about making certificates transparent. It is not a certificate of transparency.
- `security-technical-encrypted` — `browser/browser/pageInfo.ftl` — The key size reads as a separate item followed by a meaningless "llaves bit" instead of "N-bit keys".
    - Current: `{ $keySize }, llaves bit`
    - Source: `value: Connection Encrypted ({ $algorithm }, { $keySize } bit keys, { $protocol })`
    - Suggest: `claves de { $keySize } bits`
    - The source says "{ $keySize } bit keys". The comma breaks the number off from the keys, and "llaves bit" is meaningless. The broken-encryption string already uses "claves de { $keySize } bits".
- `passports-no-passports-stored-message` — `browser/browser/preferences/preferences.ftl` — "No passports added" translated as "No hay pasaportes guardados" (stored/saved).
    - Current: `No hay pasaportes guardados`
    - Source: `label: No passports added`
    - Suggest: `No se han agregado pasaportes`
    - The source label says "added", not "stored"; the developer comment distinguishes stored vs. the label wording.
- `security-privacy-issue-warning-doh2` — `browser/browser/preferences/preferences.ftl` — "sites you’re about to visit" translated as "sitios que visitas", losing the future sense.
    - Current: `conozca los sitios que visitas`
    - Source: `description: DNS over HTTPS helps hide what sites you’re about to visit from your network provider. label: DNS over HTTPS is disabled`
    - Suggest: `conozca los sitios que estás por visitar`
    - The en-US refers to sites the user is about to visit; the Spanish states sites the user visits generally.
- `security-privacy-issue-warning-ech2` — `browser/browser/preferences/preferences.ftl` — "sites you’re about to visit" translated as "sitios que visitas", losing the future sense.
    - Current: `conozca los sitios que visitas`
    - Source: `description: Encrypted Client Hello helps hide what sites you’re about to visit from your network provider. label: Encrypted Client Hello is disabled`
    - Suggest: `conozca los sitios que estás por visitar`
    - The en-US refers to sites the user is about to visit; the Spanish states sites the user visits generally.
- `edit-controls.label` — `browser/chrome/browser/customizableui/customizableWidgets.properties` — "Edit controls" (a noun phrase naming the cut/copy/paste widget) rendered as an imperative verb phrase "Editar controles".
    - Current: `Editar controles`
    - Source: `Edit controls`
    - Suggest: `Controles de edición`
    - In customizableWidgets, "Edit controls" is the name of the toolbar widget containing Cut/Copy/Paste, i.e. "editing controls", not an instruction to edit controls.
- `create-icons-desc` — `browser/installer/custom.ftl` — The plural "icons" is rendered as the singular "el ícono".
    - Current: `Crear el ícono para`
    - Source: `Create icons for { $BrandShortName }:`
    - Suggest: `Crear íconos para`
    - The source offers several icons (desktop, Start menu, taskbar). A singular definite article suggests only one icon.
- `icons-taskbar` — `browser/installer/custom.ftl` — "Taskbar" is translated as "barra de herramientas" (toolbar).
    - Current: `En mi barra de herramientas`
    - Source: `(value): On my taskbar accesskey: t`
    - Suggest: `En mi barra de tareas`
    - The Windows taskbar is "barra de tareas". "Barra de herramientas" means toolbar, which is a different UI element.
- `maintenance-service-checkbox-desc` — `browser/installer/custom.ftl` — Checkbox label reads "Installation and maintenance service" instead of "Install Maintenance Service".
    - Current: `Servicio de instalación y mantenimiento`
    - Source: `(value): Install Maintenance Service accesskey: M`
    - Suggest: `Instalar servicio de mantenimiento`
    - The en-US is an action (install the Maintenance Service). The translation names a different service, "installation and maintenance service".
- `mui-untext-confirm-title` — `browser/installer/mui.ftl` — The confirmation page title says "Uninstalling" instead of "Uninstall".
    - Current: `Desinstalando { $BrandFullNameDA }`
    - Source: `Uninstall { $BrandFullNameDA }`
    - Suggest: `Desinstalar { $BrandFullNameDA }`
    - The en-US title is an action label on the confirmation page, shown before anything is removed. The progressive "Desinstalando" says uninstallation is already happening, and it repeats the separate "Uninstalling" title.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — 'Script Animation' (an animation created by script) is rendered as 'animation script'.
    - Current: `Guión de animación`
    - Source: `{ $name } — Script Animation`
    - Suggest: `Animación de script`
    - The en-US labels an animation type created through script, parallel to 'CSS Animation'. 'Guión de animación' means 'animation script', which is a different thing.
- `animation-inspector-script-animation-unnamed` — `devtools/client/animation-inspector.ftl` — 'Script Animation' is rendered as 'animation script'.
    - Current: `Guión de animación`
    - Source: `Script Animation`
    - Suggest: `Animación de script`
    - This is the same label as the named variant. It refers to an animation created by script, not to a script for an animation.
- `boxmodel-offset-parent` — `devtools/client/boxmodel.ftl` — CSS "offset" (offset parent) translated as "ajuste" (adjustment).
    - Current: `ajuste`
    - Source: `offset`
    - Suggest: `desplazamiento`
    - The label marks the element's offset parent. "ajuste" means adjustment or setting and doesn't convey the term.
- `boxmodel-offset-parent-title` — `devtools/client/boxmodel.ftl` — "Offset parent" rendered as "offset of the parent", which inverts the noun relationship.
    - Current: `Desplazamiento del padre del elemento seleccionado`
    - Source: `Offset parent of the selected element`
    - Suggest: `Padre de desplazamiento del elemento seleccionado`
    - "Offset parent" is the ancestor the element is positioned against, not the parent's offset.
- `changes-inline-stylesheet-label` — `devtools/client/changes.ftl` — "Inline" (inline stylesheet) translated as "in the message body".
    - Current: `En el cuerpo del mensaje`
    - Source: `Inline`
    - Suggest: `En línea`
    - The comment says this labels changes to an inline <style> element. "En el cuerpo del mensaje" comes from an email context and is meaningless here.
- `debugger-editor-continue-to-here` — `devtools/client/debugger.ftl` — "Continuar aquí" means "continue here", but the action resumes execution until it reaches this line.
    - Current: `Continuar aquí`
    - Source: `accesskey: H label: Continue to here`
    - Suggest: `Continuar hasta aquí`
    - The developer comment says the action resumes execution until it reaches the line. That requires "hasta aquí" ("up to here"), not "aquí".
- `debugger-source-tree-remove-directory-root` — `devtools/client/debugger.ftl` — "Eliminar directorio raíz" reads as deleting the root directory, but the action only removes the directory-root setting.
    - Current: `Eliminar directorio raíz`
    - Source: `accesskey: R label: Remove directory root`
    - Suggest: `Quitar raíz de directorio`
    - This action undoes "Set directory root" ("Establecer raíz de directorio"). Rendering it as "directorio raíz" suggests that a directory gets deleted.
- `device-type-custom` — `devtools/client/device.ftl` — The device category "Custom" is translated as the verb "Personalizar" instead of the adjective "Personalizado".
    - Current: `Personalizar`
    - Source: `Custom`
    - Suggest: `Personalizado`
    - This sits in a list of device types (Teléfonos, Tabletas, …), so "Custom" is a category label meaning custom-made, not the action "customize".
- `font-inspector-custom-instance-name` — `devtools/client/font-inspector.ftl` — "Custom" as the name of a dropdown entry is translated as the verb "Personalizar" (Customize) instead of an adjective.
    - Current: `Personalizar`
    - Source: `Custom`
    - Suggest: `Personalizada`
    - The developer comment says this is the name of the instance entry that holds settings the user adjusted by hand. That calls for the adjective "Personalizada", agreeing with "instancia". The verb "Personalizar" reads as an action.
- `memory-dominator-tree-field-label` — `devtools/client/memory.ftl` — The column label "Dominator" is translated as "Etiqueta" ("Label").
    - Current: `(value): Etiqueta`
    - Source: `(value): Dominator title: The label for an object in memory`
    - Suggest: `(value): Dominador`
    - The en-US column name is "Dominator" (dominator tree). "Etiqueta" is a translation of the tooltip's wording instead.
- `memory-dominator-tree-field-label` — `devtools/client/memory.ftl` — The tooltip says "en la pila" ("in the heap/stack") where the source says "in memory".
    - Current: `un objeto en la pila`
    - Source: `(value): Dominator title: The label for an object in memory`
    - Suggest: `un objeto en memoria`
    - The en-US says "The label for an object in memory", not in the heap or stack.
- `memory-heap-field-name` — `devtools/client/memory.ftl` — The column label "Group" is translated as "Nombre" ("Name").
    - Current: `(value): Nombre`
    - Source: `(value): Group title: The name of this group`
    - Suggest: `(value): Grupo`
    - The en-US label is "Group". Only the tooltip talks about the group's name.
- `memory-heap-field-shallow-size` — `devtools/client/memory.ftl` — "Shallow Size" is translated as "Permitir tamaño" ("Allow size").
    - Current: `Permitir tamaño (Bytes)`
    - Source: `(value): Shallow Size (Bytes) title: The size of the object itself`
    - Suggest: `Tamaño superficial (Bytes)`
    - The source and the developer comment describe the shallow size of an object. "Permitir" means "allow", which has nothing to do with that.
- `memory-heap-field-total-count` — `devtools/client/memory.ftl` — "Total Count" is translated as "Total de la cuenta" ("total of the account").
    - Current: `Total de la cuenta`
    - Source: `(value): Total Count title: The number of reachable objects in this group, including subgroups`
    - Suggest: `Conteo total`
    - Here "Count" means the number of objects. "Cuenta" reads as an account or a bill.
- `memory-heap-no-allocation-stacks` — `devtools/client/memory.ftl` — "call stacks" is translated in this message as "ubicaciones de pilas" ("stack locations").
    - Current: `No se encontraron ubicaciones de pilas. Graba la ubicación de las pilas`
    - Source: `No call stacks found. Record call stacks before taking a snapshot.`
    - Suggest: `No se encontraron pilas de llamadas. Graba las pilas de llamadas`
    - The source talks about call stacks, not locations of stacks.
- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — The translation says "Saving census" where the source says "Generating aggregate report".
    - Current: `Guardando censo…`
    - Source: `Generating aggregate report…`
    - Suggest: `Generando informe agregado…`
    - The en-US now reads "Generating aggregate report…". The translation still describes a save action rather than generating a report.
- `memory-toolbar-clear-snapshots-button` — `devtools/client/memory.ftl` — Heap snapshots are translated as "capturas de pantalla" (screenshots).
    - Current: `Borrar todas las capturas de pantalla`
    - Source: `title: Delete all snapshots`
    - Suggest: `Borrar todas las instantáneas`
    - In the memory tool, snapshots are memory heap snapshots, not screenshots. The sibling string "Take snapshot" uses "instantánea".
- `memory-toolbar-record-call-stacks` — `devtools/client/memory.ftl` — "Record call stacks" is rendered as "Grabar ubicaciones" (record locations).
    - Current: `Grabar ubicaciones`
    - Source: `Record call stacks`
    - Suggest: `Grabar pilas de llamadas`
    - The en-US label is about recording call stacks, not locations.
- `memory-toolbar-view-census` — `devtools/client/memory.ftl` — The Aggregate view name is translated as the verb "Agregar" (to add).
    - Current: `(value): Agregar`
    - Source: `(value): Aggregate title: View a summary of the snapshot’s contents by aggregating objects into groups`
    - Suggest: `(value): Agregado`
    - The developer comment says Aggregate is a view name that groups objects together. "Agregar" means "add".
- `memory-toolbar-view-dominators` — `devtools/client/memory.ftl` — "Dominator tree" is rendered as "árbol denominador" (denominator tree).
    - Current: `árbol denominador`
    - Source: `(value): Dominators title: View the dominator tree and surface the largest structures in the snapshot`
    - Suggest: `árbol dominador`
    - The source and the developer comment refer to the dominator tree. "Denominador" is a different word.
- `memory-tree-item-load-more` — `devtools/client/memory.ftl` — "Load more…" is translated as "Saber más…" ("Learn more…").
    - Current: `Saber más…`
    - Source: `Load more…`
    - Suggest: `Cargar más…`
    - The action loads more items. "Saber más" is the usual wording for a "Learn more" link.
- `network-har-request-bodies-not-included` — `devtools/client/netmonitor.ftl` — "Request" is translated as the verb "Solicitar", giving "Request bodies not included" as a command.
    - Current: `Solicitar cuerpos no incluidos.`
    - Source: `Request bodies are not included.`
    - Suggest: `Cuerpos de solicitud no incluidos.`
    - The source states that request bodies are not included. The sibling string uses "Cuerpos de respuesta no incluidos".
- `network-request-list-copy-request-headers` — `devtools/client/netmonitor.ftl` — "Request Headers" is rendered as "requested headers" instead of the headers of the request.
    - Current: `Copiar encabezados solicitados`
    - Source: `accesskey: q label: Copy Request Headers`
    - Suggest: `Copiar encabezados de solicitud`
    - In en-US, "Request Headers" means the HTTP headers sent with the request. "Encabezados solicitados" means headers that were asked for, which is a different meaning. The item next to it uses "encabezados de respuesta", so "encabezados de solicitud" is the parallel form.
- `perftools-presets-networking-with-logs-description` — `devtools/client/perftools.ftl` — "networking logs" rendered as "registros de tráfico" and "the URLs you visit" changed to past tense.
    - Current: `incluyendo registros de tráfico`
    - Source: `Preset for investigating networking bugs in { -brand-shorter-name }, including networking logs. These logs may contain sensitive information such as the URLs you visit.`
    - Suggest: `incluyendo registros de red`
    - The source says "including networking logs"; "registros de tráfico" (traffic logs) is a different term, inconsistent with "errores de red" used in the same string for "networking".
- `options-reopen-toolbox-message` — `devtools/client/toolbox-options.ftl` — "reopening the toolbox" translated as "reiniciar la caja de herramientas" (restarting).
    - Current: `(Requiere reiniciar la caja de herramientas)`
    - Source: `(requires reopening the toolbox)`
    - Suggest: `(requiere volver a abrir la caja de herramientas)`
    - The source says the toolbox must be reopened, not restarted; also the source is lowercase inside parentheses.
- `browserconsole-parent-process-title` — `devtools/shared/webconsole.ftl` — The title is mistranslated with scrambled word order, so it names the parent process instead of the Browser Console.
    - Current: `Proceso padre del Navegador Consola`
    - Source: `Parent process Browser Console`
    - Suggest: `Consola del navegador del proceso padre`
    - The en-US means "the Browser Console for the parent process". The Spanish reads "parent process of the Browser Console", with a non-Spanish noun order ("Navegador Consola").
- `webconsole-editor-toolbar-pretty-print-button-tooltip` — `devtools/shared/webconsole.ftl` — The action 'pretty print the expression' is rendered as a noun phrase meaning 'expression of pretty printing'.
    - Current: `Expresión de impresión bonita`
    - Source: `Pretty print expression`
    - Suggest: `Formatear la expresión`
    - In the source, 'Pretty print' is the verb and 'expression' is its object, describing the button's action. The Spanish names a kind of expression, and 'impresión bonita' is a literal rendering that doesn't say the code gets formatted.
- `webconsole-filter-input-placeholder` — `devtools/shared/webconsole.ftl` — The placeholder says "output of the filter" when the English tells the user to filter the output.
    - Current: `Salida del filtro`
    - Source: `Filter Output`
    - Suggest: `Filtrar salida`
    - In "Filter Output", "Filter" is a verb: the box filters the console output. "Salida del filtro" turns it into a noun phrase meaning the filter's output.
- `webconsole-group-csp` — `devtools/shared/webconsole.ftl` — The HTTP header name “Content-Security-Policy” was translated even though the developer comment says not to translate it.
    - Current: `Advertencias de política de seguridad de contenido`
    - Source: `Content-Security-Policy warnings`
    - Suggest: `Advertencias de Content-Security-Policy`
    - The developer comment says “Content-Security-Policy” is the name of an HTTP header and should not be translated. The translation renders it as “política de seguridad de contenido”, so developers can no longer see which header the warnings refer to.
- `webconsole-level-log` — `devtools/shared/webconsole.ftl` — "Log" (the console log level) was translated as "Iniciar sesión", which means "sign in".
    - Current: `Iniciar sesión`
    - Source: `Log`
    - Suggest: `Registro`
    - This is the name of a console message level, alongside Warning and Info. It is not the action of logging in.
- `webconsole-menu-open-in-network-panel` — `devtools/shared/webconsole.ftl` — The indefinite article makes it sound like some new panel, not the existing Network panel.
    - Current: `Abrir en un panel de red`
    - Source: `accesskey: N label: Open in Network Panel`
    - Suggest: `Abrir en el panel de red`
    - The command opens the request in the single Network panel of the DevTools. "un panel" wrongly suggests a new or arbitrary panel.
- `webconsole-message-toggle-details` — `devtools/shared/webconsole.ftl` — The English word "hide" was left untranslated inside the Spanish tooltip.
    - Current: `Mostrar/hide`
    - Source: `Show/hide message details.`
    - Suggest: `Mostrar/ocultar`
    - The tooltip mixes Spanish and English. The sibling string webconsole-group-toggle uses "Mostrar/ocultar".
- _…and 22 more; see `state/` for the full list._

### C. Grammar, agreement & spelling

- `browser-neterror-short-desc-unknown-protocol-found` — `browser/browser/aboutNetError.ftl` — Interrogative "cómo" is missing its accent.
    - Current: `no sabe como abrir`
    - Source: `{ -brand-short-name } doesn’t know how to open this address, because one of the following protocols ({ $protocols }) isn’t associated with any program or is not allowed in this context.`
    - Suggest: `no sabe cómo abrir`
    - "cómo" introduces an indirect question here ("doesn't know how to open"), so it needs the written accent.
- `about-private-browsing-relay-promo-link-text` — `browser/browser/aboutPrivateBrowsing.ftl` — Missing accent in "electronico".
    - Current: `correo electronico`
    - Source: `Try email masks`
    - Suggest: `correo electrónico`
    - The correct spelling is "electrónico", and the neighbouring strings use it.
- `keyword-uri-fixup-go-to-button` — `browser/browser/browser.ftl` — Affirmative "Sí" is missing its accent.
    - Current: `Si, llévame`
    - Source: `accesskey: Y label: Yes, take me to { $hostName }`
    - Suggest: `Sí, llévame`
    - "Yes" in Spanish is "Sí"; "Si" without the accent is the conjunction "if".
- `customize-mode-toolbarspring` — `browser/browser/customizeMode.ftl` — English-style title case: Spanish capitalizes only the first word of a label.
    - Current: `Espacio Flexible`
    - Source: `title: Flexible Space`
    - Suggest: `Espacio flexible`
    - Spanish capitalization rules don't use title case, so 'Flexible' shouldn't be capitalized in this toolbar item title.
- `downloads-cmd-show-description-3` — `browser/browser/downloads.ftl` — "Carpeta" is capitalized in the middle of the label, which Spanish doesn't do.
    - Current: `Mostrar en Carpeta`
    - Source: `{$sel_1 ->} [macos] Show in Finder [other] Show in Folder`
    - Suggest: `Mostrar en carpeta`
    - Spanish UI labels use sentence case. "carpeta" is a common noun, not a proper name like Finder, so it shouldn't take a capital letter.
- `downloads-content-analysis-timeout-error` — `browser/browser/downloads.ftl` — The sentence is ungrammatical: { $agent } sits as a loose subject before "se agotó el tiempo de espera", whose subject is actually "el tiempo".
    - Current: `{ $agent } se agotó el tiempo de espera, por lo que este archivo fue bloqueado.`
    - Source: `{ $agent } timed out, so this file was blocked.`
    - Suggest: `Se agotó el tiempo de espera de { $agent }, por lo que este archivo fue bloqueado.`
    - In Spanish "agotarse el tiempo" takes "el tiempo" as its subject. The agent therefore has to be attached with "de" ("el tiempo de espera de X"), or the sentence has to be rephrased, so that it correctly says that { $agent } timed out.
- `genai-more-actions-ai-provider` — `browser/browser/genai.ftl` — Missing personal preposition "a" before the provider being asked.
    - Current: `Preguntar { $provider }`
    - Source: `label: Ask { $provider }`
    - Suggest: `Preguntar a { $provider }`
    - "Preguntar" takes the person or entity being asked with "a"; the sibling string correctly reads "Preguntar a la IA".
- `jump-list-task-new-window` — `browser/browser/jumpLists.ftl` — Typo: "venta" (sale) instead of "ventana" (window).
    - Current: `una nueva venta de navegación`
    - Source: `description: Open a new browser window. label: Open new window`
    - Suggest: `una nueva ventana de navegación`
    - The en-US says "browser window". "Venta" is a misspelling that turns it into a different word meaning "sale".
- `launch-on-login-autostart-infobar-message` — `browser/browser/newtab/asrouter.ftl` — "mas" is missing its accent; should be "más adelante".
    - Current: `Puedes cambiar esta preferencia mas adelante en los ajustes.`
    - Source: `{ -brand-short-name } now starts up when you sign in to Windows. You can always change this later in settings.`
    - Suggest: `Puedes cambiar esta preferencia más adelante en los ajustes.`
    - "más" (adverb of quantity/time) requires the accent; "mas" means "but".
- `security-technical-encrypted` — `browser/browser/pageInfo.ftl` — "Conección" is misspelled, and "encriptada" doesn't match the "cifrado" used in the other strings.
    - Current: `Conección encriptada`
    - Source: `value: Connection Encrypted ({ $algorithm }, { $keySize } bit keys, { $protocol })`
    - Suggest: `Conexión cifrada`
    - The correct spelling is "Conexión". The sibling strings consistently use "cifrado/cifrada".
- `security-technical-mixed-content-description` — `browser/browser/pageInfo.ftl` — The extra "que" turns the sentence into a fragment with no main verb.
    - Current: `Partes de la página que estás viendo que no fueron cifradas`
    - Source: `Parts of the page you are viewing were not encrypted before being transmitted over the Internet.`
    - Suggest: `Partes de la página que estás viendo no fueron cifradas`
    - The source is a complete statement. The second "que" makes it a noun phrase with no main verb.
- `security-technical-weak-cipher` — `browser/browser/pageInfo.ftl` — The adjective has the wrong gender: "privado" refers to the feminine noun "conexión".
    - Current: `no es privado`
    - Source: `Your connection to this website uses weak encryption and is not private. Other people can view your information or modify the website’s behavior.`
    - Suggest: `no es privada`
    - The subject is "Tu conexión", which is feminine.
- `perm-fullscreen-prompt-canceled` — `browser/browser/permissions.ftl` — Word order puts "DOM" in the wrong place, so the phrase reads as "entering into the DOM in fullscreen".
    - Current: `antes de entrar en DOM a pantalla completa`
    - Source: `Canceled pending permission requests: permission requests should not be issued before entering DOM fullscreen.`
    - Suggest: `antes de entrar en pantalla completa DOM`
    - en-US means entering "DOM fullscreen" mode. The sibling string perm-fullscreen-exited renders this correctly as "pantalla completa DOM", but this phrasing makes "DOM" the place being entered.
- `extension-controlling-proxy-config-noicon` — `browser/browser/preferences/preferences.ftl` — "como" needs an accent here because it is the interrogative "cómo" (how).
    - Current: `controla como`
    - Source: `<strong>{ $name }</strong> controls how { -brand-short-name } connects to the internet.`
    - Suggest: `controla cómo`
    - In "controls how … connects", "how" starts an indirect question, and Spanish spelling requires the accent: "cómo".
- `un-survey-checkbox-label` — `browser/installer/custom.ftl` — The preposition "a" is missing before the indirect object "Mozilla".
    - Current: `Dile Mozilla`
    - Source: `Tell Mozilla why you uninstalled { $BrandShortName }`
    - Suggest: `Dile a Mozilla`
    - Spanish needs "a" before a named indirect object: "Dile a Mozilla por qué…".
- `mui-text-abort-subtitle` — `browser/installer/mui.ftl` — The past-tense verb "completó" is missing its accent.
    - Current: `no se completo correctamente`
    - Source: `Setup was not completed successfully.`
    - Suggest: `no se completó correctamente`
    - Without the accent, "completo" reads as "I complete" (or the adjective "complete") instead of "was completed". The uninstall version of this string writes "completó" correctly.
- `animation-inspector-script-animation-unnamed` — `devtools/client/animation-inspector.ftl` — 'Guión' carries an accent that current orthography drops.
    - Current: `Guión`
    - Source: `Script Animation`
    - Suggest: `Guion`
    - Under RAE 2010 rules, 'guion' is a monosyllable and takes no accent. This applies only if the word is kept.
- `manifest-icon-img-title-no-sizes` — `devtools/client/application.ftl` — Wrong word / duplicated word: perftools-thread-jvm-pool ("creador" → "creados", devtools/perftools.ftl); manifest-icon-img-title-no-sizes (see devtools terminology); accessibility-text-label-issue-figure ("más más", devtools/accessibility.ftl); inactive-css-not-grid-or-flex-item ("un un ítem", devtools/tooltips.ftl); permissions-exceptions-manage-etp-desc ("clic en en", preferences/permissions.ft…
    - Source: `Unspecified size icon`
- `debugger-editor-jump-to-generated-location` — `devtools/client/debugger.ftl` — Gender agreement error: the adjective is masculine but "ubicación" is feminine.
    - Current: `ubicación generado`
    - Source: `accesskey: m label: Jump to generated location`
    - Suggest: `ubicación generada`
    - "ubicación" is a feminine noun, so the adjective must be "generada".
- `memory-dominator-tree-state-error-full` — `devtools/client/memory.ftl` — The singular article "un" is paired with the plural noun "errores".
    - Current: `Hubo un errores`
    - Source: `There was an error while processing the dominator tree`
    - Suggest: `Hubo un error`
    - The source says "There was an error", which is singular, and "un errores" is ungrammatical.
- `memory-heap-field-count` — `devtools/client/memory.ftl` — The column header "Count" (a noun) is translated with the verb "Contar".
    - Current: `(value): Contar`
    - Source: `(value): Count title: The number of reachable objects in this group, excluding subgroups`
    - Suggest: `(value): Conteo`
    - The header is the noun for the number of objects, not an instruction to count.
- `memory-toolbar-group-by-tooltip` — `devtools/client/memory.ftl` — The interrogative "cómo" is missing its accent.
    - Current: `Cambiar como los objetos`
    - Source: `title: Change how objects are grouped`
    - Suggest: `Cambiar cómo los objetos`
    - In an indirect question meaning "how", the word takes an accent: "cómo".
- `memory-toolbar-label-by-tooltip` — `devtools/client/memory.ftl` — The interrogative "cómo" is missing its accent.
    - Current: `Cambiar como los objetos`
    - Source: `title: Change how objects are labeled`
    - Suggest: `Cambiar cómo los objetos`
    - In an indirect question meaning "how", the word takes an accent: "cómo".
- `memory-tree-item-gc-roots` — `devtools/client/memory.ftl` — "GC Raíces" keeps the English word order, which is ungrammatical in Spanish.
    - Current: `GC Raíces`
    - Source: `GC Roots`
    - Suggest: `Raíces del GC`
    - In Spanish the modifier follows the noun: "Raíces del GC". The header of the same panel already uses "raíces del GC".
- `network-request-list-remove-override` — `devtools/client/netmonitor.ftl` — English title case is copied into Spanish.
    - Current: `Eliminar Anulación de Red`
    - Source: `accesskey: m label: Remove Network Override`
    - Suggest: `Eliminar anulación de red`
    - Spanish labels use sentence case, and sibling labels in the same menu do.
- `network-request-list-set-override` — `devtools/client/netmonitor.ftl` — English title case is copied into Spanish.
    - Current: `Establecer Anulación de Red`
    - Source: `accesskey: O label: Set Network Override`
    - Suggest: `Establecer anulación de red`
    - Spanish labels use sentence case, and sibling labels such as "Abrir en una nueva pestaña" already do.
- `webconsole-commands-start-tracing-to-profiler` — `devtools/shared/webconsole-commands.ftl` — "hacía" is misspelled: the preposition "hacia" takes no accent.
    - Current: `hacía el perfilador`
    - Source: `Started tracing to the Profiler. The traces will be displayed in the profiler on stop.`
    - Suggest: `hacia el perfilador`
    - "hacía" is a form of the verb hacer. The preposition meaning "toward" is "hacia".
- `webconsole-menu-save-all-messages-file` — `devtools/shared/webconsole.ftl` — "Guardar … al archivo" is unidiomatic and suggests a file that already exists.
    - Current: `Guardar todos los mensajes al archivo`
    - Source: `accesskey: F label: Save all Messages to File`
    - Suggest: `Guardar todos los mensajes en un archivo`
    - "Save to File" means saving into a new file the user picks. In Spanish that is "guardar en un archivo"; "al archivo" is the wrong preposition and article.
- `webconsole-settings-button-tooltip` — `devtools/shared/webconsole.ftl` — Singular 'Ajuste' used for the plural 'Settings'.
    - Current: `Ajuste de la consola`
    - Source: `Console Settings`
    - Suggest: `Ajustes de la consola`
    - 'Console Settings' refers to the settings menu. The singular 'Ajuste' reads as 'adjustment' rather than 'settings'.
- `a11y-android-role-combobox` — `dom/dom/accessible.ftl` — Spelling error: "deplegable" is missing an "s" and should be "desplegable".
    - Current: `caja deplegable`
    - Source: `combo box`
    - Suggest: `caja desplegable`
    - "Desplegable" is the correct spelling. The same file uses it in "lista desplegable" and "opción de caja desplegable".
- `a11y-role-highlight` — `dom/dom/accessible.ftl` — The role description uses the verb "resaltar" instead of a noun.
    - Current: `resaltar`
    - Source: `highlight`
    - Suggest: `resaltado`
    - This is the role name for the HTML mark element, a noun like the other roles (separador, resumen, detalles). The infinitive reads as a command.
- `dom-slow-script-dialog-message` — `dom/dom/dialogs.ftl` — Common noun "script" wrongly capitalized mid-sentence.
    - Current: `Algún Script`
    - Source: `A script on this page may be busy, or it may have stopped responding. You can stop the script now, or you can continue to see if the script will complete.`
    - Suggest: `Algún script`
    - Spanish doesn't capitalize common nouns. Other strings, such as the add-on script dialog, use lowercase "script".
- `dom-slow-script-dialog-stop-button` — `dom/dom/dialogs.ftl` — Common noun "script" wrongly capitalized in the button label.
    - Current: `Detener Script`
    - Source: `Stop script`
    - Suggest: `Detener script`
    - Spanish uses sentence case, so "script" should be lowercase, as in the related strings.
- `dom-document-write-ignored` — `dom/dom/dom.ftl` — Ungrammatical "de forma asincrónicamente cargado" and "ignorado" doesn't agree with "llamada".
    - Current: `desde un script externo de forma asincrónicamente cargado fue ignorado`
    - Source: `A call to document.write() from an asynchronously-loaded external script was ignored.`
    - Suggest: `desde un script externo cargado de forma asincrónica fue ignorada`
    - "de forma" plus an adverb is redundant and ungrammatical. The subject "Una llamada" is feminine, so the participle must be "ignorada".
- `dom-performance-observer-unsupported-entry-types` — `dom/dom/dom.ftl` — Singular "no soportado" doesn't agree with the plural entryTypes list.
    - Current: `entryTypes no soportado`
    - Source: `Ignoring unsupported entryTypes: { $entryTypes }.`
    - Suggest: `entryTypes no soportados`
    - The source refers to several unsupported entry types (a comma-separated list), so the adjective must be plural.
- `url-classifier-content-classifier-col-exception` — `toolkit/toolkit/about/url-classifier.ftl` — Column header rendered in plural although the source is singular, unlike the matching verdict string.
    - Current: `Excepciones`
    - Source: `Exception`
    - Suggest: `Excepción`
    - en-US "Exception" is singular and denotes a true/false per-row value; the sibling string url-classifier-content-classifier-verdict-exception uses "Excepción".
- `url-classifier-content-classifier-probe-blocking-btn` — `toolkit/toolkit/about/url-classifier.ftl` — Plural used where the source is singular and the button runs one probe.
    - Current: `Sondar bloqueos`
    - Source: `Probe blocking`
    - Suggest: `Sondar bloqueo`
    - en-US "Probe blocking" refers to a single probe reporting whether the request would be blocked; the plural "bloqueos" does not match, while the sibling "Sondar funcionalidad" is singular.
- `neterror-short-desc-malware-blocked` — `toolkit/toolkit/neterror/netError.ftl` — "Sitio" is wrongly capitalised mid-sentence, and the hostname is misplaced so the site seems to have been reported "at" the host.
    - Current: `Este Sitio web fue reportado en { $hostname } como peligroso`
    - Source: `The site at { $hostname } has been reported as an attack site and has been blocked based on your security preferences.`
    - Suggest: `El sitio en { $hostname } fue reportado como sitio de ataque`
    - Spanish does not capitalise common nouns mid-sentence. The source says the site at the hostname was reported as an attack site.
- `psmerr-mitm-detected` — `toolkit/toolkit/neterror/nsserrors.ftl` — Spelling error: "posble" instead of "posible".
    - Current: `si es posble`
    - Source: `Your connection is being intercepted by a TLS proxy. Uninstall it if possible or configure your device to trust its root certificate.`
    - Suggest: `si es posible`
    - "posble" is a misspelling of "posible".

### D. Terminology, register & consistency

- `about-private-browsing-spotlight-basics-activity-seen` — `browser/browser/aboutPrivateBrowsing.ftl` — Uses the formal possessive "su", but the locale uses informal "tú".
    - Current: `su empleador`
    - Source: `Some activity may still be seen by sites, search engines, internet providers, or your employer.`
    - Suggest: `tu empleador`
    - The locale's register is informal, and the surrounding strings use "tu".
- `about-private-browsing-spotlight-basics-no-sell-data` — `browser/browser/aboutPrivateBrowsing.ftl` — Uses the formal possessive "sus", but the locale uses informal "tú".
    - Current: `sus datos personales`
    - Source: `{ -brand-short-name } automatically asks participating sites not to sell or share your personal data.`
    - Suggest: `tus datos personales`
    - The locale's register is informal, and the neighbouring string "te alerta" uses the informal form.
- `about-private-browsing-spotlight-basics-strict-tracking` — `browser/browser/aboutPrivateBrowsing.ftl` — Uses the formal imperative "Seleccione", but the locale uses informal "tú".
    - Current: `Seleccione`
    - Source: `Switch to Strict in settings for stronger tracking protections.`
    - Suggest: `Selecciona`
    - The locale's register is informal, and the sibling string uses "Utiliza".
- `restart-required-fix-answer` — `browser/browser/aboutRestartRequired.ftl` — Uses the plural "Pueden" (ustedes) instead of the informal singular.
    - Current: `Pueden seguir`
    - Source: `Yes. We know this is disruptive, and we’re working on a fix to prevent it. Follow our progress in Bugzilla bug 2072739.`
    - Suggest: `Puedes seguir`
    - The locale addresses the user with informal "tú".
- `restart-required-intro2` — `browser/browser/aboutRestartRequired.ftl` — Uses the formal imperative "Reinícielo", but the locale uses informal "tú".
    - Current: `Reinícielo`
    - Source: `{ -brand-short-name } needs to finish an update. Restart to keep things secure and smooth.`
    - Suggest: `Reinícialo`
    - The locale's register is informal.
- `appmenu-tab-hide-controlled-message` — `browser/browser/appMenuNotifications.ftl` — Formal "sus pestañas" mixed with informal "tus pestañas" in the same string.
    - Current: `algunas de sus pestañas`
    - Source: `An extension, <img data-l10n-name="addon-icon"/> { $addonName }, is hiding some of your tabs. You can still access all of your tabs from <img data-l10n-name="all-tabs-icon"/>.`
    - Suggest: `algunas de tus pestañas`
    - The locale uses the informal register, and the second sentence already uses "tus" and "puedes". Mixing the two is inconsistent.
- `smartwindow-group-tabs-empty` — `browser/browser/autoTabGrouping.ftl` — Uses the formal 'Vuelva' where the locale uses informal address.
    - Current: `Vuelva a intentarlo más tarde.`
    - Source: `No tab groups to suggest right now. Check again later.`
    - Suggest: `Vuelve a intentarlo más tarde.`
    - The es-MX convention is informal address (tú), which appears elsewhere in this batch too, e.g. 'detén', 'tu computadora'.
- `content-analysis-indicator-tooltip` — `browser/browser/browser.ftl` — Formal address ("Haga") used where the locale convention is informal, and "click" is left untranslated/misspelled.
    - Current: `Haga click para saber más información.`
    - Source: `tooltiptext: Data Loss Prevention (DLP) by { $agentName }. Click for more info.`
    - Suggest: `Haz clic para saber más información.`
    - es-MX convention is informal address (tú); also "click" should be "clic" in Spanish.
- `genai-selection-callout-title` — `browser/browser/genai.ftl` — Formal imperative "Resalte" breaks the locale's informal register.
    - Current: `Resalte el texto`
    - Source: `Highlight text to choose an action`
    - Suggest: `Resalta el texto`
    - es-MX uses informal address throughout (e.g. "Selecciona" in the same file); "Resalte" is the usted form.
- `menu-edit-find-selection` — `browser/browser/menubar.ftl` — Menu label uses an imperative ("Utiliza") instead of the infinitive used for menu commands.
    - Current: `Utiliza la selección para buscar`
    - Source: `accesskey: S label: Use Selection for Find`
    - Suggest: `Usar la selección para buscar`
    - Menu command labels in the locale use the infinitive (e.g. "Abrir en una nueva ventana privada"). An imperative reads as an instruction rather than a command.
- `newtab-widget-lists-input-menu-move-down` — `browser/browser/newtab/newtab.ftl` — "Descender" doesn't match its paired item "Mover hacia arriba" and reads as "go down" rather than "move this item down".
    - Current: `Descender`
    - Source: `Move Down`
    - Suggest: `Mover hacia abajo`
    - The paired item Move Up is rendered "Mover hacia arriba". Move Down should be its counterpart, "Mover hacia abajo". "Descender" is inconsistent with it and less clear as a menu action.
- `desktop-to-mobile-subtitle` — `browser/browser/newtab/onboarding.ftl` — `desktop-to-mobile-subtitle` quotes “Sincronizar con el móvil” but the string it names, `sync-to-mobile-button-label`, reads “Sincronización con el móvil”
    - Current: `Escanea el código QR para descargar { -brand-product-name } para móvil. Una vez instalado, seleccione "Sincronizar con el móvil" para acceder a sus contraseñas, marcadores y mucho más sobre la marcha.`
    - Source: `Scan the QR code to download { -brand-product-name } for mobile. Once installed, select “Sync to mobile” to access your passwords, bookmarks, and more on the go.`
    - Suggest: `Sincronización con el móvil`
    - In the source this string quotes “Sync to mobile”, which is exactly the value of `sync-to-mobile-button-label` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `content-blocking-fingerprinters` — `browser/browser/preferences/preferences.ftl` — Fingerprinters: "Huellas dactilares" (content-blocking-fingerprinters, content-blocking-fingerprinters-label) vs "Detectores de huellas digitales" (content-blocking-known-and-suspected-fingerprinters, content-blocking-known-fingerprinters-label).
    - Source: `Fingerprinters`
- `content-blocking-known-and-suspected-fingerprinters` — `browser/browser/preferences/preferences.ftl` — Fingerprinters: "Huellas dactilares" (content-blocking-fingerprinters, content-blocking-fingerprinters-label) vs "Detectores de huellas digitales" (content-blocking-known-and-suspected-fingerprinters, content-blocking-known-fingerprinters-label).
    - Source: `Known and suspected fingerprinters`
- `content-blocking-known-fingerprinters-label` — `browser/browser/preferences/preferences.ftl` — Fingerprinters: "Huellas dactilares" (content-blocking-fingerprinters, content-blocking-fingerprinters-label) vs "Detectores de huellas digitales" (content-blocking-known-and-suspected-fingerprinters, content-blocking-known-fingerprinters-label).
    - Source: `accesskey: K label: Known fingerprinters`
- `extension-controlling-privacy-containers-noicon` — `browser/browser/preferences/preferences.ftl` — Container Tabs is rendered "contenedor de pestañas" (a container of tabs), not the locale's term "pestañas contenedoras".
    - Current: `requiere contenedor de pestañas`
    - Source: `<strong>{ $name }</strong> requires Container Tabs.`
    - Suggest: `requiere pestañas contenedoras`
    - The feature is Container Tabs, and this locale calls it "pestaña contenedora" (for example in sidebar-context-menu-open-in-container-tab2). "Contenedor de pestañas" means a container that holds tabs, which is a different thing.
- `protocolhandler-add-handler-button` — `browser/browser/webProtocolHandler.ftl` — The button says 'Añadir' while its own prompt says 'Agregar' for the same 'Add' action.
    - Current: `Añadir aplicación`
    - Source: `accesskey: A label: Add application`
    - Suggest: `Agregar aplicación`
    - The prompt protocolhandler-add-handler-message asks '¿Agregar … como una aplicación…?' but the button that answers it uses 'Añadir'. The two terms are inconsistent on the same surface, and 'Agregar' is the usual Mexican choice.
- `option-custom-desc` — `browser/installer/custom.ftl` — Uses the formal "Puede", but the locale convention is informal address.
    - Current: `Puede elegir`
    - Source: `You may choose individual options to be installed. Recommended for experienced users.`
    - Suggest: `Puedes elegir`
    - The es-MX register is informal (tú), and the surrounding installer strings use tú forms (Haz clic, Selecciona).
- `mui-innertext-startmenu-top` — `browser/installer/mui.ftl` — "Menú inicio" is capitalized differently from "menú Inicio" in the nearby strings.
    - Current: `Menú inicio`
    - Source: `Select the Start Menu folder in which you would like to create the program’s shortcuts. You can also enter a name to create a new folder.`
    - Suggest: `menú Inicio`
    - The Start menu title and subtitle strings use "menú Inicio", which matches how Windows names it in Spanish. "Menú inicio" is out of step with them.
- `mui-untext-uninstalling-subtitle` — `browser/installer/mui.ftl` — This string uses the formal "Espere", but the locale addresses users informally.
    - Current: `Espere mientras`
    - Source: `Please wait while { $BrandFullNameDA } is being uninstalled.`
    - Suggest: `Espera mientras`
    - The locale convention is informal address, and the matching install string uses "Espera mientras".
- `animation-inspector-tooltip-end-delay` — `devtools/client/animation-inspector.ftl` — "End delay" is rendered as "Fin de retardo" (end of delay), and the term for delay doesn't match the sibling tooltip's "Retraso".
    - Current: `Fin de retardo`
    - Source: `End delay: { $endDelay }`
    - Suggest: `Retraso final`
    - "End delay" is the delay applied at the end, not the end of a delay. The neighbouring tooltip translates Delay as "Retraso".
- `sidebar-item-session-history` — `devtools/client/application.ftl` — click: "haz clic" vs "da clic" (permissions.ftl); Subject (cert) certificate-viewer-subject-name "interesado" / certificate-viewer-subject-alt-names "sujeto" / certificate-viewer-subject-key-id "asunto"; Rating detail-rating "Clasificación" vs addon-detail-rating-label "Calificación"; Icon "Icono" vs "Ícono" (sidebar-item-session-history and siblings).
    - Source: `(value): Session History alt: Session History Icon title: Session History`
- `debugger-editor-add-breakpoint` — `devtools/client/debugger.ftl` — 'Breakpoint' is rendered as 'punto de quiebre', while sibling strings in the same menu use 'punto de interrupción'.
    - Current: `punto de quiebre`
    - Source: `accesskey: B label: Add breakpoint`
    - Suggest: `punto de interrupción`
    - The same debugger context menu uses three different terms for 'breakpoint'. 'Punto de quiebre' is not the established debugging term.
- `debugger-editor-remove-breakpoint` — `devtools/client/debugger.ftl` — 'Breakpoint' is rendered as 'punto de quiebre', which is inconsistent with the sibling strings.
    - Current: `punto de quiebre`
    - Source: `accesskey: B label: Remove breakpoint`
    - Suggest: `punto de interrupción`
    - The same menu uses 'punto de interrupción' in the enable and disable breakpoint strings.
- `debugger-editor-remove-breakpoints-on-line` — `devtools/client/debugger.ftl` — 'Breakpoints' is rendered as 'puntos de ruptura', a third term in the same menu.
    - Current: `puntos de ruptura`
    - Source: `accesskey: X label: Remove breakpoints on line`
    - Suggest: `puntos de interrupción`
    - The term is inconsistent with 'punto de interrupción' used in the neighbouring enable and disable breakpoint items.
- `noDomMutationBreakpoints.notice` — `devtools/client/debugger.properties` — `noDomMutationBreakpoints.notice` quotes “Interrumpir en……” but the string it names, `watchpoints.submenu`, reads “Interrumpir en…”
    - Current: `Haz clic derecho en un elemento del Inspector y selecciona “Interrumpir en……” para agregar un punto de interrupción`
    - Source: `Right click an element in the Inspector and select “Break on…” to add a breakpoint`
    - Suggest: `Interrumpir en…`
    - In the source this string quotes “Break on…”, which is exactly the value of `watchpoints.submenu` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `options-netmonitor-body-limit-tooltip` — `devtools/client/toolbox-options.ftl` — Formal "Establezca" used where the locale convention is informal address.
    - Current: `Establezca el valor en 0 para no aplicar ninguna limitación.`
    - Source: `title: Request or response bodies which exceed the specified size will be truncated when displayed or downloaded in the Network Monitor. Set to 0 to have no limitation.`
    - Suggest: `Establece el valor en 0 para no aplicar ninguna limitación.`
    - es-MX convention is informal (tú) address; other strings in this batch use "utiliza", "Abre", "selecciona".
- `fips-nonempty-primary-password-required` — `security/manager/security/certificates/deviceManager.ftl` — Primary Password: "contraseña primaria" vs "principal" vs "maestra" (pippki.ftl, fips-nonempty-primary-password-required, settings-pp-erased-ok, primary-password-required-by-policy).
    - Source: `FIPS mode requires that you have a Primary Password set for each security device. Please set the password before trying to enable FIPS mode.`
- `addon-detail-rating-label` — `toolkit/toolkit/about/aboutAddons.ftl` — click: "haz clic" vs "da clic" (permissions.ftl); Subject (cert) certificate-viewer-subject-name "interesado" / certificate-viewer-subject-alt-names "sujeto" / certificate-viewer-subject-key-id "asunto"; Rating detail-rating "Clasificación" vs addon-detail-rating-label "Calificación"; Icon "Icono" vs "Ícono" (sidebar-item-session-history and siblings).
    - Source: `Rating`
- `detail-rating` — `toolkit/toolkit/about/aboutAddons.ftl` — click: "haz clic" vs "da clic" (permissions.ftl); Subject (cert) certificate-viewer-subject-name "interesado" / certificate-viewer-subject-alt-names "sujeto" / certificate-viewer-subject-key-id "asunto"; Rating detail-rating "Clasificación" vs addon-detail-rating-label "Calificación"; Icon "Icono" vs "Ícono" (sidebar-item-session-history and siblings).
    - Source: `value: Rating`
- `certificate-viewer-subject-alt-names` — `toolkit/toolkit/about/certviewer.ftl` — click: "haz clic" vs "da clic" (permissions.ftl); Subject (cert) certificate-viewer-subject-name "interesado" / certificate-viewer-subject-alt-names "sujeto" / certificate-viewer-subject-key-id "asunto"; Rating detail-rating "Clasificación" vs addon-detail-rating-label "Calificación"; Icon "Icono" vs "Ícono" (sidebar-item-session-history and siblings).
    - Source: `Subject Alt Names`
- `certificate-viewer-subject-key-id` — `toolkit/toolkit/about/certviewer.ftl` — click: "haz clic" vs "da clic" (permissions.ftl); Subject (cert) certificate-viewer-subject-name "interesado" / certificate-viewer-subject-alt-names "sujeto" / certificate-viewer-subject-key-id "asunto"; Rating detail-rating "Clasificación" vs addon-detail-rating-label "Calificación"; Icon "Icono" vs "Ícono" (sidebar-item-session-history and siblings).
    - Source: `Subject Key ID`
- `certificate-viewer-subject-name` — `toolkit/toolkit/about/certviewer.ftl` — click: "haz clic" vs "da clic" (permissions.ftl); Subject (cert) certificate-viewer-subject-name "interesado" / certificate-viewer-subject-alt-names "sujeto" / certificate-viewer-subject-key-id "asunto"; Rating detail-rating "Clasificación" vs addon-detail-rating-label "Calificación"; Icon "Icono" vs "Ícono" (sidebar-item-session-history and siblings).
    - Source: `Subject Name`
- `user-context-shopping2` — `toolkit/toolkit/global/contextual-identity.ftl` — "Shopping" as a container label is rendered with the verb "Comprar" instead of a noun like "Compras".
    - Current: `Comprar`
    - Source: `label: Shopping`
    - Suggest: `Compras`
    - The sibling labels (Trabajo, Banca) are nouns naming a context; en-US "Shopping" is a noun here, not an action.
- `view-source-go-to-line-text` — `toolkit/toolkit/global/viewSource.ftl` — Uses the formal imperative 'Introduzca', which doesn't match the locale's informal form of address.
    - Current: `Introduzca número de línea`
    - Source: `Enter line number`
    - Suggest: `Introduce el número de línea`
    - The es-MX locale mostly uses informal address (1359 informal vs 237 formal). 'Introduzca' is the formal usted imperative.
- `neterror-short-desc-basic-http-auth-disabled` — `toolkit/toolkit/neterror/netError.ftl` — The string addresses the user formally (su/Su), but the locale convention is informal tú.
    - Current: `podría intentar robar su información. Su configuración de conexión`
    - Source: `Someone pretending to be the site could try to steal your info. Your connection settings could also be set up incorrectly.`
    - Suggest: `podría intentar robar tu información. Tu configuración de conexión`
    - es-MX consistently uses the informal register (1359 vs 237), and the other neterror strings in this batch use tú (revisa, vuelve a intentarlo).
- `settings-pp-erased-ok` — `toolkit/toolkit/preferences/preferences.ftl` — Primary Password: "contraseña primaria" vs "principal" vs "maestra" (pippki.ftl, fips-nonempty-primary-password-required, settings-pp-erased-ok, primary-password-required-by-policy).
    - Source: `You have deleted your Primary Password. Stored passwords and certificate private keys managed by { -brand-short-name } will not be protected.`

### E. Typography, punctuation & spacing

- `about-private-browsing-spotlight-basics-strict-tracking` — `browser/browser/aboutPrivateBrowsing.ftl` — Uses straight double quotes, but the locale uses curly quotes.
    - Current: `"Estricto"`
    - Source: `Switch to Strict in settings for stronger tracking protections.`
    - Suggest: `“Estricto”`
    - The locale's quote convention is curly double quotes.
- `process-hang-addon-message` — `browser/browser/browser.ftl` — Straight double quotes used instead of the locale's curly quotes.
    - Current: `"{ $addonName }"`
    - Source: `“{ $addonName }” is slowing down { -brand-short-name }. To speed up your browser, stop that extension.`
    - Suggest: `“{ $addonName }”`
    - The locale convention is curly double quotes, and the en-US uses curly quotes here.
- `process-hang-specific-tab-message` — `browser/browser/browser.ftl` — Straight double quotes used instead of the locale's curly quotes.
    - Current: `"{ $title }"`
    - Source: `“{ $title }” is slowing down { -brand-short-name }. To speed up your browser, stop that page.`
    - Suggest: `“{ $title }”`
    - The locale convention is curly double quotes, and the en-US uses curly quotes here.
- `urlbar-searchmode-dropmarker2` — `browser/browser/browser.ftl` — Unnecessary title-case capitalization of "Motor de Búsqueda"; Spanish uses sentence case.
    - Current: `Elige un Motor de Búsqueda`
    - Source: `title: Pick a search engine`
    - Suggest: `Elige un motor de búsqueda`
    - en-US uses English title-style capitalization, but Spanish convention (and the rest of the tree) uses sentence case for common nouns like "motor de búsqueda".
- `site-rules-inclusion-prompt` — `browser/browser/ipProtection.ftl` — The heading opens with an inverted question mark but has no closing question mark.
    - Current: `¿Activar siempre la VPN al visitar { $website }`
    - Source: `heading: Always turn on VPN for { $website }? message: Update your rules anytime in settings.`
    - Suggest: `¿Activar siempre la VPN al visitar { $website }?`
    - Spanish question marks come in pairs. The en-US heading is a question, and the target opens it with ¿ but never closes it with ?.
- `newtab-privacy-message-info-8` — `browser/browser/newtab/newtab.ftl` — Double space before the brand placeable.
    - Current: `Cuando navegas con  { -brand-short-name } apoyas`
    - Source: `Browsing with { -brand-short-name } supports { -vendor-short-name }’s mission to build a better web.`
    - Suggest: `Cuando navegas con { -brand-short-name } apoyas`
    - There is an extra space between "con" and the brand name in the user-visible text.
- `smartwindow-sidebar-auto-open-callout-accepted-subtitle` — `browser/browser/newtab/onboarding.ftl` — Closing quotation mark is a left curly quote instead of a right curly quote.
    - Current: `“Preguntar“`
    - Source: `Use Ask to open it on any page. Change this anytime in <a data-l10n-name="settings">Settings</a>.`
    - Suggest: `“Preguntar”`
    - The locale convention is curly double quotes; the closing mark here is the opening character “ instead of ”.
- `delete-profile-header-2` — `browser/browser/profiles.ftl` — Closing curly quote is an opening quote instead of a closing one.
    - Current: `¿Eliminar el perfil “{ $profilename }“?`
    - Source: `Delete “{ $profilename }” profile?`
    - Suggest: `¿Eliminar el perfil “{ $profilename }”?`
    - The source uses “…”; the localized string closes with a left double quotation mark, breaking the curly-double convention.
- `warn-min-supported-cpu-msg` — `browser/installer/custom.ftl` — There is a stray space before the period.
    - Current: `{ $MinSupportedCPU } .`
    - Source: `Sorry, { $BrandShortName } can’t be installed. This version of { $BrandShortName } requires a processor with { $MinSupportedCPU } support. Please click the OK button for additional information.`
    - Suggest: `{ $MinSupportedCPU }.`
    - The space between the placeholder and the period shows up in the user-visible text. The source has none.
- `warn-min-supported-osver-cpu-msg` — `browser/installer/custom.ftl` — There is a stray space before the period.
    - Current: `{ $MinSupportedCPU } .`
    - Source: `Sorry, { $BrandShortName } can’t be installed. This version of { $BrandShortName } requires { $MinSupportedVer } or newer and a processor with { $MinSupportedCPU } support. Please click the OK button for additional info…`
    - Suggest: `{ $MinSupportedCPU }.`
    - The space between the placeholder and the period shows up in the user-visible text. The source has none.
- `animation-inspector-css-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used instead of the em dash from the source and the locale convention.
    - Current: `{ $name } - Animación CSS`
    - Source: `{ $name } — CSS Animation`
    - Suggest: `{ $name } — Animación CSS`
    - The en-US uses an em dash, and the es-MX convention is em dash.
- `animation-inspector-css-transition-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used instead of the em dash from the source and the locale convention.
    - Current: `{ $name } - Transición CSS`
    - Source: `{ $name } — CSS Transition`
    - Suggest: `{ $name } — Transición CSS`
    - The en-US uses an em dash, and the es-MX convention is em dash.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used instead of the em dash from the source and the locale convention.
    - Current: `{ $name } -`
    - Source: `{ $name } — Script Animation`
    - Suggest: `{ $name } —`
    - The en-US uses an em dash, and the es-MX convention is em dash.
- `animation-inspector-tooltip-duration` — `devtools/client/animation-inspector.ftl` — The colon between the label and the value is missing.
    - Current: `Duración { $duration }`
    - Source: `Duration: { $duration }`
    - Suggest: `Duración: { $duration }`
    - The source has "Duration:" and all sibling tooltips keep the colon.
- `memory-diffing-state-taking-diff` — `devtools/client/memory.ftl` — Three periods are used instead of the ellipsis character.
    - Current: `diferencias...`
    - Source: `Computing difference…`
    - Suggest: `diferencias…`
    - The locale convention is the single ellipsis character (…).
- `memory-diffing-state-taking-diff-full` — `devtools/client/memory.ftl` — Three periods are used instead of the ellipsis character.
    - Current: `diferencias...`
    - Source: `Computing difference…`
    - Suggest: `diferencias…`
    - The locale convention is the single ellipsis character (…).
- `memory-snapshot-state-importing` — `devtools/client/memory.ftl` — Three periods are used instead of the ellipsis character.
    - Current: `capturas...`
    - Source: `Importing snapshot…`
    - Suggest: `capturas…`
    - The locale convention is the single ellipsis character (…), and the source uses it too.
- `network-request-list-start-performance-analysis` — `devtools/client/netmonitor.ftl` — Three periods are used instead of the ellipsis character, and the label uses title case.
    - Current: `Iniciar Análisis de Rendimiento...`
    - Source: `accesskey: A label: Start Performance Analysis…`
    - Suggest: `Iniciar análisis de rendimiento…`
    - The locale convention is the single ellipsis character (…), which the en-US also uses. Spanish also uses sentence case here.
- `webconsole-commands-blocked-url` — `devtools/shared/webconsole-commands.ftl` — Straight double quotes are used where the source and the locale convention use curly quotes.
    - Current: `"{ $url }"`
    - Source: `Requests to URL containing “{ $url }” are now blocked`
    - Suggest: `“{ $url }”`
    - The en-US uses curly quotes, and the locale convention is curly double quotes.
- `webconsole-commands-unblocked-url` — `devtools/shared/webconsole-commands.ftl` — Straight double quotes are used where the source and the locale convention use curly quotes.
    - Current: `"{ $url }"`
    - Source: `Removed blocking filter “{ $url }”`
    - Suggest: `“{ $url }”`
    - The en-US uses curly quotes, and the locale convention is curly double quotes.
- `webconsole-selfxss-message` — `devtools/shared/webconsole.ftl` — Straight single quotes are used around the text to type, where the source uses curly quotes and the locale prefers curly double quotes.
    - Current: `'{ $okString }'`
    - Source: `Scam Warning: Take care when pasting things you don’t understand. This could allow attackers to steal your identity or take control of your computer. Please type ‘{ $okString }’ below (no need to press enter) to allow p…`
    - Suggest: `“{ $okString }”`
    - The locale convention is curly double quotes, and the en-US uses typographic ‘ ’.
- `download-cert-trust-header` — `security/manager/security/pippki/pippki.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $caName }"`
    - Source: `Do you want to trust “{ $caName }” for the following purposes?`
    - Suggest: `“{ $caName }”`
    - The source uses curly quotes, and the es-MX convention is curly-double.
- `remote-debugging-title` — `toolkit/toolkit/about/aboutSupport.ftl` — Missing/incorrect terminal punctuation: about-httpsonly-suggestion-box-www-text (missing "."), about-webauthn-text-not-available (comma instead of "."), about-webauthn-ctap2-enroll-feedback-too-right (missing "."), about-glean-profiler-explanation (missing "."), remote-debugging-title (space before ")").
    - Source: `Remote Debugging (Chromium Protocol)`

---

## 4. Appendix

### Dismissed by hand (0)

_Nothing dismissed._

_One line each in `locales/es-MX/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (1)

- `about-glean-profiler-explanation` — `toolkit/toolkit/about/aboutGlean.ftl` — auto-suggest (2026-11-30, string 927d305d): The translation already ends with a period after <q>Telemetría</q>, the same as the source.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/es-MX/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (208)

- `toolbar-switcher-customizable-label-v2` — `browser/browser/aiWindow.ftl` — fixed 2026-12-02
- `policy-OverridePostUpdatePage` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-11-23
- `colorway-removal-notice-message` — `toolkit/toolkit/about/aboutAddons.ftl` — fixed 2026-11-23
- `about-logins-os-auth-dialog-message` — `browser/browser/aboutLogins.ftl` — fixed 2026-08-24
- `login-intro-instructions-fxa-settings` — `browser/browser/aboutLogins.ftl` — fixed 2026-08-24
- `account-tabs-closed-remotely` — `browser/browser/accounts.ftl` — fixed 2026-08-24
- `ai-window-delete-all-memories-message` — `browser/browser/aiFeatures.ftl` — fixed 2026-08-24
- `smart-window-model-flexible` — `browser/browser/aiFeatures.ftl` — fixed 2026-08-24
- `smartwindow-messages-document-title` — `browser/browser/aiWindowContent.ftl` — fixed 2026-08-24
- `extension-firefox-compact-dark-description` — `browser/browser/appExtensionFields.ftl` — fixed 2026-08-24
- `browser-tab-audio-blocked` — `browser/browser/browser.ftl` — fixed 2026-08-24
- `identity-description-weak-cipher-intro` — `browser/browser/browser.ftl` — fixed 2026-08-24
- `popup-warning-exceeded-with-redirect-message` — `browser/browser/browser.ftl` — fixed 2026-08-24
- `redirect-warning-with-popup-message` — `browser/browser/browser.ftl` — fixed 2026-08-24
- `urlbar-result-search-with` — `browser/browser/browser.ftl` — fixed 2026-08-24
- `main-context-menu-edit-bookmark-with-shortcut` — `browser/browser/browserContext.ftl` — fixed 2026-08-24
- `firefox-relay-offer-legal-notice-control` — `browser/browser/firefoxRelay.ftl` — fixed 2026-08-24
- `firefox-relay-offer-legal-notice-control` — `browser/browser/firefoxRelay.ftl` — fixed 2026-08-24
- `genai-onboarding-gemini-tooltip` — `browser/browser/genai.ftl` — fixed 2026-08-24
- `genai-prompts-quiz` — `browser/browser/genai.ftl` — fixed 2026-08-24
- `genai-settings-chat-chatgpt-links` — `browser/browser/genai.ftl` — fixed 2026-08-24
- `ipprotection-location-selection-callout-primary-button` — `browser/browser/ipProtection.ftl` — fixed 2026-08-24
- `vpn-paused-alert-title` — `browser/browser/ipProtection.ftl` — fixed 2026-08-24
- `import-close-source-browser` — `browser/browser/migration.ftl` — fixed 2026-08-24
- `cfr-doorhanger-bookmark-fxa-body` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-08-24
- `colorways-cfr-header-today` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-08-24
- `firefoxview-cfr-primarybutton` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-08-24
- `fxa-adoption-primary-button-label` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-08-24
- `root-certificate-succession-infobar-march-message` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-08-24
- `newtab-custom-wallpaper-cta` — `browser/browser/newtab/newtab.ftl` — fixed 2026-08-24
- `newtab-pocket-thumbs-down-tooltip` — `browser/browser/newtab/newtab.ftl` — fixed 2026-08-24
- `newtab-section-menu-collapse-section` — `browser/browser/newtab/newtab.ftl` — fixed 2026-08-24
- `newtab-weather-sponsored` — `browser/browser/newtab/newtab.ftl` — fixed 2026-08-24
- `newtab-widget-timer-notification-break` — `browser/browser/newtab/newtab.ftl` — fixed 2026-08-24
- `mr2022-onboarding-colorway-subtitle` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-08-24
- `mr2022-onboarding-existing-set-default-only-subtitle` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-08-24
- `mr2022-onboarding-gratitude-title` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-08-24
- `onboarding-genai-sidebar-subtitle` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-08-24
- `media-count` — `browser/browser/pageInfo.ftl` — fixed 2026-08-24
- `panic-button-delete-history` — `browser/browser/panicButton.ftl` — fixed 2026-08-24
