# Firefox l10n QA — es-MX

| | |
|---|---|
| **Generated** | 2026-12-22 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `2c40629392b6` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `dcdacdad551d` |
| **Previous run** | 2026-12-21 @ `5a97c93e7c1b` |
| **Mode** | incremental |
| **Strings reviewed this run** | 101 of 17,967 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for es-MX: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (5)

- `mathml-no-base` — `dom/dom/layout.ftl` — "invalido" lacks its accent, and "Código" departs from the "Marcado no válido" rendering used by every sibling MathML string.
    - Current: `Código invalido`
    - Source: `Invalid markup: Expected exactly one Base element in <mmultiscripts/>.  Found none.`
    - Suggest: `Marcado no válido`
    - en-US "Invalid markup" is rendered "Marcado no válido" in all other MathML messages in this file; "invalido" is also misspelled (should be "inválido").
- `dom-xul-processing-instruction-not-in-prolog` — `dom/dom/dom.ftl` — The placeholder is left dangling before a separate subject, making the sentence ungrammatical.
    - Current: `<?{ $target }?> la instrucción de procesamiento no tiene`
    - Source: `<?{ $target }?> processing instruction does not have any effect outside the prolog.`
    - Suggest: `La instrucción de procesamiento <?{ $target }?> no tiene`
    - In Spanish the processing instruction name must modify the noun ("la instrucción de procesamiento <?x?>"); as written, "<?x?> la instrucción..." reads as two juxtaposed subjects.
- `mathml-attribute-parsing-error` — `dom/dom/layout.ftl` — Straight single quotes used where the source and locale convention use typographic quotes.
    - Current: `'{ $value }' para el atributo '{ $attribute }'`
    - Source: `Error in parsing the value ‘{ $value }’ for ‘{ $attribute }’ attribute of <{ $tagName }/>.  Attribute ignored.`
    - Suggest: `“{ $value }” para el atributo “{ $attribute }”`
    - The en-US uses ‘ ’ and the es-MX convention is curly-double quotes; straight ASCII quotes deviate.
- `mathml-attribute-parsing-error-no-tag` — `dom/dom/layout.ftl` — Straight single quotes used where the source and locale convention use typographic quotes.
    - Current: `'{ $value }' para el atributo '{ $attribute }'`
    - Source: `Error in parsing the value ‘{ $value }’ for ‘{ $attribute }’ attribute.  Attribute ignored.`
    - Suggest: `“{ $value }” para el atributo “{ $attribute }”`
    - The en-US uses ‘ ’ and the es-MX convention is curly-double quotes; straight ASCII quotes deviate.
- `mathml-length-parsing-error` — `dom/dom/layout.ftl` — Straight single quotes used where the source and locale convention use typographic quotes.
    - Current: `'{ $value }'`
    - Source: `Error in parsing MathML attribute value ‘{ $value }’ as length.  Attribute ignored.`
    - Suggest: `“{ $value }”`
    - The en-US uses ‘ ’ and the es-MX convention is curly-double quotes; straight ASCII quotes deviate.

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
| Files | 363 |
| Strings | 17,967 |
| Missing strings | 1,065 |
| Obsolete strings | 0 |
| Files absent from the locale | 3 |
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
| Typography deviations from this locale's own norm | 131 |

### Completeness

**1,065 strings** are not translated yet, concentrated in:

- `browser/browser/newtab/newtab.ftl` — 142
- `browser/browser/aiWindow.ftl` — 135
- `browser/browser/preferences/preferences.ftl` — 92
- `browser/browser/newtab/onboarding.ftl` — 54
- `browser/browser/browser.ftl` — 44
- `toolkit/toolkit/about/aboutNetworking.ftl` — 41
- `browser/browser/customWidgets.ftl` — 30
- `toolkit/toolkit/about/aboutProcesses.ftl` — 28
- `toolkit/services/aboutSyncLog.ftl` — 25
- `browser/browser/sidebar.ftl` — 23
- `toolkit/toolkit/neterror/netError.ftl` — 21
- `toolkit/toolkit/formautofill/formAutofill.ftl` — 19

**Files absent from the locale:**

- `browser/browser/sharePanel.ftl`
- `browser/browser/windowLock.ftl`
- `toolkit/toolkit/about/pdfFeaturesNotification.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 620, `straight-double` 156, `curly-single` 104, `guillemet` 1 | **curly-double** |
| apostrophe | `typographic` 122, `straight` 46 | _mixed_ |
| ellipsis | `char` 421, `ascii` 23 | **char** |
| dash | `em` 54, `en` 1 | **em** |
| nbsp | `total` 16, `narrow` 10, `before-punctuation` 12, `space-before-punctuation` 6 | _mixed_ |
| inverted marks | `open-question` 369, `open-exclamation` 80 | **open-question** |
| register | `informal` 1338, `formal` 249 | **informal** |

---

## 2. Systemic items (decisions, not line items)

- **accesskey — 151 strings** — 151 strings. The locale kept en-US access keys rather than remapping them to its own labels. Remapping is a single decision for the locale team; it is not tracked as individual defects.
    - Affected: `addressbar-locbar-clipboard-option`, `addressbar-locbar-openpage-option`, `addressbar-locbar-quickactions-option`, `appmenu-addon-post-install-pin-toolbarbutton-checkbox`, `appmenu-help-more-troubleshooting-info`, `appmenu-help-not-deceptive`, `appmenu-homepage-controlled-changes`, `appmenu-new-tab-controlled-changes`, `appmenu-tab-hide-controlled`, `appmenu-theme-installed`, `appmenu-update-available2`, `appmenu-update-manual2` …and 138 more
- **typography — 131 strings** — 131 strings. These deviate from the convention the rest of the tree follows. Whether to normalize them is one decision.
    - Affected: `BlockMixedActiveContent`, `BlockMixedDisplayContent`, `CORSPreflightDidNotSucceed3`, `CookieRejectedByPermissionManager`, `CookieRejectedInvalidCharName`, `CookieSameSiteValueInvalid2`, `FullscreenDeniedContainerNotAllowed`, `ImageMapCircleNegativeRadius`, `ImageMapCircleWrongNumberOfCoords`, `ImageMapPolyOddNumberOfCoords`, `ImageMapPolyWrongNumberOfCoords`, `ImageMapRectBoundsError` …and 119 more

---

## 3. Open findings (275)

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
| 2 | Wrong content (says something other than the English) | 96 |
| 3 | Degraded language (grammar, spelling, terminology) | 123 |
| 4 | Cosmetic (typography, spacing) | 56 |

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
- `menu-share-mac-picker-multiple` — `browser/browser/browser.ftl` — "Mail" is translated as the generic noun "correo electrónico" instead of using the macOS app name.
    - Current: `correo electrónico`
    - Source: `accesskey: M label: Messages, Mail, and More…`
    - Suggest: `Mail`
    - The developer comment says "Messages" and "Mail" are macOS app names and should match the macOS translation of those names. On Spanish macOS the app is called "Mail", so the label should be "Mensajes, Mail y más…".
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
- `accessibility-enable-disabled-by-pref` — `devtools/client/accessibility.ftl` — The second sentence says the service will be enabled via the privacy preference, whereas the source says it is turned off via that preference.
    - Current: `Se habilitará a través de las preferencias de privacidad de servicios de accesibilidad.`
    - Source: `Accessibility service can not be turned on. It is turned off via accessibility services privacy preference.`
    - Suggest: `Está deshabilitado a través de las preferencias de privacidad de servicios de accesibilidad.`
    - en-US "It is turned off via accessibility services privacy preference" explains why it cannot be enabled; the translation reverses this to "it will be enabled via" the preference.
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
- `memory-dominator-tree-field-label` — `devtools/client/memory.ftl` — The tooltip says "en la pila" ("in the heap/stack") where the source says "in memory".
    - Current: `un objeto en la pila`
    - Source: `(value): Dominator title: The label for an object in memory`
    - Suggest: `un objeto en memoria`
    - The en-US says "The label for an object in memory", not in the heap or stack.
- `memory-dominator-tree-field-label` — `devtools/client/memory.ftl` — The column label "Dominator" is translated as "Etiqueta" ("Label").
    - Current: `(value): Etiqueta`
    - Source: `(value): Dominator title: The label for an object in memory`
    - Suggest: `(value): Dominador`
    - The en-US column name is "Dominator" (dominator tree). "Etiqueta" is a translation of the tooltip's wording instead.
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
- _…and 49 more; see `state/` for the full list._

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
- `updater-maintenance-service-description` — `browser/updater/updater.ftl` — "linea" is missing its accent in "en línea".
    - Current: `seguridad en linea`
    - Source: `The Mozilla Maintenance Service ensures that you have the latest and most secure version of Mozilla Firefox on your computer. Keeping Firefox up to date is very important for your online security, and Mozilla strongly r…`
    - Suggest: `seguridad en línea`
    - "Línea" needs a written accent, so "linea" is a spelling error.
- `accessibility-description-general` — `devtools/client/accessibility.ftl` — Gender agreement error: "usada" refers to the masculine "árbol".
    - Current: `que es usada por`
    - Source: `Accessibility Inspector lets you examine the current page’s accessibility tree, which is used by screen readers and other assistive technologies. <a>Learn more</a>`
    - Suggest: `que es usado por`
    - The relative clause modifies "el árbol de accesibilidad" (masculine), so the participle must be "usado".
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
- `accessibility-infobar-text-label-issue-form` — `devtools/shared/highlighters.ftl` — Typo: "estas" instead of the infinitive "estar".
    - Current: `deben estas etiquetados`
    - Source: `Form elements must be labeled.`
    - Suggest: `deben estar etiquetados`
    - The verb required after "deben" is the infinitive "estar"; "estas" is a spelling error.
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
- `csp-hostname-might-be-keyword` — `dom/dom/csp.ftl` — A new sentence starts with a lowercase 'si'.
    - Current: `no como palabra clave. si pretendías`
    - Source: `Content-Security-Policy: Interpreting { $hostname } as a hostname, not a keyword. If you intended this to be a keyword, use ‘{ $keyword }’ (wrapped in single quotes).`
    - Suggest: `no como palabra clave. Si pretendías`
    - A sentence that follows a period must start with a capital letter.
- `csp-report-only-event-handler-violation` — `dom/dom/csp.ftl` — "Report-Only policy" rendered in plural "Políticas".
    - Current: `(Políticas Report-Only)`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block an event handler ({ $effectiveDirective }) from being executed because it violates the following directive: “{ $directive }”. Consider using…`
    - Suggest: `(Política Report-Only)`
    - Source is singular "policy"; all sibling strings use "Política".
- `dom-deprecated-image-bitmap-rendering-context-transfer-image-bitmap` — `dom/dom/deprecations.ftl` — Missing preposition: 'está desuso' should be 'está en desuso'.
    - Current: `está desuso`
    - Source: `ImageBitmapRenderingContext.transferImageBitmap is deprecated and will be removed soon. Use ImageBitmapRenderingContext.transferFromImageBitmap instead.`
    - Suggest: `está en desuso`
    - 'Desuso' needs 'en' here. Without it the sentence is ungrammatical.
- `dom-deprecated-lenient-this` — `dom/dom/deprecations.ftl` — Misspelling 'obejto' instead of 'objeto'.
    - Current: `obejto`
    - Source: `Ignoring get or set of property that has [LenientThis] because the “this” object is incorrect.`
    - Suggest: `objeto`
    - Spelling error.
- `dom-deprecated-testing-interface` — `dom/dom/deprecations.ftl` — The conjunction 'y' is missing between the two clauses.
    - Current: `solamente para pruebas este es`
    - Source: `TestingDeprecatedInterface is a testing-only interface and this is its testing deprecation message.`
    - Suggest: `solamente para pruebas y este es`
    - The source says 'and this is'. Without 'y' the two clauses run together ungrammatically, and the sibling strings do include 'y'.
- `dom-deprecated-testing-interface` — `dom/dom/deprecations.ftl` — 'interfase' is misspelled; the correct form is 'interfaz'.
    - Current: `interfase`
    - Source: `TestingDeprecatedInterface is a testing-only interface and this is its testing deprecation message.`
    - Suggest: `interfaz`
    - The standard Spanish term for 'interface' is 'interfaz'.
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
- `dom-fullscreen-denied-not-in-document` — `dom/dom/dom.ftl` — 'ya' appears twice.
    - Current: `porque ya el elemento solicitante ya no está`
    - Source: `Request for fullscreen was denied because requesting element is no longer in its document.`
    - Suggest: `porque el elemento solicitante ya no está`
    - Duplicated word.
- `dom-performance-observer-unsupported-entry-types` — `dom/dom/dom.ftl` — Singular "no soportado" doesn't agree with the plural entryTypes list.
    - Current: `entryTypes no soportado`
    - Source: `Ignoring unsupported entryTypes: { $entryTypes }.`
    - Suggest: `entryTypes no soportados`
    - The source refers to several unsupported entry types (a comma-separated list), so the adjective must be plural.
- `dom-xul-processing-instruction-not-in-prolog` — `dom/dom/dom.ftl` — The placeholder is left dangling before a separate subject, making the sentence ungrammatical.
    - Current: `<?{ $target }?> la instrucción de procesamiento no tiene`
    - Source: `<?{ $target }?> processing instruction does not have any effect outside the prolog.`
    - Suggest: `La instrucción de procesamiento <?{ $target }?> no tiene`
    - In Spanish the processing instruction name must modify the noun ("la instrucción de procesamiento <?x?>"); as written, "<?x?> la instrucción..." reads as two juxtaposed subjects.
- `css-property-syntax-empty` — `dom/dom/layout.ftl` — The error message starts with a lowercase letter.
    - Current: `el descriptor de sintaxis @property está vacío.`
    - Source: `@property syntax descriptor is empty.`
    - Suggest: `El descriptor de sintaxis @property está vacío.`
    - A sentence must begin with a capital letter, as other messages in this file do.
- `css-property-syntax-expected-pipe` — `dom/dom/layout.ftl` — The error message starts with a lowercase letter.
    - Current: `el descriptor de sintaxis @property ‘{ $snippet }’ contiene componentes`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains components without a pipe between them.`
    - Suggest: `El descriptor de sintaxis @property ‘{ $snippet }’ contiene componentes`
    - A sentence must begin with a capital letter.
- `css-property-syntax-invalid-name` — `dom/dom/layout.ftl` — The error message starts with a lowercase letter.
    - Current: `el descriptor de sintaxis @property`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains a component name with an invalid character.`
    - Suggest: `El descriptor de sintaxis @property`
    - A sentence must begin with a capital letter.
- `css-property-syntax-invalid-name-start` — `dom/dom/layout.ftl` — The error message starts with a lowercase letter.
    - Current: `el descriptor de sintaxis @property ‘{ $snippet }’ contiene un nombre de componente que`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains a component name that starts with an invalid character.`
    - Suggest: `El descriptor de sintaxis @property ‘{ $snippet }’ contiene un nombre de componente que`
    - A sentence must begin with a capital letter.
- `css-property-syntax-unclosed-data-type-name` — `dom/dom/layout.ftl` — The error message starts with a lowercase letter.
    - Current: `el descriptor de sintaxis @property`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains an unclosed data type name.`
    - Suggest: `El descriptor de sintaxis @property`
    - A sentence must begin with a capital letter.
- `css-property-syntax-unexpected-eof` — `dom/dom/layout.ftl` — The error message starts with a lowercase letter.
    - Current: `el descriptor de sintaxis de @property`
    - Source: `@property syntax descriptor ‘{ $snippet }’ is incomplete.`
    - Suggest: `El descriptor de sintaxis de @property`
    - A sentence must begin with a capital letter.
- `css-property-syntax-unknown-data-type-name` — `dom/dom/layout.ftl` — The error message starts with a lowercase letter.
    - Current: `el descriptor de sintaxis @property`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains an unknown data type name.`
    - Suggest: `El descriptor de sintaxis @property`
    - A sentence must begin with a capital letter.
- `css-ruleset-ignored-bad-selector` — `dom/dom/layout.ftl` — Agreement error: the participle should agree with "Juego".
    - Current: `Juego de reglas ignoradas`
    - Source: `Ruleset ignored due to bad selector.`
    - Suggest: `Juego de reglas ignorado`
    - It is the ruleset that is ignored, so the participle must agree with the masculine singular "juego".
- `layout-forced-layout-start` — `dom/dom/layout.ftl` — Wrong tense and spelling: future indicative "cargará" used where the imperfect subjunctive "cargara" is required.
    - Current: `se cargará completamente`
    - Source: `Layout was forced before the page was fully loaded. If stylesheets are not yet loaded this may cause a flash of unstyled content.`
    - Suggest: `se cargara completamente`
    - After "antes de que" referring to the past, Spanish needs the imperfect subjunctive "cargara", which has no accent. "cargará" is the future tense.
- `layout-image-map-poly-odd-number-of-coords` — `dom/dom/layout.ftl` — The verb "es" is missing from the parenthetical "el formato correcto …".
    - Current: `(el formato correcto "x1,y1,x2,y2 …")`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is missing the last “y” coordinate (the correct format is “x1,y1,x2,y2 …”).`
    - Suggest: `(el formato correcto es "x1,y1,x2,y2 …")`
    - The en-US says "the correct format is …". Without a verb the Spanish clause is incomplete.
- `mathml-no-base` — `dom/dom/layout.ftl` — "invalido" lacks its accent, and "Código" departs from the "Marcado no válido" rendering used by every sibling MathML string.
    - Current: `Código invalido`
    - Source: `Invalid markup: Expected exactly one Base element in <mmultiscripts/>.  Found none.`
    - Suggest: `Marcado no válido`
    - en-US "Invalid markup" is rendered "Marcado no válido" in all other MathML messages in this file; "invalido" is also misspelled (should be "inválido").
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
- `profile-encrypted-but-pref-off-message` — `toolkit/toolkit/global/profileStartup.ftl` — Gender agreement error: "cifrados" should be "cifradas" because it modifies "bases", which is feminine.
    - Current: `bases de datos cifrados`
    - Source: `Your { -brand-product-name } profile has encrypted databases, but this build of { -brand-product-name } is configured to open them unencrypted. To avoid corrupting the profile, { -brand-product-name } will not start. En…`
    - Suggest: `bases de datos cifradas`
    - "Bases de datos" is feminine plural, so the adjective must agree. The same sentence later says "abrirlas", which is correctly feminine.
- _…and 4 more; see `state/` for the full list._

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
- `menu-share-mac-picker-single` — `browser/browser/browser.ftl` — The macOS app name 'Messages' is rendered as lowercase generic 'mensajes' instead of the app name 'Mensajes'.
    - Current: `AirDrop, mensajes y más…`
    - Source: `accesskey: M label: AirDrop, Messages, and More…`
    - Suggest: `AirDrop, Mensajes y más…`
    - The comment says Messages is a macOS app name and should match the macOS translation, which is 'Mensajes' (capitalized).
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
- `csp-report-only-trusted-types-sink-violation` — `dom/dom/csp.ftl` — "injection sink" left in English while the sibling string translates it.
    - Current: `un injection sink`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block assigning to an injection sink because it violates the following directive: “require-trusted-types-for ’script’“`
    - Suggest: `un punto de inyección`
    - csp-trusted-types-sink-violation renders the same term as "punto de inyección"; leaving it in English here is inconsistent.
- `dom-deprecated-init-mouse-event` — `dom/dom/deprecations.ftl` — Formal imperative 'Utilice' goes against the locale's informal register.
    - Current: `Utilice el constructor`
    - Source: `initMouseEvent() is deprecated. Use the MouseEvent() constructor instead.`
    - Suggest: `Utiliza el constructor`
    - The locale's convention is informal (tú).
- `dom-deprecated-init-ns-mouse-event` — `dom/dom/deprecations.ftl` — Formal imperative 'Utilice' goes against the locale's informal register.
    - Current: `Utilice el constructor`
    - Source: `initNSMouseEvent() is deprecated. Use the MouseEvent() constructor instead.`
    - Suggest: `Utiliza el constructor`
    - The locale's convention is informal (tú).
- `dom-deprecated-mouse-event-moz-input-source` — `dom/dom/deprecations.ftl` — Formal imperative 'Utilice' goes against the locale's informal register.
    - Current: `Utilice PointerEvent.pointerType`
    - Source: `MouseEvent.mozInputSource is deprecated. Use PointerEvent.pointerType instead.`
    - Suggest: `Utiliza PointerEvent.pointerType`
    - The locale's convention is informal (tú).
- `dom-deprecated-mouse-event-moz-pressure` — `dom/dom/deprecations.ftl` — Formal imperative 'Use' goes against the locale's informal register.
    - Current: `Use PointerEvent.pressure`
    - Source: `MouseEvent.mozPressure is deprecated. Use PointerEvent.pressure instead.`
    - Suggest: `Usa PointerEvent.pressure`
    - The locale's convention is informal (tú), and sibling strings use 'Usa'.
- `html-parser-error-lt-gt` — `dom/dom/htmlparser.ftl` — This string uses the formal "escápelo" (usted), but es-MX uses informal address (tú).
    - Current: `escápelo como`
    - Source: `Saw “<>”. Probable causes: Unescaped “<” (escape as “&lt;”) or mistyped start tag.`
    - Suggest: `escápalo como`
    - The locale convention is informal address. A sibling string in the same file, html-parser-error-bad-char-after-lt, uses the informal "Prueba a escaparlo". The formal imperative here breaks that convention.
- `css-media-query-unexpected-token` — `dom/dom/layout.ftl` — "Token" is rendered as "Ficha", although the same file uses "Token".
    - Current: `Ficha inesperada`
    - Source: `Unexpected token ‘{ $snippet }’ in media list.`
    - Suggest: `Token inesperado`
    - css-attribute-selector-unexpected-token uses "Token inesperado". "Ficha" is a game piece and is wrong in this parser context.
- `layout-scroll-linked-effect-found` — `dom/dom/layout.ftl` — Formal "únase" mixed with informal "mira" in one sentence, against the locale's informal register.
    - Current: `únase a la discusión`
    - Source: `This site appears to use a scroll-linked positioning effect. This may not work well with asynchronous panning; see { $url } for further details and to join the discussion on related tools and features!`
    - Suggest: `únete a la discusión`
    - es-MX uses the informal form of address, and this same sentence already says "mira".
- `fips-nonempty-primary-password-required` — `security/manager/security/certificates/deviceManager.ftl` — Primary Password: "contraseña primaria" vs "principal" vs "maestra" (pippki.ftl, fips-nonempty-primary-password-required, settings-pp-erased-ok, primary-password-required-by-policy).
    - Source: `FIPS mode requires that you have a Primary Password set for each security device. Please set the password before trying to enable FIPS mode.`
- `pipnss-user-cert-imported` — `security/manager/security/pipnss/pipnss.ftl` — The string mixes formal 'Su' with informal 'Deberías', and the locale uses informal address.
    - Current: `Su certificado personal`
    - Source: `Your personal certificate has been installed. You should keep a backup copy of this certificate.`
    - Suggest: `Tu certificado personal`
    - The locale convention is informal address, and the second sentence already uses tú.
- `no-config-label` — `toolkit/crashreporter/aboutcrashes.ftl` — The formal "Debe establecer" breaks the locale's informal register.
    - Current: `Debe establecer la preferencia`
    - Source: `This application has not been configured to display crash reports. The preference <code>breakpad.reportURL</code> must be set.`
    - Suggest: `Se debe establecer la preferencia`
    - es-MX uses informal address. "Debe establecer" speaks to the user as usted, so it should be impersonal or use tú.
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
- `site-rules-inclusion-prompt` — `browser/browser/ipProtection.ftl` — The heading opens with an inverted question mark but has no closing question mark.
    - Current: `¿Activar siempre la VPN al visitar { $website }`
    - Source: `heading: Always turn on VPN for { $website }? message: Update your rules anytime in settings.`
    - Suggest: `¿Activar siempre la VPN al visitar { $website }?`
    - Spanish question marks come in pairs. The en-US heading is a question, and the target opens it with ¿ but never closes it with ?.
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
- `webconsole-commands-unblocked-url` — `devtools/shared/webconsole-commands.ftl` — Straight double quotes are used where the source and the locale convention use curly quotes.
    - Current: `"{ $url }"`
    - Source: `Removed blocking filter “{ $url }”`
    - Suggest: `“{ $url }”`
    - The en-US uses curly quotes, and the locale convention is curly double quotes.
- `csp-block-all-mixed-content` — `dom/dom/csp.ftl` — Straight quotes used instead of curly quotes.
    - Current: `'{ $url }'`
    - Source: `Content-Security-Policy: Blocking insecure request ‘{ $url }’.`
    - Suggest: `‘{ $url }’`
    - Locale convention is curly quotes; source uses ‘ ’.
- `csp-ignoring-directive-from-meta` — `dom/dom/csp.ftl` — Straight quotes used instead of curly quotes.
    - Current: `'{ $directive }'`
    - Source: `Content-Security-Policy: Ignoring source ‘{ $directive }’ (Not supported when delivered via meta element).`
    - Suggest: `‘{ $directive }’`
    - Locale convention is curly quotes; source uses ‘ ’.
- `csp-ignoring-directive-without-values` — `dom/dom/csp.ftl` — Closing quote uses opening mark ‘ instead of ’.
    - Current: `‘{ $directive }‘`
    - Source: `Content-Security-Policy: Ignoring ‘{ $directive }’ since it does not contain any parameters.`
    - Suggest: `‘{ $directive }’`
    - Source closes with ’; the translation uses the opening single quote on both sides.
- `csp-ignoring-sources-for-directive` — `dom/dom/csp.ftl` — Straight quotes used instead of curly quotes.
    - Current: `'{ $directive }'`
    - Source: `Content-Security-Policy: Ignoring srcs for directive ‘{ $directive }’`
    - Suggest: `‘{ $directive }’`
    - Locale convention is curly quotes; source uses ‘ ’.
- `csp-ignoring-unsafe-eval` — `dom/dom/csp.ftl` — Closing quote missing after 'wasm-unsafe-eval'.
    - Current: `‘wasm-unsafe-eval dentro`
    - Source: `Content-Security-Policy: Ignoring ‘unsafe-eval’ or ‘wasm-unsafe-eval’ inside “{ $directive }”.`
    - Suggest: `‘wasm-unsafe-eval’ dentro`
    - Source has the keyword fully quoted; the closing ’ was dropped.
- `csp-unsupported-directive` — `dom/dom/csp.ftl` — Straight quotes used instead of curly quotes.
    - Current: `'{ $directive }'`
    - Source: `Content-Security-Policy: Not supporting directive ‘{ $directive }’. Directive and values will be ignored.`
    - Suggest: `‘{ $directive }’`
    - Locale convention is curly quotes; source uses ‘ ’.
- `csp-upgrade-insecure-request` — `dom/dom/csp.ftl` — Straight quotes used instead of the curly quotes in source and locale convention.
    - Current: `'{ $url }' para usar '{ $scheme }'`
    - Source: `Content-Security-Policy: Upgrading insecure request ‘{ $url }’ to use ‘{ $scheme }’`
    - Suggest: `‘{ $url }’ para usar ‘{ $scheme }’`
    - Locale convention is curly quotes; source uses ‘ ’.
- `dom-deprecated-idb-object-store-create-index-locale` — `dom/dom/deprecations.ftl` — A closing quote mark (’) is used as the opening quote.
    - Current: `’locale’`
    - Source: `The ‘locale’ option for IDBObjectStore.createIndex() is deprecated.`
    - Suggest: `‘locale’`
    - The source uses a matching pair ‘locale’, but the target opens with the closing mark.
- `dom-fullscreen-denied-not-html-svg-or-mathml` — `dom/dom/dom.ftl` — No space after the comma between <svg> and <math>.
    - Current: `<svg>,<math>`
    - Source: `Request for fullscreen was denied because requesting element is not <svg>, <math>, or an HTML element.`
    - Suggest: `<svg>, <math>`
    - The missing space is visible to the reader.
- `html-parser-error-bad-start-tag-in-noscript-in-head` — `dom/dom/htmlparser.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $name }" en "noscript" en "head"`
    - Source: `Bad start tag “{ $name }” in “noscript” in “head”.`
    - Suggest: `“{ $name }” en “noscript” en “head”`
    - The es-MX convention is curly double quotes; the en-US and the surrounding strings use “…”.
- `html-parser-error-end-tag-seen-with-select-open` — `dom/dom/htmlparser.ftl` — Closing quote after “select” is an opening curly quote instead of a closing one.
    - Current: `“select“`
    - Source: `“{ $name }” end tag with “select” open.`
    - Suggest: `“select”`
    - Curly quotes must close with ”; the rest of the file uses “…” pairs correctly.
- `html-parser-error-foo-seen-when-foo-open` — `dom/dom/htmlparser.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $name }"`
    - Source: `Start tag “{ $name }” seen but an element of the same type was already open.`
    - Suggest: `“{ $name }”`
    - The es-MX convention is curly double quotes; the en-US and the surrounding strings use “…”.
- `html-parser-error-start-tag-with-select-open` — `dom/dom/htmlparser.ftl` — Closing quote after “select” is an opening curly quote instead of a closing one.
    - Current: `“select“`
    - Source: `“{ $name }” start tag with “select” open.`
    - Suggest: `“select”`
    - Curly quotes must close with ”; the rest of the file uses “…” pairs correctly.
- `css-attribute-name-expected` — `dom/dom/layout.ftl` — Straight quotes are used where the source and the locale use curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Expected identifier for attribute name but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The source uses ‘ ’ and the locale convention is curly quotes.
- `css-class-selector-not-identifier` — `dom/dom/layout.ftl` — Straight quotes are used where the source and the locale use curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Expected identifier for class selector but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The source uses ‘ ’ and the locale convention is curly quotes. Sibling strings in this file keep ‘ ’.
- `css-declaration-expected` — `dom/dom/layout.ftl` — Straight single quotes used where the source has curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Expected declaration but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The en-US uses curly single quotes, and the locale uses curly quotes.
- `css-media-query-expected-feature-name` — `dom/dom/layout.ftl` — Straight quotes are used where the source and the locale use curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Expected media feature name but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The source uses ‘ ’ and the locale convention is curly quotes.
- `css-namespace-unexpected-token` — `dom/dom/layout.ftl` — Straight single quotes used where the source has curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Unexpected token within @namespace: ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The en-US uses curly single quotes, and the locale uses curly quotes.
- `css-property-syntax-invalid-name` — `dom/dom/layout.ftl` — The snippet is closed with an opening quote mark.
    - Current: `‘{ $snippet }‘`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains a component name with an invalid character.`
    - Suggest: `‘{ $snippet }’`
    - The closing quote must be ’, as in the source.
- `css-property-syntax-unclosed-data-type-name` — `dom/dom/layout.ftl` — The snippet is closed with an opening quote mark.
    - Current: `‘{ $snippet }‘`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains an unclosed data type name.`
    - Suggest: `‘{ $snippet }’`
    - The closing quote must be ’, as in the source.
- `css-property-syntax-unexpected-eof` — `dom/dom/layout.ftl` — The snippet is closed with an opening quote mark.
    - Current: `‘{ $snippet }‘`
    - Source: `@property syntax descriptor ‘{ $snippet }’ is incomplete.`
    - Suggest: `‘{ $snippet }’`
    - The closing quote must be ’, as in the source.
- `css-property-syntax-unknown-data-type-name` — `dom/dom/layout.ftl` — The snippet is closed with an opening quote mark.
    - Current: `‘{ $snippet }‘`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains an unknown data type name.`
    - Suggest: `‘{ $snippet }’`
    - The closing quote must be ’, as in the source.
- `css-type-selector-not-type` — `dom/dom/layout.ftl` — Straight quotes are used where the source and the locale use curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Expected element name or ‘*’ but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The source uses ‘ ’ and the locale convention is curly quotes.
- `css-unknown-at-rule` — `dom/dom/layout.ftl` — Straight single quotes used where the source has curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Unrecognized at-rule or error parsing at-rule ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The en-US uses curly single quotes, and the locale uses curly quotes.
- `css-unknown-font-face-descriptor` — `dom/dom/layout.ftl` — Straight single quotes used where the source has curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Unknown descriptor ‘{ $snippet }’ in @font-face rule.`
    - Suggest: `‘{ $snippet }’`
    - The en-US uses curly single quotes, and the locale uses curly quotes.
- `css-unknown-namespace-prefix` — `dom/dom/layout.ftl` — Straight quotes are used where the source and the locale use curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Unknown namespace prefix ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The source uses ‘ ’ and the locale convention is curly quotes.
- `css-unknown-property` — `dom/dom/layout.ftl` — Straight single quotes used where the source has curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Unknown property ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The en-US uses curly single quotes, and the locale uses curly quotes.
- `css-value-parsing-error` — `dom/dom/layout.ftl` — Straight single quotes used where the source has curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Error in parsing value for ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The en-US uses curly single quotes, and the locale uses curly quotes.
- `layout-image-map-circle-negative-radius` — `dom/dom/layout.ftl` — Straight double quotes used instead of the curly quotes that are the locale convention.
    - Current: `"coords"`
    - Source: `The “coords” attribute of the <area shape="circle"> tag has a negative radius.`
    - Suggest: `“coords”`
    - Both the en-US and the es-MX convention use curly double quotes.
- `layout-image-map-circle-wrong-number-of-coords` — `dom/dom/layout.ftl` — Straight double quotes used instead of the curly quotes that are the locale convention.
    - Current: `"coords"`
    - Source: `The “coords” attribute of the <area shape="circle"> tag is not in the “center-x,center-y,radius” format.`
    - Suggest: `“coords”`
    - Both the en-US and the es-MX convention use curly double quotes.
- `layout-image-map-poly-odd-number-of-coords` — `dom/dom/layout.ftl` — Straight double quotes used instead of the curly quotes that are the locale convention.
    - Current: `"coords"`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is missing the last “y” coordinate (the correct format is “x1,y1,x2,y2 …”).`
    - Suggest: `“coords”`
    - Both the en-US and the es-MX convention use curly double quotes.
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — Straight double quotes used instead of the curly quotes that are the locale convention.
    - Current: `"coords"`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `“coords”`
    - Both the en-US and the es-MX convention use curly double quotes.
- `layout-image-map-rect-bounds-error` — `dom/dom/layout.ftl` — Straight double quotes used instead of the curly quotes that are the locale convention.
    - Current: `"coords"`
    - Source: `The “coords” attribute of the <area shape="rect"> tag is not in the “left,top,right,bottom” format.`
    - Suggest: `“coords”`
    - Both the en-US and the es-MX convention use curly double quotes.
- `layout-scroll-linked-effect-found` — `dom/dom/layout.ftl` — Straight double quotes used instead of the curly quotes that are the locale convention.
    - Current: `"scroll-linked"`
    - Source: `This site appears to use a scroll-linked positioning effect. This may not work well with asynchronous panning; see { $url } for further details and to join the discussion on related tools and features!`
    - Suggest: `“scroll-linked”`
    - The es-MX convention is curly double quotes.
- `mathml-attribute-parsing-error` — `dom/dom/layout.ftl` — Straight single quotes used where the source and locale convention use typographic quotes.
    - Current: `'{ $value }' para el atributo '{ $attribute }'`
    - Source: `Error in parsing the value ‘{ $value }’ for ‘{ $attribute }’ attribute of <{ $tagName }/>.  Attribute ignored.`
    - Suggest: `“{ $value }” para el atributo “{ $attribute }”`
    - The en-US uses ‘ ’ and the es-MX convention is curly-double quotes; straight ASCII quotes deviate.
- `mathml-attribute-parsing-error-no-tag` — `dom/dom/layout.ftl` — Straight single quotes used where the source and locale convention use typographic quotes.
    - Current: `'{ $value }' para el atributo '{ $attribute }'`
    - Source: `Error in parsing the value ‘{ $value }’ for ‘{ $attribute }’ attribute.  Attribute ignored.`
    - Suggest: `“{ $value }” para el atributo “{ $attribute }”`
    - The en-US uses ‘ ’ and the es-MX convention is curly-double quotes; straight ASCII quotes deviate.
- `mathml-length-parsing-error` — `dom/dom/layout.ftl` — Straight single quotes used where the source and locale convention use typographic quotes.
    - Current: `'{ $value }'`
    - Source: `Error in parsing MathML attribute value ‘{ $value }’ as length.  Attribute ignored.`
    - Suggest: `“{ $value }”`
    - The en-US uses ‘ ’ and the es-MX convention is curly-double quotes; straight ASCII quotes deviate.
- `create-profile-name-invalid-character` — `toolkit/toolkit/global/createProfileWizard.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $character }"`
    - Source: `The character “{ $character }” is not allowed in profile names. Please choose a different name.`
    - Suggest: `“{ $character }”`
    - The en-US uses curly quotes and the es-MX convention is curly-double.
- `profile-selection-delete-message` — `toolkit/toolkit/global/profileSelection.ftl` — Uses straight double quotes where the source and the locale convention use curly quotes.
    - Current: `"{ $path }"`
    - Source: `Deleting a profile will remove the profile from the list of available profiles and cannot be undone. You may also choose to delete the profile data files, including your settings, certificates and other user-related dat…`
    - Suggest: `“{ $path }”`
    - The locale's established convention is curly double quotes, and the en-US also uses them.
- `profile-selection-invalid-name-message` — `toolkit/toolkit/global/profileSelection.ftl` — Uses straight double quotes where the source and the locale convention use curly quotes.
    - Current: `"{ $name }"`
    - Source: `The profile name “{ $name }” is not allowed.`
    - Suggest: `“{ $name }”`
    - The locale's established convention is curly double quotes, and the en-US also uses them.
- `profile-selection-list-item` — `toolkit/toolkit/global/profileSelection.ftl` — Straight single quotes and a hyphen used instead of curly quotes and an em dash.
    - Current: `Perfil: '{ $name }' - Ruta: '{ $path }'`
    - Source: `tooltiptext: Profile: ‘{ $name }’ — Path: ‘{ $path }’`
    - Suggest: `Perfil: “{ $name }” — Ruta: “{ $path }”`
    - The en-US uses typographic quotes and an em dash. The es-MX conventions are curly-double quotes and em dashes.
- `profile-selection-rename-prompt` — `toolkit/toolkit/global/profileSelection.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $name }"`
    - Source: `Rename the profile “{ $name }” to:`
    - Suggest: `“{ $name }”`
    - The en-US uses curly quotes and the es-MX convention is curly-double.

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

### Fixed to date (220)

- `about-private-browsing-spotlight-basics-strict-tracking` — `browser/browser/aboutPrivateBrowsing.ftl` — fixed 2026-12-21
- `about-private-browsing-spotlight-basics-strict-tracking` — `browser/browser/aboutPrivateBrowsing.ftl` — fixed 2026-12-21
- `urlbar-searchmode-dropmarker2` — `browser/browser/browser.ftl` — fixed 2026-12-21
- `newtab-privacy-message-info-8` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-21
- `smartwindow-sidebar-auto-open-callout-accepted-subtitle` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-21
- `delete-profile-header-2` — `browser/browser/profiles.ftl` — fixed 2026-12-21
- `warn-min-supported-cpu-msg` — `browser/installer/custom.ftl` — fixed 2026-12-21
- `warn-min-supported-osver-cpu-msg` — `browser/installer/custom.ftl` — fixed 2026-12-21
- `webconsole-commands-blocked-url` — `devtools/shared/webconsole-commands.ftl` — fixed 2026-12-21
- `webconsole-selfxss-message` — `devtools/shared/webconsole.ftl` — fixed 2026-12-21
- `download-cert-trust-header` — `security/manager/security/pippki/pippki.ftl` — fixed 2026-12-21
- `remote-debugging-title` — `toolkit/toolkit/about/aboutSupport.ftl` — fixed 2026-12-21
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
