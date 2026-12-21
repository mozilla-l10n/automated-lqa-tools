# Firefox l10n QA — es-ES

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `5a97c93e7c1b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3a1edb37dd02` |
| **Previous run** | 2026-12-14 @ `292f03ca723b` |
| **Mode** | incremental |
| **Strings reviewed this run** | 553 of 18,356 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for es-ES: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (48)

- `csp-report-only-inline-style-violation` — `dom/dom/csp.ftl` — "would block" is rendered as "debería bloquear" (should block) instead of the conditional.
    - Current: `debería bloquear`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block an inline style ({ $effectiveDirective }) from being applied because it violates the following directive: “{ $directive }”. Consider using a…`
    - Suggest: `bloquearía`
    - A Report-Only policy reports what it would block; "debería" means "should", which changes the meaning. The other Report-Only strings correctly use "bloquearía".
- `csp-report-only-inline-script-violation` — `dom/dom/csp.ftl` — "would block" is rendered as "debería bloquear" (should block) instead of the conditional.
    - Current: `debería bloquear`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block an inline script ({ $effectiveDirective }) from being executed because it violates the following directive: “{ $directive }”. Consider using…`
    - Suggest: `bloquearía`
    - The en-US says "would block" (conditional), not "should block". The sibling strings use "bloquearía".
- `csp-report-only-event-handler-violation` — `dom/dom/csp.ftl` — "would block" is rendered as "debería bloquear" (should block) instead of the conditional.
    - Current: `debería bloquear`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block an event handler ({ $effectiveDirective }) from being executed because it violates the following directive: “{ $directive }”. Consider using…`
    - Suggest: `bloquearía`
    - The en-US says "would block" (conditional), not "should block". The sibling strings use "bloquearía".
- `csp-report-only-without-reporting` — `dom/dom/csp.ftl` — A stray space breaks the directive name "report-to".
    - Current: `report -to`
    - Source: `Content-Security-Policy: This site ({ $origin }) has a Report-Only policy without a report-uri directive nor a report-to directive. CSP will not block and cannot report violations of this policy.`
    - Suggest: `report-to`
    - The directive name is report-to, as in the source.
- `csp-report-invalid-uri` — `dom/dom/csp.ftl` — Straight double quotes are used instead of the curly quotes in the source and the locale convention.
    - Current: `"{ $uri }"`
    - Source: `Content-Security-Policy: Tried to send report to invalid URI: “{ $uri }”`
    - Suggest: `“{ $uri }”`
    - The locale convention is curly double quotes, and the source uses “ ”.
- `csp-strict-dynamic-without-hash-or-nonce` — `dom/dom/csp.ftl` — Straight double quotes are used instead of curly quotes.
    - Current: `"{ $directive }"`
    - Source: `Content-Security-Policy: Keyword ‘strict-dynamic’ within “{ $directive }” with no valid nonce or hash might block all scripts from loading`
    - Suggest: `“{ $directive }”`
    - The locale convention is curly double quotes, and the source uses “ ” around the directive.
- `csp-strict-dynamic-without-hash-or-nonce` — `dom/dom/csp.ftl` — Straight double quotes surround the keyword instead of typographic quotes.
    - Current: `"strict-dynamic"`
    - Source: `Content-Security-Policy: Keyword ‘strict-dynamic’ within “{ $directive }” with no valid nonce or hash might block all scripts from loading`
    - Suggest: `‘strict-dynamic’`
    - The source uses typographic quotes ‘ ’, and the locale convention avoids straight double quotes.
- `csp-ignoring-directive-without-values` — `dom/dom/csp.ftl` — The closing quote uses the opening single-quote character.
    - Current: `‘{ $directive }‘`
    - Source: `Content-Security-Policy: Ignoring ‘{ $directive }’ since it does not contain any parameters.`
    - Suggest: `‘{ $directive }’`
    - The closing quote should be ’, as in the source.
- `dom-deprecated-document-release-capture` — `dom/dom/deprecations.ftl` — The code identifier Document.releaseCapture() has been altered to Document.releasecapture().
    - Current: `Document.releasecapture()`
    - Source: `Document.releaseCapture() is deprecated. Use Element.releasePointerCapture() instead. For more help { $url }`
    - Suggest: `Document.releaseCapture()`
    - API names are case-sensitive code identifiers and must match the en-US exactly; the lowercase 'c' names a method that does not exist.
- `csp-ignoring-source-with-strict-dynamic` — `dom/dom/csp.ftl` — The colon separating the directive from the reason is missing.
    - Current: `dentro de { $directive } se ha especificado`
    - Source: `Content-Security-Policy: Ignoring “{ $source }” within { $directive }: ‘strict-dynamic’ specified`
    - Suggest: `dentro de { $directive }: se ha especificado`
    - The en-US has 'within { $directive }: ‘strict-dynamic’ specified'. Without the colon the sentence runs together. The sibling string csp-ignoring-source-with-nonce-or-hash keeps the colon.
- `csp-hostname-might-be-keyword` — `dom/dom/csp.ftl` — A new sentence after a period starts with a lowercase letter.
    - Current: `no como palabra clave. si pretendía`
    - Source: `Content-Security-Policy: Interpreting { $hostname } as a hostname, not a keyword. If you intended this to be a keyword, use ‘{ $keyword }’ (wrapped in single quotes).`
    - Suggest: `no como palabra clave. Si pretendía`
    - In Spanish, a sentence that follows a period must start with a capital letter.
- `csp-ignoring-strict-dynamic` — `dom/dom/csp.ftl` — Straight double quotes are used where the source and the locale convention use curly quotes.
    - Current: `"{ $source }"`
    - Source: `Content-Security-Policy: Ignoring source “{ $source }” (Only supported within script-src).`
    - Suggest: `“{ $source }”`
    - The en-US uses “ ” and es-ES uses curly double quotes by convention, as the sibling CSP strings do.
- `dom-deprecated-motion-event` — `dom/dom/deprecations.ftl` — "Movimiento" is misspelled as "moviento".
    - Current: `sensor de moviento`
    - Source: `Use of the motion sensor is deprecated.`
    - Suggest: `sensor de movimiento`
    - This is a spelling error: the Spanish word for "motion" is "movimiento".
- `dom-fullscreen-denied-not-in-document` — `dom/dom/dom.ftl` — "Ya" appears twice, and "its document" is rendered as "este documento" (this document).
    - Current: `porque ya el elemento solicitante ya no está en este documento`
    - Source: `Request for fullscreen was denied because requesting element is no longer in its document.`
    - Suggest: `porque el elemento solicitante ya no está en su documento`
    - The first "ya" is a stray duplicate. The source says "its document" (the element's own document), which is "su documento", not "este documento".
- `dom-fullscreen-denied-moved-document` — `dom/dom/dom.ftl` — The translation says the element moved the document, but the source means the element moved to a different document.
    - Current: `ha movido el documento`
    - Source: `Request for fullscreen was denied because requesting element has moved document.`
    - Suggest: `ha cambiado de documento`
    - "Requesting element has moved document" means the element is now in a different document. "Ha movido el documento" says the element moved the document itself.
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — The relationship is reversed: the source means the elements that contain the document, but the translation says the elements the document contains.
    - Current: `al menos uno de los elementos que contiene el documento`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `al menos uno de los elementos que contienen el documento`
    - "The document's containing elements" are the ancestor iframes that hold the document. "Que contiene el documento" makes the document the subject, so it means the elements inside the document. The plural verb "contienen" puts the meaning back the right way round.
- `html-parser-encoding-no-decl` — `dom/dom/htmlparser.ftl` — Missing "que" in "por lo ha sido adivinada".
    - Current: `por lo ha sido adivinada`
    - Source: `The character encoding of the document was not declared, so the encoding was guessed from content. The character encoding needs to be declared in the Content-Type HTTP header, using a meta tag, or using a byte order mar…`
    - Suggest: `por lo que ha sido adivinada`
    - "por lo ha sido" is ungrammatical; the connective is "por lo que".
- `html-parser-encoding-no-decl-plain` — `dom/dom/htmlparser.ftl` — Missing "que" in "por lo ha sido adivinada".
    - Current: `por lo ha sido adivinada`
    - Source: `The character encoding of the document was not declared, so the encoding was guessed from content. The character encoding needs to be declared in the Content-Type HTTP header or using a byte order mark.`
    - Suggest: `por lo que ha sido adivinada`
    - "por lo ha sido" is ungrammatical; the connective is "por lo que".
- `html-parser-encoding-detector-reload` — `dom/dom/htmlparser.ftl` — Missing "que" in "por lo ha sido adivinada"; the source's "only late" is also lost.
    - Current: `por lo ha sido adivinada analizando el contenido`
    - Source: `The character encoding of the document was not declared, and the encoding was guessable from content only late. This caused the document to be reloaded. The character encoding needs to be declared in the Content-Type HT…`
    - Suggest: `y la codificación solo se pudo adivinar tarde a partir del contenido`
    - "por lo ha sido" is ungrammatical, and the source says the encoding could be guessed from the content only late, which is why the page reloaded.
- `html-parser-encoding-detector-reload-plain` — `dom/dom/htmlparser.ftl` — Missing "que" in "por lo ha sido adivinada"; the source's "only late" is also lost.
    - Current: `por lo ha sido adivinada analizando el contenido`
    - Source: `The character encoding of the document was not declared, and the encoding was guessable from content only late. This caused the document to be reloaded. The character encoding needs to be declared in the Content-Type HT…`
    - Suggest: `y la codificación solo se pudo adivinar tarde a partir del contenido`
    - "por lo ha sido" is ungrammatical, and the source says the encoding could be guessed from the content only late, which is why the page reloaded.
- `html-parser-error-char-ref-lacks-semicolon` — `dom/dom/htmlparser.ftl` — Gender agreement error: "terminado" should agree with the feminine "referencia".
    - Current: `Referencia a carácter no está terminado`
    - Source: `Character reference was not terminated by a semicolon.`
    - Suggest: `La referencia a carácter no está terminada`
    - "referencia" is feminine, so the participle must be "terminada".
- `html-parser-encoding-xml-decl` — `dom/dom/htmlparser.ftl` — "head part" is rendered as "parte principal" (main part), which names the wrong section of the document.
    - Current: `al comienzo de la parte principal`
    - Source: `The character encoding of an HTML document was declared using the XML declaration syntax. This is non-conforming, and declaring the encoding using a meta tag at the start of the head part is more efficient.`
    - Suggest: `al comienzo de la sección head`
    - The source means the HTML head element, not the main part of the document. The sibling strings use "sección head".
- `html-parser-error-deep-tree` — `dom/dom/htmlparser.ftl` — The preposition "a" is missing after "limitado", so the sentence is ungrammatical.
    - Current: `El árbol será limitado 513 elementos de profundidad`
    - Source: `The document tree is too deep. The tree will be flattened to be 513 elements deep.`
    - Suggest: `El árbol se limitará a 513 elementos de profundidad`
    - In Spanish, "limitar" needs "a" before the limit. Without it, "limitado 513 elementos" is ungrammatical. The en-US says the tree will be flattened to 513 elements deep.
- `html-parser-error-almost-standards-doctype-verbose` — `dom/dom/htmlparser.ftl` — The literal doctype code has a space inside it, which makes it invalid.
    - Current: `“<! DOCTYPE html>”`
    - Source: `This page is in Almost Standards Mode. Page layout may be impacted. For Standards Mode use “<!DOCTYPE html>”.`
    - Suggest: `“<!DOCTYPE html>”`
    - The en-US asks the developer to use the exact code “<!DOCTYPE html>”. With a space after `<!` the declaration is no longer valid, so the advice is wrong. Other strings in this file keep it intact.
- `html-parser-error-quirky-doctype-verbose` — `dom/dom/htmlparser.ftl` — The literal doctype code has a space inside it, which makes it invalid.
    - Current: `“<! DOCTYPE html>”`
    - Source: `This page is in Quirks Mode. Page layout may be impacted. For Standards Mode use “<!DOCTYPE html>”.`
    - Suggest: `“<!DOCTYPE html>”`
    - The en-US asks the developer to use the exact code “<!DOCTYPE html>”. With a space after `<!` the declaration is no longer valid, so the advice is wrong.
- `html-parser-error-start-tag-with-select-open` — `dom/dom/htmlparser.ftl` — The closing quote mark is an opening quote mark.
    - Current: `“select“`
    - Source: `“{ $name }” start tag with “select” open.`
    - Suggest: `“select”`
    - The quote around select should close with ” to match the opening “, as in the source.
- `html-parser-error-end-tag-seen-with-select-open` — `dom/dom/htmlparser.ftl` — The closing quote mark is an opening quote mark.
    - Current: `“select“`
    - Source: `“{ $name }” end tag with “select” open.`
    - Suggest: `“select”`
    - The quote around select should close with ” to match the opening “, as in the source.
- `html-parser-error-bad-start-tag-in-noscript-in-head` — `dom/dom/htmlparser.ftl` — Straight double quotes are used instead of the locale's curly ones.
    - Current: `"{ $name }" en "noscript" en "head"`
    - Source: `Bad start tag “{ $name }” in “noscript” in “head”.`
    - Suggest: `“{ $name }” en “noscript” en “head”`
    - The source and the locale convention use curly double quotes, and every other string in this file does too.
- `layout-image-map-poly-odd-number-of-coords` — `dom/dom/layout.ftl` — The verb is missing in the parenthetical "el formato correcto".
    - Current: `(el formato correcto "x1,y1,x2,y2 …")`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is missing the last “y” coordinate (the correct format is “x1,y1,x2,y2 …”).`
    - Suggest: `(el formato correcto es "x1,y1,x2,y2 …")`
    - The en-US reads "the correct format is …". Without "es" the parenthetical is not a grammatical sentence.
- `layout-compositor-animation-warning-transform-frame-inactive` — `dom/dom/layout.ftl` — Adds "el tamaño" (the size): the source says the frame, not its size, was not marked active.
    - Current: `el tamaño del cuadro no estaba marcado como activo`
    - Source: `Animation cannot be run on the compositor because the frame was not marked active for ‘transform’ animation`
    - Suggest: `el cuadro no estaba marcado como activo`
    - en-US: "the frame was not marked active". The translation says the frame's size was not marked active, which is a different meaning.
- `layout-compositor-animation-warning-opacity-frame-inactive` — `dom/dom/layout.ftl` — Adds "el tamaño" (the size): the source says the frame, not its size, was not marked active.
    - Current: `el tamaño del cuadro no estaba marcado como activo`
    - Source: `Animation cannot be run on the compositor because the frame was not marked active for ‘opacity’ animation`
    - Suggest: `el cuadro no estaba marcado como activo`
    - en-US: "the frame was not marked active". The translation says the frame's size was not marked active, which is a different meaning.
- `layout-compositor-animation-warning-has-rendering-observer` — `dom/dom/layout.ftl` — "ha generado observadores" means "has generated observers", not "has rendering observers".
    - Current: `el elemento ha generado observadores`
    - Source: `Animation cannot be run on the compositor because the element has rendering observers (-moz-element or SVG clipping/masking)`
    - Suggest: `el elemento tiene observadores de renderizado`
    - The en-US says the element has rendering observers (observers attached to its rendering). The translation says the element generated observers.
- `css-unknown-font-face-descriptor` — `dom/dom/layout.ftl` — There is a double space in the visible text after "desconocido".
    - Current: `Descriptor desconocido  '`
    - Source: `Unknown descriptor ‘{ $snippet }’ in @font-face rule.`
    - Suggest: `Descriptor desconocido '`
    - Two consecutive spaces appear in the message users read.
- `css-property-syntax-invalid-name` — `dom/dom/layout.ftl` — Translation copied from the 'invalid-name-start' string says the name starts with an invalid character, while the source says it merely contains one.
    - Current: `que comienza con un carácter no válido`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains a component name with an invalid character.`
    - Suggest: `con un carácter no válido`
    - en-US: 'contains a component name with an invalid character'; the target duplicates the sibling string css-property-syntax-invalid-name-start.
- `css-property-syntax-unclosed-data-type-name` — `dom/dom/layout.ftl` — 'unclosed data type name' is translated as 'unknown data type name'.
    - Current: `nombre de tipo de datos desconocido`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains an unclosed data type name.`
    - Suggest: `nombre de tipo de datos sin cerrar`
    - en-US says 'unclosed'; the target duplicates css-property-syntax-unknown-data-type-name and says 'desconocido' (unknown).
- `css-property-inherits-missing` — `dom/dom/layout.ftl` — The technical term 'inherits' is translated as 'herencia' despite the do-not-translate comment.
    - Current: `Falta el descriptor de herencia de @property.`
    - Source: `@property inherits descriptor is missing.`
    - Suggest: `Falta el descriptor inherits de @property.`
    - Developer comment: Do not translate “inherits”, it’s a technical term.
- `css-property-inherits-invalid` — `dom/dom/layout.ftl` — The technical term 'inherits' is translated as 'herencia' despite the do-not-translate comment.
    - Current: `El descriptor de herencia ‘{ $snippet }’ de @property`
    - Source: `@property inherits descriptor ‘{ $snippet }’ does not match specified syntax.`
    - Suggest: `El descriptor inherits ‘{ $snippet }’ de @property`
    - Developer comment: Do not translate “inherits”, it’s a technical term.
- `css-ruleset-ignored-bad-selector` — `dom/dom/layout.ftl` — The participle agrees with 'reglas' rather than the head noun 'Juego'; it is the ruleset that is ignored.
    - Current: `Juego de reglas ignoradas`
    - Source: `Ruleset ignored due to bad selector.`
    - Suggest: `Juego de reglas ignorado`
    - en-US 'Ruleset ignored': the whole ruleset is ignored, so the participle must agree with masculine singular 'juego'.
- `accessibility-infobar-keyboard-issue-focusable` — `devtools/shared/highlighters.ftl` — The phrase "tienen que ser poder recibir" has a stray "ser", which makes the sentence ungrammatical.
    - Current: `tienen que ser poder recibir el foco`
    - Source: `Interactive elements must be focusable.`
    - Suggest: `tienen que poder recibir el foco`
    - The en-US says "must be focusable". In Spanish, "ser" and "poder" can't be chained like this. Sibling strings use "tienen que poder recibir el foco", so that wording fits here too.
- `profile-selection-list-item` — `toolkit/toolkit/global/profileSelection.ftl` — Hyphen used as separator instead of the em dash used in the source and the locale's convention.
    - Current: `'{ $name }' - Ruta:`
    - Source: `tooltiptext: Profile: ‘{ $name }’ — Path: ‘{ $path }’`
    - Suggest: `“{ $name }” — Ruta:`
    - The en-US uses an em dash between the two fields, and the locale's established dash is the em dash; a spaced hyphen is a typographic deviation.
- `create-profile-name-invalid-character` — `toolkit/toolkit/global/createProfileWizard.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $character }"`
    - Source: `The character “{ $character }” is not allowed in profile names. Please choose a different name.`
    - Suggest: `“{ $character }”`
    - es-ES convention is curly double quotes, matching the en-US source.
- `profile-selection-rename-prompt` — `toolkit/toolkit/global/profileSelection.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $name }"`
    - Source: `Rename the profile “{ $name }” to:`
    - Suggest: `“{ $name }”`
    - es-ES convention is curly double quotes, matching the en-US source.
- `profile-selection-invalid-name-message` — `toolkit/toolkit/global/profileSelection.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $name }"`
    - Source: `The profile name “{ $name }” is not allowed.`
    - Suggest: `“{ $name }”`
    - es-ES convention is curly double quotes, matching the en-US source.
- `profile-selection-delete-message` — `toolkit/toolkit/global/profileSelection.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $path }"`
    - Source: `Deleting a profile will remove the profile from the list of available profiles and cannot be undone. You may also choose to delete the profile data files, including your settings, certificates and other user-related dat…`
    - Suggest: `“{ $path }”`
    - es-ES convention is curly double quotes, matching the en-US source.
- `site-permissions-state-blocked` — `browser/browser/sitePermissions.ftl` — State label uses feminine plural "Bloqueadas" while all sibling states are masculine singular.
    - Current: `Bloqueadas`
    - Source: `Blocked`
    - Suggest: `Bloqueado`
    - Sibling states are "Permitido", "Bloqueado temporalmente", "Permitido temporalmente"; "Bloqueadas" does not agree with the same implicit subject.
- `site-permissions-option-autoplay-block-all` — `browser/browser/sitePermissions.ftl` — Uses Latin American spelling "video" instead of peninsular "vídeo".
    - Current: `Bloquear audio y video`
    - Source: `label: Block Audio and Video`
    - Suggest: `Bloquear audio y vídeo`
    - es-ES convention requires "vídeo".
- `site-permissions-option-autoplay-allow-all` — `browser/browser/sitePermissions.ftl` — Uses Latin American spelling "video" instead of peninsular "vídeo".
    - Current: `Permitir audio y video`
    - Source: `label: Allow Audio and Video`
    - Suggest: `Permitir audio y vídeo`
    - es-ES convention requires "vídeo".
- `pipnss-not-a-ca-cert` — `security/manager/security/pipnss/pipnss.ftl` — Translation says "this is not a certificate authority" instead of "this is not a certificate authority certificate".
    - Current: `Esta no es una autoridad certificadora,`
    - Source: `This is not a certificate authority certificate, so it can’t be imported into the certificate authority list.`
    - Suggest: `Este no es un certificado de autoridad certificadora,`
    - The source refers to the certificate not being a CA certificate; the Spanish drops "certificado" and calls the item itself an authority.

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
| Files | 364 |
| Strings | 18,356 |
| Missing strings | 584 |
| Obsolete strings | 0 |
| Files absent from the locale | 1 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 0 |
| Text quoting a UI label that no longer matches | 2 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 21 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 119 |

### Completeness

**584 strings** are not translated yet, concentrated in:

- `browser/browser/aiWindow.ftl` — 147
- `browser/browser/browser.ftl` — 46
- `toolkit/toolkit/about/aboutNetworking.ftl` — 40
- `browser/browser/preferences/preferences.ftl` — 38
- `devtools/client/toolbox-options.ftl` — 28
- `dom/chrome/dom/dom.properties` — 17
- `browser/browser/newtab/onboarding.ftl` — 16
- `devtools/client/inspector.ftl` — 15
- `browser/browser/newtab/newtab.ftl` — 13
- `devtools/client/debugger.properties` — 12
- `browser/browser/browserContext.ftl` — 12
- `toolkit/toolkit/about/certviewer.ftl` — 11

**Files absent from the locale:**

- `browser/browser/windowLock.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 606, `straight-double` 170, `curly-single` 65, `guillemet` 1 | **curly-double** |
| apostrophe | `typographic` 85, `straight` 82 | _mixed_ |
| ellipsis | `char` 445 | **char** |
| dash | `em` 61, `en` 1 | **em** |
| nbsp | `total` 14, `before-punctuation` 2, `space-before-punctuation` 6 | _mixed_ |
| inverted marks | `open-question` 381, `open-exclamation` 79 | **open-question** |
| register | `informal` 6, `formal` 1452 | **formal** |

---

## 2. Systemic items (decisions, not line items)

- **typography — 119 strings** — 119 strings. These deviate from the convention the rest of the tree follows. Whether to normalize them is one decision.
    - Affected: `BlockMixedActiveContent`, `BlockMixedDisplayContent`, `BlockTopLevelDataURINavigation`, `CORSPreflightDidNotSucceed3`, `CookieLaxForced2`, `CookieOversize`, `CookieRejectedByPermissionManager`, `CookieRejectedInvalidCharName`, `FullscreenDeniedContainerNotAllowed`, `ImageMapCircleNegativeRadius`, `ImageMapCircleWrongNumberOfCoords`, `ImageMapPolyOddNumberOfCoords` …and 107 more

---

## 3. Open findings (145)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 58 |
| 3 | Degraded language (grammar, spelling, terminology) | 59 |
| 4 | Cosmetic (typography, spacing) | 28 |

### A. Functional, markup, variables & plurals

- `appmenu-homepage-controlled-changes` — `browser/browser/appMenuNotifications.ftl` — Access key `K` of `appmenu-homepage-controlled-changes` is not present in its label
    - Current: `K`
    - Source: `buttonaccesskey: K buttonlabel: Keep Changes label: Your homepage has changed. secondarybuttonaccesskey: M secondarybuttonlabel: Manage Homepage`
    - The label is “Mantener los cambios”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `appmenu-new-tab-controlled-changes` — `browser/browser/appMenuNotifications.ftl` — Access key `K` of `appmenu-new-tab-controlled-changes` is not present in its label
    - Current: `K`
    - Source: `buttonaccesskey: K buttonlabel: Keep Changes label: Your new tab has changed. secondarybuttonaccesskey: M secondarybuttonlabel: Manage New Tabs`
    - The label is “Mantener los cambios”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `appmenu-help-more-troubleshooting-info` — `browser/browser/appmenu.ftl` — Access key `T` of `appmenu-help-more-troubleshooting-info` is not present in its label
    - Current: `T`
    - Source: `accesskey: t label: More Troubleshooting Information`
    - The label is “Más información para solucionar problemas”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `picture-in-picture-hide-toggle` — `browser/browser/browser.ftl` — Access key `H` of `picture-in-picture-hide-toggle` is not present in its label
    - Current: `H`
    - Source: `accesskey: H label: Hide Picture-in-Picture Toggle`
    - The label is “Ocultar botón de Picture-in-Picture”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `downloads-cmd-always-use-system-default` — `browser/browser/downloads.ftl` — Access key `w` of `downloads-cmd-always-use-system-default` is not present in its label
    - Current: `w`
    - Source: `accesskey: w label: Always Open In System Viewer`
    - The label is “Abrir siempre en el visor del sistema”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `menu-edit-find-in-page` — `browser/browser/menubar.ftl` — Access key `F` of `menu-edit-find-in-page` is not present in its label
    - Current: `F`
    - Source: `accesskey: F label: Find in Page…`
    - The label is “Buscar en la página…”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `menu-help-more-troubleshooting-info` — `browser/browser/menubar.ftl` — Access key `T` of `menu-help-more-troubleshooting-info` is not present in its label
    - Current: `T`
    - Source: `accesskey: T label: More Troubleshooting Information`
    - The label is “Más información para solucionar problemas”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `perm-canvas-allow` — `browser/browser/permissions.ftl` — Access key `A` of `perm-canvas-allow` is not present in its label
    - Current: `A`
    - Source: `accesskey: A label: Allow`
    - The label is “Permitir”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `perm-geolocation-allow` — `browser/browser/permissions.ftl` — Access key `A` of `perm-geolocation-allow` is not present in its label
    - Current: `A`
    - Source: `accesskey: A label: Allow`
    - The label is “Permitir”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `perm-midi-allow` — `browser/browser/permissions.ftl` — Access key `A` of `perm-midi-allow` is not present in its label
    - Current: `A`
    - Source: `accesskey: A label: Allow`
    - The label is “Permitir”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `perm-serial-allow` — `browser/browser/permissions.ftl` — Access key `A` of `perm-serial-allow` is not present in its label
    - Current: `A`
    - Source: `accesskey: A label: Allow`
    - The label is “Permitir”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `perm-web-notifications-allow` — `browser/browser/permissions.ftl` — Access key `A` of `perm-web-notifications-allow` is not present in its label
    - Current: `A`
    - Source: `accesskey: A label: Allow`
    - The label is “Permitir”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `perm-xr-allow` — `browser/browser/permissions.ftl` — Access key `A` of `perm-xr-allow` is not present in its label
    - Current: `A`
    - Source: `accesskey: A label: Allow`
    - The label is “Permitir”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `forms-primary-pw-change` — `browser/browser/preferences/preferences.ftl` — Access key `P` of `forms-primary-pw-change` is not present in its label
    - Current: `P`
    - Source: `accesskey: P label: Change Primary Password…`
    - The label is “Cambiar la contraseña maestra…”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `protections-panel-content-blocking-manage-settings` — `browser/browser/protectionsPanel.ftl` — Access key `M` of `protections-panel-content-blocking-manage-settings` is not present in its label
    - Current: `M`
    - Source: `accesskey: M label: Manage protection settings`
    - The label is “Gestionar los ajustes de protección”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `bookmark-selected-tabs` — `browser/browser/tabContextMenu.ftl` — Access key `k` of `bookmark-selected-tabs` is not present in its label
    - Current: `k`
    - Source: `accesskey: B label: Bookmark Tabs…`
    - The label is “Añadir pestañas a marcadores…”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `tab-context-play-tabs` — `browser/browser/tabContextMenu.ftl` — Access key `y` of `tab-context-play-tabs` is not present in its label
    - Current: `y`
    - Source: `accesskey: y label: Play Tabs`
    - The label is “Reproducir pestañas”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `unpin-selected-tabs` — `browser/browser/tabContextMenu.ftl` — Access key `b` of `unpin-selected-tabs` is not present in its label
    - Current: `b`
    - Source: `accesskey: p label: Unpin Tabs`
    - The label is “Soltar pestañas”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `debugger-editor-unignore-lines` — `devtools/client/debugger.ftl` — Access key `u` of `debugger-editor-unignore-lines` is not present in its label
    - Current: `u`
    - Source: `accesskey: n label: Unignore lines`
    - The label is “Dejar de ignorar líneas”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `markup-context-menu-edit-as-svg` — `devtools/client/inspector.ftl` — Access key `H` of `markup-context-menu-edit-as-svg` is not present in its label
    - Current: `H`
    - Source: `accesskey: E label: Edit As SVG`
    - The label is “Editar como SVG”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `view-source-context-go-to-line` — `toolkit/toolkit/global/viewSource.ftl` — Access key `x` of `view-source-context-go-to-line` is not present in its label
    - Current: `x`
    - Source: `accesskey: L label: Go to Line…`
    - The label is “Ir a la línea…”. An access key not in the label cannot be underlined and is unreachable by keyboard.

### B. Mistranslation, reversed meaning, wrong names & brand

- `safebrowsing-reported-attack-site-message` — `browser/browser/browser.ftl` — The translation drops "Reported" and states as fact that the site is an attack site.
    - Current: `¡Este sitio es una web atacante!`
    - Source: `Reported Attack Site!`
    - Suggest: `¡Sitio atacante denunciado!`
    - The en-US says the site has been reported as an attack site; the Spanish states as fact that it attacks. The sibling strings ("sospechoso de", "identificado como") keep the reported/identified hedge.
- `taskbar-tabs-media-callout-title-v3` — `browser/browser/featureCallout.ftl` — "Keep your streaming" rendered as "sus vídeos", narrowing/changing the meaning.
    - Current: `Mantenga sus vídeos en la barra de tareas`
    - Source: `Keep your streaming in your taskbar`
    - Suggest: `Mantenga sus sitios de streaming en la barra de tareas`
    - The en-US refers to streaming (media) sites, not to the user's videos; the subtitle also refers to "sitios de medios".
- `site-rules-status-heading` — `browser/browser/ipProtection.ftl` — "Your rule" translated as "Regla personalizada" (custom rule).
    - Current: `Regla personalizada`
    - Source: `Your rule`
    - Suggest: `Su regla`
    - The source heading is "Your rule", referring to the user's rule for this site, not "custom rule".
- `refresh-profile-infobar-button` — `browser/browser/newtab/asrouter.ftl` — "Refresh { -brand-short-name }" is rendered as "Reiniciar" (restart) instead of the established "Restaurar" for profile refresh.
    - Current: `Reiniciar { -brand-short-name }…`
    - Source: `(value): Refresh { -brand-short-name }… accesskey: e`
    - Suggest: `Restaurar { -brand-short-name }…`
    - The button triggers the profile refresh (reset) feature, not a restart; "Reiniciar" tells the user the browser will simply be restarted, which is a different action. Firefox es-ES uses "Restaurar { -brand-short-name }" for Refresh.
- `permissions-exceptions-shutdown-clearing-window` — `browser/browser/preferences/permissions.ftl` — "on Shutdown" refers to closing Firefox, not shutting down the system.
    - Current: `Excepciones: Borrar el historial al apagar el sistema`
    - Source: `style: { permissions-window2.style } title: Exceptions - Clear History on Shutdown`
    - Suggest: `Excepciones: Borrar el historial al cerrar`
    - The related description string clarifies it is "when { -brand-short-name } clears history on close"; "apagar el sistema" wrongly says the operating system shuts down.
- `site-data-clear-all-prompt-text` — `browser/browser/preferences/siteDataSettings.ftl` — "datos del sitio" (singular, one site) misrenders "site data" for all sites stored by the browser.
    - Current: `todas las cookies y datos del sitio guardados`
    - Source: `Selecting ‘Clear Now’ will clear all cookies and site data stored by { -brand-short-name }. This may sign you out of websites and remove offline web content.`
    - Suggest: `todas las cookies y datos de sitios guardados`
    - The prompt clears data for every site; "del sitio" refers to a single specific site.
- `site-data-clear-all-prompt-title` — `browser/browser/preferences/siteDataSettings.ftl` — "datos del sitio" implies one site, but the action clears data for all sites.
    - Current: `datos del sitio`
    - Source: `Clear all cookies and site data`
    - Suggest: `datos de sitios`
    - "Clear all cookies and site data" covers all sites; singular definite "del sitio" narrows it to one site.
- `changes-context-menu-copy-rule2` — `devtools/client/changes.ftl` — The label "Regla para copiar" means "rule to copy" rather than the action "Copy Rule".
    - Current: `Regla para copiar`
    - Source: `accesskey: R label: Copy Rule`
    - Suggest: `Copiar regla`
    - The comment says this menu item copies the CSS rule, so it must be an action label. That also makes it match the sibling "Copiar declaración".
- `changes-copy-rule-button` — `devtools/client/changes.ftl` — Button label "Copy Rule" is rendered as a noun phrase meaning "Rule to copy" instead of an action.
    - Current: `Regla para copiar`
    - Source: `Copy Rule`
    - Suggest: `Copiar regla`
    - The en-US is an imperative command (copy the rule). "Regla para copiar" means "rule for copying" and does not describe the button's action. It is also inconsistent with "Copiar todos los cambios" and "Copiar declaración".
- `font-inspector-font-instance-label` — `devtools/client/font-inspector.ftl` — "Instance" (a named font preset) is translated as "Ejemplo" (example).
    - Current: `Ejemplo`
    - Source: `Instance`
    - Suggest: `Instancia`
    - The developer comment says an instance is a named group of predefined font settings, similar to a preset. "Ejemplo" means "example", which is a different thing.
- `markup-context-menu-edit-as-xml` — `devtools/client/inspector.ftl` — The "Edit As XML" menu item is translated as "Edit As HTML".
    - Current: `Editar como HTML`
    - Source: `accesskey: E label: Edit As XML`
    - Suggest: `Editar como XML`
    - The en-US label names XML. The Spanish says HTML, which repeats the label of the HTML item next to it, so XML nodes show the wrong format name.
- `memory-dominator-tree-state-computing` — `devtools/client/memory.ftl` — The singular "report" is translated in the plural as "informes".
    - Current: `Generando informes de dominadores…`
    - Source: `Generating dominators report…`
    - Suggest: `Generando informe de dominadores…`
    - The en-US "Generating dominators report…" refers to one report, and the -full version of this message already uses the singular "informe".
- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — "Generating aggregate report…" is translated as "Saving" rather than "Generating".
    - Current: `Guardando informe agregado…`
    - Source: `Generating aggregate report…`
    - Suggest: `Generando informe agregado…`
    - The en-US says "Generating", but the translation says "Guardando" (saving). It looks like the translation wasn't updated after the source changed.
- `memory-toolbar-view-dominators` — `devtools/client/memory.ftl` — "dominator tree" is rendered as "árbol denominador" (denominator tree) rather than "árbol dominador".
    - Current: `árbol denominador`
    - Source: `(value): Dominators title: View the dominator tree and surface the largest structures in the snapshot`
    - Suggest: `árbol dominador`
    - The en-US and the developer comment both refer to the dominator tree, and the view's own label is "Dominadores". "Denominador" means denominator, which is a different concept.
- `webconsole-commands-start-tracing-to-debugger-sidebar` — `devtools/shared/webconsole-commands.ftl` — "Debugger Sidebar" is rendered as "the debugger of the sidebar", which reverses the relationship.
    - Current: `en el depurador de la barra lateral`
    - Source: `Started tracing to Debugger Sidebar`
    - Suggest: `en la barra lateral del depurador`
    - The source refers to the debugger's sidebar, not a debugger that belongs to the sidebar.
- `browserconsole-parent-process-title` — `devtools/shared/webconsole.ftl` — Title reads as 'parent process of the browser console' instead of 'browser console of the parent process'.
    - Current: `Proceso padre de la consola del navegador`
    - Source: `Parent process Browser Console`
    - Suggest: `Consola del navegador del proceso padre`
    - The en-US means the Browser Console running in parent-process mode (pref set to "parent-process"). The translation instead names the parent process that belongs to the browser console, which is a different thing.
- `webconsole-group-csp` — `devtools/shared/webconsole.ftl` — The HTTP header name Content-Security-Policy is translated, even though the developer comment says not to translate it.
    - Current: `Advertencias de política de seguridad de contenido`
    - Source: `Content-Security-Policy warnings`
    - Suggest: `Advertencias de Content-Security-Policy`
    - The developer comment says "Content-Security-Policy" is the name of an HTTP header and must not be translated.
- `a11y-action-click-ancestor` — `dom/dom/accessible.ftl` — "Ancestor" (the container element) is rendered as "elemento anterior" (the previous element).
    - Current: `Hacer clic en el elemento anterior`
    - Source: `Click ancestor`
    - Suggest: `Hacer clic en el elemento contenedor`
    - The developer comment explains that the click is handled by a container (ancestor) element. "Anterior" means preceding or previous, which names a different element. "Contenedor" or "ascendiente" keeps the meaning.
- `a11y-role-figure` — `dom/dom/accessible.ftl` — The figure role is translated as "cantidad" (amount) rather than "figura" (illustration).
    - Current: `cantidad`
    - Source: `figure`
    - Suggest: `figura`
    - The developer comment links to the ARIA figure role, which is an illustration or diagram, not a number. "cantidad" means amount, so screen-reader users hear the wrong role.
- `csp-report-only-event-handler-violation` — `dom/dom/csp.ftl` — "would block" is rendered as "debería bloquear" (should block) instead of the conditional.
    - Current: `debería bloquear`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block an event handler ({ $effectiveDirective }) from being executed because it violates the following directive: “{ $directive }”. Consider using…`
    - Suggest: `bloquearía`
    - The en-US says "would block" (conditional), not "should block". The sibling strings use "bloquearía".
- `csp-report-only-inline-script-violation` — `dom/dom/csp.ftl` — "would block" is rendered as "debería bloquear" (should block) instead of the conditional.
    - Current: `debería bloquear`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block an inline script ({ $effectiveDirective }) from being executed because it violates the following directive: “{ $directive }”. Consider using…`
    - Suggest: `bloquearía`
    - The en-US says "would block" (conditional), not "should block". The sibling strings use "bloquearía".
- `csp-report-only-inline-style-violation` — `dom/dom/csp.ftl` — "would block" is rendered as "debería bloquear" (should block) instead of the conditional.
    - Current: `debería bloquear`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block an inline style ({ $effectiveDirective }) from being applied because it violates the following directive: “{ $directive }”. Consider using a…`
    - Suggest: `bloquearía`
    - A Report-Only policy reports what it would block; "debería" means "should", which changes the meaning. The other Report-Only strings correctly use "bloquearía".
- `dom-deprecated-document-release-capture` — `dom/dom/deprecations.ftl` — The code identifier Document.releaseCapture() has been altered to Document.releasecapture().
    - Current: `Document.releasecapture()`
    - Source: `Document.releaseCapture() is deprecated. Use Element.releasePointerCapture() instead. For more help { $url }`
    - Suggest: `Document.releaseCapture()`
    - API names are case-sensitive code identifiers and must match the en-US exactly; the lowercase 'c' names a method that does not exist.
- `dom-slow-addon-script-dialog-message` — `dom/dom/dialogs.ftl` — 'Unresponsive' is rendered as 'responds slowly' instead of 'stops responding'.
    - Current: `responda con lentitud`
    - Source: `A script from the extension “{ $extensionName }” is running on this page, and making { -brand-short-name } unresponsive.  It may be busy, or it may have stopped responding permanently. You can stop the script now, or yo…`
    - Suggest: `deje de responder`
    - The en-US says the script is making the browser unresponsive, which is a hang. 'Responda con lentitud' means it is only slow, which understates the problem. The dialog title correctly says 'sin respuesta'.
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — The relationship is reversed: the source means the elements that contain the document, but the translation says the elements the document contains.
    - Current: `al menos uno de los elementos que contiene el documento`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `al menos uno de los elementos que contienen el documento`
    - "The document's containing elements" are the ancestor iframes that hold the document. "Que contiene el documento" makes the document the subject, so it means the elements inside the document. The plural verb "contienen" puts the meaning back the right way round.
- `dom-fullscreen-denied-moved-document` — `dom/dom/dom.ftl` — The translation says the element moved the document, but the source means the element moved to a different document.
    - Current: `ha movido el documento`
    - Source: `Request for fullscreen was denied because requesting element has moved document.`
    - Suggest: `ha cambiado de documento`
    - "Requesting element has moved document" means the element is now in a different document. "Ha movido el documento" says the element moved the document itself.
- `html-parser-encoding-xml-decl` — `dom/dom/htmlparser.ftl` — "head part" is rendered as "parte principal" (main part), which names the wrong section of the document.
    - Current: `al comienzo de la parte principal`
    - Source: `The character encoding of an HTML document was declared using the XML declaration syntax. This is non-conforming, and declaring the encoding using a meta tag at the start of the head part is more efficient.`
    - Suggest: `al comienzo de la sección head`
    - The source means the HTML head element, not the main part of the document. The sibling strings use "sección head".
- `html-parser-error-almost-standards-doctype-verbose` — `dom/dom/htmlparser.ftl` — The literal doctype code has a space inside it, which makes it invalid.
    - Current: `“<! DOCTYPE html>”`
    - Source: `This page is in Almost Standards Mode. Page layout may be impacted. For Standards Mode use “<!DOCTYPE html>”.`
    - Suggest: `“<!DOCTYPE html>”`
    - The en-US asks the developer to use the exact code “<!DOCTYPE html>”. With a space after `<!` the declaration is no longer valid, so the advice is wrong. Other strings in this file keep it intact.
- `html-parser-error-quirky-doctype-verbose` — `dom/dom/htmlparser.ftl` — The literal doctype code has a space inside it, which makes it invalid.
    - Current: `“<! DOCTYPE html>”`
    - Source: `This page is in Quirks Mode. Page layout may be impacted. For Standards Mode use “<!DOCTYPE html>”.`
    - Suggest: `“<!DOCTYPE html>”`
    - The en-US asks the developer to use the exact code “<!DOCTYPE html>”. With a space after `<!` the declaration is no longer valid, so the advice is wrong.
- `css-property-syntax-invalid-name` — `dom/dom/layout.ftl` — Translation copied from the 'invalid-name-start' string says the name starts with an invalid character, while the source says it merely contains one.
    - Current: `que comienza con un carácter no válido`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains a component name with an invalid character.`
    - Suggest: `con un carácter no válido`
    - en-US: 'contains a component name with an invalid character'; the target duplicates the sibling string css-property-syntax-invalid-name-start.
- `css-property-syntax-unclosed-data-type-name` — `dom/dom/layout.ftl` — 'unclosed data type name' is translated as 'unknown data type name'.
    - Current: `nombre de tipo de datos desconocido`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains an unclosed data type name.`
    - Suggest: `nombre de tipo de datos sin cerrar`
    - en-US says 'unclosed'; the target duplicates css-property-syntax-unknown-data-type-name and says 'desconocido' (unknown).
- `layout-compositor-animation-warning-has-rendering-observer` — `dom/dom/layout.ftl` — "ha generado observadores" means "has generated observers", not "has rendering observers".
    - Current: `el elemento ha generado observadores`
    - Source: `Animation cannot be run on the compositor because the element has rendering observers (-moz-element or SVG clipping/masking)`
    - Suggest: `el elemento tiene observadores de renderizado`
    - The en-US says the element has rendering observers (observers attached to its rendering). The translation says the element generated observers.
- `layout-compositor-animation-warning-opacity-frame-inactive` — `dom/dom/layout.ftl` — Adds "el tamaño" (the size): the source says the frame, not its size, was not marked active.
    - Current: `el tamaño del cuadro no estaba marcado como activo`
    - Source: `Animation cannot be run on the compositor because the frame was not marked active for ‘opacity’ animation`
    - Suggest: `el cuadro no estaba marcado como activo`
    - en-US: "the frame was not marked active". The translation says the frame's size was not marked active, which is a different meaning.
- `layout-compositor-animation-warning-transform-frame-inactive` — `dom/dom/layout.ftl` — Adds "el tamaño" (the size): the source says the frame, not its size, was not marked active.
    - Current: `el tamaño del cuadro no estaba marcado como activo`
    - Source: `Animation cannot be run on the compositor because the frame was not marked active for ‘transform’ animation`
    - Suggest: `el cuadro no estaba marcado como activo`
    - en-US: "the frame was not marked active". The translation says the frame's size was not marked active, which is a different meaning.
- `dom-manifest-id-is-invalid` — `dom/dom/manifest.ftl` — "The id member" is rendered as "the id of the member" instead of "the member called id".
    - Current: `El id del miembro`
    - Source: `The id member did not resolve to a valid URL.`
    - Suggest: `El miembro id`
    - In the en-US, "id" is the name of the manifest member. "El id del miembro" means "the member's id", which is a different thing.
- `dom-manifest-id-not-same-origin` — `dom/dom/manifest.ftl` — "The id member" is rendered as "the id of the member" instead of "the member called id".
    - Current: `El id del miembro`
    - Source: `The id member must have the same origin as the start_url member.`
    - Suggest: `El miembro id`
    - In the en-US, "id" is the member's name, just as start_url is in the same sentence. The translation instead talks about a member's id.
- `pipnss-not-a-ca-cert` — `security/manager/security/pipnss/pipnss.ftl` — Translation says "this is not a certificate authority" instead of "this is not a certificate authority certificate".
    - Current: `Esta no es una autoridad certificadora,`
    - Source: `This is not a certificate authority certificate, so it can’t be imported into the certificate authority list.`
    - Suggest: `Este no es un certificado de autoridad certificadora,`
    - The source refers to the certificate not being a CA certificate; the Spanish drops "certificado" and calls the item itself an authority.
- `pdfjs-digital-signature-properties-timestamp` — `toolkit/toolkit/pdfviewer/viewer.ftl` — "Timestamp" translated as "Fecha" (date), losing the time component.
    - Current: `Fecha: { $dateObj }`
    - Source: `Timestamp: { $dateObj }`
    - Suggest: `Marca de tiempo: { $dateObj }`
    - The source label is "Timestamp", which includes the signing time, not just the date.

### C. Grammar, agreement & spelling

- `about-logins-confirm-delete-all-sync-dialog-title` — `browser/browser/aboutLogins.ftl` — The singular variant uses the plural noun "contraseñas".
    - Current: `[one] ¿Eliminar { $count } contraseñas?`
    - Source: `{$count ->} [one] Delete { $count } password? [other] Delete { $count } passwords?`
    - Suggest: `[one] ¿Eliminar { $count } contraseña?`
    - The en-US [one] variant says "password" (singular). The Spanish copies the plural, so the title reads "1 contraseñas".
- `smart-window-model-section-v2` — `browser/browser/aiFeatures.ftl` — The participle does not agree in gender with a mixed-gender subject.
    - Current: `Los chats y las acciones son impulsadas por modelos.`
    - Source: `description: Models are what power chats and actions. label: Model`
    - Suggest: `Los chats y las acciones son impulsados por modelos.`
    - A subject that coordinates a masculine noun (chats) and a feminine noun (acciones) takes masculine plural agreement in Spanish.
- `downloads-state-completed` — `browser/browser/downloads.ftl` — The status 'Completada' is feminine, but the other download states shown in the same place are masculine.
    - Current: `Completada`
    - Source: `Completed`
    - Suggest: `Completado`
    - The download states shown together are 'Fallido', 'Pausado', 'Cancelado' and 'Bloqueado por el Control parental', all masculine. 'Completada' is the only feminine one, so the gender of the status labels is inconsistent.
- `jump-list-task-new-window` — `browser/browser/jumpLists.ftl` — Typo: "navegado" should be "navegador".
    - Current: `Abrir una ventana nueva del navegado.`
    - Source: `description: Open a new browser window. label: Open new window`
    - Suggest: `Abrir una ventana nueva del navegador.`
    - en-US "browser window". The final letter is missing, so "navegado" ("navigated") appears where "navegador" ("browser") is meant. The same file spells it correctly in jump-list-task-new-tab.
- `launch-on-login-autostart-infobar-message` — `browser/browser/newtab/asrouter.ftl` — Incorrect verb mood/agreement: "se inicia cuando usted inicie sesión" mixes indicative and subjunctive.
    - Current: `Ahora { -brand-short-name } se inicia cuando usted inicie sesión en Windows.`
    - Source: `{ -brand-short-name } now starts up when you sign in to Windows. You can always change this later in settings.`
    - Suggest: `Ahora { -brand-short-name } se inicia cuando inicia sesión en Windows.`
    - The en-US states a present habitual fact ("starts up when you sign in"); the Spanish subjunctive "inicie" after the indicative main clause is ungrammatical in this context.
- `security-technical-encrypted-description` — `browser/browser/pageInfo.ftl` — The tenses do not match: present subjunctive "lea" is used alongside past "viajó".
    - Current: `improbable que nadie lea esta página mientras viajó`
    - Source: `Encryption makes it difficult for unauthorized people to view information traveling between computers. It is therefore unlikely that anyone read this page as it traveled across the network.`
    - Suggest: `improbable que nadie haya leído esta página mientras viajaba`
    - The en-US "anyone read this page as it traveled" refers to the past. "lea" (present) does not fit with "viajó" (past), so the sentence is ungrammatical.
- `security-technical-weak-cipher` — `browser/browser/pageInfo.ftl` — The adjective has the wrong gender: "privado" should agree with the feminine noun "conexión".
    - Current: `no es privado`
    - Source: `Your connection to this website uses weak encryption and is not private. Other people can view your information or modify the website’s behavior.`
    - Suggest: `no es privada`
    - The subject is "Su conexión", which is feminine, so the adjective must be "privada".
- `perm-fullscreen-prompt-canceled` — `browser/browser/permissions.ftl` — The phrase "entrar en DOM a pantalla completa" garbles the term "DOM fullscreen".
    - Current: `antes de entrar en DOM a pantalla completa`
    - Source: `Canceled pending permission requests: permission requests should not be issued before entering DOM fullscreen.`
    - Suggest: `antes de entrar en pantalla completa DOM`
    - The source means entering DOM fullscreen mode. The Spanish wording reads as entering "the DOM" in fullscreen. It also doesn't match the sibling string perm-fullscreen-exited, which uses "pantalla completa DOM".
- `containers-sites-card-header` — `browser/browser/preferences/preferences.ftl` — Typo: "Elia" instead of "Elija".
    - Current: `Elia un contenedor para un sitio`
    - Source: `description: Choose a container for a site and { -brand-short-name } will use it every time the site opens. label: Site-specific containers`
    - Suggest: `Elija un contenedor para un sitio`
    - "Choose a container" should be "Elija un contenedor"; "Elia" is not a Spanish word.
- `passports-no-passports-stored-message` — `browser/browser/preferences/preferences.ftl` — State description rendered as a past-tense event instead of a status.
    - Current: `No se añadieron pasaportes`
    - Source: `label: No passports added`
    - Suggest: `No hay pasaportes añadidos`
    - en-US "No passports added" is an empty-state status message; the preterite "No se añadieron" reports a past action rather than the current absence of stored passports.
- `site-permissions-option-autoplay-allow-all` — `browser/browser/sitePermissions.ftl` — Uses Latin American spelling "video" instead of peninsular "vídeo".
    - Current: `Permitir audio y video`
    - Source: `label: Allow Audio and Video`
    - Suggest: `Permitir audio y vídeo`
    - es-ES convention requires "vídeo".
- `site-permissions-option-autoplay-block-all` — `browser/browser/sitePermissions.ftl` — Uses Latin American spelling "video" instead of peninsular "vídeo".
    - Current: `Bloquear audio y video`
    - Source: `label: Block Audio and Video`
    - Suggest: `Bloquear audio y vídeo`
    - es-ES convention requires "vídeo".
- `site-permissions-state-blocked` — `browser/browser/sitePermissions.ftl` — State label uses feminine plural "Bloqueadas" while all sibling states are masculine singular.
    - Current: `Bloqueadas`
    - Source: `Blocked`
    - Suggest: `Bloqueado`
    - Sibling states are "Permitido", "Bloqueado temporalmente", "Permitido temporalmente"; "Bloqueadas" does not agree with the same implicit subject.
- `context-safe-mode` — `browser/installer/custom.ftl` — The label keeps the English word order and capitalisation ("{ $BrandShortName } Modo Seguro").
    - Current: `{ $BrandShortName } Modo Seguro`
    - Source: `(value): { $BrandShortName } Safe Mode accesskey: S`
    - Suggest: `Modo seguro de { $BrandShortName }`
    - Spanish needs the possessive construction here, as in the sibling string "Opciones de { $BrandShortName }". Spanish also does not capitalise common nouns this way: the policy string uses "modo seguro".
- `reg-app-desc` — `browser/installer/custom.ftl` — Spelling error: "usario" instead of "usuario".
    - Current: `interfaz de usario`
    - Source: `{ $BrandShortName } delivers safe, easy web browsing. A familiar user interface, enhanced security features including protection from online identity theft, and integrated search let you get the most out of the web.`
    - Suggest: `interfaz de usuario`
    - "User interface" is "interfaz de usuario" in Spanish; "usario" is a typo.
- `mui-text-startmenu-subtitle` — `browser/installer/mui.ftl` — Stray preposition: "accesos de directos" should be "accesos directos".
    - Current: `accesos de directos`
    - Source: `Choose a Start Menu folder for the { $BrandFullNameDA } shortcuts.`
    - Suggest: `accesos directos`
    - The Spanish term for 'shortcuts' is "accesos directos"; the extra "de" is ungrammatical, and the neighbouring string mui-innertext-startmenu-top correctly uses "accesos directos".
- `nsis-unregistering` — `browser/installer/override.ftl` — "Deregistrando" is not a Spanish word; the reversal prefix in Spanish is "des-".
    - Current: `Deregistrando:`
    - Source: `Unregistering:{   }`
    - Suggest: `Desregistrando:`
    - en-US "Unregistering" is the reverse of "Registrando". Spanish forms that reverse with the prefix "des-" (desregistrar), not "de-". So "Deregistrando" is a misspelling.
- `debugger-editor-jump-to-generated-location` — `devtools/client/debugger.ftl` — The adjective "generado" should be feminine to agree with "ubicación".
    - Current: `la ubicación generado`
    - Source: `accesskey: m label: Jump to generated location`
    - Suggest: `la ubicación generada`
    - "Ubicación" is a feminine noun, so the adjective has to be feminine too. The companion string correctly uses "la ubicación original".
- `memory-toolbar-record-call-stacks-tooltip` — `devtools/client/memory.ftl` — A stray "cuando" makes the phrase "pero solo cuando con esos objetos" ungrammatical.
    - Current: `pero solo cuando con esos objetos`
    - Source: `title: Toggle the recording of the call stack of when an object was allocated. Subsequent snapshots will be able to group and label objects by call stacks, but only with those objects created after toggling this option.…`
    - Suggest: `pero solo con esos objetos`
    - The source says "but only with those objects created after toggling this option". "cuando con" is a leftover word that breaks the sentence.
- `accessibility-infobar-keyboard-issue-focusable` — `devtools/shared/highlighters.ftl` — The phrase "tienen que ser poder recibir" has a stray "ser", which makes the sentence ungrammatical.
    - Current: `tienen que ser poder recibir el foco`
    - Source: `Interactive elements must be focusable.`
    - Suggest: `tienen que poder recibir el foco`
    - The en-US says "must be focusable". In Spanish, "ser" and "poder" can't be chained like this. Sibling strings use "tienen que poder recibir el foco", so that wording fits here too.
- `webconsole-commands-start-tracing-to-profiler` — `devtools/shared/webconsole-commands.ftl` — The preposition "hacia" is wrongly written with an accent as "hacía", which is a form of the verb "hacer".
    - Current: `hacía el analizador`
    - Source: `Started tracing to the Profiler. The traces will be displayed in the profiler on stop.`
    - Suggest: `hacia el analizador`
    - "Hacía" is the imperfect of "hacer". The preposition meaning "towards" is "hacia", with no accent.
- `webconsole-confirm-dialog-getter-label` — `devtools/shared/webconsole.ftl` — "propriedades" is misspelled; Spanish uses "propiedades".
    - Current: `propriedades`
    - Source: `Invoke getter <span data-l10n-name="getter-name">{ $getterName }</span> to retrieve the property list?`
    - Suggest: `propiedades`
    - "Propriedades" is the Portuguese/Italian-like form; the correct Spanish word is "propiedades".
- `webconsole-navigated` — `devtools/shared/webconsole.ftl` — "Navega a" is present tense (and reads like an informal command) where the source is a past-tense log line saying the page has moved to a new URL.
    - Current: `Navega a { $url }`
    - Source: `Navigated to { $url }`
    - Suggest: `Navegado a { $url }`
    - The developer comment says this is shown after the inspected page has moved to a new location. "Navega a" means "navigates to", or "navigate to" as an informal command, which doesn't match the past-tense "Navigated to".
- `csp-hostname-might-be-keyword` — `dom/dom/csp.ftl` — A new sentence after a period starts with a lowercase letter.
    - Current: `no como palabra clave. si pretendía`
    - Source: `Content-Security-Policy: Interpreting { $hostname } as a hostname, not a keyword. If you intended this to be a keyword, use ‘{ $keyword }’ (wrapped in single quotes).`
    - Suggest: `no como palabra clave. Si pretendía`
    - In Spanish, a sentence that follows a period must start with a capital letter.
- `dom-deprecated-motion-event` — `dom/dom/deprecations.ftl` — "Movimiento" is misspelled as "moviento".
    - Current: `sensor de moviento`
    - Source: `Use of the motion sensor is deprecated.`
    - Suggest: `sensor de movimiento`
    - This is a spelling error: the Spanish word for "motion" is "movimiento".
- `dom-fullscreen-denied-not-in-document` — `dom/dom/dom.ftl` — "Ya" appears twice, and "its document" is rendered as "este documento" (this document).
    - Current: `porque ya el elemento solicitante ya no está en este documento`
    - Source: `Request for fullscreen was denied because requesting element is no longer in its document.`
    - Suggest: `porque el elemento solicitante ya no está en su documento`
    - The first "ya" is a stray duplicate. The source says "its document" (the element's own document), which is "su documento", not "este documento".
- `dom-svg-reference-chain-length-exceeded` — `dom/dom/dom.ftl` — Wrong preposition: the chain is abandoned 'at' (en) the element, not 'al' (to the) element.
    - Current: `ha sido abandonada al elemento`
    - Source: `An SVG <{ $tagName }> reference chain which is too long was abandoned at the element with ID “{ $id }”.`
    - Suggest: `se ha abandonado en el elemento`
    - 'Abandonada al elemento' is ungrammatical in Spanish when the meaning is the place where the chain was abandoned ('at the element').
- `html-parser-encoding-detector-reload` — `dom/dom/htmlparser.ftl` — Missing "que" in "por lo ha sido adivinada"; the source's "only late" is also lost.
    - Current: `por lo ha sido adivinada analizando el contenido`
    - Source: `The character encoding of the document was not declared, and the encoding was guessable from content only late. This caused the document to be reloaded. The character encoding needs to be declared in the Content-Type HT…`
    - Suggest: `y la codificación solo se pudo adivinar tarde a partir del contenido`
    - "por lo ha sido" is ungrammatical, and the source says the encoding could be guessed from the content only late, which is why the page reloaded.
- `html-parser-encoding-detector-reload-plain` — `dom/dom/htmlparser.ftl` — Missing "que" in "por lo ha sido adivinada"; the source's "only late" is also lost.
    - Current: `por lo ha sido adivinada analizando el contenido`
    - Source: `The character encoding of the document was not declared, and the encoding was guessable from content only late. This caused the document to be reloaded. The character encoding needs to be declared in the Content-Type HT…`
    - Suggest: `y la codificación solo se pudo adivinar tarde a partir del contenido`
    - "por lo ha sido" is ungrammatical, and the source says the encoding could be guessed from the content only late, which is why the page reloaded.
- `html-parser-encoding-no-decl` — `dom/dom/htmlparser.ftl` — Missing "que" in "por lo ha sido adivinada".
    - Current: `por lo ha sido adivinada`
    - Source: `The character encoding of the document was not declared, so the encoding was guessed from content. The character encoding needs to be declared in the Content-Type HTTP header, using a meta tag, or using a byte order mar…`
    - Suggest: `por lo que ha sido adivinada`
    - "por lo ha sido" is ungrammatical; the connective is "por lo que".
- `html-parser-encoding-no-decl-plain` — `dom/dom/htmlparser.ftl` — Missing "que" in "por lo ha sido adivinada".
    - Current: `por lo ha sido adivinada`
    - Source: `The character encoding of the document was not declared, so the encoding was guessed from content. The character encoding needs to be declared in the Content-Type HTTP header or using a byte order mark.`
    - Suggest: `por lo que ha sido adivinada`
    - "por lo ha sido" is ungrammatical; the connective is "por lo que".
- `html-parser-error-char-ref-lacks-semicolon` — `dom/dom/htmlparser.ftl` — Gender agreement error: "terminado" should agree with the feminine "referencia".
    - Current: `Referencia a carácter no está terminado`
    - Source: `Character reference was not terminated by a semicolon.`
    - Suggest: `La referencia a carácter no está terminada`
    - "referencia" is feminine, so the participle must be "terminada".
- `html-parser-error-deep-tree` — `dom/dom/htmlparser.ftl` — The preposition "a" is missing after "limitado", so the sentence is ungrammatical.
    - Current: `El árbol será limitado 513 elementos de profundidad`
    - Source: `The document tree is too deep. The tree will be flattened to be 513 elements deep.`
    - Suggest: `El árbol se limitará a 513 elementos de profundidad`
    - In Spanish, "limitar" needs "a" before the limit. Without it, "limitado 513 elementos" is ungrammatical. The en-US says the tree will be flattened to 513 elements deep.
- `css-ruleset-ignored-bad-selector` — `dom/dom/layout.ftl` — The participle agrees with 'reglas' rather than the head noun 'Juego'; it is the ruleset that is ignored.
    - Current: `Juego de reglas ignoradas`
    - Source: `Ruleset ignored due to bad selector.`
    - Suggest: `Juego de reglas ignorado`
    - en-US 'Ruleset ignored': the whole ruleset is ignored, so the participle must agree with masculine singular 'juego'.
- `layout-image-map-poly-odd-number-of-coords` — `dom/dom/layout.ftl` — The verb is missing in the parenthetical "el formato correcto".
    - Current: `(el formato correcto "x1,y1,x2,y2 …")`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is missing the last “y” coordinate (the correct format is “x1,y1,x2,y2 …”).`
    - Suggest: `(el formato correcto es "x1,y1,x2,y2 …")`
    - The en-US reads "the correct format is …". Without "es" the parenthetical is not a grammatical sentence.

### D. Terminology, register & consistency

- `ai-smart-form-fill-review-description` — `browser/browser/aiWindow.ftl` — Uses informal tú ("Edita o elimina") where the locale uses formal usted.
    - Current: `Edita o elimina las sugerencias incorrectas.`
    - Source: `{$count ->} [one] We found suggestions for { $count } field. Edit or delete anything that’s not correct. [other] We found suggestions for { $count } fields. Edit or delete anything that’s not correct.`
    - Suggest: `Edite o elimine las sugerencias incorrectas.`
    - The locale convention is formal register, and the surrounding strings in the same feature use usted ("Abra o seleccione").
- `backup-service-error-corrupt-file` — `browser/browser/backupSettings.ftl` — backup — "respaldo" (backup-service-error-corrupt-file) vs "copia de seguridad" (rest of backupSettings.ftl).
    - Source: `heading: This file isn’t working message: There was a problem with your backup file. Choose a different file and try again.`
- `desktop-to-mobile-subtitle` — `browser/browser/newtab/onboarding.ftl` — `desktop-to-mobile-subtitle` quotes “Sincronizar con móvil” but the string it names, `sync-to-mobile-button-label`, reads “Sincronización con el móvil”
    - Current: `Escanee el código QR para descargar { -brand-product-name } para dispositivos móviles. Una vez instalado, seleccione “Sincronizar con móvil” para acceder a las contraseñas, marcadores y más sobre la marcha.`
    - Source: `Scan the QR code to download { -brand-product-name } for mobile. Once installed, select “Sync to mobile” to access your passwords, bookmarks, and more on the go.`
    - Suggest: `Sincronización con el móvil`
    - In the source this string quotes “Sync to mobile”, which is exactly the value of `sync-to-mobile-button-label` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `connection-proxy-socks-remote-dns` — `browser/browser/preferences/connection.ftl` — SOCKS DNS — connection-proxy-socks-remote-dns "Proxy DNS al usar SOCKS v4" vs -socks4-remote-dns "DNS proxy usando SOCKS v5".
    - Source: `accesskey: D label: Proxy DNS when using SOCKS v5`
    - Suggest: `-socks4-remote-dns`
- `backup-multi-profile-warning-message` — `browser/browser/preferences/preferences.ftl` — `backup-multi-profile-warning-message` quotes “Hacer copia de seguridad ahora” but the string it names, `settings-data-backup-trigger-button`, reads “Hacer ahora copia de seguridad”
    - Current: `message: Para garantizar que este cambio sea incluido en sus copias de seguridad, abra cada perfil y seleccione “Hacer copia de seguridad ahora” en Ajustes.`
    - Source: `message: To make sure this change is included in your backups, open each profile and choose “Backup now” in Settings.`
    - Suggest: `Hacer ahora copia de seguridad`
    - In the source this string quotes “Backup now”, which is exactly the value of `settings-data-backup-trigger-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `containers-new-tab-check2` — `browser/browser/preferences/preferences.ftl` — Label uses informal "Selecciona" while the description in the same string uses formal address.
    - Current: `Selecciona un contenedor para cada pestaña nueva`
    - Source: `accesskey: S description: This will open the containers menu every time you press the open new tab button. label: Select a container for each new tab`
    - Suggest: `Seleccione un contenedor para cada pestaña nueva`
    - The locale convention is formal (usted); the accompanying description uses "presione", so the informal imperative is inconsistent within the same string.
- `forms-primary-pw-on-2` — `browser/browser/preferences/preferences.ftl` — "Primary password" translated as "contraseña maestra" instead of the current term "contraseña principal".
    - Current: `La contraseña maestra está <strong>ACTIVADA</strong>`
    - Source: `Primary password is <strong>ON</strong>`
    - Suggest: `La contraseña principal está <strong>ACTIVADA</strong>`
    - Mozilla renamed "master password" to "primary password"; es-ES uses "contraseña principal" for "primary password", so this reintroduces the deprecated term.
- `tracking-protection-icon-active` — `browser/browser/siteProtections.ftl` — "entre sitios" vs "sitios cruzados" (tracking-protection-icon-active and prefs). Unify to entre sitios.
    - Source: `Blocking social media trackers, cross-site tracking cookies, and fingerprinters.`
- `un-refresh-page-explanation` — `browser/installer/custom.ftl` — "Refresh" rendered as "reparación" (repair), which doesn't match the "Restaurar" button on the same page.
    - Current: `una reparación puede ayudar`
    - Source: `If you’re having problems with { $BrandShortName }, a refresh can help.  This will restore the default settings and remove add-ons. Start fresh for optimal performance.`
    - Suggest: `una restauración puede ayudar`
    - The refresh feature resets settings and removes add-ons. It is not a repair. The button on the same page says "Restaurar { $BrandShortName }", so the explanation should use the same term.
- `un-refresh-page-title` — `browser/installer/custom.ftl` — Title uses the calque "Refrescar" while the button on the same page says "Restaurar".
    - Current: `¿Refrescar { $BrandShortName } en su lugar?`
    - Source: `Refresh { $BrandShortName } Instead?`
    - Suggest: `¿Restaurar { $BrandShortName } en su lugar?`
    - The same feature has three names on one page (Refrescar / reparación / Restaurar). The title should match the action button.
- `warn-min-supported-cpu-msg` — `browser/installer/custom.ftl` — Button referred to as "OK" instead of the localized "Aceptar".
    - Current: `Pulse el botón OK`
    - Source: `Sorry, { $BrandShortName } can’t be installed. This version of { $BrandShortName } requires a processor with { $MinSupportedCPU } support. Please click the OK button for additional information.`
    - Suggest: `Pulse el botón Aceptar`
    - The Windows es-ES button is "Aceptar", and other installer strings already use it.
- `warn-min-supported-osver-cpu-msg` — `browser/installer/custom.ftl` — Button referred to as "OK" instead of the localized "Aceptar".
    - Current: `Pulse el botón OK`
    - Source: `Sorry, { $BrandShortName } can’t be installed. This version of { $BrandShortName } requires { $MinSupportedVer } or newer and a processor with { $MinSupportedCPU } support. Please click the OK button for additional info…`
    - Suggest: `Pulse el botón Aceptar`
    - The Windows es-ES button is "Aceptar", and other installer strings already use it.
- `warn-min-supported-osver-msg` — `browser/installer/custom.ftl` — Button referred to as "OK" instead of the localized "Aceptar".
    - Current: `Pulse el botón OK`
    - Source: `Sorry, { $BrandShortName } can’t be installed. This version of { $BrandShortName } requires { $MinSupportedVer } or newer. Please click the OK button for additional information.`
    - Suggest: `Pulse el botón Aceptar`
    - The Windows es-ES button is "Aceptar", and other installer strings (warn-write-access, warn-disk-space) already say "Pulse Aceptar".
- `manifest-empty-intro2` — `devtools/client/application.ftl` — manifest — "Manifesto" (manifest-view-header, manifest-loading, etc.) vs "Manifiesto" (manifest-empty-intro2) → Manifiesto.
    - Source: `No web app manifest detected`
    - Suggest: `Manifiesto.`
- `manifest-view-header` — `devtools/client/application.ftl` — manifest — "Manifesto" (manifest-view-header, manifest-loading, etc.) vs "Manifiesto" (manifest-empty-intro2) → Manifiesto.
    - Source: `App Manifest`
    - Suggest: `Manifiesto.`
- `network-request-list-set-override` — `devtools/client/netmonitor.ftl` — “Network Override” is translated as “anulación de red” here but as “sustitución de red” in the paired Remove item of the same menu.
    - Current: `Establecer anulación de red`
    - Source: `accesskey: O label: Set Network Override`
    - Suggest: `Establecer sustitución de red`
    - Both items appear in the same context menu and refer to the same feature, which replaces a network response with a local file. “Anulación” means cancellation, which misdescribes the feature. “Sustitución”, already used in network-request-list-remove-override, is the accurate term.
- `toolbox-meatball-menu-dock-bottom-label` — `devtools/client/toolbox.ftl` — Dock — "Fijar" (toolbox-meatball-menu-dock-bottom-label) vs "Anclar" (left/right).
    - Source: `Dock to Bottom`
- `css-property-inherits-invalid` — `dom/dom/layout.ftl` — The technical term 'inherits' is translated as 'herencia' despite the do-not-translate comment.
    - Current: `El descriptor de herencia ‘{ $snippet }’ de @property`
    - Source: `@property inherits descriptor ‘{ $snippet }’ does not match specified syntax.`
    - Suggest: `El descriptor inherits ‘{ $snippet }’ de @property`
    - Developer comment: Do not translate “inherits”, it’s a technical term.
- `css-property-inherits-missing` — `dom/dom/layout.ftl` — The technical term 'inherits' is translated as 'herencia' despite the do-not-translate comment.
    - Current: `Falta el descriptor de herencia de @property.`
    - Source: `@property inherits descriptor is missing.`
    - Suggest: `Falta el descriptor inherits de @property.`
    - Developer comment: Do not translate “inherits”, it’s a technical term.
- `certificate-viewer-subject-name` — `toolkit/toolkit/about/certviewer.ftl` — Subject (cert) — "asunto" (certificate-viewer-subject-name/-key-id) vs "sujeto" (-subject-alt-names).
    - Source: `Subject Name`
    - Suggest: `-key-id`
- `primary-password-prompt-message` — `toolkit/toolkit/passwordmgr/passwordmgr.ftl` — Primary Password — contraseña maestra (in failed-pp-change, incorrect-pp, primary-password-, remove-primary-password, primary-password-prompt-message) vs contraseña principal (settings-pp-erased-ok, settings-pp-not-wanted). Unify to contraseña principal.
    - Current: `contraseña maestra`
    - Source: `Please enter your Primary Password.`
- `failed-pp-change` — `toolkit/toolkit/preferences/preferences.ftl` — Primary Password — contraseña maestra (in failed-pp-change, incorrect-pp, primary-password-, remove-primary-password, primary-password-prompt-message) vs contraseña principal (settings-pp-erased-ok, settings-pp-not-wanted). Unify to contraseña principal.
    - Current: `contraseña maestra`
    - Source: `Unable to change Primary Password.`
- `incorrect-pp` — `toolkit/toolkit/preferences/preferences.ftl` — Primary Password — contraseña maestra (in failed-pp-change, incorrect-pp, primary-password-, remove-primary-password, primary-password-prompt-message) vs contraseña principal (settings-pp-erased-ok, settings-pp-not-wanted). Unify to contraseña principal.
    - Current: `contraseña maestra`
    - Source: `You did not enter the correct current Primary Password. Please try again.`

### E. Typography, punctuation & spacing

- `site-data-clear-all-prompt-text` — `browser/browser/preferences/siteDataSettings.ftl` — Straight single quotes used around the button name instead of the locale's curly quotes.
    - Current: `'Limpiar ahora'`
    - Source: `Selecting ‘Clear Now’ will clear all cookies and site data stored by { -brand-short-name }. This may sign you out of websites and remove offline web content.`
    - Suggest: `“Limpiar ahora”`
    - The en-US uses typographic quotes and es-ES convention is curly double quotes; straight ASCII apostrophes deviate from it.
- `animation-inspector-css-animation-name` — `devtools/client/animation-inspector.ftl` — A double space and a hyphen are used where the source and the locale convention use a spaced em dash.
    - Current: `{ $name }  - Animación CSS`
    - Source: `{ $name } — CSS Animation`
    - Suggest: `{ $name } — Animación CSS`
    - The en-US uses "—", and es-ES conventionally uses the em dash. The double space shows up in the visible text.
- `animation-inspector-css-transition-name` — `devtools/client/animation-inspector.ftl` — A double space and a hyphen are used where the source and the locale convention use a spaced em dash.
    - Current: `{ $name }  - Transición CSS`
    - Source: `{ $name } — CSS Transition`
    - Suggest: `{ $name } — Transición CSS`
    - The en-US uses "—", and es-ES conventionally uses the em dash. The double space shows up in the visible text.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used where the source and the locale convention use an em dash.
    - Current: `{ $name } - Animación de script`
    - Source: `{ $name } — Script Animation`
    - Suggest: `{ $name } — Animación de script`
    - The en-US uses "—", and es-ES conventionally uses the em dash.
- `markup-context-menu-copy-attribute-value` — `devtools/client/inspector.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $value }"`
    - Source: `accesskey: V label: Copy Attribute Value “{ $value }”`
    - Suggest: `“{ $value }”`
    - en-US uses curly quotes and the es-ES convention is curly-double quotes.
- `markup-context-menu-edit-attribute` — `devtools/client/inspector.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $name }"`
    - Source: `accesskey: E label: Edit Attribute “{ $name }”`
    - Suggest: `“{ $name }”`
    - en-US uses curly quotes and the es-ES convention is curly-double quotes.
- `markup-context-menu-remove-attribute` — `devtools/client/inspector.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $name }"`
    - Source: `accesskey: R label: Remove Attribute “{ $name }”`
    - Suggest: `“{ $name }”`
    - en-US uses curly quotes and the es-ES convention is curly-double quotes.
- `webconsole-timer-already-exists` — `devtools/shared/webconsole.ftl` — Straight double quotes where the locale uses curly double quotes.
    - Current: `"{ $name }"`
    - Source: `Timer “{ $name }” already exists.`
    - Suggest: `“{ $name }”`
    - The locale convention is curly double quotes, and the source and the sibling counter message use “ ”.
- `webconsole-timer-doesnt-exist` — `devtools/shared/webconsole.ftl` — Straight double quotes where the locale uses curly double quotes.
    - Current: `"{ $name }"`
    - Source: `Timer “{ $name }” doesn’t exist.`
    - Suggest: `“{ $name }”`
    - The locale convention is curly double quotes, and the source and the sibling counter message use “ ”.
- `csp-ignoring-directive-without-values` — `dom/dom/csp.ftl` — The closing quote uses the opening single-quote character.
    - Current: `‘{ $directive }‘`
    - Source: `Content-Security-Policy: Ignoring ‘{ $directive }’ since it does not contain any parameters.`
    - Suggest: `‘{ $directive }’`
    - The closing quote should be ’, as in the source.
- `csp-ignoring-source-with-strict-dynamic` — `dom/dom/csp.ftl` — The colon separating the directive from the reason is missing.
    - Current: `dentro de { $directive } se ha especificado`
    - Source: `Content-Security-Policy: Ignoring “{ $source }” within { $directive }: ‘strict-dynamic’ specified`
    - Suggest: `dentro de { $directive }: se ha especificado`
    - The en-US has 'within { $directive }: ‘strict-dynamic’ specified'. Without the colon the sentence runs together. The sibling string csp-ignoring-source-with-nonce-or-hash keeps the colon.
- `csp-ignoring-strict-dynamic` — `dom/dom/csp.ftl` — Straight double quotes are used where the source and the locale convention use curly quotes.
    - Current: `"{ $source }"`
    - Source: `Content-Security-Policy: Ignoring source “{ $source }” (Only supported within script-src).`
    - Suggest: `“{ $source }”`
    - The en-US uses “ ” and es-ES uses curly double quotes by convention, as the sibling CSP strings do.
- `csp-report-invalid-uri` — `dom/dom/csp.ftl` — Straight double quotes are used instead of the curly quotes in the source and the locale convention.
    - Current: `"{ $uri }"`
    - Source: `Content-Security-Policy: Tried to send report to invalid URI: “{ $uri }”`
    - Suggest: `“{ $uri }”`
    - The locale convention is curly double quotes, and the source uses “ ”.
- `csp-report-only-without-reporting` — `dom/dom/csp.ftl` — A stray space breaks the directive name "report-to".
    - Current: `report -to`
    - Source: `Content-Security-Policy: This site ({ $origin }) has a Report-Only policy without a report-uri directive nor a report-to directive. CSP will not block and cannot report violations of this policy.`
    - Suggest: `report-to`
    - The directive name is report-to, as in the source.
- `csp-strict-dynamic-without-hash-or-nonce` — `dom/dom/csp.ftl` — Straight double quotes are used instead of curly quotes.
    - Current: `"{ $directive }"`
    - Source: `Content-Security-Policy: Keyword ‘strict-dynamic’ within “{ $directive }” with no valid nonce or hash might block all scripts from loading`
    - Suggest: `“{ $directive }”`
    - The locale convention is curly double quotes, and the source uses “ ” around the directive.
- `csp-strict-dynamic-without-hash-or-nonce` — `dom/dom/csp.ftl` — Straight double quotes surround the keyword instead of typographic quotes.
    - Current: `"strict-dynamic"`
    - Source: `Content-Security-Policy: Keyword ‘strict-dynamic’ within “{ $directive }” with no valid nonce or hash might block all scripts from loading`
    - Suggest: `‘strict-dynamic’`
    - The source uses typographic quotes ‘ ’, and the locale convention avoids straight double quotes.
- `dom-deprecated-capture-events` — `dom/dom/deprecations.ftl` — There are two spaces between 'visite' and the URL.
    - Current: `visite  { $url }`
    - Source: `Use of captureEvents() is deprecated. To upgrade your code, use the DOM 2 addEventListener() method. For more help { $url }`
    - Suggest: `visite { $url }`
    - The double space sits inside the text users read, so it shows in the console message.
- `dom-deprecated-release-events` — `dom/dom/deprecations.ftl` — There are two spaces between 'visite' and the URL.
    - Current: `visite  { $url }`
    - Source: `Use of releaseEvents() is deprecated. To upgrade your code, use the DOM 2 removeEventListener() method. For more help { $url }`
    - Suggest: `visite { $url }`
    - The double space sits inside the text users read, so it shows in the console message.
- `html-parser-error-bad-start-tag-in-noscript-in-head` — `dom/dom/htmlparser.ftl` — Straight double quotes are used instead of the locale's curly ones.
    - Current: `"{ $name }" en "noscript" en "head"`
    - Source: `Bad start tag “{ $name }” in “noscript” in “head”.`
    - Suggest: `“{ $name }” en “noscript” en “head”`
    - The source and the locale convention use curly double quotes, and every other string in this file does too.
- `html-parser-error-end-tag-seen-with-select-open` — `dom/dom/htmlparser.ftl` — The closing quote mark is an opening quote mark.
    - Current: `“select“`
    - Source: `“{ $name }” end tag with “select” open.`
    - Suggest: `“select”`
    - The quote around select should close with ” to match the opening “, as in the source.
- `html-parser-error-start-tag-with-select-open` — `dom/dom/htmlparser.ftl` — The closing quote mark is an opening quote mark.
    - Current: `“select“`
    - Source: `“{ $name }” start tag with “select” open.`
    - Suggest: `“select”`
    - The quote around select should close with ” to match the opening “, as in the source.
- `css-unknown-font-face-descriptor` — `dom/dom/layout.ftl` — There is a double space in the visible text after "desconocido".
    - Current: `Descriptor desconocido  '`
    - Source: `Unknown descriptor ‘{ $snippet }’ in @font-face rule.`
    - Suggest: `Descriptor desconocido '`
    - Two consecutive spaces appear in the message users read.
- `create-profile-name-invalid-character` — `toolkit/toolkit/global/createProfileWizard.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $character }"`
    - Source: `The character “{ $character }” is not allowed in profile names. Please choose a different name.`
    - Suggest: `“{ $character }”`
    - es-ES convention is curly double quotes, matching the en-US source.
- `profile-selection-delete-message` — `toolkit/toolkit/global/profileSelection.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $path }"`
    - Source: `Deleting a profile will remove the profile from the list of available profiles and cannot be undone. You may also choose to delete the profile data files, including your settings, certificates and other user-related dat…`
    - Suggest: `“{ $path }”`
    - es-ES convention is curly double quotes, matching the en-US source.
- `profile-selection-invalid-name-message` — `toolkit/toolkit/global/profileSelection.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $name }"`
    - Source: `The profile name “{ $name }” is not allowed.`
    - Suggest: `“{ $name }”`
    - es-ES convention is curly double quotes, matching the en-US source.
- `profile-selection-list-item` — `toolkit/toolkit/global/profileSelection.ftl` — Hyphen used as separator instead of the em dash used in the source and the locale's convention.
    - Current: `'{ $name }' - Ruta:`
    - Source: `tooltiptext: Profile: ‘{ $name }’ — Path: ‘{ $path }’`
    - Suggest: `“{ $name }” — Ruta:`
    - The en-US uses an em dash between the two fields, and the locale's established dash is the em dash; a spaced hyphen is a typographic deviation.
- `profile-selection-rename-prompt` — `toolkit/toolkit/global/profileSelection.ftl` — Straight double quotes used instead of the locale's curly double quotes.
    - Current: `"{ $name }"`
    - Source: `Rename the profile “{ $name }” to:`
    - Suggest: `“{ $name }”`
    - es-ES convention is curly double quotes, matching the en-US source.
- `neterror-short-desc-proxy-resolve-failure` — `toolkit/toolkit/neterror/netError.ftl` — There are two spaces between "vuelva" and "a" in the text users see.
    - Current: `vuelva  a intentarlo`
    - Source: `The proxy server you have configured could not be found. Please check your proxy settings and try again.`
    - Suggest: `vuelva a intentarlo`
    - The extra space between two words is visible to users. The same phrase in the other strings uses a single space.

---

## 4. Appendix

### Dismissed by hand (0)

_Nothing dismissed._

_One line each in `locales/es-ES/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (0)

_Nothing closed by the fixer._

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/es-ES/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (2)

- `bookmarks-toolbar` — `browser/browser/browser.ftl` — raised by `accesskey`, withdrawn 2026-09-03
- `styleeditor-visibility-toggle` — `devtools/client/styleeditor.ftl` — raised by `accesskey`, withdrawn 2026-09-03

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (116)

- `policy-OverridePostUpdatePage` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-11-23
- `UseOfCaptureEventsWarning` — `dom/chrome/dom/dom.properties` — fixed 2026-11-23
- `UseOfReleaseEventsWarning` — `dom/chrome/dom/dom.properties` — fixed 2026-11-23
- `neterror-net-offline` — `toolkit/toolkit/neterror/netError.ftl` — fixed 2026-09-14
- `manifest-loading` — `devtools/client/application.ftl` — fixed 2026-09-03
- `about-logins-error-message-duplicate-login-with-link` — `browser/browser/aboutLogins.ftl` — fixed 2026-08-24
- `about-logins-export-password-os-auth-dialog-message-macosx` — `browser/browser/aboutLogins.ftl` — fixed 2026-08-24
- `restore-page-error-title` — `browser/browser/aboutSessionRestore.ftl` — fixed 2026-08-24
- `welcome-back-page-info-link` — `browser/browser/aboutSessionRestore.ftl` — fixed 2026-08-24
- `addon-install-error-not-signed` — `browser/browser/addonNotifications.ftl` — fixed 2026-08-24
- `ai-window-memories-section` — `browser/browser/aiFeatures.ftl` — fixed 2026-08-24
- `ai-window-open-sidebar` — `browser/browser/aiFeatures.ftl` — fixed 2026-08-24
- `contextual-manager-passwords-username-tooltip` — `browser/browser/contextual-manager.ftl` — fixed 2026-08-24
- `taskbar-tabs-value-prop-callout-subtitle` — `browser/browser/featureCallout.ftl` — fixed 2026-08-24
- `vertical-tabs-callout-2-subtitle` — `browser/browser/featureCallout.ftl` — fixed 2026-08-24
- `annotations-make-default-pdf-handler-title` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-08-24
- `etp-strict-exceptions-infobar-message` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-08-24
- `spotlight-peace-mind-body` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-08-24
- `newtab-privacy-modal-paragraph-2` — `browser/browser/newtab/newtab.ftl` — fixed 2026-08-24
- `newtab-toast-thumbs-up-or-down2` — `browser/browser/newtab/newtab.ftl` — fixed 2026-08-24
- `newtab-wallpaper-celestial-river` — `browser/browser/newtab/newtab.ftl` — fixed 2026-08-24
- `mr2022-onboarding-colorway-description-visionary` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-08-24
- `onboarding-new-tabs-subtitle` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-08-24
- `onboarding-new-user-time-based-survey-title` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-08-24
- `onboarding-refresh-gratitude-subtitle` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-08-24
- `general-meta-tags` — `browser/browser/pageInfo.ftl` — fixed 2026-08-24
- `app-manager-handle-file` — `browser/browser/preferences/applicationManager.ftl` — fixed 2026-08-24
- `app-manager-handle-protocol` — `browser/browser/preferences/applicationManager.ftl` — fixed 2026-08-24
- `connection-proxy-noproxy-localhost-desc-2` — `browser/browser/preferences/connection.ftl` — fixed 2026-08-24
- `fxa-qrcode-pair-step2-signin` — `browser/browser/preferences/fxaPairDevice.ftl` — fixed 2026-08-24
- `permissions-site-notification-disable-desc` — `browser/browser/preferences/permissions.ftl` — fixed 2026-08-24
- `info-known-breaches-found` — `browser/browser/protections.ftl` — fixed 2026-08-24
- `recently-closed-window-panel-tooltip` — `browser/browser/recentlyClosed.ftl` — fixed 2026-08-24
- `report-broken-site-panel-reason-account2` — `browser/browser/reportBrokenSite.ftl` — fixed 2026-08-24
- `protections-blocking-tracking-content` — `browser/browser/siteProtections.ftl` — fixed 2026-08-24
- `protections-not-blocking-cross-site-tracking-cookies` — `browser/browser/siteProtections.ftl` — fixed 2026-08-24
- `webrtc-allow-share-screen-with-file` — `browser/browser/webrtcIndicator.ftl` — fixed 2026-08-24
- `manifest-loading` — `devtools/client/application.ftl` — fixed 2026-08-24
- `options-show-user-agent-shadow-dom-label` — `devtools/client/toolbox-options.ftl` — fixed 2026-08-24
- `inactive-css-no-width-height` — `devtools/client/tooltips.ftl` — fixed 2026-08-24
