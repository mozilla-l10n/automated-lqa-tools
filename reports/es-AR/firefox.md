# Firefox l10n QA — es-AR

| | |
|---|---|
| **Generated** | 2026-12-02 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `4e2b4346c9a7` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3cffe8b4bd13` |
| **Previous run** | 2026-11-30 @ `86333dde1d6e` |
| **Mode** | incremental |
| **Strings reviewed this run** | 28 of 17,452 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for es-AR: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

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
| Files | 347 |
| Strings | 17,452 |
| Missing strings | 39 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 0 |
| Text quoting a UI label that no longer matches | 2 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 2 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 86 |

### Completeness

**39 strings** are not translated yet, concentrated in:

- `browser/browser/newtab/newtab.ftl` — 10
- `toolkit/toolkit/about/url-classifier.ftl` — 6
- `browser/browser/aiWindow.ftl` — 5
- `browser/browser/featureCallout.ftl` — 3
- `browser/browser/newtab/onboarding.ftl` — 3
- `browser/browser/preferences/preferences.ftl` — 2
- `toolkit/toolkit/about/aboutProcesses.ftl` — 2
- `browser/browser/browser.ftl` — 1
- `browser/browser/newtab/asrouter.ftl` — 1
- `dom/chrome/dom/dom.properties` — 1
- `toolkit/toolkit/about/aboutAddons.ftl` — 1
- `toolkit/toolkit/about/aboutLogging.ftl` — 1

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 488, `straight-double` 142, `curly-single` 94 | **curly-double** |
| apostrophe | `typographic` 106, `straight` 67 | _mixed_ |
| ellipsis | `char` 413, `ascii` 1 | **char** |
| dash | `em` 63, `en` 1 | **em** |
| nbsp | `total` 5, `before-punctuation` 3, `space-before-punctuation` 7 | _mixed_ |
| inverted marks | `open-question` 367, `open-exclamation` 75 | **open-question** |

---

## 2. Systemic items (decisions, not line items)

- **typography — 86 strings** — 86 strings. These deviate from the convention the rest of the tree follows. Whether to normalize them is one decision.
    - Affected: `BlockExtensionScriptWithWrongExt`, `CORPBlocked`, `CompositorAnimationWarningHasCurrentColor`, `CookieAllowedForOriginByHeuristic`, `CookieAllowedForOriginByStorageAccessAPI`, `CookieLaxForcedForBeta2`, `CookieOversize`, `CookiePartitionedForeign2`, `CookieRejectedByPermissionManager`, `CookieRejectedForNonSameSiteness`, `CookieRejectedInvalidCharName`, `CookieRejectedInvalidDomain` …and 73 more

---

## 3. Open findings (326)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 47 |
| 2 | Wrong content (says something other than the English) | 107 |
| 3 | Degraded language (grammar, spelling, terminology) | 132 |
| 4 | Cosmetic (typography, spacing) | 35 |

### A. Functional, markup, variables & plurals

- `about-private-browsing-pin-promo-link-text` — `browser/browser/aboutPrivateBrowsing.ftl` — macOS variant says taskbar instead of Dock.
    - Current: `[macos] Fijar en la barra de tareas`
    - Source: `{$sel_1 ->} [macos] Keep in Dock [other] Pin to taskbar`
    - Suggest: `[macos] Mantener en el Dock`
    - en-US macOS variant is “Keep in Dock”; macOS has no taskbar, and the variant is now identical to the *[other] one.
- `xpinstall-disabled` — `browser/browser/addonNotifications.ftl` — Instruction points to a non-existent “Editar opciones…” control instead of the Enable button.
    - Current: `Haga click en Editar opciones… para habilitarla y vuelva a intentar.`
    - Source: `Software installation is currently disabled. Click Enable and try again.`
    - Suggest: `Haga clic en Habilitar y vuelva a intentarlo.`
    - en-US says “Click Enable and try again.” and the adjacent button is labelled «Habilitar»; the current text instructs the user to use a control that isn't there.
- `appmenu-homepage-controlled-changes` — `browser/browser/appMenuNotifications.ftl` — Access key `K` of `appmenu-homepage-controlled-changes` is not present in its label
    - Current: `K`
    - Source: `buttonaccesskey: K buttonlabel: Keep Changes label: Your homepage has changed. secondarybuttonaccesskey: M secondarybuttonlabel: Manage Homepage`
    - The label is “Mantener los cambios”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `appmenu-new-tab-controlled-changes` — `browser/browser/appMenuNotifications.ftl` — Access key `K` of `appmenu-new-tab-controlled-changes` is not present in its label
    - Current: `K`
    - Source: `buttonaccesskey: K buttonlabel: Keep Changes label: Your new tab has changed. secondarybuttonaccesskey: M secondarybuttonlabel: Manage New Tabs`
    - The label is “Mantener los cambios”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `picture-in-picture-enable-toggle` — `browser/browser/browser.ftl` — “Enable anyway” translated as «Habilitar lo mismo», which does not mean “anyway”.
    - Current: `Habilitar lo mismo`
    - Source: `label: Enable anyway`
    - Suggest: `Habilitar de todos modos`
    - «lo mismo» means “the same thing”; the button enables PiP despite the site's recommendation.
- `urlbar-web-rtc-share-speaker-notification-anchor` — `browser/browser/browser.ftl` — Speakers rendered as «micrófono», naming the wrong device.
    - Current: `Administrar el compartir micrófono con el sitio`
    - Source: `tooltiptext: Manage sharing other speakers with the site`
    - Suggest: `Administrar el compartir altavoces con el sitio`
    - en-US is “Manage sharing other speakers with the site”; the tooltip is for audio output, and it duplicates the microphone tooltip above it.
- `bookmark-overlay-location-2` — `browser/browser/editBookmarkOverlay.ftl` — “Location” (folder position) translated as «Dirección» (address), contradicting the developer comment.
    - Current: `Dirección`
    - Source: `accesskey: L value: Location`
    - Suggest: `Ubicación`
    - The comment states Location refers to the bookmark's position among bookmarks, not its URL; «Dirección» collides with the URL field right above.
- `migration-safari-password-import-step4` — `browser/browser/migrationWizard.ftl` — "the passwords file you saved" turned into "the passwords file to save".
    - Current: `elegir el archivo de contraseñas a guardar`
    - Source: `Use “Select file” below to choose the passwords file you saved`
    - Suggest: `elegir el archivo de contraseñas que guardó`
    - The step tells the user to pick the previously saved file; the localization inverts it into a file yet to be saved.
- `fxa-menu-message-sync-devices-secondary-text` — `browser/browser/newtab/asrouter.ftl` — “passwords” was rendered as “contrato” (contract) instead of “contraseñas”.
    - Current: `como marcadores y contrato`
    - Source: `Instantly get your info — like bookmarks and passwords — everywhere you use { -brand-short-name }.`
    - Suggest: `como marcadores y contraseñas`
    - en-US: “like bookmarks and passwords”. “contrato” is a different concept and makes the sentence nonsensical.
- `newtab-discovery-empty-section-topstories-header` — `browser/browser/newtab/newtab.ftl` — “You are caught up!” translated as “you are trapped”.
    - Current: `¡Estás atrapado!`
    - Source: `You are caught up!`
    - Suggest: `¡Estás al día!`
    - “caught up” means having read everything; “atrapado” means trapped/caught, reversing the intended positive meaning.
- `newtab-widget-timer-label-play` — `browser/browser/newtab/newtab.ftl` — Timer “Play” control translated as “let's play” (a game).
    - Current: `A jugar`
    - Source: `label: Play`
    - Suggest: `Iniciar`
    - This is the play/pause control of the Pomodoro-style timer (paired with newtab-widget-timer-label-pause = Pausa), not a game.
- `origin-controls-state-temporary-access` — `browser/browser/originControls.ftl` — Temporary, single-visit access described as permanent and recurring.
    - Current: `Siempre podrá leer y cambiar los datos para cada visita`
    - Source: `Can read and change data for this visit`
    - Suggest: `Puede leer y cambiar datos en esta visita`
    - en-US is "Can read and change data for this visit"; adding "Siempre" and "cada visita" reverses the temporary nature of the grant and duplicates origin-controls-state-always-on.
- `security-view-identity-owner` — `browser/browser/pageInfo.ftl` — "Owner:" translated as "Autor:" (Author).
    - Current: `Autor:`
    - Source: `value: Owner:`
    - Suggest: `Propietario:`
    - The field shows the certificate/site owner, not an author; page-info-security-no-owner in the same file uses "propietario".
- `policy-DisableSetAsDesktopBackground` — `browser/browser/policies/policies-descriptions.ftl` — The menu command name “Set as Desktop Background” was translated as a past participle phrase.
    - Current: `el comando de menú configurado como Fondo de escritorio`
    - Source: `Disable the menu command Set as Desktop Background for images.`
    - Suggest: `el comando de menú Establecer como fondo de escritorio`
    - en-US refers to the menu command named “Set as Desktop Background”; “configurado como” turns it into “the menu command configured as…”, changing the meaning.
- `clear-site-data-cache-info` — `browser/browser/preferences/clearSiteData.ftl` — Meaning inverted: says sites will be needed, not that sites will have to reload data.
    - Current: `Se necesitarán sitios para recargar imágenes y datos`
    - Source: `Will require websites to reload images and data`
    - Suggest: `Los sitios web tendrán que volver a cargar imágenes y datos`
    - en-US: “Will require websites to reload images and data”. The subject/object are swapped, producing a nonsensical sentence.
- `colors-text-background` — `browser/browser/preferences/colors.ftl` — “Background” (page background colour) rendered as “Fondo de pantalla” (wallpaper).
    - Current: `Fondo de pantalla`
    - Source: `accesskey: B label: Background`
    - Suggest: `Fondo`
    - In the Colors dialog “Background” is the page background colour paired with “Texto”; “fondo de pantalla” means wallpaper (see home-prefs-choose-wallpaper-link, “Elegir un fondo de pantalla”).
- `autofill-country-warning-message` — `browser/browser/preferences/formAutofill.ftl` — “Form autofill” rendered as “the autofill form”.
    - Current: `El formulario de autocompletado`
    - Source: `Form autofill is currently available only for certain countries.`
    - Suggest: `El autocompletado de formularios`
    - en-US: “Form autofill is currently available only for certain countries.” The sibling string autofill-country-warning-message-2 already uses the correct “El autocompletado de formularios”.
- `permissions-site-camera-disable-desc` — `browser/browser/preferences/permissions.ftl` — “no listados debajo” reverses the en-US “not listed above”.
    - Current: `los sitios web no listados debajo`
    - Source: `This will prevent any websites not listed above from requesting permission to access your camera. Blocking access to your camera may break some website features.`
    - Suggest: `los sitios web no listados arriba`
    - en-US: “any websites not listed above”; the site list is above the checkbox, and sibling strings such as permissions-site-notification-disable-desc use “no incluidos en la lista”.
- `permissions-site-microphone-disable-desc` — `browser/browser/preferences/permissions.ftl` — “no listados debajo” reverses the en-US “not listed above”.
    - Current: `los sitios web no listados debajo`
    - Source: `This will prevent any websites not listed above from requesting permission to access your microphone. Blocking access to your microphone may break some website features.`
    - Suggest: `los sitios web no listados arriba`
    - Same inversion as the camera description; en-US reads “any websites not listed above”.
- `permissions-site-xr-disable-desc` — `browser/browser/preferences/permissions.ftl` — Virtual-reality permission description talks about location instead of VR devices.
    - Current: `soliciten permiso para acceder a tu ubicación. Bloquear el acceso a tu ubicación`
    - Source: `This will prevent any websites not listed above from requesting permission to access your virtual reality devices. Blocking access to your virtual reality devices may break some website features.`
    - Suggest: `soliciten permiso para acceder a tus dispositivos de realidad virtual. Bloquear el acceso a tus dispositivos de realidad virtual`
    - en-US: “…from requesting permission to access your virtual reality devices. Blocking access to your virtual reality devices…”. The string was copied from the Location pane and describes the wrong permission.
- `content-blocking-known-fingerprinters-label` — `browser/browser/preferences/preferences.ftl` — Agreement makes “known” modify the fingerprints instead of the fingerprinters.
    - Current: `Detectores de huellas digitales conocidas`
    - Source: `accesskey: K label: Known fingerprinters`
    - Suggest: `Detectores de huellas digitales conocidos`
    - The developer comment states the known fingerprinters are the trackers that are known; content-blocking-known-and-suspected-fingerprinters in the same file correctly uses “conocidos y sospechosos”.
- `performance-limit-content-process-blocked-desc` — `browser/browser/preferences/preferences.ftl` — “content processes” rendered as “procesos contenidos” (contained processes).
    - Current: `el número de procesos contenidos`
    - Source: `Modifying the number of content processes is only possible with multiprocess { -brand-short-name }. <a data-l10n-name="learn-more">Learn how to check if multiprocess is enabled</a>`
    - Suggest: `el número de procesos de contenido`
    - The adjacent performance-limit-content-process-enabled-desc correctly uses “procesos de contenido”.
- `graph-private-window` — `browser/browser/protections.ftl` — "Private Windows" rendered as just "ventanas", dropping the key qualifier.
    - Current: `bloqueando rastreadores en ventanas , pero`
    - Source: `{ -brand-short-name } continues to  block trackers in Private Windows, but does not keep a record of what was blocked.`
    - Suggest: `bloqueando rastreadores en ventanas privadas, pero`
    - en-US says "in Private Windows"; the localized text drops "privadas" (and leaves a stray space), changing the meaning to all windows. privacy-metrics-private-window in the same file translates it correctly.
- `protections-panel-fingerprinters` — `browser/browser/protectionsPanel.ftl` — "this digital fingerprint" rendered as "this fingerprint detector".
    - Current: `Usando este detector de huella digital pueden seguirlo`
    - Source: `Fingerprinters collect settings from your browser and computer to create a profile of you. Using this digital fingerprint, they can track you across different websites.`
    - Suggest: `Usando esta huella digital pueden seguirlo`
    - The English refers to the fingerprint itself, not the detector; fingerprinter-tab-content in protections.ftl translates the same sentence as "Usando esta huella digital".
- `protections-milestone` — `browser/browser/siteProtections.ftl` — Plural variant is garbled: missing space and a stray literal "# 2" where the count belongs.
    - Current: `{ -brand-short-name }más de # 2 rastreadores bloqueados desde`
    - Source: `{$trackerCount ->} [one] { -brand-short-name } blocked { $trackerCount } tracker since { $date } [other] { -brand-short-name } blocked over { $trackerCount } trackers since { $date }`
    - Suggest: `{ -brand-short-name } bloqueó más de { $trackerCount } rastreadores desde`
    - en-US is "blocked over { $trackerCount } trackers since"; the localized text runs the brand into "más de" and shows a literal "# 2" instead of the number.
- `permission.open-protocol-handler.label` — `browser/chrome/browser/sitePermissions.properties` — "Open applications" rendered as an adjective phrase, contrary to the developer comment
    - Current: `Aplicaciones abiertas`
    - Source: `Open applications`
    - Suggest: `Abrir aplicaciones`
    - The developer comment explicitly says "Open as a verb. 'This site may open applications'." "Aplicaciones abiertas" means "opened applications", so the permission label reads as a state instead of an action.
- `WARN_WRITE_ACCESS` — `browser/installer/custom.properties` — Untranslated English fragment left appended to the translated sentence.
    - Current: `Haga clic en Aceptar para seleccionar un directorio diferente OK to select a different directory.`
    - Source: `You don’t have access to write to the installation directory.  Click OK to select a different directory.`
    - Suggest: `Haga clic en Aceptar para seleccionar un directorio diferente.`
    - The English source tail was left in the string, producing a duplicated bilingual sentence in the installer dialog.
- `FileError` — `browser/installer/override.properties` — English conjunction “or” left untranslated mid-sentence.
    - Current: `en Reintentar para tratar nuevamente or en`
    - Source: `Error opening file for writing:   $0  Click Abort to stop the installation, Retry to try again, or Ignore to skip this file.`
    - Suggest: `en Reintentar para tratar nuevamente o en`
    - Source “Retry to try again, or Ignore…”; “or” should be Spanish “o”. The parallel string FileError_NoIgnore correctly uses “o”.
- `about-debugging-runtime-profile-button2` — `devtools/client/aboutdebugging.ftl` — “Profile performance” rendered as “Rendimiento del perfil”
    - Current: `Rendimiento del perfil`
    - Source: `Profile performance`
    - Suggest: `Perfilar rendimiento`
    - en-US “Profile performance” is a verb+object button label; the translation inverts it into “performance of the profile”, which does not describe the button’s action.
- `accessibility-best-practices` — `devtools/client/accessibility.ftl` — “Best Practices” translated as “Buenas costumbres” (good manners)
    - Current: `Buenas costumbres`
    - Source: `alt: Best Practices`
    - Suggest: `Buenas prácticas`
    - “Best Practices” is the accessibility-audit category; “costumbres” means customs/manners and is not the established term for practices.
- `accessibility.badge.contrast.tooltip` — `devtools/client/accessibility.properties` — Negation broken: “Con cumple” instead of “No cumple”, reversing the meaning
    - Current: `Con cumple los estándares de WCAG para texto accesible.`
    - Source: `Does not meet WCAG standards for accessible text.`
    - Suggest: `No cumple con los estándares WCAG para texto accesible.`
    - en-US: “Does not meet WCAG standards for accessible text.” The badge flags a failure; the current text reads as if the criterion were met.
- `accessibility.contrast.annotation.AAA` — `devtools/client/accessibility.properties` — AAA conformance message says WCAG AA instead of AAA, duplicating the AA string
    - Current: `Cumple con las normas WCAG AA para el texto accesible. %S`
    - Source: `Meets WCAG AAA standards for accessible text. %S`
    - Suggest: `Cumple con las normas WCAG AAA para el texto accesible. %S`
    - en-US is “Meets WCAG AAA standards for accessible text.”; as translated it is identical to accessibility.contrast.annotation.AA, so the user can no longer tell AA from AAA contrast.
- `scopes.block` — `devtools/client/debugger.properties` — “Block” (a code block) translated as the verb “Bloquear”
    - Current: `Bloquear`
    - Source: `Block`
    - Suggest: `Bloque`
    - The developer comment says it “refers to a block of code in the scopes pane”; “Bloquear” means “to block”, showing a verb where a scope name is expected.
- `unignoreAllOutsideDir.label` — `devtools/client/debugger.properties` — “Unignore files outside this directory” translated as “in this directory”
    - Current: `Dejar de ignorar archivos en este directorio`
    - Source: `Unignore files outside this directory`
    - Suggest: `Dejar de ignorar archivos fuera de este directorio`
    - en-US: “Unignore files outside this directory”. Identical to unignoreAllInDir.label, so the user cannot distinguish the two opposite menu entries.
- `unignoreAllOutsideGroup.label` — `devtools/client/debugger.properties` — “Unignore files outside this group” translated as “in this group”
    - Current: `Dejar de ignorar archivos en este grupo`
    - Source: `Unignore files outside this group`
    - Suggest: `Dejar de ignorar archivos fuera de este grupo`
    - en-US: “Unignore files outside this group”. As translated it is identical to unignoreAllInGroup.label, so two context-menu items with opposite effects read the same.
- `markupView.display.grid.tooltiptext2` — `devtools/client/inspector.properties` — Grid display tooltip describes the flexbox model and flexbox overlay
    - Current: `presenta su contenido de acuerdo con el modelo flexbox. Haga clic para alternar la superposición de flexbox para este elemento.`
    - Source: `This element behaves like a block element and lays out its content according to the grid model. Click to toggle the grid overlay for this element.`
    - Suggest: `presenta su contenido de acuerdo con el modelo de cuadrícula. Haga clic para alternar la superposición de cuadrícula para este elemento.`
    - en-US says “grid model … grid overlay”; hovering the display badge of a `display:grid` element states the wrong layout model and the wrong highlighter.
- `markupView.display.inlineFlex.tooltiptext2` — `devtools/client/inspector.properties` — inline-flex tooltip says the element behaves like a block element
    - Current: `Este elemento se comporta como un elemento de bloqueo y presenta su contenido`
    - Source: `This element behaves like an inline element and lays out its content according to the flexbox model. Click to toggle the flexbox overlay for this element.`
    - Suggest: `Este elemento se comporta como un elemento en línea y presenta su contenido`
    - en-US: “behaves like an inline element”; the translation duplicates the flex (block) string, so inline-flex and flex tooltips are indistinguishable. “de bloqueo” (blocking) is also the wrong rendering of “block”.
- `markupView.display.inlineGrid.tooltiptext2` — `devtools/client/inspector.properties` — inline-grid tooltip says block element and flexbox model
    - Current: `Este elemento se comporta como un elemento de bloqueo y presenta su contenido de acuerdo con el modelo flexbox. Haga clic para alternar la superposición de flexbox para este elemento.`
    - Source: `This element behaves like an inline element and lays out its content according to the grid model. Click to toggle the grid overlay for this element.`
    - Suggest: `Este elemento se comporta como un elemento en línea y presenta su contenido de acuerdo con el modelo de cuadrícula. Haga clic para alternar la superposición de cuadrícula para este elemento.`
    - en-US: “behaves like an inline element and lays out its content according to the grid model … grid overlay”. Both the display type and the layout model are wrong.
- `dominatortree.field.label` — `devtools/client/memory.properties` — Dominator tree column header translated as “Etiqueta” instead of “Dominador”
    - Current: `Etiqueta`
    - Source: `Dominator`
    - Suggest: `Dominador`
    - en-US value is “Dominator”; the translator rendered the key name (label) instead of the string, mislabelling the dominator column in the memory tool.
- `storage-table-type-localstorage-hint` — `devtools/client/storage.ftl` — Local storage hint talks about cookies
    - Current: `Ver y editar cookies seleccionando un host.`
    - Source: `View and edit the local storage by selecting a host. <a data-l10n-name="learn-more-link">Learn more</a>`
    - Suggest: `Ver y editar el almacenamiento local seleccionando un host.`
    - en-US: “View and edit the local storage by selecting a host.” The string was copied from the cookies hint, so the Local Storage panel describes the wrong storage type.
- `storage-table-type-sessionstorage-hint` — `devtools/client/storage.ftl` — Session storage hint talks about cookies
    - Current: `Ver y editar cookies seleccionando un host.`
    - Source: `View and edit the session storage by selecting a host. <a data-l10n-name="learn-more-link">Learn more</a>`
    - Suggest: `Ver y editar el almacenamiento de sesión seleccionando un host.`
    - en-US: “View and edit the session storage by selecting a host.” Copied from the cookies hint; the Session Storage panel names the wrong storage type.
- `whypaused-exception` — `devtools/shared/debugger-paused-reasons.ftl` — Pause reason uses the infinitive “Pausar” instead of the state “Pausado”
    - Current: `Pausar en excepción`
    - Source: `Paused on exception`
    - Suggest: `Pausado en excepción`
    - en-US “Paused on exception” describes the current state, like every other whypaused-* string in the file (“Pausado en…”); the infinitive reads as a command/setting.
- `webconsole.input.selector.top` — `devtools/shared/webconsole.properties` — Thread selector “Top” translated as a spatial position
    - Current: `Parte superior`
    - Source: `Top`
    - Suggest: `Top`
    - The developer comment states this is “the term used to describe the primary thread of execution in the page”; “Parte superior” renders it as “upper part”, losing the meaning in the evaluation-context selector.
- `gridcell` — `dom/chrome/accessibility/AccessFu.properties` — ARIA role “gridcell” announced as “cuadrícula” (grid).
    - Current: `gridcell = cuadrícula`
    - Source: `gridcell`
    - Suggest: `gridcell = celda de cuadrícula`
    - The role is the cell of a grid, not the grid itself; screen-reader users would hear the container role instead of the cell role.
- `mathmltable` — `dom/chrome/accessibility/AccessFu.properties` — “math table” rendered as the truncated non-word “tabla mat”.
    - Current: `mathmltable = tabla mat`
    - Source: `math table`
    - Suggest: `mathmltable = tabla matemática`
    - “mat” is not a Spanish word; this role name is spoken aloud by screen readers.
- `DeprecatedTestingAttributeWarning` — `dom/chrome/dom/dom.properties` — Names deprecatedMethod where en-US names deprecatedAttribute.
    - Current: `TestingDeprecatedInterface.deprecatedMethod es un atributo de prueba`
    - Source: `TestingDeprecatedInterface.deprecatedAttribute is a testing-only attribute and this is its testing deprecation message.`
    - Suggest: `TestingDeprecatedInterface.deprecatedAttribute es un atributo de prueba`
    - en-US: “TestingDeprecatedInterface.deprecatedAttribute is a testing-only attribute…”. The identifier was altered.
- `IndexedDBTransactionAbortNavigation` — `dom/chrome/dom/dom.properties` — Dropped negation: says the transaction was already complete.
    - Current: `Una transacción IndexedDB que fue aún completada fue abortada`
    - Source: `An IndexedDB transaction that was not yet complete has been aborted due to page navigation.`
    - Suggest: `Una transacción IndexedDB que aún no se había completado fue abortada`
    - en-US: “An IndexedDB transaction that was not yet complete has been aborted due to page navigation.”
- `ManifestImageRepeatedPurposes` — `dom/chrome/dom/dom.properties` — “Repeated purpose(s)” rendered as “unsupported purpose(s)”, duplicating the previous string.
    - Current: `incluye propósito/s no admitidos: %3$S.`
    - Source: `%1$S item at index %2$S includes repeated purpose(s): %3$S.`
    - Suggest: `incluye propósito/s repetidos: %3$S.`
    - en-US: “…includes repeated purpose(s): %3$S.” The translation copies ManifestImageUnsupportedPurposes, so both diagnostics read the same.
- `ManifestStartURLOutsideScope` — `dom/chrome/dom/dom.properties` — “Start URL” translated as “URL de alcance” (scope URL).
    - Current: `URL de alcance está fuera de alcance, así que es inválido.`
    - Source: `The start URL is outside the scope, so the scope is invalid.`
    - Suggest: `La URL de inicio está fuera del alcance, por lo que el alcance no es válido.`
    - en-US: “The start URL is outside the scope, so the scope is invalid.” The subject is wrong and conflicts with ManifestScopeURLInvalid, which also uses “URL de alcance”.
- `MediaStreamAudioSourceNodeCrossOrigin` — `dom/chrome/dom/dom.properties` — Copy of the MediaElement string: names the wrong API objects.
    - Current: `HTMLMediaElement pasado a createMediaElementSource tiene un recurso cross-origin, el nodo emitirá silencio.`
    - Source: `The MediaStream passed to createMediaStreamSource has a cross-origin resource, the node will output silence.`
    - Suggest: `El MediaStream pasado a createMediaStreamSource tiene un recurso cross-origin, el nodo emitirá silencio.`
    - en-US: “The MediaStream passed to createMediaStreamSource has a cross-origin resource…”. The developer comment names MediaStream and createMediaStreamSource; the translation duplicates MediaElementAudioSourceNodeCrossOrigin instead.
- `MozfullscreenerrorDeprecatedPrefixWarning` — `dom/chrome/dom/dom.properties` — Deprecates the wrong API name (onmozfullscreenchange instead of onmozfullscreenerror).
    - Current: `onmozfullscreenchange está en desuso.`
    - Source: `onmozfullscreenerror is deprecated.`
    - Suggest: `onmozfullscreenerror está en desuso.`
    - en-US: “onmozfullscreenerror is deprecated.” The developer comment says not to translate onmozfullscreenerror; here it was replaced by a different identifier, duplicating MozfullscreenchangeDeprecatedPrefixWarning.
- `PEPRSyntaxFieldUnclosedDataTypeName` — `dom/chrome/layout/css.properties` — “Unclosed data type name” rendered as “unknown data type name”.
    - Current: `contiene un nombre de tipo de datos desconocido`
    - Source: `@property syntax descriptor ‘%S’ contains an unclosed data type name.`
    - Suggest: `contiene un nombre de tipo de datos sin cerrar`
    - en-US: “…contains an unclosed data type name.” As translated it duplicates PEPRSyntaxFieldUnknownDataTypeName.
- `errNotSemicolonTerminated` — `dom/chrome/layout/htmlparser.properties` — Dropped negation: says the character reference WAS terminated by a semicolon.
    - Current: `Una referencia de caracter nombrada se terminó con un punto y coma.`
    - Source: `Named character reference was not terminated by a semicolon. (Or “&” should have been escaped as “&amp;”.)`
    - Suggest: `Una referencia de caracter nombrada no se terminó con un punto y coma.`
    - en-US: “Named character reference was not terminated by a semicolon.” Without the negation the error message states the opposite of the actual problem.
- `errUnclosedElements` — `dom/chrome/layout/htmlparser.properties` — Negation added: says there were no open elements, en-US says there were open elements.
    - Current: `pero no había elementos abiertos`
    - Source: `End tag “%1$S” seen, but there were open elements.`
    - Suggest: `pero había elementos abiertos`
    - en-US: “End tag “%1$S” seen, but there were open elements.” The sibling string errUnclosedElementsImplied correctly uses “pero había elementos abiertos”.
- `29` — `dom/chrome/layout/xmlparser.properties` — Expat error 29 shows a reserved-prefix message instead of “incomplete markup in parameter entity”.
    - Current: `29 = prefijo reservado (xml) must not be undeclared or bound to another namespace URI`
    - Source: `incomplete markup in parameter entity`
    - Suggest: `29 = marcado incompleto en la entidad de parámetro`
    - en-US: “29 = incomplete markup in parameter entity”. The code-to-message mapping is shifted, so the wrong error text is displayed.
- `30` — `dom/chrome/layout/xmlparser.properties` — Expat error 30 shows a reserved-prefix message instead of “XML declaration not well-formed”.
    - Current: `30 = prefijo reservado (xmlns) must not be declared or undeclared`
    - Source: `XML declaration not well-formed`
    - Suggest: `30 = declaración XML mal formada`
    - en-US: “30 = XML declaration not well-formed”. Wrong message mapped to this code.
- `6` — `dom/chrome/layout/xmlparser.properties` — Expat error 6 (“partial character”) rendered as “unclosed token”.
    - Current: `6 = token sin cerrar`
    - Source: `partial character`
    - Suggest: `6 = carácter parcial`
    - en-US: “6 = partial character”. As translated it duplicates error 5 (“unclosed token”), so two different parser errors are indistinguishable.
- `BlockMixedActiveContent` — `dom/chrome/security/security.properties` — Mixed active content rendered as mixed display content, duplicating the previous string.
    - Current: `Bloqueado al cargar contenido de visualización mixto “%1$S”`
    - Source: `Blocked loading mixed active content “%1$S”`
    - Suggest: `Bloqueado al cargar contenido activo mixto “%1$S”`
    - en-US: “Blocked loading mixed active content”. As translated it is identical to BlockMixedDisplayContent, so the two distinct security conditions are indistinguishable.
- `XTCOWithMIMEValueMissing` — `dom/chrome/security/security.properties` — Says the resource was blocked for a MIME mismatch instead of not rendered due to unknown/incorrect/missing MIME type.
    - Current: `El recurso de “%1$S” fue bloqueado por diferencia de tipo MIME (X-Content-Type-Options: nosniff).`
    - Source: `The resource from “%1$S” was not rendered due to an unknown, incorrect or missing MIME type (X-Content-Type-Options: nosniff).`
    - Suggest: `El recurso de “%1$S” no se procesó debido a un tipo MIME desconocido, incorrecto o faltante (X-Content-Type-Options: nosniff).`
    - en-US: “The resource from “%1$S” was not rendered due to an unknown, incorrect or missing MIME type…”. As translated it duplicates MimeTypeMismatch2.
- `SSL_ERROR_BAD_SERVER` — `security/manager/chrome/pipnss/nsserrors.properties` — Says the server encountered bad data from the server; en-US says the client encountered bad data from the server.
    - Current: `El servidor encontró datos erróneos del servidor.`
    - Source: `The client has encountered bad data from the server.`
    - Suggest: `El cliente encontró datos erróneos del servidor.`
    - en-US: “The client has encountered bad data from the server.” The subject is wrong, and the string becomes identical in sense to SSL_ERROR_BAD_CLIENT.
- _…and 41 more; see `state/` for the full list._

### B. Mistranslation, reversed meaning, wrong names & brand

- `trademarkInfo` — `browser/branding/official/brand.ftl` — Brand name "Mozilla Foundation" translated as "Fundación Mozilla".
    - Current: `Fundación Mozilla`
    - Source: `Firefox and the Firefox logos are trademarks of the Mozilla Foundation.`
    - Suggest: `Mozilla Foundation`
    - "Mozilla Foundation" is the legal entity name in a trademark notice and must not be translated.
- `about-private-browsing-private-window-redesign-subheader` — `browser/browser/aboutPrivateBrowsing.ftl` — "keep your browsing private from others who use this device" is rendered as "mantener privada la navegación de otras personas", which says the browsing belongs to other people.
    - Current: `para mantener privada la navegación de otras personas que usen este dispositivo`
    - Source: `{ -brand-short-name } is designed to protect your privacy as you browse, with built-in tracking protections. Closing this window erases its history, cookies, and site data to keep your browsing private from others who u…`
    - Suggest: `para mantener su navegación privada frente a otras personas que usen este dispositivo`
    - The en-US means keeping the user's browsing hidden from other people using the device; the Spanish as written reads as keeping other people's browsing private, reversing whose data is protected.
- `restart-required-fix-answer` — `browser/browser/aboutRestartRequired.ftl` — "Follow our progress in Bugzilla bug 2072739" is rendered with an added "en" and "número", altering the bug reference wording.
    - Current: `Siga nuestro progreso en Bugzilla en bug número 2072739.`
    - Source: `Yes. We know this is disruptive, and we’re working on a fix to prevent it. Follow our progress in Bugzilla bug 2072739.`
    - Suggest: `Siga nuestro progreso en el bug 2072739 de Bugzilla.`
    - The source references "Bugzilla bug 2072739"; the target's "en Bugzilla en bug número" is ungrammatical/duplicated preposition.
- `restore-page-show-tabs` — `browser/browser/aboutSessionRestore.ftl` — "View" translated as "Mostrar" (show) instead of "Ver".
    - Current: `Mostrar pestañas anteriores`
    - Source: `View Previous Tabs`
    - Suggest: `Ver pestañas anteriores`
    - en-US is "View Previous Tabs"; "Mostrar" corresponds to "Show", used elsewhere for a different action.
- `ai-window-open-sidebar` — `browser/browser/aiFeatures.ftl` — "on each new tab" is rendered as "cuando se abra una nueva pestaña", altering the meaning slightly but acceptably? No — description drops "each".
    - Current: `Mostrar la barra lateral del asistente cuando se abra una nueva pestaña.`
    - Source: `description: Show the assistant sidebar on each new tab. Close it anytime. label: Open assistant automatically`
    - Suggest: `Mostrar la barra lateral del asistente en cada nueva pestaña.`
    - en-US says the sidebar shows on each new tab; the target paraphrases as "when a new tab is opened", losing the "each new tab" scope.
- `smart-window-switched-tab-label` — `browser/browser/aiWindowContent.ftl` — "Switched tabs" (action result: switched to a tab) is rendered as "Pestañas cambiadas" ("tabs changed/replaced").
    - Current: `Pestañas cambiadas`
    - Source: `Switched tabs`
    - Suggest: `Se cambió de pestaña`
    - The developer comment says this is the result label for switching to a single already-open tab; the target reads as a plural noun phrase meaning tabs were modified, not that the browser switched tabs.
- `process-hang-nonspecific-tab-message` — `browser/browser/browser.ftl` — The reflexive "se está ralentizando" says the page is slowing down itself, not that it is slowing down the browser.
    - Current: `Una página web se está ralentizando { -brand-short-name }.`
    - Source: `A web page is slowing down { -brand-short-name }. To speed up your browser, stop that page.`
    - Suggest: `Una página web está ralentizando { -brand-short-name }.`
    - en-US "A web page is slowing down Firefox" uses a transitive verb. The reflexive "se" makes the page the thing getting slower and leaves the brand name dangling. The sibling strings correctly use "está ralentizando".
- `trustpanel-clear-cookies-description` — `browser/browser/browser.ftl` — "might log you out of websites" translated as "puede cerrar sesión en los sitios web", losing the subject/object relation (the user being logged out).
    - Current: `puede cerrar sesión en los sitios web`
    - Source: `Removing cookies and site data might log you out of websites and clear shopping carts.`
    - Suggest: `puede cerrar tu sesión en los sitios web`
    - The en-US says removing cookies may log the user out; the Spanish literally reads as the removal closing session, omitting that it is the user's session.
- `urlbar-tabtosearch-onboard` — `browser/browser/browser.ftl` — "shortcut" is rendered as "atajo de teclado" (keyboard shortcut) though the developer comment describes a urlbar result, not a key combination.
    - Current: `Seleccione este atajo de teclado para encontrar más rápido lo que necesita.`
    - Source: `Select this shortcut to find what you need faster.`
    - Suggest: `Seleccione este atajo para encontrar más rápido lo que necesita.`
    - The comment says users are typing a search engine domain in the urlbar and select the offered shortcut; adding "de teclado" invents a keyboard shortcut not in the source.
- `site-rules-status-heading` — `browser/browser/ipProtection.ftl` — "Your rule" translated as "Regla personalizada" (custom rule), changing the meaning.
    - Current: `Regla personalizada`
    - Source: `Your rule`
    - Suggest: `Tu regla`
    - The en-US heading is "Your rule", referring to the user's own rule, not to a "custom rule".
- `newtab-privacy-empty-state-tally` — `browser/browser/newtab/newtab.ftl` — "See a running tally here." translated as a statement about future updating and the final period is dropped.
    - Current: `Acá se actualizará el total`
    - Source: `See a running tally here.`
    - Suggest: `Acá vas a ver el total actualizado.`
    - The source invites the user to see a running tally; the target asserts that the total will be updated here, and omits the sentence-final period present in en-US.
- `newtab-wallpaper-reset` — `browser/browser/newtab/newtab.ftl` — "Reset to default" translated as a plural "restore default values" instead of resetting to the default wallpaper.
    - Current: `Restablecer los valores predeterminados`
    - Source: `Reset to default`
    - Suggest: `Restablecer al predeterminado`
    - The source is a wallpaper reset button meaning "reset to default"; "los valores predeterminados" refers to settings values, not the default wallpaper.
- `newtab-wallpaper-your-images` — `browser/browser/newtab/newtab.ftl` — "Your images" rendered as "Mis imágenes" (My images), changing the possessive person.
    - Current: `Mis imágenes`
    - Source: `Your images`
    - Suggest: `Tus imágenes`
    - en-US uses second person "Your images"; the target switches to first person "Mis", inconsistent with the source's form of address.
- `newtab-wallpaper-your-images-folder` — `browser/browser/newtab/newtab.ftl` — "Your images, wallpapers that you have saved" rendered in first person and drops the "you have saved" relative clause wording.
    - Current: `Mis imágenes, fondos de pantalla guardados`
    - Source: `aria-label: Your images, wallpapers that you have saved`
    - Suggest: `Tus imágenes, fondos de pantalla que guardaste`
    - en-US addresses the user in second person; the target uses "Mis" (my), inconsistent with the source and with the rest of the picker.
- `newtab-widget-wrexhamafc-menu-view` — `browser/browser/newtab/newtab.ftl` — "View" is translated as the verb "Ver", but the comment says it is a noun.
    - Current: `Ver`
    - Source: `View`
    - Suggest: `Vista`
    - The developer comment says "View" is a noun, as in the view the widget shows, and it opens a submenu for switching views. "Ver" is the verb "to see".
- `mr2022-onboarding-gratitude-primary-button-label` — `browser/browser/newtab/onboarding.ftl` — Button label changed from an imperative addressed to the user to a first-person plural exhortation.
    - Current: `Veamos qué hay de nuevo`
    - Source: `See what’s new`
    - Suggest: `Vea qué hay de nuevo`
    - The en-US "See what’s new" is addressed to the user (usted form, consistent with other buttons like "Vea cómo funciona"); "Veamos" means "let's see".
- `policy-3rdparty` — `browser/browser/policies/policies-descriptions.ftl` — "Set policies that WebExtensions can access" rendered as "Establecer políticas de manera que..." changes the meaning to setting policies so that extensions can access.
    - Current: `Establecer políticas de manera que las WebExtensions puedan acceder mediante chrome.storage.managed.`
    - Source: `Set policies that WebExtensions can access via chrome.storage.managed.`
    - Suggest: `Establecer políticas a las que las WebExtensions pueden acceder mediante chrome.storage.managed.`
    - The en-US says the policies themselves are accessible via chrome.storage.managed; the Spanish turns it into a purpose clause.
- `autofill-address-oblast` — `browser/browser/preferences/formAutofill.ftl` — “Oblast” replaced by “Provincia autónoma”, which names a different kind of entity.
    - Current: `Provincia autónoma`
    - Source: `Oblast`
    - Suggest: `Óblast`
    - The developer comment identifies this as the primary administrative division used in Russia and Ukraine; an óblast is not an autonomous province, and neighbouring entries (Do/Si, Eircode, Townland) keep the local term.
- `sync-engine-tabs2` — `browser/browser/preferences/preferences.ftl` — The tooltip renders "Open tabs" as the verb "Abrir" instead of the noun phrase "tabs that are open".
    - Current: `Abrir pestañas de los otros dispositivos`
    - Source: `accesskey: t label: Open tabs tooltiptext: Open tabs from your other devices`
    - Suggest: `Pestañas abiertas en los otros dispositivos`
    - The developer comment says "Open tabs" is a modified noun (tabs that are open). The translation turns it into an instruction to open tabs.
- `warn-restart-required-uninstall` — `browser/installer/custom.ftl` — 'previous uninstall' translated as 'previous installation'.
    - Current: `una instalación previa`
    - Source: `Your computer must be restarted to complete a previous uninstall of { $BrandShortName }. Do you want to reboot now?`
    - Suggest: `una desinstalación previa`
    - The source refers to completing a previous uninstall; 'instalación' states the opposite operation.
- `warn-write-access` — `browser/installer/custom.ftl` — Leftover English fragment duplicated after the translated instruction.
    - Current: `un directorio diferente OK to select a different directory.`
    - Source: `You don’t have access to write to the installation directory.  Click OK to select a different directory.`
    - Suggest: `un directorio diferente.`
    - The second sentence contains the untranslated English tail 'OK to select a different directory.' appended after the Spanish, producing garbled text.
- `warn-write-access` — `browser/installer/custom.ftl` — Translation drops 'to write' and has a stray space before the period.
    - Current: `No tiene acceso al directorio de instalación .`
    - Source: `You don’t have access to write to the installation directory.  Click OK to select a different directory.`
    - Suggest: `No tiene permiso para escribir en el directorio de instalación.`
    - en-US says the user lacks write access to the installation directory; the es-AR says they have no access at all, and includes a space before the period.
- `nsis-invalid-opcode` — `browser/installer/override.ftl` — "invalid opcode" is still in English inside an otherwise translated sentence.
    - Current: `invalid opcode`
    - Source: `Installer corrupted: invalid opcode`
    - Suggest: `código de operación no válido`
    - The rest of the string is translated, so the English fragment is a partial translation slip that users will see in the middle of a Spanish message.
- `browserconsole-parent-process-title` — `devtools/shared/webconsole.ftl` — "Browser Console" is translated as "Caja de herramientas del navegador" (Browser Toolbox), which is a different tool.
    - Current: `Caja de herramientas del navegador del proceso principal`
    - Source: `Parent process Browser Console`
    - Suggest: `Consola del navegador del proceso principal`
    - The en-US says Browser Console, and the string next to it uses "Consola del navegador". "Caja de herramientas" is the Browser Toolbox.
- `webconsole-editor-toolbar-close-reverse-search-tooltip` — `devtools/shared/webconsole.ftl` — The word order changes what is closed: it reads as "close the history of reverse searches" instead of "close the history reverse search".
    - Current: `Cerrar historial de búsqueda inversa`
    - Source: `Close History Reverse Search ({ $shortcut })`
    - Suggest: `Cerrar búsqueda inversa del historial`
    - The thing being closed is the reverse search of the command history, not a history of reverse searches. It should also match the Open tooltip.
- `webconsole-editor-toolbar-open-reverse-search-tooltip` — `devtools/shared/webconsole.ftl` — "Open" (a verb meaning open the search) was translated as the adjective "abierto" describing the history.
    - Current: `Búsqueda inversa de historial abierto`
    - Source: `Open History Reverse Search ({ $shortcut })`
    - Suggest: `Abrir búsqueda inversa del historial`
    - The tooltip is for a button that opens the history reverse search. The translation says "reverse search of the open history" instead.
- `webconsole-filter-input-placeholder` — `devtools/shared/webconsole.ftl` — Placeholder "Filter Output" (an action) is translated as the noun phrase "output of the filter".
    - Current: `Salida del filtro`
    - Source: `Filter Output`
    - Suggest: `Filtrar salida`
    - The en-US asks the user to filter the console output. "Salida del filtro" means the filter's output, which is a different meaning.
- `webconsole-group-csp` — `devtools/shared/webconsole.ftl` — The HTTP header name "Content-Security-Policy" was translated, although the comment says not to translate it.
    - Current: `Advertencias de política de seguridad de contenido`
    - Source: `Content-Security-Policy warnings`
    - Suggest: `Advertencias de Content-Security-Policy`
    - The developer comment says "Content-Security-Policy" is the name of an HTTP header and should not be translated.
- `webconsole-settings-autocomplete` — `devtools/shared/webconsole.ftl` — "the input" is translated as "el resultado" (the result/output).
    - Current: `el resultado va a mostrar sugerencias`
    - Source: `label: Enable Autocompletion title: If you enable this option the input will display suggestions as you type in it`
    - Suggest: `el campo de entrada va a mostrar sugerencias`
    - The suggestions appear in the field the user types in, not in the output. "Resultado" names the wrong element.
- `DrawWindowCanvasRenderingContext2DWarning` — `dom/chrome/dom/dom.properties` — The API name tabs.captureTab was translated to “pestañas.captureTab”.
    - Current: `Usar las pestañas.captureTab extensions API en lugar de`
    - Source: `Use of drawWindow method from CanvasRenderingContext2D is deprecated. Use tabs.captureTab extensions API instead https://developer.mozilla.org/docs/Mozilla/Add-ons/WebExtensions/API/tabs/captureTab`
    - Suggest: `Use la API de extensiones tabs.captureTab en su lugar:`
    - Developer comment: “Do not translate CanvasRenderingContext2D, drawWindow and tabs.captureTab.”
- `GTK2Conflict2` — `dom/chrome/dom/dom.properties` — The literal key/modifiers labels were translated despite the do-not-localize note.
    - Current: `clave="%S" modificadores="%S"id=“%S”`
    - Source: `Key event not available on GTK2: key=“%S” modifiers=“%S” id=“%S”`
    - Suggest: `key=“%S” modifiers=“%S” id=“%S”`
    - Developer comment: “do not localize key=“%S” modifiers=“%S” id=“%S””. WinConflict2 has the same problem.
- `PreloadIgnoredInvalidAttr` — `dom/chrome/dom/dom.properties` — HTML attribute names “as”, “type” and “media” translated as words.
    - Current: `valores desconocidos de "como" o "tipo", o al atributo "media" que no coincide`
    - Source: `Preload of %S was ignored due to unknown “as” or “type” values, or non-matching “media” attribute.`
    - Suggest: `valores desconocidos de “as” o “type”, o al atributo “media” que no coincide`
    - en-US quotes the literal attribute names (“as”, “type”, “media”); “como”/“tipo” are not attributes a developer can look for.
- `UseSendBeaconDuringUnloadAndPagehideWarning` — `dom/chrome/dom/dom.properties` — navigator.sendBeacon was translated to “navegador.sendBeacon”.
    - Current: `El uso del navegador.sendBeacon`
    - Source: `Use of navigator.sendBeacon instead of synchronous XMLHttpRequest during unload and pagehide improves user experience.`
    - Suggest: `El uso de navigator.sendBeacon`
    - Developer comment: “Do not translate navigator.sendBeacon, unload, pagehide, or XMLHttpRequest.”
- `errAlmostStandardsDoctypeVerbose` — `dom/chrome/layout/htmlparser.properties` — Stray space inserted inside the doctype literal.
    - Current: `“<! DOCTYPE html>”`
    - Source: `This page is in Almost Standards Mode. Page layout may be impacted. For Standards Mode use “<!DOCTYPE html>”.`
    - Suggest: `“<!DOCTYPE html>”`
    - The doctype is code; “<! DOCTYPE html>” is not valid and misleads authors who copy it. errQuirkyDoctypeVerbose has the same defect, while errAlmostStandardsDoctype/errQuirkyDoctype are correct.
- `CompositorAnimationWarningHasCurrentColor` — `dom/chrome/layout/layout_errors.properties` — CSS identifiers ‘background-color’ and ‘current-color’ were translated.
    - Current: `Las animaciones de "color de fondo" no se pueden ejecutar en el compositor con el punto de control de "color actual".`
    - Source: `Animations of ‘background-color’ cannot be run on the compositor with ‘current-color’ keyframe.`
    - Suggest: `Las animaciones de ‘background-color’ no se pueden ejecutar en el compositor con un keyframe ‘current-color’.`
    - en-US: “Animations of ‘background-color’ cannot be run on the compositor with ‘current-color’ keyframe.” The surrounding strings in this file keep ‘transform’ and ‘opacity’ untranslated per the file’s notes.
- `PrincipalWritingModePropagationWarning` — `dom/chrome/layout/layout_errors.properties` — CSS property names and :root marked do-not-translate were translated.
    - Current: `las propiedades CSS "modo de escritura", "dirección" y "orientación de texto"`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `las propiedades CSS “writing-mode”, “direction” y “text-orientation”`
    - Developer comment: “Do not translate <html>, <body>, CSS, "writing-mode", "direction", "text-orientation", :root, and "The Principal Writing Mode"”. The same string also renders :root as “la pseudoclase: raíz CSS”.
- `ignoringScriptSrcForStrictDynamic` — `dom/chrome/security/csp.properties` — The CSP keyword 'strict-dynamic' was translated despite the do-not-localize note.
    - Current: `'estricto-dinámico'`
    - Source: `Ignoring “%1$S” within %2$S: ‘strict-dynamic’ specified`
    - Suggest: `‘strict-dynamic’ especificado`
    - Developer comment: “'strict-dynamic' should not be localized”. The neighbouring string strictDynamicButNoHashOrNonce correctly keeps ‘strict-dynamic’.
- `PermissionsPolicyInvalidAllowValue` — `dom/chrome/security/security.properties` — The added "para" turns the placeholder from the unsupported allow value into the thing the value belongs to.
    - Current: `el valor permitido no soportado para “%S”`
    - Source: `Permissions Policy: Skipping unsupported allow value “%S”.`
    - Suggest: `el valor permitido no soportado “%S”`
    - In en-US, %S is the unsupported allow value itself ("Skipping unsupported allow value “%S”"). The translation says "value ... for “%S”", so the placeholder now reads as the feature rather than the value that was rejected.
- `dom-slow-addon-script-dialog-checkbox` — `dom/dom/dialogs.ftl` — "until it next reloads" (page reload) is rendered as "hasta el próximo reinicio" (restart).
    - Current: `hasta el próximo reinicio`
    - Source: `Prevent the extension script from running on this page until it next reloads`
    - Suggest: `hasta la próxima recarga`
    - The en-US refers to the page being reloaded, not a restart of the browser or the extension; "reinicio" names the wrong event.
- `dom-manifest-image-repeated-purposes` — `dom/dom/manifest.ftl` — "repeated purpose(s)" translated as "unsupported purposes".
    - Current: `propósito/s no admitidos`
    - Source: `{ $memberName } item at index { $index } includes repeated purpose(s): { $purposes }.`
    - Suggest: `propósito/s repetido/s`
    - Source says the purposes are repeated, not unsupported.
- `dom-manifest-start-url-outside-scope` — `dom/dom/manifest.ftl` — "start URL" rendered as "URL de alcance" (scope URL).
    - Current: `URL de alcance está fuera de alcance`
    - Source: `The start URL is outside the scope, so the scope is invalid.`
    - Suggest: `La URL de inicio está fuera del alcance`
    - The en-US speaks of the start URL being outside the scope; the translation says the scope URL is outside the scope.
- `crashreporter-comment-prompt` — `toolkit/crashreporter/crashreporter.ftl` — The parenthetical remark is rewritten as a separate "Note:" sentence with a stray period and double space.
    - Current: `Agregar un comentario.  Nota: Los comentarios son visibles públicamente`
    - Source: `Add a comment (comments are publicly visible)`
    - Suggest: `Agregar un comentario (los comentarios son visibles públicamente)`
    - en-US is a single label "Add a comment (comments are publicly visible)"; the target splits it into two sentences with an extra period and double space, not matching the source.
- `about-sync-log-filter-date-all` — `toolkit/services/aboutSyncLog.ftl` — "All time" (date filter) translated as "Completo" instead of a time-range label.
    - Current: `label: Completo`
    - Source: `label: All time`
    - Suggest: `label: Todo el tiempo`
    - en-US "All time" is a date-range option meaning no date restriction; "Completo" ("complete") does not express a time range.
- `addon-detail-private-browsing-help` — `toolkit/toolkit/about/aboutAddons.ftl` — "the extension" is rendered as "el complemento" (add-on) instead of "la extensión".
    - Current: `el complemento tendrá acceso`
    - Source: `When allowed, the extension will have access to your online activities while private browsing. <a data-l10n-name="learn-more">Learn more</a>`
    - Suggest: `la extensión tendrá acceso`
    - The en-US says "extension"; es-AR consistently uses "extensión" for extension and reserves "complemento" for add-on.
- `about-glean-about-data-list-item-about-telemetry` — `toolkit/toolkit/about/aboutGlean.ftl` — Spurious space inside the about: URL, which must not be altered.
    - Current: `<a data-l10n-name="about-telemetry-link">about: telemetry</a>`
    - Source: `To browse the data being collected by legacy telemetry, please consult <a data-l10n-name="about-telemetry-link">about:telemetry</a>.`
    - Suggest: `<a data-l10n-name="about-telemetry-link">about:telemetry</a>`
    - “about:telemetry” is a browser URL and a do-not-translate identifier; with the inserted space it no longer names a valid page.
- `pdfjs-open-attachments-inline` — `toolkit/toolkit/about/aboutSupport.ftl` — "Open PDF Attachments Inline" is rendered as if "integrados" modifies the attachments rather than the manner of opening.
    - Current: `Abrir adjuntos PDF integrados`
    - Source: `Open PDF Attachments Inline`
    - Suggest: `Abrir adjuntos PDF en línea`
    - The en-US means opening PDF attachments inline (within the page); the target says "open embedded PDF attachments", changing the meaning.
- `autofill-delete-payment-method-os-prompt-windows` — `toolkit/toolkit/formautofill/formAutofill.ftl` — "Confirm access to this Windows account below" is mistranslated as confirming access to the Windows account that is below.
    - Current: `Confirme el acceso a la cuenta de Windows que está abajo.`
    - Source: `{ -brand-short-name } is trying to delete stored payment method information. Confirm access to this Windows account below.`
    - Suggest: `Confirme abajo el acceso a esta cuenta de Windows.`
    - In en-US "below" modifies where the user confirms, not which account; the target asserts there is an account shown below.
- `language-name-af` — `toolkit/toolkit/intl/languageNames.ftl` — Afrikaans rendered as "Africano" (African)
    - Current: `language-name-af = Africano`
    - Source: `Afrikaans`
    - Suggest: `language-name-af = Afrikáans`
    - "Africano" names the continent's inhabitants, not the language Afrikaans.
- `language-name-hi` — `toolkit/toolkit/intl/languageNames.ftl` — Hindi rendered as "Hindú" (a Hindu person)
    - Current: `language-name-hi = Hindú`
    - Source: `Hindi`
    - Suggest: `language-name-hi = Hindi`
    - "hindú" designates an adherent of Hinduism; the language is "hindi".
- `language-name-lo` — `toolkit/toolkit/intl/languageNames.ftl` — Lao language named with the country "Laos"
    - Current: `language-name-lo = Laos`
    - Source: `Lao`
    - Suggest: `language-name-lo = Lao`
    - en-US is "Lao" (the language); "Laos" is the country, already used as region-name-la.
- `language-name-ml` — `toolkit/toolkit/intl/languageNames.ftl` — Malayalam labelled "Malayo", duplicating Malay (ms)
    - Current: `language-name-ml = Malayo`
    - Source: `Malayalam`
    - Suggest: `language-name-ml = Malayalam`
    - en-US ml is Malayalam and ms is Malay; both are "Malayo" here, so Malayalam names the wrong language.
- `language-name-sg` — `toolkit/toolkit/intl/languageNames.ftl` — Sango misspelled as "Sangro"
    - Current: `language-name-sg = Sangro`
    - Source: `Sango`
    - Suggest: `language-name-sg = Sango`
    - en-US "Sango"; "Sangro" is not a language name.
- `language-name-su` — `toolkit/toolkit/intl/languageNames.ftl` — Sundanese rendered as "Sudanés" (Sudanese)
    - Current: `language-name-su = Sudanés`
    - Source: `Sundanese`
    - Suggest: `language-name-su = Sundanés`
    - en-US "Sundanese" is the language of Java; "sudanés" refers to Sudan.
- `region-name-ae` — `toolkit/toolkit/intl/regionNames.ftl` — English abbreviation "U.A.E." left untranslated
    - Current: `region-name-ae = U.A.E.`
    - Source: `United Arab Emirates`
    - Suggest: `region-name-ae = Emiratos Árabes Unidos`
    - en-US spells out "United Arab Emirates" and every other country in the file is given its Spanish name.
- `region-name-fo` — `toolkit/toolkit/intl/regionNames.ftl` — Faroe Islands left in English form
    - Current: `region-name-fo = Islas Faroe`
    - Source: `Faroe Islands`
    - Suggest: `region-name-fo = Islas Feroe`
    - The Spanish exonym is "Islas Feroe".
- `region-name-sb` — `toolkit/toolkit/intl/regionNames.ftl` — Solomon Islands half-untranslated
    - Current: `region-name-sb = Islas Solomon`
    - Source: `Solomon Islands`
    - Suggest: `region-name-sb = Islas Salomón`
    - The Spanish name is "Islas Salomón"; the locale translates every other island group in this file.
- `region-name-sz-2019` — `toolkit/toolkit/intl/regionNames.ftl` — Uses the pre-2018 name Swaziland instead of Eswatini
    - Current: `region-name-sz-2019 = Suazilandia`
    - Source: `Eswatini`
    - Suggest: `region-name-sz-2019 = Esuatini`
    - en-US is "Eswatini"; the -2019 key suffix exists precisely because the country was renamed, so the old name is now the wrong name.
- `printui-portrait-2` — `toolkit/toolkit/printing/printUI.ftl` — "Portrait" page orientation rendered as "Normal" instead of "Vertical".
    - Current: `label: Normal`
    - Source: `label: Portrait title: Portrait`
    - Suggest: `label: Vertical`
    - The en-US "Portrait" is the page orientation paired with "Landscape" ("Apaisada"); "Normal" does not name the orientation and is inconsistent with the standard es-AR term "Vertical".

### C. Grammar, agreement & spelling

- `smartwindow-onboarding-default-window` — `browser/browser/aiWindow.ftl` — Misspelling "incie" instead of "inicie".
    - Current: `se incie`
    - Source: `description: Use it when { -brand-short-name } starts, restarts, or opens links from other apps. label: Start in { -smart-window-brand-name }`
    - Suggest: `se inicie`
    - Typo in the verb iniciar (subjunctive "inicie").
- `appmenu-sync-promo-connectdevice` — `browser/browser/appmenu.ftl` — Heading begins with a stray infinitive marker "A traer", which is not idiomatic Spanish for the imperative heading.
    - Current: `A traer las pestañas del dispositivo móvil`
    - Source: `heading: Grab your mobile tabs`
    - Suggest: `Traé las pestañas del dispositivo móvil`
    - The en-US "Grab your mobile tabs" is an imperative; "A traer…" is ungrammatical/odd as a heading.
- `decoder-doctor-learn-how-link` — `browser/browser/browser.ftl` — Missing accent on the interrogative "cómo".
    - Current: `Aprender como`
    - Source: `Learn how`
    - Suggest: `Aprender cómo`
    - In "Learn how", "how" is an indirect interrogative, so Spanish requires the accented "cómo".
- `keyword-uri-fixup-go-to-button` — `browser/browser/browser.ftl` — Affirmative "Sí" is missing its accent.
    - Current: `Si, ir a`
    - Source: `accesskey: Y label: Yes, take me to { $hostName }`
    - Suggest: `Sí, ir a`
    - en-US "Yes" is the adverb "sí", which needs an accent. Without it, "si" means "if".
- `downloads-unblock-type-uncommon` — `browser/browser/downloads.ftl` — Missing accent in "comunmente".
    - Current: `comunmente`
    - Source: `This file is not commonly downloaded and may not be safe to open. It may contain a virus or make unexpected changes to your programs and settings.`
    - Suggest: `comúnmente`
    - The correct Spanish spelling is "comúnmente", with an accent.
- `ipprotection-feature-introduction-description-private-browsing-3` — `browser/browser/ipProtection.ftl` — Typo "noqueiera" (missing space and misspelled "quiera").
    - Current: `noqueiera`
    - Source: `Help hide your location as you browse. Set rules to turn on VPN when you want <a data-l10n-name="learn-more-vpn">extra privacy</a> or location-based browsing, and off when you don’t.`
    - Suggest: `no quiera`
    - The intended phrase is "cuando no quiera" ("when you don't"). As written, the text has a garbled word.
- `ipprotection-message-default-browser-confirmation` — `browser/browser/ipProtection.ftl` — Typo "TiTiene" in the plural heading variant.
    - Current: `TiTiene`
    - Source: `heading: {$additionalLocationsCount ->} [one] You’ve got { $additionalLocationsCount } more VPN location [other] You’ve got { $additionalLocationsCount } more VPN locations message: Thanks for making { -brand-short-name…`
    - Suggest: `Tiene`
    - Duplicated syllable; the word is "Tiene" as in the singular variant.
- `ipprotection-site-inclusions-callout-description-lapsed-users` — `browser/browser/ipProtection.ftl` — Typo in the verb: "Establezcam" should be "Establezca".
    - Current: `Establezcam`
    - Source: `Set rules to turn on VPN when you want extra privacy or location-based browsing, and off when you don’t.`
    - Suggest: `Establezca`
    - "Establezcam" is not a word. The rest of the sentence uses the usted form ("quiera"), so the verb should be "Establezca".
- `migration-no-selected-data-label` — `browser/browser/migrationWizard.ftl` — Accented "sé" used instead of the reflexive pronoun "se".
    - Current: `No sé seleccionaron datos a importar`
    - Source: `No data selected for import`
    - Suggest: `No se seleccionaron datos a importar`
    - "sé" is the verb "saber"; the impersonal reflexive requires unaccented "se".
- `migration-wizard-progress-extensions-support-link` — `browser/browser/migrationWizard.ftl` — Interrogative "cómo" missing its accent.
    - Current: `Conocer como { -brand-product-name } hace coincidir`
    - Source: `Learn how { -brand-product-name } matches extensions`
    - Suggest: `Conocer cómo { -brand-product-name } hace coincidir`
    - Indirect interrogative "cómo" is written with an accent.
- `refresh-unused-profile-infobar-message` — `browser/browser/newtab/asrouter.ftl` — "no ha iniciado … hace un tiempo" is ungrammatical; should be "desde hace un tiempo".
    - Current: `Parece que no ha iniciado { -brand-short-name } hace un tiempo.`
    - Source: `It looks like you haven’t started { -brand-short-name } in a while. Do you want to clean it up for a fresh, like-new experience? And by the way, welcome back!`
    - Suggest: `Parece que no iniciaste { -brand-short-name } desde hace un tiempo.`
    - The negative perfect requires "desde hace"; also the surrounding es-AR copy uses voseo rather than "ha iniciado".
- `newtab-clock-widget-input-nickname2` — `browser/browser/newtab/newtab.ftl` — "caracter" is missing its written accent; the correct spelling is "carácter".
    - Current: `{ $count } caracter restante`
    - Source: `aria-label: Nickname (optional) description: {$count ->} [one] { $count } character left [other] { $count } characters left label: Nickname (optional) placeholder: Add a nickname`
    - Suggest: `{ $count } carácter restante`
    - The singular of "caracteres" is spelled "carácter" in Spanish (it's stressed on the second-to-last syllable and ends in -r, so it takes an accent). Without the accent it's a spelling error.
- `onboarding-refresh-fro-import-body` — `browser/browser/newtab/onboarding.ftl` — Pronoun disagreement: "los datos" (plural) referenced by singular "lo".
    - Current: `{ -brand-product-name } nunca lo venderá.`
    - Source: `Your personal data stays personal. { -brand-product-name } will never sell it.`
    - Suggest: `{ -brand-product-name } nunca los venderá.`
    - The referent is "Los datos personales" (plural), so the clitic must be "los", matching the en-US "will never sell it" referring to your personal data.
- `saved-passwords-yes` — `browser/browser/pageInfo.ftl` — "Si" missing its accent.
    - Current: `Si`
    - Source: `Yes`
    - Suggest: `Sí`
    - The affirmative adverb requires the accent; security-visits-number in the same file uses "Sí".
- `security-technical-mixed-content-description` — `browser/browser/pageInfo.ftl` — Missing accent on the verb "está".
    - Current: `que esta visitando`
    - Source: `Parts of the page you are viewing were not encrypted before being transmitted over the Internet.`
    - Suggest: `que está visitando`
    - "esta" is a demonstrative; the verb form "está" needs the accent.
- `security-technical-mixed-content-description` — `browser/browser/pageInfo.ftl` — Gender agreement error: "transmitidos" should agree with feminine "Partes".
    - Current: `antes de ser transmitidos por Internet`
    - Source: `Parts of the page you are viewing were not encrypted before being transmitted over the Internet.`
    - Suggest: `antes de ser transmitidas por Internet`
    - The subject "Partes" is feminine plural (cf. "cifradas"), so the participle must be "transmitidas".
- `security-technical-weak-cipher` — `browser/browser/pageInfo.ftl` — Subject-verb agreement error: plural subject with singular verb.
    - Current: `Otras personas puede ver`
    - Source: `Your connection to this website uses weak encryption and is not private. Other people can view your information or modify the website’s behavior.`
    - Suggest: `Otras personas pueden ver`
    - "Otras personas" is plural and requires "pueden".
- `panic-button-thankyou-msg1` — `browser/browser/panelUI.ftl` — "es" written instead of the article "el".
    - Current: `Se limpió es historial reciente`
    - Source: `Your recent history is cleared.`
    - Suggest: `Se limpió el historial reciente`
    - "es historial" is ungrammatical; the definite article "el" is required.
- `connection-proxy-noproxy-localhost-desc-2` — `browser/browser/preferences/connection.ftl` — Do-not-translate literal “127.0.0.1/8” was altered to “127.0.0.1”.
    - Current: `Las conexiones a localhost, 127.0.0.1 y ::1 nunca pasan por proxy.`
    - Source: `Connections to localhost, 127.0.0.1/8, and ::1 are never proxied.`
    - Suggest: `Las conexiones a localhost, 127.0.0.1/8 y ::1 nunca pasan por proxy.`
    - The developer comment says: Do not translate "localhost", "127.0.0.1/8" and "::1". The CIDR suffix /8 was dropped, changing the technical statement.
- `payment-moz-box-item-with-security-code-3` — `browser/browser/preferences/preferences.ftl` — Plural "guardados" does not agree with the singular security code name.
    - Current: `{ $securityCode } guardados`
    - Source: `description: { $expDate } \| { $securityCode } saved label: { $cardNumber }`
    - Suggest: `{ $securityCode } guardado`
    - $securityCode is one code name (e.g. CVV). The sibling string payment-moz-box-item-security-code-only-3 correctly uses "guardado".
- `preferences-connection-link-section` — `browser/browser/preferences/preferences.ftl` — Missing accent on "cómo" in the interrogative/relative clause.
    - Current: `Vea como las conexiones`
    - Source: `description: See how connections stay secure, harmful software is blocked, and websites are verified. label: Connection and software security`
    - Suggest: `Vea cómo las conexiones`
    - In "See how connections stay secure" the indirect interrogative requires the accented "cómo".
- `site-data-clear-all-prompt-text` — `browser/browser/preferences/siteDataSettings.ftl` — The masculine demonstrative "Este" is used where the neuter "Esto" is needed.
    - Current: `Este puede desconectarlo`
    - Source: `Selecting ‘Clear Now’ will clear all cookies and site data stored by { -brand-short-name }. This may sign you out of websites and remove offline web content.`
    - Suggest: `Esto puede desconectarlo`
    - The subject refers to the whole preceding action ("This may sign you out") and has no masculine noun to agree with, so Spanish needs the neuter pronoun "Esto".
- `preonboarding-manage-and-read-header-v2` — `browser/browser/preonboarding.ftl` — Garbled duplicated word at the start of the string.
    - Current: `LeeLea los términos de uso`
    - Source: `Read Terms of Use and Privacy Notice. Manage additional settings.`
    - Suggest: `Lea los términos de uso`
    - "LeeLea" is a leftover from an edit (voseo "Leé"/tuteo "Lee" merged with "Lea"); it is not a word and appears as a visible header.
- `etp-card-content-description` — `browser/browser/protections.ftl` — Missing space joins two words.
    - Current: `automáticamenteque`
    - Source: `{ -brand-short-name } automatically stops companies from secretly following you around the web.`
    - Suggest: `automáticamente que`
    - Two separate words were run together.
- `protections-vpn-header-content` — `browser/browser/protections.ftl` — Garbled text replaces "hides your location".
    - Current: `ocultattlal ubicación`
    - Source: `Protect your entire device with { -mozilla-vpn-brand-name }. One tap encrypts all traffic and hides your location.`
    - Suggest: `oculta la ubicación`
    - "ocultattlal" is corrupted; the parallel string protections-vpn-header-content-subscribed uses "oculta la ubicación".
- `protections-panel-smartblock-desc-label` — `browser/browser/protectionsPanel.ftl` — Ungrammatical clause with a stray capitalized "Este" mid-sentence.
    - Current: `mientras se navegue Este sitio a menos que se lo permita`
    - Source: `{ -brand-short-name } blocks tracking content while you’re on this site unless you allow it.`
    - Suggest: `mientras navega en este sitio, a menos que lo permita`
    - en-US is "while you're on this site"; the localized clause lacks the preposition and capitalizes "Este" mid-sentence.
- `smartblock-placeholder-desc` — `browser/browser/protectionsPanel.ftl` — Verb form "esté" used instead of the demonstrative "este".
    - Current: `bloqueó que esté contenido lo rastree`
    - Source: `Your { -brand-short-name } settings blocked this content from tracking you across sites or being used for ads.`
    - Suggest: `bloqueó que este contenido lo rastree`
    - The demonstrative adjective is unaccented "este".
- `report-broken-site-panel-header` — `browser/browser/reportBrokenSite.ftl` — Typo "rotor" in the panel label.
    - Current: `Informar sitio rotor`
    - Source: `label: Report broken site title: Report broken site`
    - Suggest: `Informar sitio roto`
    - The .title attribute of the same message correctly reads "Informar sitio roto"; "rotor" is a typo.
- `auto-safe-mode-description` — `browser/browser/safeMode.ftl` — Demonstrative pronoun "esto" incorrectly accented.
    - Current: `Ésto pudo haber sido causado`
    - Source: `{ -brand-short-name } closed unexpectedly while starting. This might be caused by add-ons or other problems. You can try to resolve the problem by troubleshooting in Safe Mode.`
    - Suggest: `Esto pudo haber sido causado`
    - The neuter demonstrative "esto" never takes a written accent.
- `troubleshoot-mode-description` — `browser/browser/safeMode.ftl` — Gender agreement error in the participle.
    - Current: `Sus complementos y personalizaciones serán deshabilitadas temporalmente.`
    - Source: `Use this special mode of { -brand-short-name } to diagnose issues. Your extensions and customizations will be temporarily disabled.`
    - Suggest: `Sus complementos y personalizaciones serán deshabilitados temporalmente.`
    - A coordinated masculine + feminine subject takes the masculine plural participle "deshabilitados".
- `safeb-blocked-harmful-page-short-desc` — `browser/browser/safebrowsing/blockedSite.ftl` — "pagina" missing its accent
    - Current: `bloqueó esta pagina porque podría`
    - Source: `{ -brand-short-name } blocked this page because it might try to install dangerous apps that steal or delete your information (for example, photos, passwords, messages and credit cards).`
    - Suggest: `bloqueó esta página porque podría`
    - "página" is esdrújula and always accented; the surrounding strings in the same file spell it correctly.
- `safeb-blocked-phishing-page-short-desc` — `browser/browser/safebrowsing/blockedSite.ftl` — "información personas" instead of "información personal"
    - Current: `revelar información personas como contraseñas`
    - Source: `{ -brand-short-name } blocked this page because it may trick you into doing something dangerous like installing software or revealing personal information like passwords or credit cards.`
    - Suggest: `revelar información personal como contraseñas`
    - en-US says "revealing personal information"; "información personas" is ungrammatical and loses the meaning of the security warning.
- `safeb-blocked-unwanted-page-short-desc` — `browser/browser/safebrowsing/blockedSite.ftl` — Verb form "está" used for the demonstrative "esta"
    - Current: `bloqueó está página porque puede intentar`
    - Source: `{ -brand-short-name } blocked this page because it might try to trick you into installing programs that harm your browsing experience (for example, by changing your homepage or showing extra ads on sites you visit).`
    - Suggest: `bloqueó esta página porque puede intentar`
    - "está" is the verb "estar"; the demonstrative adjective is unaccented "esta". Same error in safeb-blocked-addon-page-short-desc.
- `protections-milestone` — `browser/browser/siteProtections.ftl` — Singular variant uses the participle instead of the verb.
    - Current: `{ -brand-short-name } bloqueado { $trackerCount } rastreador desde`
    - Source: `{$trackerCount ->} [one] { -brand-short-name } blocked { $trackerCount } tracker since { $date } [other] { -brand-short-name } blocked over { $trackerCount } trackers since { $date }`
    - Suggest: `{ -brand-short-name } bloqueó { $trackerCount } rastreador desde`
    - "bloqueado" is a past participle; the sentence needs the preterite "bloqueó" as in graph-week-summary.
- `tab-context-bookmark-tab2` — `browser/browser/tabContextMenu.ftl` — Misspelling "marcdores".
    - Current: `Agregar a marcdores`
    - Source: `accesskey: B label: Bookmark`
    - Suggest: `Agregar a marcadores`
    - The correct spelling is "marcadores", used everywhere else in the same file.
- `tabbrowser-confirm-open-multiple-tabs-message` — `browser/browser/tabbrowser.ftl` — Demonstrative pronoun "esto" incorrectly accented.
    - Current: `Ésto puede hacer que`
    - Source: `{$tabCount ->} [other] You are about to open { $tabCount } tabs. This might slow down { -brand-short-name } while the pages are loading. Are you sure you want to continue?`
    - Suggest: `Esto puede hacer que`
    - The neuter demonstrative "esto" never takes a written accent.
- `tabbrowser-unmute-tab-audio-tooltip` — `browser/browser/tabbrowser.ftl` — Duplicated noun in the plural variant.
    - Current: `Desenmudecer pestaña { $tabCount } pestañas ({ $shortcut })`
    - Source: `label: {$tabCount ->} [one] Unmute tab ({ $shortcut }) [other] Unmute { $tabCount } tabs ({ $shortcut })`
    - Suggest: `Desenmudecer { $tabCount } pestañas ({ $shortcut })`
    - "pestaña" is repeated before the count; the parallel mute tooltip has the correct form.
- `translations-panel-revisit-header` — `browser/browser/translations.ftl` — Verb form "Está" used instead of the demonstrative "Esta".
    - Current: `Está página está traducida`
    - Source: `This page is translated from { $fromLanguage } to { $toLanguage }`
    - Suggest: `Esta página está traducida`
    - The demonstrative adjective is unaccented "Esta"; "Está" is the verb, producing "Is page is translated".
- `unified-extensions-mb-blocklist-error-single` — `browser/browser/unifiedExtensions.ftl` — Verb form "Está" used instead of the demonstrative "Esta".
    - Current: `Está extensión viola las políticas de Mozilla y ha sido deshabilitada.`
    - Source: `heading: { $extensionName } disabled message: This extension violates Mozilla’s policies and has been disabled.`
    - Suggest: `Esta extensión viola las políticas de Mozilla y ha sido deshabilitada.`
    - The demonstrative adjective is unaccented "Esta".
- `webrtc-allow-share-camera-and-microphone-with-file` — `browser/browser/webrtcIndicator.ftl` — Verb form "esté" used instead of the demonstrative "este" (also in the other -with-file prompts).
    - Current: `¿Permitir que esté archivo local use la cámara y el micrófono?`
    - Source: `Allow this local file to use your camera and microphone?`
    - Suggest: `¿Permitir que este archivo local use la cámara y el micrófono?`
    - The demonstrative adjective is unaccented "este"; webrtc-allow-share-camera-with-file in the same section spells it correctly.
- `webrtc-indicator-menuitem-sharing-application-with-n-tabs` — `browser/browser/webrtcIndicator.ftl` — Misspelling "Compatiendo" in the singular variant.
    - Current: `Compatiendo una aplicación`
    - Source: `label: {$tabCount ->} [one] Sharing an Application with { $tabCount } tab [other] Sharing Applications with { $tabCount } tabs`
    - Suggest: `Compartiendo una aplicación`
    - The gerund is "Compartiendo", as in every sibling string.
- `webrtc-indicator-menuitem-sharing-camera-with-n-tabs` — `browser/browser/webrtcIndicator.ftl` — Spurious accent in "pestañás".
    - Current: `Compartiendo cámara con { $tabCount } pestañás`
    - Source: `label: {$tabCount ->} [one] Sharing Camera with { $tabCount } tab [other] Sharing Camera with { $tabCount } tabs`
    - Suggest: `Compartiendo cámara con { $tabCount } pestañas`
    - "pestañas" carries no accent; all parallel strings spell it correctly.
- `webrtc-sharing-screen` — `browser/browser/webrtcIndicator.ftl` — Voseo verb mixed with usted possessive in the same sentence.
    - Current: `Estás compartiendo toda su pantalla.`
    - Source: `You are sharing your entire screen.`
    - Suggest: `Está compartiendo toda su pantalla.`
    - "Estás" (vos/tú) clashes with "su"; the adjacent webrtc-sharing-window and webrtc-sharing-browser-window use "Está".
- `window-lock-private-description-macos` — `browser/browser/windowLock.ftl` — Subjunctive used after "cuando" in a habitual present-tense statement; the verbs should be indicative.
    - Current: `cuando la computadora se bloquee, entre en suspensión o inicie el protector de pantalla`
    - Source: `{ -brand-short-name } hides your private pages when your computer locks, goes to sleep, or starts the screen saver.`
    - Suggest: `cuando la computadora se bloquea, entra en suspensión o inicia el protector de pantalla`
    - With the main verb "oculta" in the habitual present, Spanish requires the indicative in the "cuando" clause; the subjunctive is only for future reference.
- `window-lock-private-description-windows` — `browser/browser/windowLock.ftl` — Subjunctive used after "cuando" in a habitual present-tense statement; it should be indicative.
    - Current: `cuando la computadora se bloquee`
    - Source: `{ -brand-short-name } hides your private pages when your computer locks.`
    - Suggest: `cuando la computadora se bloquea`
    - With the main verb "oculta" in the habitual present, Spanish requires the indicative in the "cuando" clause.
- `decoder.noCodecs.button` — `browser/chrome/browser/browser.properties` — Interrogative "cómo" written without accent
    - Current: `Aprender como`
    - Source: `Learn how`
    - Suggest: `Aprender cómo`
    - en-US "Learn how"; the indirect interrogative requires an accent.
- `keywordURIFixup.goTo` — `browser/chrome/browser/browser.properties` — Missing accent on affirmative "Sí"
    - Current: `Si, ir a %S`
    - Source: `Yes, take me to %S`
    - Suggest: `Sí, ir a %S`
    - en-US is "Yes, take me to %S"; unaccented "si" is the conditional conjunction "if".
- `processHang.nonspecific_tab.label` — `browser/chrome/browser/browser.properties` — Spurious reflexive "se" reverses who is slowing down whom
    - Current: `Una página web se está ralentizando %1$S.`
    - Source: `A web page is slowing down %1$S. To speed up your browser, stop that page.`
    - Suggest: `Una página web está ralentizando %1$S.`
    - en-US: "A web page is slowing down %1$S". With "se", the sentence reads as the page slowing itself; the parallel strings processHang.selected_tab.label and processHang.specific_tab.label correctly omit it.
- `unblockTypeUncommon2` — `browser/chrome/browser/downloads/downloads.properties` — Missing accent in "comunmente"
    - Current: `Este archivo no es comunmente descargado`
    - Source: `This file is not commonly downloaded and may not be safe to open. It may contain a virus or make unexpected changes to your programs and settings.`
    - Suggest: `Este archivo no es comúnmente descargado`
    - The adverb formed from "común" keeps the accent: "comúnmente".
- `clearSiteDataPromptText` — `browser/chrome/browser/siteData.properties` — "Este" should be the neuter "Esto"
    - Current: `Este puede desconectarlo de sitios web`
    - Source: `Selecting ‘Clear Now’ will clear all cookies and site data stored by %S. This may sign you out of websites and remove offline web content.`
    - Suggest: `Esto puede desconectarlo de sitios web`
    - en-US "This may sign you out of websites" refers to the whole preceding action, which requires the neuter demonstrative "Esto"; "Este" would have to agree with a masculine noun.
- `permission.midi.label` — `browser/chrome/browser/sitePermissions.properties` — Missing preposition "a" after "Acceder"
    - Current: `Acceder dispositivos MIDI`
    - Source: `Access MIDI devices`
    - Suggest: `Acceder a dispositivos MIDI`
    - "Acceder" governs "a"; the neighbouring permission.serial.label correctly reads "Acceder a puertos serie". Same defect in permission.midi-sysex.label.
- `clientSocketMisconfiguration` — `browser/chrome/overrides/appstrings.properties` — Interrogative "cómo" written without accent
    - Current: `Firefox no sabe como comunicarse con el servidor.`
    - Source: `Firefox doesn’t know how to communicate with the server.`
    - Suggest: `Firefox no sabe cómo comunicarse con el servidor.`
    - Indirect interrogative "cómo" requires the accent; the identical text in unknownSocketType has the same defect.
- `cspBlocked` — `browser/chrome/overrides/appstrings.properties` — Missing conjunction "que" after "evita"
    - Current: `una política de seguridad de contenido que evita sea cargada de esta forma`
    - Source: `This page has a content security policy that prevents it from being loaded in this way.`
    - Suggest: `una política de seguridad de contenido que evita que se cargue de esta forma`
    - "evitar" requires "que" before the subordinate clause; the parallel string xfoBlocked correctly writes "evita que se cargue".
- `externalProtocolPrompt` — `browser/chrome/overrides/appstrings.properties` — Misspelling "Apliación" and missing accent in "este seguro"
    - Current: `Apliación: %3$S`
    - Source: `An external application must be launched to handle %1$S: links.   Requested link:  %2$S  Application: %3$S   If you were not expecting this request it may be an attempt to exploit a weakness in that other program. Cance…`
    - Suggest: `Aplicación: %3$S`
    - "Apliación" is a typo for "Aplicación"; the same string also has "a menos que este seguro", which needs the subjunctive "esté".
- `unknownProtocolFound` — `browser/chrome/overrides/appstrings.properties` — Interrogative "cómo" written without accent
    - Current: `Firefox no sabe como abrir esta dirección`
    - Source: `Firefox doesn’t know how to open this address, because one of the following protocols (%S) isn’t associated with any program or is not allowed in this context.`
    - Suggest: `Firefox no sabe cómo abrir esta dirección`
    - Indirect interrogative "cómo" is always accented. Same error in clientSocketMisconfiguration and unknownSocketType ("no sabe como comunicarse").
- `reg-app-desc` — `browser/installer/custom.ftl` — Spurious accent in "obtenér".
    - Current: `obtenér`
    - Source: `{ $BrandShortName } delivers safe, easy web browsing. A familiar user interface, enhanced security features including protection from online identity theft, and integrated search let you get the most out of the web.`
    - Suggest: `obtener`
    - "obtener" is a word stressed on the last syllable and ending in r, so it takes no written accent.
- `REG_APP_DESC` — `browser/installer/custom.properties` — Misspelled infinitive "obtenér" with a spurious accent.
    - Current: `obtenér`
    - Source: `$BrandShortName delivers safe, easy web browsing. A familiar user interface, enhanced security features including protection from online identity theft, and integrated search let you get the most out of the web.`
    - Suggest: `obtener`
    - Infinitives ending in -er carry no written accent; "obtenér" is a spelling error.
- `nsis-file-error` — `browser/installer/override.ftl` — The English conjunction "or" was left in the Spanish sentence instead of "o".
    - Current: `tratar nuevamente or en`
    - Source: `Error opening file for writing:  { $FilePath }  Click Abort to stop the installation, Retry to try again, or Ignore to skip this file.`
    - Suggest: `tratar nuevamente o en`
    - "or" is English, so the sentence is ungrammatical in Spanish. The sibling string nsis-file-error-no-ignore correctly uses "o en".
- `serviceworker-list-aboutdebugging` — `devtools/client/application.ftl` — "domínios" is misspelled (Portuguese form); Spanish is "dominios".
    - Current: `de otros domínios`
    - Source: `Open <a>about:debugging</a> for Service Workers from other domains`
    - Suggest: `de otros dominios`
    - en-US "from other domains"; the correct Spanish spelling has no accent: "dominios".
- `changes-context-menu-copy-declaration` — `devtools/client/changes.ftl` — The word "Declaración" is wrongly capitalized in the middle of the label.
    - Current: `Copiar la Declaración`
    - Source: `label: Copy Declaration`
    - Suggest: `Copiar la declaración`
    - Spanish labels use sentence case, as in "Copiar la regla" and "Seleccionar todo" in the same menu. The capital D is a stray carry-over of English title case.
- _…and 55 more; see `state/` for the full list._

### D. Terminology, register & consistency

- `smartwindow-onboarding-memories-label` — `browser/browser/aiWindow.ftl` — Uses formal "usted" where es-AR uses vos.
    - Current: `aprende sobre usted`
    - Source: `Choose how { -smart-window-brand-name } learns about you`
    - Suggest: `aprende sobre vos`
    - Doesn't match the locale's voseo, which the other Smart Window strings use.
- `smartwindow-onboarding-memories-none-description` — `browser/browser/aiWindow.ftl` — Uses formal usted forms where es-AR uses voseo.
    - Current: `Verá menos sugerencias personalizadas y es posible que tenga que repetir`
    - Source: `You’ll see fewer tailored suggestions and may need to repeat details across chats.`
    - Suggest: `Vas a ver menos sugerencias personalizadas y es posible que tengas que repetir`
    - Doesn't match the locale's voseo, which the other Smart Window strings use.
- `smartwindow-onboarding-model-label` — `browser/browser/aiWindow.ftl` — Uses formal usted forms where es-AR uses voseo.
    - Current: `Elija su modelo de IA`
    - Source: `Pick your AI model`
    - Suggest: `Elegí tu modelo de IA`
    - Doesn't match the locale's voseo, which the other Smart Window strings use.
- `smartwindow-onboarding-subtitle` — `browser/browser/aiWindow.ftl` — Uses formal usted forms where es-AR uses voseo.
    - Current: `Configure { -smart-window-brand-name } a su gusto. Puede hacer cambios`
    - Source: `Set up { -smart-window-brand-name } the way you like. Make changes anytime in settings.`
    - Suggest: `Configurá { -smart-window-brand-name } a tu gusto. Podés hacer cambios`
    - Doesn't match the locale's voseo, which the other Smart Window strings use.
- `smartwindow-onboarding-welcome-subtitle` — `browser/browser/aiWindow.ftl` — Uses formal usted forms where es-AR uses voseo.
    - Current: `Trabaja a su lado para hacer las cosas. Planifique, compare, explore y mucho más.`
    - Source: `It works alongside you to get stuff done. Plan, compare, explore, and more.`
    - Suggest: `Trabaja a tu lado para hacer las cosas. Planificá, compará, explorá y mucho más.`
    - es-AR addresses the user with vos/tu, as the other Smart Window strings here do ("chateás", "tu tarea"). These onboarding strings switch to usted.
- `appmenu-new-tab-controlled-message` — `browser/browser/appMenuNotifications.ftl` — This string speaks to the user informally as "ves", while the strings around it use the formal "usted" form.
    - Current: `cambió la página que ves cuando se abre`
    - Source: `An extension, <img data-l10n-name="addon-icon"/> { $addonName }, changed the page you see when you open a new tab.`
    - Suggest: `cambió la página que ve cuando abre`
    - The companion message appmenu-homepage-controlled-message says "la página que ve cuando abre su página de inicio", and other strings in this batch also use "usted" ("Revise", "Edite", "Aún puede acceder"). Here "ves" is the informal vos/tú form, which breaks the locale's form of address in the same notification surface.
- `callout-pdfjs-draw-body-a` — `browser/browser/featureCallout.ftl` — Uses the peninsular "usted" imperative forms instead of the es-AR voseo/register used elsewhere.
    - Current: `Haga anotaciones en los archivos PDF y luego guarde los cambios.`
    - Source: `Mark up PDFs, then save your changes.`
    - Suggest: `Hacé anotaciones en los archivos PDF y luego guardá los cambios.`
    - es-AR addresses the user with voseo imperatives; "Haga"/"guarde" is the wrong form of address for this locale.
- `genai-prompts-summarize-page` — `browser/browser/genai.ftl` — Imperative uses tuteo "Resume"/"Debes" while the rest of the locale (and this same file) uses the usted form.
    - Current: `Resume la página web en { $url } usando un lenguaje preciso y conciso. Debes usar encabezados y listas con viñetas en el resumen para hacerlo escaneable. Debes mantener el significado y exactitud fáctica.`
    - Source: `Please summarize the webpage at { $url } using precise and concise language. Use headers and bulleted lists in the summary, to make it scannable. Maintain the meaning and factual accuracy.`
    - Suggest: `Resuma la página web en { $url } usando un lenguaje preciso y conciso. Use encabezados y listas con viñetas en el resumen para hacerlo escaneable. Mantenga el significado y la exactitud fáctica.`
    - es-AR Firefox consistently addresses with usted (e.g. "Obtenga acceso rápido…", "Seleccione { -brand-short-name }…" in this batch); this string switches to tú/vos forms.
- `notifications-filter` — `browser/browser/preferences/preferences.ftl` — "sitios Web" is capitalized, inconsistent with "sitios web" used in the adjacent strings of the same panel.
    - Current: `Buscar sitios Web`
    - Source: `placeholder: Search websites`
    - Suggest: `Buscar sitios web`
    - The same settings panel renders "website(s)" as "sitio web" / "sitios web" in lowercase (header, empty-state, card label); standard Spanish spelling writes "web" in lowercase here.
- `preferences-ai-controls-sidebar-chatbot-group-3` — `browser/browser/preferences/preferences.ftl` — Uses the peninsular "usted" imperative "Mantenga" instead of the es-AR voseo/impersonal register used elsewhere in the string.
    - Current: `Mantenga un chatbot a la vista mientras se navega.`
    - Source: `description: Keep a chatbot in view as you browse. Choose from multiple providers and switch anytime. label: AI chatbot providers in sidebar`
    - Suggest: `Mantené un chatbot a la vista mientras navegás.`
    - es-AR addresses the user with voseo ("Mantené"), not the "usted" form "Mantenga"; the rest of the string already switches to an impersonal construction, so the register is inconsistent.
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — `preferences-etp-level-warning-message` quotes “Corregir problemas del sitio” but the string it names, `trustpanel-fix-site-issue-button`, reads “Corregir problema del sitio”
    - Current: `heading: ¡Atención! Algunos sitios pueden no funcionar como se esperaba. message: Algunos sitios incluyen a los rastreadores dentro de sus funcionalidades o contenido. Cuando { -brand-short-name } los bloquea, el sitio…`
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `Corregir problema del sitio`
    - In the source this string quotes “Fix site issue”, which is exactly the value of `trustpanel-fix-site-issue-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `default-bookmarks-firefox-community` — `browser/browser/profile/default-bookmarks.ftl` — Tuteo imperative in a file that otherwise uses voseo
    - Current: `default-bookmarks-firefox-community = Participa`
    - Source: `Get Involved`
    - Suggest: `Participá`
    - The neighbouring bookmark titles use the Argentine voseo imperative ("Obtené ayuda", "Personalizá Firefox"); "Participa" is the tuteo form and breaks that form of address within the same surface.
- `nsis-click-uninstall` — `browser/installer/override.ftl` — The button name "Desinstalar" is lowercase, unlike the other button names in the installer instructions.
    - Current: `Haga clic en desinstalar`
    - Source: `Click Uninstall to start the uninstallation.`
    - Suggest: `Haga clic en Desinstalar`
    - The source refers to the Uninstall button by name. The other instructions capitalize button labels ("Siguiente", "Instalar", "Examinar"), so the lowercase form is inconsistent and does not read as a button label.
- `preventedConsoleClear` — `devtools/shared/webconsole.properties` — `preventedConsoleClear` quotes “Registros presistentes” but the string it names, `webconsole.console.settings.menu.item.enablePersistentLogs.label`, reads “Registros persistentes”
    - Current: `console.clear() se evitó debido a “Registros presistentes”`
    - Source: `console.clear() was prevented due to “Persist Logs”`
    - Suggest: `Registros persistentes`
    - In the source this string quotes “Persist Logs”, which is exactly the value of `webconsole.console.settings.menu.item.enablePersistentLogs.label` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `SpeechRecognitionLangDefaultedToUserLanguageWarning` — `dom/chrome/dom/dom.properties` — Uses peninsular "usted" imperative form "Establezca" instead of the es-AR voseo/infinitive style used elsewhere.
    - Current: `Establezca SpeechRecognition.lang o un atributo lang en el elemento raíz del documento.`
    - Source: `SpeechRecognition.lang is unset and this document declares no language, so speech will be recognized in the user’s preferred language. Set SpeechRecognition.lang, or a lang attribute on the document’s root element.`
    - Suggest: `Establecé SpeechRecognition.lang o un atributo lang en el elemento raíz del documento.`
    - es-AR uses voseo imperatives ("Establecé") rather than "Establezca"; the rest of the locale addresses the user in Argentine form.
- `dom-manifest-id-is-invalid` — `dom/dom/manifest.ftl` — "member" left in English while other manifest strings use "miembro".
    - Current: `El id member no resolvió`
    - Source: `The id member did not resolve to a valid URL.`
    - Suggest: `El miembro id no resolvió`
    - Mixing English and Spanish breaks the grammar; sibling strings translate member as "miembro".
- `dom-manifest-id-not-same-origin` — `dom/dom/manifest.ftl` — "member" left in English while other manifest strings use "miembro".
    - Current: `El id member debe tener el mismo origen que start_url member.`
    - Source: `The id member must have the same origin as the start_url member.`
    - Suggest: `El miembro id debe tener el mismo origen que el miembro start_url.`
    - Sibling strings translate member as "miembro"; the half-English phrase is ungrammatical.
- `dom-manifest-image-url-is-invalid` — `dom/dom/manifest.ftl` — "item" rendered as "artículo" (article/product) instead of "elemento".
    - Current: `El artículo { $memberName }`
    - Source: `{ $memberName } item at index { $index } is invalid. The { $member } member is an invalid URL { $value }`
    - Suggest: `El elemento { $memberName }`
    - "item" here means a list entry; the sibling manifest strings use "elemento".
- `config-new-pref-string` — `mobile/android/mobile/android/aboutConfig.ftl` — Voseo (“Ingresá”) where the locale uses the usted form.
    - Current: `Ingresá una cadena`
    - Source: `placeholder: Enter a string`
    - Suggest: `Ingrese una cadena`
    - Inconsistent with the locale’s dominant usted register (config-new-pref-number has the same issue).
- `APIDeprecationWarning` — `netwerk/necko.properties` — Tú-form imperative “usa” instead of the locale’s usted form.
    - Current: `por favor usa ´%2$S´`
    - Source: `Warning: ‘%1$S’ deprecated, please use ‘%2$S’`
    - Suggest: `use ‘%2$S’`
    - The locale uses usted throughout (“Use … en su lugar” in dom.properties); this string switches address form.
- `client-auth-send-no-certificate` — `security/manager/security/pippki/pippki.ftl` — Tú/vos imperative “No envíes” in an otherwise usted-form dialog.
    - Current: `No envíes un certificado`
    - Source: `label: Don’t send a certificate`
    - Suggest: `No enviar certificado`
    - The rest of this dialog uses usted (“Autentíquese”, “Seleccionar…”), and certManager.ftl renders the same en-US string as “No enviar certificado de cliente”.
- `privacy-spoof-english` — `toolkit/toolkit/global/resistFingerPrinting.ftl` — Language name capitalized as in English
    - Current: `Cambiar la configuración de idioma a Inglés`
    - Source: `Changing your language setting to English will make you more difficult to identify and enhance your privacy. Do you want to request English language versions of web pages?`
    - Suggest: `Cambiar la configuración de idioma a inglés`
    - Spanish writes language names in lowercase; the string capitalizes "Inglés" twice, following English convention.

### E. Typography, punctuation & spacing

- `customkeys-conflict-unusable-title` — `browser/browser/customkeys.ftl` — “Key” rendered as «clave» (password/cipher key) instead of «tecla», inconsistent with the rest of the file.
    - Current: `La clave no puede ser usada`
    - Source: `Key cannot be used`
    - Suggest: `La tecla no puede ser usada`
    - This dialog is about a keyboard key; customkeys-conflict-confirm and customkeys-key-invalid use «tecla», and «clave» reads as “password” in this product.
- `closed-browser-notifications-callout-body` — `browser/browser/featureCallout.ftl` — A comma wrongly separates the subject "Los sitios que lo tengan permitido" from its verb "pueden".
    - Current: `Los sitios que lo tengan permitido, ahora pueden`
    - Source: `Sites you allow can now send notifications even when { -brand-short-name } is closed. <a data-l10n-name="learn-more">Learn more</a>`
    - Suggest: `Los sitios que lo tengan permitido ahora pueden`
    - Spanish rules (RAE) do not allow a comma between a subject and its verb. The en-US has no pause there either.
- `firefoxview-history-empty-description-two` — `browser/browser/firefoxView.ftl` — Tuteo «puedes … tu» in a page that otherwise uses usted.
    - Current: `puedes controlar la actividad que { -brand-short-name } recuerda, en tu`
    - Source: `Protecting your privacy is at the heart of what we do. It’s why you can control the activity { -brand-short-name } remembers, in your <a data-l10n-name="history-settings-url">history settings</a>.`
    - Suggest: `puede controlar la actividad que { -brand-short-name } recuerda, en su`
    - The replacement string firefoxview-history-empty-description-2 and the rest of the page use usted/impersonal forms.
- `ipprotection-bandwidth-upgrade-text` — `browser/browser/ipProtection.ftl` — Two different forms of address inside one sentence: «Selecciona» (tú) then «agregue» (usted).
    - Current: `Selecciona una ubicación de la VPN y agregue protección`
    - Source: `Choose a VPN location and add protection to all your apps on up to 5 devices, whether you’re at home or on public Wi-Fi.`
    - Suggest: `Seleccione una ubicación de la VPN y agregue protección`
    - The verbs must agree; the rest of the file uses usted.
- `ipprotection-bandwidth-upgrade-title` — `browser/browser/ipProtection.ftl` — Mixed address in one string: «¿Te gusta…?» followed by «Consiga».
    - Current: `¿Te gusta la VPN integrada? Consiga aún más protección`
    - Source: `Like built-in VPN? Get even more protection outside { -brand-product-name } with { -mozilla-vpn-brand-name }.`
    - Suggest: `¿Le gusta la VPN integrada? Consiga aún más protección`
    - The two halves of the same sentence use different persons; the file's convention is usted.
- `ipprotection-feature-introduction-title-summer-promo` — `browser/browser/ipProtection.ftl` — Voseo «¿Tenés…? Llevá … con vos» while the paired description uses usted.
    - Current: `¿Tenés planes de viaje? Llevá tu privacidad con vos.`
    - Source: `Got travel plans? Take privacy with you.`
    - Suggest: `¿Tiene planes de viaje? Lleve su privacidad con usted.`
    - ipprotection-feature-introduction-description-summer-promo and the rest of the file use usted.
- `ipprotection-site-inclusions-callout-title-lapsed-users` — `browser/browser/ipProtection.ftl` — Trailing period added to a title that has none in the source.
    - Current: `Pruebe la VPN integrada, ahora sitio por sitio.`
    - Source: `Try built-in VPN, now site by site`
    - Suggest: `Pruebe la VPN integrada, ahora sitio por sitio`
    - The en-US title "Try built-in VPN, now site by site" has no final punctuation.
- `newtab-section-mangage-topics-title` — `browser/browser/newtab/newtab.ftl` — “Topics” rendered as “Tópicos” while the same panel uses “temas”.
    - Current: `Tópicos`
    - Source: `Topics`
    - Suggest: `Temas`
    - The adjacent button newtab-section-manage-topics-button-v2 is “Administrar temas” and home-prefs-manage-topics-link2 is “Administrar temas”; “Tópicos” is an anglicism inconsistent with the same surface.
- `security-technical-no-encryption` — `browser/browser/pageInfo.ftl` — Stray trailing period on a status label that has none in the source or in sibling labels.
    - Current: `Conexión no cifrada.`
    - Source: `value: Connection Not Encrypted`
    - Suggest: `Conexión no cifrada`
    - The en-US label "Connection Not Encrypted" has no period, and the sibling labels ("Conexión parcialmente cifrada", "Conexión cifrada (…)") have none.
- `policy-Windows10SSO` — `browser/browser/policies/policies-descriptions.ftl` — “single sign-on” rendered as “un solo inicio de sesión” (only one sign-in), inconsistent with the next policy.
    - Current: `Permitir un solo inicio de sesión de Windows`
    - Source: `Allow Windows single sign-on for Microsoft, work, and school accounts.`
    - Suggest: `Permitir el inicio de sesión único de Windows`
    - policy-MicrosoftEntraSSO in the same file uses the correct term “inicio de sesión único”; “un solo inicio de sesión” reads as a numeric limit rather than the SSO feature.
- `permissions-exceptions-manage-etp-desc` — `browser/browser/preferences/permissions.ftl` — “Enhanced Tracking Protection” rendered two different ways in the same dialog.
    - Current: `protección de rastreo avanzada`
    - Source: `You can specify which websites have Enhanced Tracking Protection turned off. Type the exact address of the site you want to manage and then click Add Exception.`
    - Suggest: `protección de rastreo aumentada`
    - The dialog title permissions-exceptions-etp-window2 uses “protección de rastreo aumentada”, which is also the form used in preferences.ftl (content-blocking-enhanced-tracking-protection, preferences-etp-status-header).
- `permissions-site-xr-desc` — `browser/browser/preferences/permissions.ftl` — Voseo (“tus”, “Podés”) in a file that otherwise addresses the user with usted.
    - Current: `Podés especificar cuales son los sitios web que tienen permitido el acceso a tus dispositivos`
    - Source: `The following websites have requested to access your virtual reality devices. You can specify which websites are allowed to access your virtual reality devices. You can also block new requests asking to access your virt…`
    - Suggest: `Puede especificar cuáles son los sitios web que tienen permitido el acceso a sus dispositivos`
    - Every other permission description in this file uses usted (“Puede especificar qué sitios web…”); “cuales” also needs its accent in an indirect question.
- `content-blocking-etp-standard-tcp-rollout-description` — `browser/browser/preferences/preferences.ftl` — Voseo/tuteo (“estás”, “seguirte”) in a file that addresses the user with usted.
    - Current: `el sitio en el que estás, así que los rastreadores no pueden usarlas para seguirte entre sitios`
    - Source: `Total Cookie Protection contains cookies to the site you’re on, so trackers can’t use them to follow you between sites.`
    - Suggest: `el sitio en el que está, así que los rastreadores no pueden usarlas para seguirlo entre sitios`
    - The surrounding content-blocking and ETP strings consistently use usted (“Elija…”, “protege al navegar… usted tenga el control”).
- `content-blocking-suspected-fingerprinters-label` — `browser/browser/preferences/preferences.ftl` — “huellas dactilares” breaks with “huellas digitales” used for fingerprinters everywhere else.
    - Current: `Presuntos detectores de huellas dactilares`
    - Source: `accesskey: S label: Suspected fingerprinters`
    - Suggest: `Presuntos detectores de huellas digitales`
    - All other fingerprinter strings in this file (including preferences-etp-custom-suspect-fingerprinting-protection-enabled) use “huellas digitales”.
- `forms-primary-pw-change` — `browser/browser/preferences/preferences.ftl` — “Primary Password” rendered with the old term “maestra”, duplicating the legacy string.
    - Current: `Cambiar la contraseña maestra…`
    - Source: `accesskey: P label: Change Primary Password…`
    - Suggest: `Cambiar la contraseña primaria…`
    - forms-master-pw-change is the string that intentionally keeps the former “Master Password” name; forms-primary-pw-change is the current label and should match forms-primary-pw-set / forms-primary-pw-change-2, which use “contraseña primaria”.
- `skip-troubleshoot-refresh-profile` — `browser/browser/safeMode.ftl` — Tuteo "puedes" in a file and tree that address the user with usted.
    - Current: `También puedes omitir`
    - Source: `You can also skip troubleshooting and refresh { -brand-short-name }, instead.`
    - Suggest: `También puede omitir`
    - The rest of the file uses usted ("Sus complementos", "Puede intentar"), and usted is overwhelmingly dominant across the locale.
- `mui-text-welcome-info-title` — `browser/installer/mui.ftl` — There's a double space between "de" and "instalación" in the welcome title.
    - Current: `asistente de  instalación`
    - Source: `Welcome to the { $BrandFullNameDA } Setup Wizard`
    - Suggest: `asistente de instalación`
    - Users see this extra space in the welcome screen title. The en-US has a single space there.
- `webconsole-commands-copy-error` — `devtools/shared/webconsole-commands.ftl` — There is no space between the colon and the error message.
    - Current: `cadena:{ $error }`
    - Source: `` `copy` command failed, object can’t be stringified: { $error } ``
    - Suggest: `cadena: { $error }`
    - The en-US has a space after the colon. Without it, the error text runs straight into the colon.
- `ImageMapPolyWrongNumberOfCoords` — `dom/chrome/layout/layout_errors.properties` — `ImageMapPolyWrongNumberOfCoords` uses three dots where this locale uses …
    - Current: `El atributo "coords" del tag <area shape="poly"> no tiene el formato "x1,y1,x2,y2 ...".`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - The tree uses … 462 times against 2 ASCII runs.
- `dom-manifest-image-repeated-purposes` — `dom/dom/manifest.ftl` — Missing spaces before the variables, so words run together.
    - Current: `El elemento{ $memberName } en el índice{ $index }`
    - Source: `{ $memberName } item at index { $index } includes repeated purpose(s): { $purposes }.`
    - Suggest: `El elemento { $memberName } en el índice { $index }`
    - The output reads e.g. "El elementoicons en el índice2".
- `dom-manifest-image-unusable` — `dom/dom/manifest.ftl` — Missing spaces before the variables, so words run together.
    - Current: `El elemento{ $memberName } en el índice{ $index }`
    - Source: `{ $memberName } item at index { $index } lacks a usable purpose. It will be ignored.`
    - Suggest: `El elemento { $memberName } en el índice { $index }`
    - The output reads e.g. "El elementoicons en el índice2".
- `content-uses-tiling` — `toolkit/toolkit/about/aboutSupport.ftl` — “Tiling” rendered as “baldosas” (floor tiles) here but as “mosaicos” in the adjacent uses-tiling row.
    - Current: `content-uses-tiling = Utiliza baldosas (contenido)`
    - Source: `Uses Tiling (Content)`
    - Suggest: `Utiliza mosaicos (contenido)`
    - Two consecutive rows for the same graphics feature use different terms, and “baldosas” is not used for graphics tiling anywhere else in the tree.
- `certificate-viewer-subject-name` — `toolkit/toolkit/about/certviewer.ftl` — “Subject” rendered as “asunto” (email subject) here, but as “sujeto” in certificate-viewer-subject-alt-names.
    - Current: `certificate-viewer-subject-name = Nombre del asunto`
    - Source: `Subject Name`
    - Suggest: `Nombre del sujeto`
    - Within the same certificate viewer the X.509 subject is called “sujeto” in one label and “asunto” in two others (also certificate-viewer-subject-key-id); “asunto” names an email header, not the certificate subject.
- `user-context-color-purple` — `toolkit/toolkit/global/contextual-identity.ftl` — "Purple" and "Violet" both rendered "Violeta"
    - Current: `user-context-color-purple =     .label = Violeta`
    - Source: `label: Purple`
    - Suggest: `user-context-color-purple =     .label = Púrpura`
    - These are two selectable swatches; identical labels make one colour unidentifiable, and user-context-color-violet already holds "Violeta".
- `webext-perms-description-trialML` — `toolkit/toolkit/global/extensionPermissions.ftl` — Tuteo "tu dispositivo" among usted forms
    - Current: `Descargar y ejecutar modelos de IA en tu dispositivo`
    - Source: `Download and run AI models on your device`
    - Suggest: `Descargar y ejecutar modelos de IA en su dispositivo`
    - All other permission descriptions in the file use "su" (e.g. "Acceder a su ubicación").
- `permission-dialog-unset-description` — `toolkit/toolkit/global/handlerDialog.ftl` — Tuteo "Tendrás" breaks the usted register
    - Current: `Tendrás que elegir una aplicación.`
    - Source: `You’ll need to choose an application.`
    - Suggest: `Tendrá que elegir una aplicación.`
    - Every other string in this file and the surrounding tree uses usted ("Elegir…", "se puede cambiar").
- `certerror-expired-cert-what-can-you-do-about-it-clock` — `toolkit/toolkit/neterror/netError.ftl` — Mixes "su computadora" with tuteo "tu sistema"
    - Current: `en la configuración de tu sistema`
    - Source: `Your computer clock is set to { $now }. Make sure your computer is set to the correct date, time, and time zone in your system settings, and then refresh <b>{ $hostname }</b>.`
    - Suggest: `en la configuración de su sistema`
    - The same sentence uses usted ("su computadora", "Asegúrese"); "tu" breaks the register mid-string.
- `pdfjs-editor-alt-text-settings-show-dialog-description` — `toolkit/toolkit/pdfviewer/viewer.ftl` — Mixes tuteo "Te" with usted "asegurarse"
    - Current: `Te ayuda a asegurarse de que todas las imágenes tengan texto alternativo.`
    - Source: `Helps you make sure all your images have alt text.`
    - Suggest: `Ayuda a asegurarse de que todas las imágenes tengan texto alternativo.`
    - The file and the whole tree address the user with "usted"; "Te" is inconsistent even within this one sentence.
- `printui-error-invalid-start-overflow` — `toolkit/toolkit/printing/printUI.ftl` — Closing curly quote is an opening quote
    - Current: `el número “hasta“.`
    - Source: `The “from” page number must be smaller than the “to” page number.`
    - Suggest: `el número “hasta”.`
    - The pair should be “ … ”; the file (and tree) otherwise uses matched curly quotes.
- `printui-two-sided-printing-long-edge` — `toolkit/toolkit/printing/printUI.ftl` — "edge" rendered as "margen" in one string, "borde" in the next
    - Current: `Doblar por el margen largo`
    - Source: `Flip on long edge`
    - Suggest: `Doblar por el borde largo`
    - The paired string printui-two-sided-printing-short-edge uses "borde"; "margen" means margin, a different print concept already used for printui-margins.

---

## 4. Appendix

### Dismissed by hand (0)

_Nothing dismissed._

_One line each in `locales/es-AR/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (18)

- `about-private-browsing-pin-promo-title` — `browser/browser/aboutPrivateBrowsing.ftl` — auto-suggest (2026-11-30, string 9fe44ea5): unreliable finding: Register isn't in the measured es-AR conventions, and newer es-AR strings appear to use Argentine voseo; this string's voseo is internally consistent, so changing it to usted is a team policy decision, not a clear defect.
- `aiwindow-firstrun-model-subtitle-v2` — `browser/browser/aiWindow.ftl` — auto-suggest (2026-11-30, string b0057521): unreliable finding: «tus» is the voseo possessive too; register isn't in the measured conventions and the tree mixes voseo and usted.
- `appmenuitem-sign-in-account` — `browser/browser/appmenu.ftl` — auto-suggest (2026-11-30, string 52122575): unreliable finding: «tu cuenta» fits voseo; the tree mixes registers, so this can't be confirmed as an error.
- `contextual-manager-passwords-no-passwords-get-started-message` — `browser/browser/contextual-manager.ftl` — auto-suggest (2026-11-30, string 4e7b65fd): unreliable finding: «Agregalas» is correct, unaccented voseo imperative in es-AR; the register mix across the locale makes this a preference, and the rationale's accent claim is wrong.
- `contextual-manager-passwords-no-passwords-message` — `browser/browser/contextual-manager.ftl` — auto-suggest (2026-11-30, string d19b3f58): unreliable finding: «si te ves afectado» is also the valid voseo form (vos te ves), not tuteo; register choice is not a confirmed defect.
- `crashed-subframe-message` — `browser/browser/contentCrash.ftl` — auto-suggest (2026-11-30, string 0b3367f1): unreliable finding: «enviá» is correct es-AR voseo; the locale mixes voseo and usted, so register alignment with the title is a style decision rather than a confirmed defect.
- `identity-permissions-storage-access-hint` — `browser/browser/browser.ftl` — auto-suggest (2026-11-30, string c2c2791d): unreliable finding: «estás» is also the voseo form; the tree mixes voseo and usted, so this can't be confirmed as a defect.
- `newTabControlled.message2` — `toolkit/chrome/global/extensions.properties` — auto-suggest (2026-11-30, string 0987b662): unreliable finding: “ves” is also the correct vos form (“vos ves”), which es-AR uses, so it isn't clearly tú-form; this is a register-consistency preference.
- `newtab-wallpaper-category-title-celestial` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-11-30, string 14ba03c0): unreliable finding: “Celeste” is a valid Spanish adjective for celestial (cuerpos celestes); the overlap with the color name is a stylistic concern.
- `private-browsing-info-panel-title` — `browser/browser/browser.ftl` — auto-suggest (2026-11-30, string 7d5225d2): unreliable finding: «Estás» is correct voseo; the tree mixes registers and newer es-AR strings appear to use voseo, so this is a policy matter, not a confirmed error.
- `profiler-popup-description` — `browser/browser/appmenu.ftl` — auto-suggest (2026-11-30, string 5f653e20): unreliable finding: «Colaborá… tu equipo» is consistent Argentine voseo; register isn't in the measured conventions.
- `restart-required-intro` — `browser/browser/aboutRestartRequired.ftl` — auto-suggest (2026-11-30, string 010be51d): unreliable finding: «Tendrás» is also the correct voseo future form; register isn't in the measured conventions and the tree mixes voseo and usted, so this can't be confirmed as a defect.
- `restore-page-problem-desc` — `browser/browser/aboutSessionRestore.ftl` — auto-suggest (2026-11-30, string 56b659e0): unreliable finding: «Elegí» is correct Argentine voseo; the tree mixes registers and newer es-AR strings appear to use voseo, so this isn't a confirmable error.
- `sidebar-callout-survey-thank-you` — `browser/browser/featureCallout.ftl` — auto-suggest (2026-11-30, string 3f9bafc1): unreliable finding: «tu» is the possessive used with voseo in es-AR, not tuteo; register choice is not a confirmed defect.
- `smartwindow-assistant-error-capacity-header` — `browser/browser/aiWindowContent.ftl` — auto-suggest (2026-11-30, string 594291bd): unreliable finding: «Probá» is correct Argentine voseo; switching register is a team policy decision, not a clear defect.
- `start-page-callout-subtitle` — `browser/browser/featureCallout.ftl` — auto-suggest (2026-11-30, string 51fc3ecc): unreliable finding: «Probá» is correct es-AR voseo, and the locale mixes registers; aligning it is a style decision.
- `urlbar-trending-dismissal-acknowledgment` — `browser/browser/browser.ftl` — auto-suggest (2026-11-30, string 083f87a1): unreliable finding: «tu opinión… verás» is consistent voseo; register isn't in the measured conventions and the tree mixes registers.
- `windows-10-eos-sync-tour-title-1` — `browser/browser/featureCallout.ftl` — auto-suggest (2026-11-30, string 1ee752a3): unreliable finding: «Ordenalas» is correct voseo and needs no accent; the register mix is a locale-wide preference.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/es-AR/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (2)

- `bookmarks-toolbar` — `browser/browser/browser.ftl` — raised by `accesskey`, withdrawn 2026-09-03
- `styleeditor-visibility-toggle` — `devtools/client/styleeditor.ftl` — raised by `accesskey`, withdrawn 2026-09-03

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (145)

- `policy-OverridePostUpdatePage` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-11-23
- `tab-context-move-tab-to-group` — `browser/browser/tabbrowser.ftl` — fixed 2026-11-08
- `about-pdf-features-intro` — `toolkit/toolkit/about/aboutPDF.ftl` — fixed 2026-09-28
- `tou-existing-user-spotlight-body` — `browser/browser/termsofuse.ftl` — fixed 2026-09-01
- `inactive-css-not-grid-or-flex-or-absolutely-positioned-item-fix` — `devtools/client/tooltips.ftl` — fixed 2026-09-01
- `inactive-css-not-grid-or-flex-or-absolutely-positioned-item-fix-1` — `devtools/client/tooltips.ftl` — fixed 2026-09-01
- `share-panel-missing-device` — `browser/browser/sharePanel.ftl` — fixed 2026-08-31
- `appmenu-nova-switch-device-promo` — `browser/browser/appmenu.ftl` — fixed 2026-08-27
- `genai-prompts-quiz` — `browser/browser/genai.ftl` — fixed 2026-08-27
- `link-preview-optin-message` — `browser/browser/genai.ftl` — fixed 2026-08-27
- `about-logins-breach-alert-date` — `browser/browser/aboutLogins.ftl` — fixed 2026-08-25
- `about-logins-confirm-remove-all-dialog-message2` — `browser/browser/aboutLogins.ftl` — fixed 2026-08-25
- `pocket-panel-saved-error-only-links` — `browser/browser/aboutPocket.ftl` — fixed 2026-08-25
- `pocket-panel-signup-signup-cta` — `browser/browser/aboutPocket.ftl` — fixed 2026-08-25
- `restore-page-show-tabs` — `browser/browser/aboutSessionRestore.ftl` — fixed 2026-08-25
- `crashed-include-URL-2` — `browser/browser/aboutTabCrashed.ftl` — fixed 2026-08-25
- `addon-install-error-corrupt-file` — `browser/browser/addonNotifications.ftl` — fixed 2026-08-25
- `ai-window-open-sidebar` — `browser/browser/aiFeatures.ftl` — fixed 2026-08-25
- `appmenu-homepage-controlled-changes` — `browser/browser/appMenuNotifications.ftl` — fixed 2026-08-25
- `appmenu-remote-tabs-tabsnotsyncing` — `browser/browser/appmenu.ftl` — fixed 2026-08-25
- `appmenuitem-vpn-description3` — `browser/browser/appmenu.ftl` — fixed 2026-08-25
- `appmenuitem-vpn-description5` — `browser/browser/appmenu.ftl` — fixed 2026-08-25
- `browser-tab-audio-blocked` — `browser/browser/browser.ftl` — fixed 2026-08-25
- `data-reporting-notification-button` — `browser/browser/browser.ftl` — fixed 2026-08-25
- `identity-description-insecure-login-forms` — `browser/browser/browser.ftl` — fixed 2026-08-25
- `restore-session-startup-suggestion-button` — `browser/browser/browser.ftl` — fixed 2026-08-25
- `toolbar-button-share-tab` — `browser/browser/browser.ftl` — fixed 2026-08-25
- `trustpanel-clear-cookies-description` — `browser/browser/browser.ftl` — fixed 2026-08-25
- `urlbar-tabtosearch-onboard` — `browser/browser/browser.ftl` — fixed 2026-08-25
- `contextual-manager-passwords-remove-all-message` — `browser/browser/contextual-manager.ftl` — fixed 2026-08-25
- `contextual-manager-passwords-vulnerable-password-heading-and-message` — `browser/browser/contextual-manager.ftl` — fixed 2026-08-25
- `customkeys-description` — `browser/browser/customkeys.ftl` — fixed 2026-08-25
- `bookmarks-toolbar-callout-2a-title` — `browser/browser/featureCallout.ftl` — fixed 2026-08-25
- `pin-tabs-callout-2-subtitle` — `browser/browser/featureCallout.ftl` — fixed 2026-08-25
- `taskbar-tabs-value-prop-callout-subtitle-v3` — `browser/browser/featureCallout.ftl` — fixed 2026-08-25
- `firefoxview-dont-remember-history-empty-header-2` — `browser/browser/firefoxView.ftl` — fixed 2026-08-25
- `firefoxview-syncedtabs-adddevice-description-3` — `browser/browser/firefoxView.ftl` — fixed 2026-08-25
- `genai-prompts-quiz` — `browser/browser/genai.ftl` — fixed 2026-08-25
- `link-preview-optin-message` — `browser/browser/genai.ftl` — fixed 2026-08-25
- `ipprotection-come-back-title` — `browser/browser/ipProtection.ftl` — fixed 2026-08-25
