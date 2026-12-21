# Firefox l10n QA — fy-NL

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `5a97c93e7c1b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3a1edb37dd02` |
| **Previous run** | 2026-12-14 @ `292f03ca723b` |
| **Mode** | incremental |
| **Strings reviewed this run** | 739 of 18,920 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for fy-NL: [Firefox for Android](android.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (71)

- `smartwindow-tasks-page-empty-description` — `browser/browser/aiWindow.ftl` — `smartwindow-tasks-page-empty-description` uses a straight apostrophe
    - Current: `Meitsje in taak oan om prizen of ynhâld op siden dy't jo kieze te folgjen. Jo krije in melding as { -smart-window-brand-name } in oerienkomst fynt.`
    - Source: `Create a task to track prices or content on pages you choose. You’ll get notified when { -smart-window-brand-name } finds a match.`
    - The tree uses ’ 1922 times against 1 straight.
- `csp-report-only-event-handler-violation` — `dom/dom/csp.ftl` — This report-only message says the event handler was blocked, when the source says it would be blocked.
    - Current: `hawwe de útfiering fan in barrens-handler ({ $effectiveDirective }) blokkearre`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block an event handler ({ $effectiveDirective }) from being executed because it violates the following directive: “{ $directive }”. Consider using…`
    - Suggest: `soene de útfiering fan in barrens-handler ({ $effectiveDirective }) blokkearje`
    - The en-US says 'would block'. Report-only policies don't block anything, and the sibling report-only strings use 'soene … blokkearje'.
- `csp-report-only-wasm-eval-violation` — `dom/dom/csp.ftl` — This report-only message says WebAssembly was blocked, when the source says it would be blocked.
    - Current: `hawwe it útfieren fan WebAssembly ({ $effectiveDirective }) blokkearre`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block WebAssembly ({ $effectiveDirective }) from being executed because it violates the following directive: “{ $directive }” (Missing 'wasm-unsafe…`
    - Suggest: `soene it útfieren fan WebAssembly ({ $effectiveDirective }) blokkearje`
    - The en-US says 'would block'. Report-only policies don't actually block anything.
- `csp-report-only-eval-violation` — `dom/dom/csp.ftl` — 'soene' is followed by the participle 'blokkearre' instead of the infinitive.
    - Current: `soene it útfieren fan in JavaScript-eval ({ $effectiveDirective }) blokkearre`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a JavaScript eval ({ $effectiveDirective }) from being executed because it violates the following directive: “{ $directive }” (Missing 'unsaf…`
    - Suggest: `soene it útfieren fan in JavaScript-eval ({ $effectiveDirective }) blokkearje`
    - After 'soene' Frisian needs the infinitive 'blokkearje', as in the other report-only strings.
- `csp-script-violation` — `dom/dom/csp.ftl` — 'executed' is rendered as 'applied' ('tapassen').
    - Current: `it tapassen fan in script`
    - Source: `Content-Security-Policy: The page’s settings blocked a script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `de útfiering fan in script`
    - The en-US says the script was blocked 'from being executed'. 'tapassen' (apply) is the verb used for styles, and the report-only sibling correctly uses 'útfiering'.
- `csp-worker-violation` — `dom/dom/csp.ftl` — 'executed' is rendered as 'applied' ('tapassen').
    - Current: `it tapassen fan in worker-script`
    - Source: `Content-Security-Policy: The page’s settings blocked a worker script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `de útfiering fan in worker-script`
    - The en-US says 'from being executed'. The report-only sibling correctly uses 'útfiering'.
- `csp-report-uri-parse-error` — `dom/dom/csp.ftl` — Wrong verb form 'ferwurkjet' after 'Koe … net', and 'report URI' is reversed to 'URI-rapport' (URI report).
    - Current: `Koe URI-rapport net ferwurkjet`
    - Source: `Content-Security-Policy: couldn’t parse report URI: { $uri }`
    - Suggest: `Koe rapport-URI net ferwurkje`
    - After a modal verb Frisian needs the infinitive 'ferwurkje'. The source term is 'report URI', not 'URI report'.
- `csp-block-all-mixed-content` — `dom/dom/csp.ftl` — 'Blocking' is translated as 'ignored' ('negearre').
    - Current: `wurdt negearre`
    - Source: `Content-Security-Policy: Blocking insecure request ‘{ $url }’.`
    - Suggest: `wurdt blokkearre`
    - The en-US says the insecure request is being blocked. 'negearre' means ignored.
- `csp-report-only-without-reporting` — `dom/dom/csp.ftl` — The CSP keyword 'report-uri' is partly translated as 'rapport-uri'.
    - Current: `rapport-uri-ynstruksje`
    - Source: `Content-Security-Policy: This site ({ $origin }) has a Report-Only policy without a report-uri directive nor a report-to directive. CSP will not block and cannot report violations of this policy.`
    - Suggest: `report-uri-ynstruksje`
    - 'report-uri' is a literal directive name and must stay as is. The same sentence leaves 'report-to' untranslated.
- `csp-ignoring-invalid-report-group` — `dom/dom/csp.ftl` — The CSP keyword 'report-to' is translated as 'Rapportearjen oan'.
    - Current: `Rapportearjen oan-ynstruksjegroep`
    - Source: `Content-Security-Policy: Ignoring report-to directive group ‘{ $group }’ with invalid token ‘{ $character }’.`
    - Suggest: `report-to-ynstruksjegroep`
    - 'report-to' is a literal directive name and must not be translated.
- `dom-deprecated-moz-unlock-orientation` — `dom/dom/deprecations.ftl` — The code identifier mozUnlockOrientation() is altered to mozUnLockOrientation().
    - Current: `mozUnLockOrientation()`
    - Source: `mozUnlockOrientation() is deprecated. Use orientation.unlock() instead.`
    - Suggest: `mozUnlockOrientation()`
    - The en-US names the method mozUnlockOrientation(). The capital L names a method that does not exist, which misleads developers.
- `dom-compat-hack-ckeditor4` — `dom/dom/deprecations.ftl` — 'komptabiliteit' is misspelled.
    - Current: `komptabiliteit`
    - Source: `Altered iframe load event timing for compatibility with CKEditor 4’s browser detection`
    - Suggest: `kompatibiliteit`
    - The Frisian word for compatibility is 'kompatibiliteit'.
- `dom-compat-hack-gwt-rich-text-area` — `dom/dom/deprecations.ftl` — 'komptabiliteit' is misspelled.
    - Current: `komptabiliteit`
    - Source: `Altered iframe load event timing for compatibility with GWT RichTextArea’s browser detection`
    - Suggest: `kompatibiliteit`
    - The Frisian word for compatibility is 'kompatibiliteit'.
- `csp-invalid-sandbox-flag` — `dom/dom/csp.ftl` — The English verb 'parse' is left in, while the rest of the file uses 'ferwurkje'.
    - Current: `net parse`
    - Source: `Content-Security-Policy: Couldn’t parse invalid sandbox flag ‘{ $flag }’`
    - Suggest: `net ferwurkje`
    - The other 'Couldn't parse' strings in csp.ftl are rendered 'Koe … net ferwurkje'. 'parse' is not a Frisian verb.
- `csp-ignored-because-of-directive` — `dom/dom/csp.ftl` — 'directive' is left in English, while the file translates it as 'ynstruksje'.
    - Current: `de directive fan`
    - Source: `Content-Security-Policy: Ignoring ‘{ $ignored }’ because of ‘{ $directive }’ directive.`
    - Suggest: `de ynstruksje fan`
    - Other csp.ftl strings render 'directive' as 'ynstruksje' (e.g. 'Sandbox-ynstruksje', '-ynstruksje ûntfongen').
- `dom-compat-hack-old-ze` — `dom/dom/deprecations.ftl` — Misspelling of 'kompatibiliteit' as 'komptabiliteit'.
    - Current: `komptabiliteit`
    - Source: `Altered iframe load event timing for compatibility with an old version of the ZE rich text editor`
    - Suggest: `kompatibiliteit`
    - 'Compatibility' is 'kompatibiliteit' (as used in the Synology string); 'komptabiliteit' is a typo.
- `dom-compat-hack-old-ze` — `dom/dom/deprecations.ftl` — 'eiketekstbewurker' appears to be a typo for 'riketekstbewurker' (rich text editor).
    - Current: `ZE-eiketekstbewurker`
    - Source: `Altered iframe load event timing for compatibility with an old version of the ZE rich text editor`
    - Suggest: `ZE-riketekstbewurker`
    - The source says 'rich text editor'. 'rich' is 'ryk/rike' in Frisian, and 'eike' looks like 'rike' with the first letter missing.
- `dom-fullscreen-denied-disabled` — `dom/dom/dom.ftl` — API name misspelled as 'Fullscreean'.
    - Current: `Fullscreean-API`
    - Source: `Request for fullscreen was denied because Fullscreen API is disabled by user preference.`
    - Suggest: `Fullscreen-API`
    - The source refers to the Fullscreen API. 'Fullscreean' is a typo.
- `dom-fullscreen-denied-not-input-driven` — `dom/dom/dom.ftl` — Wrong API identifier: Element.mozRequestFullScreen() instead of Element.requestFullscreen().
    - Current: `Element.mozRequestFullScreen()`
    - Source: `Request for fullscreen was denied because Element.requestFullscreen() was not called from inside a short running user-generated event handler.`
    - Suggest: `Element.requestFullscreen()`
    - The developer comment says not to translate 'Element.requestFullscreen()'. The translation swaps in a different, deprecated method name, so developers get the wrong information.
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — 'containing elements' is rendered as just 'elements of the document', which loses the meaning of the elements that contain it.
    - Current: `ien fan de eleminten fan it dokumint`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `ien fan de befetsjende eleminten fan it dokumint`
    - The source refers to the document's containing (ancestor/container) elements, not to any element in the document.
- `dom-fullscreen-denied-not-html-svg-or-mathml` — `dom/dom/dom.ftl` — "HTML element" is translated as "HTML document".
    - Current: `HTML-dokumint`
    - Source: `Request for fullscreen was denied because requesting element is not <svg>, <math>, or an HTML element.`
    - Suggest: `HTML-elemint`
    - The source says the requesting element is not an HTML element. The translation says HTML document, which changes the meaning.
- `dom-fullscreen-exit-window-focus` — `dom/dom/dom.ftl` — The infinitive is used where the past participle is needed.
    - Current: `Folslein skerm ferlitte,`
    - Source: `Exited fullscreen because a window was focused.`
    - Suggest: `Folslein skerm ferlitten,`
    - "Exited" needs the past participle "ferlitten", as the sibling string dom-fullscreen-element-removed uses.
- `html-parser-encoding-speculation-fail-meta` — `dom/dom/htmlparser.ftl` — "first child of head" is rendered as "first level under the parent document".
    - Current: `it earste nivo ûnder it boppelizzende dokumint`
    - Source: `The start of the document was reparsed, because there were non-ASCII characters before the meta tag that declared the encoding. The meta should be the first child of head without non-ASCII comments before.`
    - Suggest: `it earste ûnderlizzende elemint fan head`
    - The source refers to the head element of the same document, not to a parent document. The translation points to the wrong place.
- `html-parser-encoding-meta-user-defined` — `dom/dom/htmlparser.ftl` — "komptabiliteit" (accounting) is used instead of "kompatibiliteit" (compatibility).
    - Current: `komptabiliteit`
    - Source: `A meta tag was used to declare the character encoding as x-user-defined. This was interpreted as a windows-1252 declaration instead for compatibility with intentionally mis-encoded legacy fonts. This site should migrate…`
    - Suggest: `kompatibiliteit`
    - The source says "compatibility". "Komptabiliteit" means bookkeeping.
- `html-parser-error-premature-end-of-comment` — `dom/dom/htmlparser.ftl` — The noun "Gebrûk" is used where the imperative verb is needed.
    - Current: `Gebrûk ‘-->’`
    - Source: `Premature end of comment. Use “-->” to end a comment properly.`
    - Suggest: `Brûk ‘-->’`
    - "Use" here is an instruction. The Frisian imperative is "Brûk"; "gebrûk" is the noun "use".
- `html-parser-error-equals-sign-before-attribute-name` — `dom/dom/htmlparser.ftl` — Typo: 'attibútnamme' is missing an 'r'.
    - Current: `attibútnamme`
    - Source: `Saw “=” when expecting an attribute name. Probable cause: Attribute name missing.`
    - Suggest: `attribútnamme`
    - The word is spelled 'attribútnamme' elsewhere in the same string and throughout the file.
- `html-parser-error-lt-in-attribute-name` — `dom/dom/htmlparser.ftl` — Stray space before the full stop.
    - Current: `attribútnamme .`
    - Source: `“<” in attribute name. Probable cause: “>” missing immediately before.`
    - Suggest: `attribútnamme.`
    - A space before a sentence-ending full stop is a typographic error.
- `html-parser-error-unquoted-attribute-quote` — `dom/dom/htmlparser.ftl` — 'Attributes running together' is mistranslated as 'attributes working at the same time'.
    - Current: `attributen wurkje tagelyk`
    - Source: `Quote in an unquoted attribute value. Probable causes: Attributes running together or a URL query string in an unquoted attribute value.`
    - Suggest: `attributen rinne yn inoar oer`
    - The English means two attributes run into each other with no separator. 'wurkje tagelyk' means 'work at the same time', which is wrong in this parser error context.
- `html-parser-error-unquoted-attribute-equals` — `dom/dom/htmlparser.ftl` — 'Attributes running together' is mistranslated as 'attributes working at the same time'.
    - Current: `attributen wurkje tagelyk`
    - Source: `“=” in an unquoted attribute value. Probable causes: Attributes running together or a URL query string in an unquoted attribute value.`
    - Suggest: `attributen rinne yn inoar oer`
    - The English means two attributes run into each other with no separator. 'wurkje tagelyk' means 'work at the same time'.
- `html-parser-error-eof-after-lt` — `dom/dom/htmlparser.ftl` — There is a double space before the quoted ‘<’.
    - Current: `nei  ‘<’`
    - Source: `End of file after “<”.`
    - Suggest: `nei ‘<’`
    - Users can see the doubled space in the error message.
- `html-parser-error-duplicate-attribute` — `dom/dom/htmlparser.ftl` — "Duplicate" was translated as the verb 'to duplicate', so the error reads as an instruction.
    - Current: `Attribút duplisearje.`
    - Source: `Duplicate attribute.`
    - Suggest: `Dûbel attribút.`
    - The en-US error reports that an attribute appears twice. "Attribút duplisearje" means 'duplicate the attribute', which is an imperative.
- `html-parser-error-nested-comment` — `dom/dom/htmlparser.ftl` — This string uses curly double quotes instead of the locale's curly single quotes.
    - Current: `“<!--”`
    - Source: `Saw “<!--” within a comment. Probable cause: Nested comment (not allowed).`
    - Suggest: `‘<!--’`
    - The locale convention is curly-single quotes, and every other string in this file uses ‘…’.
- `html-parser-error-almost-standards-doctype-verbose` — `dom/dom/htmlparser.ftl` — "standertdmodus" is misspelled.
    - Current: `standertdmodus`
    - Source: `This page is in Almost Standards Mode. Page layout may be impacted. For Standards Mode use “<!DOCTYPE html>”.`
    - Suggest: `standertmodus`
    - The word has a stray 'd'. The same sentence spells it 'standertmodus' later on.
- `html-parser-error-start-select-where-end-select-expected` — `dom/dom/htmlparser.ftl` — The interrogative "wêr" is used where the relative form "wêr't" is needed, and the clause has no verb.
    - Current: `wêr eintag ferwachte`
    - Source: `“select” start tag where end tag expected.`
    - Suggest: `wêr't in eintag ferwachte waard`
    - In Frisian, a relative clause introduced by 'where' takes "wêr't".
- `html-parser-error-heading-when-heading-open` — `dom/dom/htmlparser.ftl` — The ordinary English word "Heading" was left untranslated.
    - Current: `Heading kin gjin bern wêze fan in oare heading.`
    - Source: `Heading cannot be a child of another heading.`
    - Suggest: `In kop kin gjin bern wêze fan in oare kop.`
    - In the source, "heading" is plain prose, not a quoted keyword or tag name. The rest of the file translates such terms (begjintag, elemint, sel).
- `html-parser-error-start-tag-in-table-body` — `dom/dom/htmlparser.ftl` — "begjint" (begins) is used instead of "begjintag" (start tag).
    - Current: `-begjint yn`
    - Source: `“{ $name }” start tag in table body.`
    - Suggest: `-begjintag yn`
    - The source says "start tag". The Frisian word is truncated to "begjint", which means "begins".
- `layout-image-map-circle-negative-radius` — `dom/dom/layout.ftl` — Dutch spelling "attribuut" instead of Frisian "attribút".
    - Current: `attribuut`
    - Source: `The “coords” attribute of the <area shape="circle"> tag has a negative radius.`
    - Suggest: `attribút`
    - The Frisian spelling is "attribút", which the same file uses in layout-image-map-rect-bounds-error.
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — Dutch spelling "attribuut" instead of Frisian "attribút".
    - Current: `attribuut`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `attribút`
    - The Frisian spelling is "attribút", which the same file uses elsewhere.
- `layout-image-map-poly-odd-number-of-coords` — `dom/dom/layout.ftl` — Dutch spelling "attribuut" instead of Frisian "attribút".
    - Current: `attribuut`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is missing the last “y” coordinate (the correct format is “x1,y1,x2,y2 …”).`
    - Suggest: `attribút`
    - The Frisian spelling is "attribút", which the same file uses elsewhere.
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — Wrong article: "yndieling" takes "de", not "it".
    - Current: `net yn it ‘x1`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `net yn de ‘x1`
    - "yndieling" is a common-gender noun, so the article "it" is ungrammatical.
- `layout-image-map-circle-wrong-number-of-coords` — `dom/dom/layout.ftl` — "center-x" is translated as "sintrearre-x" (centred-x) instead of the coordinate of the centre.
    - Current: `sintrearre-x, sintrearre-y`
    - Source: `The “coords” attribute of the <area shape="circle"> tag is not in the “center-x,center-y,radius” format.`
    - Suggest: `sintrum-x, sintrum-y`
    - center-x and center-y are the coordinates of the circle's centre, not something that has been centred.
- `layout-principal-writing-mode-propagation-warning` — `dom/dom/layout.ftl` — The CSS property name "writing-mode" lost its hyphen.
    - Current: `‘writing mode’`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `‘writing-mode’`
    - The developer comment says not to translate the technical term "writing-mode". The property name has to match exactly.
- `layout-principal-writing-mode-propagation-warning` — `dom/dom/layout.ftl` — The property name "text-orientation" is misspelled.
    - Current: `text-orientiation`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `text-orientation`
    - This is a CSS property name that must not be translated, and it should be spelled exactly as in the source.
- `layout-compositor-animation-warning-content-too-large` — `dom/dom/layout.ftl` — Stray space after the opening bracket and a missing closing bracket.
    - Current: `( grutter as ({ $viewportLimitWidth }, { $viewportLimitHeight }) of`
    - Source: `Animation cannot be run on the compositor because the frame size ({ $frameWidth }, { $frameHeight }) is too large relative to the viewport (larger than ({ $viewportLimitWidth }, { $viewportLimitHeight })) or larger than…`
    - Suggest: `(grutter as ({ $viewportLimitWidth }, { $viewportLimitHeight })) of`
    - The source closes both brackets, "…))". The target leaves one open and adds a space inside it.
- `layout-compositor-animation-warning-transform-svg` — `dom/dom/layout.ftl` — Dutch form "transformaties" instead of Frisian "transformaasjes".
    - Current: `SVG-transformaties`
    - Source: `Animations of ‘transform’ on elements with SVG transforms cannot be run on the compositor`
    - Suggest: `SVG-transformaasjes`
    - Frisian writes "-aasje/-aasjes" (compare "animaasje" in the same string). "-aties" is Dutch.
- `layout-compositor-animation-warning-transform-blocked-by-important-rules` — `dom/dom/layout.ftl` — "rules" is translated as "rigels" (lines) instead of "regels" (rules).
    - Current: `!important-rigels`
    - Source: `Transform animation cannot be run on the compositor because transform-related properties are overridden by !important rules`
    - Suggest: `!important-regels`
    - In Frisian "rigel" means a line of text and "regel" means a rule. The source refers to CSS !important rules.
- `css-unknown-property` — `dom/dom/layout.ftl` — Opening quote is a right single quotation mark instead of a left one.
    - Current: `’{ $snippet }’`
    - Source: `Unknown property ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses curly single quotes ‘…’, and every other string in this file opens with ‘.
- `css-keyframes-bad-name` — `dom/dom/layout.ftl` — The sentence starts with a lowercase letter.
    - Current: `identifikator foar namme`
    - Source: `Expected identifier for name of @keyframes rule.`
    - Suggest: `Identifikator foar namme`
    - This is a full sentence, and all sibling messages start with a capital letter.
- `css-pseudo-class-argument-not-identifier` — `dom/dom/layout.ftl` — 'wer' is missing its accent and 'ydentifikator' is misspelled.
    - Current: `fûn wer ydentifikator`
    - Source: `Expected identifier for pseudo-class parameter but found ‘{ $snippet }’.`
    - Suggest: `fûn wêr identifikator`
    - The sibling strings use 'wêr' and 'identifikator'; 'wer' (again) is a different word.
- `css-media-query-unexpected-operator` — `dom/dom/layout.ftl` — 'Unfewachte' is missing an 'r'.
    - Current: `Unfewachte`
    - Source: `Unexpected operator in media list.`
    - Suggest: `Unferwachte`
    - The correct spelling is 'ûnferwacht', which the rest of the file also uses.
- `css-media-query-unexpected-token` — `dom/dom/layout.ftl` — 'Unfewachte' is missing an 'r'.
    - Current: `Unfewachte`
    - Source: `Unexpected token ‘{ $snippet }’ in media list.`
    - Suggest: `Unferwachte`
    - The correct spelling is 'ûnferwacht', which the rest of the file also uses.
- `css-attribute-selector-unexpected-token` — `dom/dom/layout.ftl` — 'selector' is written with the English spelling instead of 'selektor'.
    - Current: `attribuutselector`
    - Source: `Unexpected token in attribute selector: ‘{ $snippet }’.`
    - Suggest: `attribuutselektor`
    - The Frisian spelling is 'selektor', which this file uses elsewhere (e.g. css-attribute-selector-bad-value).
- `css-pseudo-selector-end-or-user-action` — `dom/dom/layout.ftl` — 'selector' is written with the English spelling instead of 'selektor'.
    - Current: `ein fan selector`
    - Source: `Expected end of selector or a user action pseudo-class after pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `ein fan selektor`
    - The Frisian spelling is 'selektor', which this file uses elsewhere.
- `accessibility-enable-disabled-by-pref` — `devtools/client/accessibility.ftl` — "Can not be turned on" is translated as "cannot be turned off" (útskeakele).
    - Current: `Tagonklikheidstsjinst kin net útskeakele wurde.`
    - Source: `Accessibility service can not be turned on. It is turned off via accessibility services privacy preference.`
    - Suggest: `Tagonklikheidstsjinst kin net ynskeakele wurde.`
    - The source says the service cannot be turned on because a preference has turned it off. The Frisian says it cannot be turned off, which is the opposite.
- `security-check-load-uri-error` — `dom/dom/security.ftl` — "May not" (not permitted) is rendered as "miskien net" (perhaps not).
    - Current: `laadt of ferwiist miskien net nei`
    - Source: `Security Error: Content at { $source } may not load or link to { $target }.`
    - Suggest: `mei net lade fan of ferwize nei`
    - In this security error, "may not" means the content is not allowed to load or link. "miskien" makes it sound uncertain.
- `security-check-same-origin-error` — `dom/dom/security.ftl` — "May not" (not permitted) is rendered as "miskien" (perhaps).
    - Current: `laadt miskien gjin gegevens fan`
    - Source: `Security Error: Content at { $source } may not load data from { $target }.`
    - Suggest: `mei gjin gegevens lade fan`
    - In this security error, "may not" means the content is not allowed to load data. "miskien" changes that to uncertainty.
- `accessibility-infobar-keyboard-issue-focusable` — `devtools/shared/highlighters.ftl` — Typo: "Ynterative" is missing a k.
    - Current: `Ynterative`
    - Source: `Interactive elements must be focusable.`
    - Suggest: `Ynteraktive`
    - The correct spelling is "Ynteraktive", which the other strings use.
- `accessibility-infobar-text-label-issue-area` — `devtools/shared/highlighters.ftl` — The Dutch spelling "attribuut" is used instead of the Frisian "attribút".
    - Current: `Brûk it attribuut ‘alt’`
    - Source: `Use “alt” attribute to label “area” elements that have the “href” attribute.`
    - Suggest: `Brûk it attribút ‘alt’`
    - The same sentence and the surrounding strings use "attribút".
- `accessibility-display-tabbing-order` — `devtools/client/accessibility.ftl` — Typo: 'yndeksx' has a stray trailing 'x'.
    - Current: `tabulaasje-yndeksx`
    - Source: `(value): Show Tabbing Order title: Show tabbing order of elements and their tabbing index.`
    - Suggest: `tabulaasje-yndeks`
    - The en-US says 'tabbing index'. The Frisian word is 'yndeks', and the extra 'x' is a spelling error.
- `colorpicker-tooltip-alpha-slider-title` — `devtools/client/colorpicker.ftl` — The 'Opacity' slider title is translated as 'Transparânsje' (transparency), which is the opposite property.
    - Current: `Transparânsje`
    - Source: `Opacity`
    - Suggest: `Dekking`
    - en-US 'Opacity' names how opaque the color is. 'Transparânsje' means transparency, the inverse, so the label reverses what the slider controls: moving it up makes the color less transparent, not more.
- _…and 11 more._

### ✅ Fixed since the last run (37)

- `browser-neterror-short-desc-net-reset` — `browser/browser/aboutNetError.ftl` — Translation says the document contains no data instead of saying the connection was reset during loading.
    - Current: `It dokument hat gjin gegevens.`
    - Source: `The connection to the server was reset while the page was loading.`
    - Suggest: `De ferbining mei de server is opnij ynsteld wylst de side laden waard.`
    - The en-US says 'The connection to the server was reset while the page was loading'. The Frisian means 'The document has no data', which is the text of a different error.
- `browser-neterror-short-desc-unknown-protocol-found` — `browser/browser/aboutNetError.ftl` — Wrong word order: the verb should come last in this subordinate clause.
    - Current: `of is net tastien yn dizze kontekst`
    - Source: `{ -brand-short-name } doesn’t know how to open this address, because one of the following protocols ({ $protocols }) isn’t associated with any program or is not allowed in this context.`
    - Suggest: `of net tastien is yn dizze kontekst`
    - This part continues the 'omdat' subordinate clause, so the finite verb 'is' should come at the end, matching the earlier 'net assosjearre is'.
- `about-unloads-column-weight` — `browser/browser/aboutUnloads.ftl` — In the tooltip, "first sorted" is translated as "alteast" (at least/always) instead of "earst" (first).
    - Current: `Ljepblêden wurde alteast op dizze wearde sortearre`
    - Source: `(value): Base Weight title: Tabs are first sorted by this value, which derives from some special attributes such as playing a sound, WebRTC, etc.`
    - Suggest: `Ljepblêden wurde earst op dizze wearde sortearre`
    - The en-US says tabs are first sorted by this value. The base weight is the primary sort key, and the secondary weight's tooltip relies on that order. 'alteast' means 'at least/always', so the ordering is lost.
- `ai-smart-form-fill-other-tabs-heading` — `browser/browser/aiWindow.ftl` — The word for 'tabs' is misspelled as 'ljeplêden': the 'b' is missing.
    - Current: `Oare ljeplêden`
    - Source: `Other tabs`
    - Suggest: `Oare ljepblêden`
    - The Frisian word for tab is 'ljepblêd' (plural 'ljepblêden'). It is spelled that way in the sibling strings ai-smart-form-fill-suggested-tabs-heading and ai-smart-form-fill-autocomplete-tabs-count.
- `smartwindow-onboarding-memories-description` — `browser/browser/aiWindow.ftl` — The second sentence says the memories make answers more useful, not that they personalize the user's experience.
    - Current: `Se meitsje antwurden yn de rin fan de tiid nuttiger.`
    - Source: `{ -smart-window-brand-name } can learn from chats, browsing, or both to create memories. It uses them to personalize your experience over time.`
    - Suggest: `It brûkt se om jo ûnderfining yn de rin fan de tiid oan te passen.`
    - en-US: 'It uses them to personalize your experience over time.' The Frisian means 'They make answers more useful over time', which drops the personalization and narrows 'your experience' to answers.
- `urlbar-result-sports-status-final` — `browser/browser/browser.ftl` — Game status "Final" (game has ended) is rendered as "Finale", which means the final match of a tournament.
    - Current: `Finale`
    - Source: `Final`
    - Suggest: `Ofrûn`
    - In the sports suggestion UI, "Final" is a game status meaning the game has finished. Frisian "Finale" names a championship final, so users would read it as "this is the final" rather than "this game is over".
- `sidebar-bookmarks-context-menu-delete-bookmark2` — `browser/browser/sidebar.ftl` — Singular 'Delete Bookmark' is translated as plural 'Blêdwizers'.
    - Current: `Blêdwizers fuortsmite`
    - Source: `accesskey: D label: Delete Bookmark`
    - Suggest: `Blêdwizer fuortsmite`
    - The en-US source deletes a single bookmark. The plural form says something different, and the sibling 'Blêdwizer bewurkje…' uses the singular.
- `tabbrowser-manager-current-window-tab-group-collapsed` — `browser/browser/tabbrowser.ftl` — The adjective is inflected before the article-less neuter noun 'finster'.
    - Current: `Aktuele finster`
    - Source: `aria-description: { $tabGroupName } — Collapsed Tab Group label: { $tabGroupName } tooltiptext: { $tabGroupName } — Current window`
    - Suggest: `Aktueel finster`
    - An article-less neuter noun takes the uninflected adjective. The sibling string uses 'Aktueel finster'.
- `tabbrowser-manager-current-window-tab-group-collapsed` — `browser/browser/tabbrowser.ftl` — An em dash is used where the locale's house dash is the en dash.
    - Current: `{ $tabGroupName } — Ynklapte ljepblêdgroep`
    - Source: `aria-description: { $tabGroupName } — Collapsed Tab Group label: { $tabGroupName } tooltiptext: { $tabGroupName } — Current window`
    - Suggest: `{ $tabGroupName } – Ynklapte ljepblêdgroep`
    - The fy-NL convention is the en dash, and the sibling expanded-group string uses '–'. The tooltiptext has the same em dash.
- `animation-inspector-css-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used where the locale's en dash belongs.
    - Current: `{ $name } - CSS-animaasje`
    - Source: `{ $name } — CSS Animation`
    - Suggest: `{ $name } – CSS-animaasje`
    - The source uses a dash as a separator. The fy-NL house dash is the en dash, not a hyphen.
- `animation-inspector-css-transition-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used where the locale's en dash belongs.
    - Current: `{ $name } - CSS-oergong`
    - Source: `{ $name } — CSS Transition`
    - Suggest: `{ $name } – CSS-oergong`
    - The source uses a dash as a separator. The fy-NL house dash is the en dash, not a hyphen.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used where the locale's en dash belongs.
    - Current: `{ $name } - Scriptanimaasje`
    - Source: `{ $name } — Script Animation`
    - Suggest: `{ $name } – Scriptanimaasje`
    - The source uses a dash as a separator. The fy-NL house dash is the en dash, not a hyphen.
- `animation-inspector-tooltip-duration` — `devtools/client/animation-inspector.ftl` — 'Djoer' (expensive) is used instead of 'Doer' (duration).
    - Current: `Djoer:`
    - Source: `Duration: { $duration }`
    - Suggest: `Doer:`
    - The en-US label is 'Duration'. In Frisian 'djoer' means 'expensive/dear' and 'doer' means duration.
- `debugger-editor-jump-to-generated-location` — `devtools/client/debugger.ftl` — The adjective 'generearre' is wrongly joined to the noun with a hyphen.
    - Current: `generearre-lokaasje`
    - Source: `accesskey: m label: Jump to generated location`
    - Suggest: `generearre lokaasje`
    - 'generated location' is adjective + noun; in Frisian the participle adjective stands separately before the noun, not hyphenated as a compound.
- `debugger-editor-jump-to-original-location` — `devtools/client/debugger.ftl` — The adjective is uninflected and hyphenated to the noun.
    - Current: `orizjineel-lokaasje`
    - Source: `accesskey: m label: Jump to original location`
    - Suggest: `orizjinele lokaasje`
    - 'original location' is adjective + common-gender noun; Frisian requires the inflected attributive form 'orizjinele' written as a separate word.
- `memory-dominator-tree-state-fetching-full` — `devtools/client/memory.ftl` — Noun and verb wrongly joined into 'dominatorberekkenje'.
    - Current: `dominatorberekkenje`
    - Source: `Computing dominator’s retained sizes…`
    - Suggest: `dominator berekkenje`
    - The en-US means 'Computing dominator's retained sizes'. Gluing the noun to the infinitive 'berekkenje' makes a word that doesn't exist and garbles the phrase. It needs to be 'Behâlden gruttes fan dominator berekkenje…'.
- `memory-heap-field-shallow-size` — `devtools/client/memory.ftl` — Typo: 'sela' should be 'sels' (itself).
    - Current: `De grutte fan it objekt sela`
    - Source: `(value): Shallow Size (Bytes) title: The size of the object itself`
    - Suggest: `De grutte fan it objekt sels`
    - The en-US says 'The size of the object itself'. The Frisian for 'itself' is 'sels', as used in the retained-size tooltip. 'sela' isn't a word.
- `network-request-list-start-performance-analysis` — `devtools/client/netmonitor.ftl` — The compound 'Prestaasjanalyse' is missing the final -e of 'prestaasje'.
    - Current: `Prestaasjanalyse starte…`
    - Source: `accesskey: A label: Start Performance Analysis…`
    - Suggest: `Prestaasjeanalyse starte…`
    - The Frisian noun is 'prestaasje', and the locale writes it that way elsewhere ('prestaasjes'). Joined with 'analyse' it should be 'prestaasjeanalyse'. Dropping the -e is a spelling error.
- `SpeculationRulesPrefetchDocumentBytesExceeded` — `dom/chrome/dom/dom.properties` — Plural subject 'ophelaksjes' takes singular verb 'giet'.
    - Current: `(%2$S) giet`
    - Source: `The speculation rules prefetch of “%1$S” was canceled because this page’s prefetches exceed the maximum total size (%2$S).`
    - Suggest: `(%2$S) gean`
    - The subject 'de yn it foar ophelaksjes' is plural (en-US 'prefetches exceed'), so the verb must be plural: 'gean'.
- `a11y-role-highlight` — `dom/dom/accessible.ftl` — The role description for the mark element is rendered as a verb ('markearje') instead of a noun.
    - Current: `markearje`
    - Source: `highlight`
    - Suggest: `markearring`
    - The developer comment says this is a role description for the HTML mark element, which needs a noun like the other role names; 'markearje' is the infinitive 'to mark'.
- `dom-connection-failure` — `dom/dom/dom.ftl` — Verb 'wurde' (plural/infinitive) does not agree with singular subject 'De ferbining'; past tense needed.
    - Current: `wurde wegere`
    - Source: `The connection was refused when attempting to contact { $url }.`
    - Suggest: `waard wegere`
    - The singular subject 'De ferbining' needs a singular finite verb. The en-US 'was refused' is past tense, so it should be 'waard wegere' (or 'is wegere').
- `dom-form-validation-step-mismatch` — `dom/dom/form-validation.ftl` — "valid" is rendered as "falide", while the sibling validation messages use "jildige".
    - Current: `Selektearje in falide wearde. De twa tichtstbykommende falide weardes`
    - Source: `Please select a valid value. The two nearest valid values are { $lowValue } and { $highValue }.`
    - Suggest: `Selektearje in jildige wearde. De twa tichtstbylizzende jildige weardes`
    - The matching one-value message and all the other form-validation messages translate "valid" as "jildige". "falide" looks like a Dutch calque ("valide") and is out of line with this surface.
- `dom-form-validation-text-too-long` — `dom/dom/form-validation.ftl` — The singular variant leaves out "or less", which the plural variant has.
    - Current: `Koartsje dizze tekst yn oant { $maxLengthText } teken (aktuele`
    - Source: `{$maxLength ->} [one] Please shorten this text to { $maxLengthText } character or less (current length: { $textLength }). [other] Please shorten this text to { $maxLengthText } characters or less (current length: { $tex…`
    - Suggest: `Koartsje dizze tekst yn oant { $maxLengthText } teken of minder (aktuele`
    - en-US says "character or less". The [one] variant omits "of minder", so it asks for exactly that length, which differs from the source and from the [other] variant.
- `about-networking-ssl-tokens-tokens-size` — `toolkit/toolkit/about/aboutNetworking.ftl` — 'Encoded' is translated as 'Fersifere', which means 'encrypted'.
    - Current: `Fersifere:`
    - Source: `(value): { $compressedLength } B ({ $saved }% saved) title: Tokens: { $tokenLength } B. Encoded: { $decompressedLength } → { $compressedLength } B.`
    - Suggest: `Kodearre:`
    - The en-US 'Encoded' refers to token encoding/compression sizes (decompressed → compressed), not encryption; 'fersiferje' means to encrypt.
- `about-processes-column-cpu-total-tab2` — `toolkit/toolkit/about/aboutProcesses.ftl` — 'estimated' rendered with the stem 'skat' instead of the participle adjective 'skatte'.
    - Current: `in skat oandiel`
    - Source: `(value): CPU title: % of total CPU capacity across all cores. Tabs that run together show an estimated share.`
    - Suggest: `in skatte oandiel`
    - An attributive 'estimated' requires the participle 'skatte'; 'skat' is the noun/verb stem.
- `about-processes-column-memory-resident-tab2` — `toolkit/toolkit/about/aboutProcesses.ftl` — 'estimated' rendered with the stem 'skat' instead of the participle adjective 'skatte'.
    - Current: `in skat oandiel`
    - Source: `(value): RAM title: Tabs that run together show an estimated share of their memory.`
    - Suggest: `in skatte oandiel`
    - An attributive 'estimated' requires the participle 'skatte'; 'skat' is the noun/verb stem.
- `certificate-viewer-directory-name` — `toolkit/toolkit/about/certviewer.ftl` — 'Directory Name' (an X.500 directory name) is rendered as 'Mapnamme', i.e. a file-system folder name.
    - Current: `Mapnamme`
    - Source: `Directory Name`
    - Suggest: `Directorynamme`
    - The developer comment says this is a name in an X.500 directory, used as an alternative name of the certificate subject. 'Map' means a folder in the file system, so the field label names the wrong concept.
- `notification-disable-when-closed` — `toolkit/toolkit/global/alert.ftl` — 'when Firefox is closed' is rendered as 'as … sletten wurdt' ('when … is being closed'), which describes the moment of closing instead of the period while it is closed.
    - Current: `sletten wurdt`
    - Source: `Don’t notify me when { -brand-short-name } is closed`
    - Suggest: `sletten is`
    - The comment says this option turns off notifications while the browser is closed. The passive 'wurdt' describes the act of closing, not the closed state.
- `keyboard-key-end` — `toolkit/toolkit/global/keys.ftl` — The End key label uses the Dutch word 'Eind' instead of the Frisian 'Ein'.
    - Current: `Eind`
    - Source: `End`
    - Suggest: `Ein`
    - The Frisian word for 'end' is 'ein'. 'Eind' is Dutch.
- `keyboard-key-right` — `toolkit/toolkit/global/keys.ftl` — The Right Arrow label wrongly capitalises 'Rjochts' in the middle of the phrase.
    - Current: `Pylkje Rjochts`
    - Source: `Right Arrow`
    - Suggest: `Pylkje rjochts`
    - Frisian doesn't capitalise direction words mid-phrase. The matching labels 'Pylkje omheech' and 'Pylkje omleech' use lowercase.
- `neterror-short-desc-basic-http-auth-disabled` — `toolkit/toolkit/neterror/netError.ftl` — Compound missing linking 's': 'ferbiningynstellingen'.
    - Current: `ferbiningynstellingen`
    - Source: `Someone pretending to be the site could try to steal your info. Your connection settings could also be set up incorrectly.`
    - Suggest: `ferbiningsynstellingen`
    - The neighbouring string uses the correct form 'ferbiningsynstellingen'.
- `neterror-short-desc-connection-failure` — `toolkit/toolkit/neterror/netError.ftl` — Plural verb 'wurde' used with singular subject; should be past singular.
    - Current: `wurde wegere`
    - Source: `The connection was refused when attempting to contact { $hostAndPort }.`
    - Suggest: `waard wegere`
    - Subject 'De ferbining' is singular and the source is past tense ('was refused'); 'wurde' is plural/infinitive.
- `neterror-short-desc-corrupted-content` — `toolkit/toolkit/neterror/netError.ftl` — 'violation' rendered as 'skansearring' (damage), inconsistent with 'skeining' used for the same phrase elsewhere.
    - Current: `skansearring fan it netwurkprotokol`
    - Source: `The site at { $url } has experienced a network protocol violation that cannot be repaired.`
    - Suggest: `skeining fan it netwurkprotokol`
    - en-US 'network protocol violation' means a breach of the protocol, not damage; neterror-short-desc-network-protocol-error correctly uses 'skeining'.
- `neterror-short-desc-is-printing` — `toolkit/toolkit/neterror/netError.ftl` — Infinitive used instead of past participle in passive construction.
    - Current: `kin net wizigje wurde`
    - Source: `The document cannot change while Printing or in Print Preview.`
    - Suggest: `kin net wizige wurde`
    - Passive with 'wurde' requires the past participle 'wizige', not the infinitive 'wizigje'.
- `neterror-short-desc-malware-blocked` — `toolkit/toolkit/neterror/netError.ftl` — 'attack site' rendered as 'fertochte side' (suspicious site).
    - Current: `fertochte side`
    - Source: `The site at { $hostname } has been reported as an attack site and has been blocked based on your security preferences.`
    - Suggest: `oanfalswebsite`
    - The source reports the site as an attack site; 'fertochte' means merely suspicious, which weakens the warning.
- `neterror-short-desc-xfo-blocked` — `toolkit/toolkit/neterror/netError.ftl` — 'in this context' rendered as 'from this context', and the verb is a participle instead of a finite form.
    - Current: `laden fan dizze kontekst opkeard`
    - Source: `This page has an X-Frame-Options policy that prevents it from being loaded in this context.`
    - Suggest: `laden yn dizze kontekst foarkomt`
    - Source says the policy prevents loading 'in this context'; 'fan' means 'from', and 'opkeard' is a past participle where a finite present verb is required.
- `neterror-short-desc-deceptive-blocked` — `toolkit/toolkit/neterror/netError.ftl` — Double space between 'in' and 'misliedende'.
    - Current: `in  misliedende`
    - Source: `This web page at { $hostname } has been reported as a deceptive site and has been blocked based on your security preferences.`
    - Suggest: `in misliedende`
    - Stray extra space visible to users.

### ↩︎ Withdrawn — no longer considered a defect (0)

_Nothing withdrawn._

### 🔁 String changed, defect not verifiable — needs a re-read (0)

_Nothing to re-read._

### 🗑 Retired — the string no longer exists upstream (1)

- `SynologyFileStationCompatHackWarning` — `dom/chrome/dom/dom.properties` — The do-not-translate identifier application/x-moz-file was changed to start with a capital letter.
    - Current: `Application/x-moz-file`
    - Suggest: `application/x-moz-file`
    - The developer comment says application/x-moz-file must not be translated. It is a literal MIME type identifier and should stay exactly as written, in lowercase.

---

## 1. Health check

| Check | Result |
|---|---|
| Files | 365 |
| Strings | 18,920 |
| Missing strings | 20 |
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
| Typography deviations from this locale's own norm | 2 |

### Completeness

**20 strings** are not translated yet, concentrated in:

- `browser/browser/aiWindow.ftl` — 16
- `dom/dom/layout.ftl` — 2
- `toolkit/toolkit/about/aboutLogging.ftl` — 1
- `browser/browser/aiWindowContent.ftl` — 1

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-single` 1085, `straight-double` 26, `curly-double` 17 | **curly-single** |
| apostrophe | `typographic` 1922, `straight` 1 | **typographic** |
| ellipsis | `char` 459 | **char** |
| dash | `em` 12, `en` 96 | **en** |
| nbsp | `total` 4, `before-punctuation` 2, `space-before-punctuation` 6 | _mixed_ |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (84)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 1 |
| 2 | Wrong content (says something other than the English) | 28 |
| 3 | Degraded language (grammar, spelling, terminology) | 42 |
| 4 | Cosmetic (typography, spacing) | 13 |

### A. Functional, markup, variables & plurals

- `styleeditor-pretty-print-button` — `devtools/client/styleeditor.ftl` — Left in English ("Stylesheet Pretty Print") while both siblings are translated
    - Source: `title: Pretty print style sheet`
- `styleeditor-save-button` — `devtools/client/styleeditor.ftl` — Access key `s` of `styleeditor-save-button` is not present in its label
    - Current: `s`
    - Source: `(value): Save accesskey: S tooltiptext: Save this style sheet to a file`
    - The label is “Bewarje”. An access key not in the label cannot be underlined and is unreachable by keyboard.

### B. Mistranslation, reversed meaning, wrong names & brand

- `newtab-privacy-message-streak` — `browser/browser/newtab/newtab.ftl` — "op rige" dropped in the singular variant only
    - Source: `{$count ->} [one] You’ve been protected { $count } day in a row. [other] You’ve been protected { $count } days in a row.`
- `site-permissions-name-desktop-notification` — `browser/browser/sitePermissions.ftl` — 'ferstoere' (disturb) is used instead of 'ferstjoere' (send).
    - Current: `Notifikaasjes ferstoere`
    - Source: `Send notifications`
    - Suggest: `Notifikaasjes ferstjoere`
    - en-US 'Send notifications'; Frisian 'ferstjoere' means send, while 'ferstoere' means disturb, so the label reads 'Disturb notifications'.
- `accessibility-enable-disabled-by-pref` — `devtools/client/accessibility.ftl` — "Can not be turned on" is translated as "cannot be turned off" (útskeakele).
    - Current: `Tagonklikheidstsjinst kin net útskeakele wurde.`
    - Source: `Accessibility service can not be turned on. It is turned off via accessibility services privacy preference.`
    - Suggest: `Tagonklikheidstsjinst kin net ynskeakele wurde.`
    - The source says the service cannot be turned on because a preference has turned it off. The Frisian says it cannot be turned off, which is the opposite.
- `colorpicker-tooltip-alpha-slider-title` — `devtools/client/colorpicker.ftl` — The 'Opacity' slider title is translated as 'Transparânsje' (transparency), which is the opposite property.
    - Current: `Transparânsje`
    - Source: `Opacity`
    - Suggest: `Dekking`
    - en-US 'Opacity' names how opaque the color is. 'Transparânsje' means transparency, the inverse, so the label reverses what the slider controls: moving it up makes the color less transparent, not more.
- `csp-block-all-mixed-content` — `dom/dom/csp.ftl` — 'Blocking' is translated as 'ignored' ('negearre').
    - Current: `wurdt negearre`
    - Source: `Content-Security-Policy: Blocking insecure request ‘{ $url }’.`
    - Suggest: `wurdt blokkearre`
    - The en-US says the insecure request is being blocked. 'negearre' means ignored.
- `csp-ignoring-invalid-report-group` — `dom/dom/csp.ftl` — The CSP keyword 'report-to' is translated as 'Rapportearjen oan'.
    - Current: `Rapportearjen oan-ynstruksjegroep`
    - Source: `Content-Security-Policy: Ignoring report-to directive group ‘{ $group }’ with invalid token ‘{ $character }’.`
    - Suggest: `report-to-ynstruksjegroep`
    - 'report-to' is a literal directive name and must not be translated.
- `csp-report-only-event-handler-violation` — `dom/dom/csp.ftl` — This report-only message says the event handler was blocked, when the source says it would be blocked.
    - Current: `hawwe de útfiering fan in barrens-handler ({ $effectiveDirective }) blokkearre`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block an event handler ({ $effectiveDirective }) from being executed because it violates the following directive: “{ $directive }”. Consider using…`
    - Suggest: `soene de útfiering fan in barrens-handler ({ $effectiveDirective }) blokkearje`
    - The en-US says 'would block'. Report-only policies don't block anything, and the sibling report-only strings use 'soene … blokkearje'.
- `csp-report-only-wasm-eval-violation` — `dom/dom/csp.ftl` — This report-only message says WebAssembly was blocked, when the source says it would be blocked.
    - Current: `hawwe it útfieren fan WebAssembly ({ $effectiveDirective }) blokkearre`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block WebAssembly ({ $effectiveDirective }) from being executed because it violates the following directive: “{ $directive }” (Missing 'wasm-unsafe…`
    - Suggest: `soene it útfieren fan WebAssembly ({ $effectiveDirective }) blokkearje`
    - The en-US says 'would block'. Report-only policies don't actually block anything.
- `csp-report-only-without-reporting` — `dom/dom/csp.ftl` — The CSP keyword 'report-uri' is partly translated as 'rapport-uri'.
    - Current: `rapport-uri-ynstruksje`
    - Source: `Content-Security-Policy: This site ({ $origin }) has a Report-Only policy without a report-uri directive nor a report-to directive. CSP will not block and cannot report violations of this policy.`
    - Suggest: `report-uri-ynstruksje`
    - 'report-uri' is a literal directive name and must stay as is. The same sentence leaves 'report-to' untranslated.
- `csp-script-violation` — `dom/dom/csp.ftl` — 'executed' is rendered as 'applied' ('tapassen').
    - Current: `it tapassen fan in script`
    - Source: `Content-Security-Policy: The page’s settings blocked a script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `de útfiering fan in script`
    - The en-US says the script was blocked 'from being executed'. 'tapassen' (apply) is the verb used for styles, and the report-only sibling correctly uses 'útfiering'.
- `csp-worker-violation` — `dom/dom/csp.ftl` — 'executed' is rendered as 'applied' ('tapassen').
    - Current: `it tapassen fan in worker-script`
    - Source: `Content-Security-Policy: The page’s settings blocked a worker script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `de útfiering fan in worker-script`
    - The en-US says 'from being executed'. The report-only sibling correctly uses 'útfiering'.
- `dom-deprecated-moz-unlock-orientation` — `dom/dom/deprecations.ftl` — The code identifier mozUnlockOrientation() is altered to mozUnLockOrientation().
    - Current: `mozUnLockOrientation()`
    - Source: `mozUnlockOrientation() is deprecated. Use orientation.unlock() instead.`
    - Suggest: `mozUnlockOrientation()`
    - The en-US names the method mozUnlockOrientation(). The capital L names a method that does not exist, which misleads developers.
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — 'containing elements' is rendered as just 'elements of the document', which loses the meaning of the elements that contain it.
    - Current: `ien fan de eleminten fan it dokumint`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `ien fan de befetsjende eleminten fan it dokumint`
    - The source refers to the document's containing (ancestor/container) elements, not to any element in the document.
- `dom-fullscreen-denied-not-html-svg-or-mathml` — `dom/dom/dom.ftl` — "HTML element" is translated as "HTML document".
    - Current: `HTML-dokumint`
    - Source: `Request for fullscreen was denied because requesting element is not <svg>, <math>, or an HTML element.`
    - Suggest: `HTML-elemint`
    - The source says the requesting element is not an HTML element. The translation says HTML document, which changes the meaning.
- `dom-fullscreen-denied-not-input-driven` — `dom/dom/dom.ftl` — Wrong API identifier: Element.mozRequestFullScreen() instead of Element.requestFullscreen().
    - Current: `Element.mozRequestFullScreen()`
    - Source: `Request for fullscreen was denied because Element.requestFullscreen() was not called from inside a short running user-generated event handler.`
    - Suggest: `Element.requestFullscreen()`
    - The developer comment says not to translate 'Element.requestFullscreen()'. The translation swaps in a different, deprecated method name, so developers get the wrong information.
- `html-parser-encoding-speculation-fail-meta` — `dom/dom/htmlparser.ftl` — "first child of head" is rendered as "first level under the parent document".
    - Current: `it earste nivo ûnder it boppelizzende dokumint`
    - Source: `The start of the document was reparsed, because there were non-ASCII characters before the meta tag that declared the encoding. The meta should be the first child of head without non-ASCII comments before.`
    - Suggest: `it earste ûnderlizzende elemint fan head`
    - The source refers to the head element of the same document, not to a parent document. The translation points to the wrong place.
- `html-parser-error-duplicate-attribute` — `dom/dom/htmlparser.ftl` — "Duplicate" was translated as the verb 'to duplicate', so the error reads as an instruction.
    - Current: `Attribút duplisearje.`
    - Source: `Duplicate attribute.`
    - Suggest: `Dûbel attribút.`
    - The en-US error reports that an attribute appears twice. "Attribút duplisearje" means 'duplicate the attribute', which is an imperative.
- `html-parser-error-start-tag-in-table-body` — `dom/dom/htmlparser.ftl` — "begjint" (begins) is used instead of "begjintag" (start tag).
    - Current: `-begjint yn`
    - Source: `“{ $name }” start tag in table body.`
    - Suggest: `-begjintag yn`
    - The source says "start tag". The Frisian word is truncated to "begjint", which means "begins".
- `html-parser-error-unquoted-attribute-equals` — `dom/dom/htmlparser.ftl` — 'Attributes running together' is mistranslated as 'attributes working at the same time'.
    - Current: `attributen wurkje tagelyk`
    - Source: `“=” in an unquoted attribute value. Probable causes: Attributes running together or a URL query string in an unquoted attribute value.`
    - Suggest: `attributen rinne yn inoar oer`
    - The English means two attributes run into each other with no separator. 'wurkje tagelyk' means 'work at the same time'.
- `html-parser-error-unquoted-attribute-quote` — `dom/dom/htmlparser.ftl` — 'Attributes running together' is mistranslated as 'attributes working at the same time'.
    - Current: `attributen wurkje tagelyk`
    - Source: `Quote in an unquoted attribute value. Probable causes: Attributes running together or a URL query string in an unquoted attribute value.`
    - Suggest: `attributen rinne yn inoar oer`
    - The English means two attributes run into each other with no separator. 'wurkje tagelyk' means 'work at the same time', which is wrong in this parser error context.
- `layout-compositor-animation-warning-transform-blocked-by-important-rules` — `dom/dom/layout.ftl` — "rules" is translated as "rigels" (lines) instead of "regels" (rules).
    - Current: `!important-rigels`
    - Source: `Transform animation cannot be run on the compositor because transform-related properties are overridden by !important rules`
    - Suggest: `!important-regels`
    - In Frisian "rigel" means a line of text and "regel" means a rule. The source refers to CSS !important rules.
- `layout-image-map-circle-wrong-number-of-coords` — `dom/dom/layout.ftl` — "center-x" is translated as "sintrearre-x" (centred-x) instead of the coordinate of the centre.
    - Current: `sintrearre-x, sintrearre-y`
    - Source: `The “coords” attribute of the <area shape="circle"> tag is not in the “center-x,center-y,radius” format.`
    - Suggest: `sintrum-x, sintrum-y`
    - center-x and center-y are the coordinates of the circle's centre, not something that has been centred.
- `layout-principal-writing-mode-propagation-warning` — `dom/dom/layout.ftl` — The CSS property name "writing-mode" lost its hyphen.
    - Current: `‘writing mode’`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `‘writing-mode’`
    - The developer comment says not to translate the technical term "writing-mode". The property name has to match exactly.
- `security-check-load-uri-error` — `dom/dom/security.ftl` — "May not" (not permitted) is rendered as "miskien net" (perhaps not).
    - Current: `laadt of ferwiist miskien net nei`
    - Source: `Security Error: Content at { $source } may not load or link to { $target }.`
    - Suggest: `mei net lade fan of ferwize nei`
    - In this security error, "may not" means the content is not allowed to load or link. "miskien" makes it sound uncertain.
- `security-check-same-origin-error` — `dom/dom/security.ftl` — "May not" (not permitted) is rendered as "miskien" (perhaps).
    - Current: `laadt miskien gjin gegevens fan`
    - Source: `Security Error: Content at { $source } may not load data from { $target }.`
    - Suggest: `mei gjin gegevens lade fan`
    - In this security error, "may not" means the content is not allowed to load data. "miskien" changes that to uncertainty.
- `keyboard-key-return` — `toolkit/toolkit/global/keys.ftl` — The macOS variant says 'Enter', but the key is labelled Return on macOS.
    - Current: `[macos] Enter`
    - Source: `{$sel_1 ->} [macos] Return [other] Enter`
    - Suggest: `[macos] Return`
    - The developer comment says the key is labelled Return on macOS. The macOS variant should name the key as it is labelled.
- `profile-locked-title` — `toolkit/toolkit/global/profileStartup.ftl` — "Close { -brand-product-name }" is translated as "Restart { -brand-product-name }".
    - Current: `Start { -brand-product-name } opnij`
    - Source: `Close { -brand-product-name }`
    - Suggest: `{ -brand-product-name } slute`
    - The source and the developer comment both say this closes the running copy. They say nothing about restarting. The label is also used on that button, so the button text gives the wrong action.

### C. Grammar, agreement & spelling

- `browser-neterror-short-desc-net-reset` — `browser/browser/aboutNetError.ftl` — The subordinate clause after 'wylst' has no finite verb, so the sentence is ungrammatical.
    - Current: `wylst it laden fan de side`
    - Source: `The connection to the server was reset while the page was loading.`
    - Suggest: `wylst de side laden waard`
    - The en-US says 'while the page was loading'. 'wylst it laden fan de side' means 'while the loading of the page' and has no verb. 'wylst' needs a full clause.
- `smartwindow-tasks-delete-dialog-title` — `browser/browser/aiWindow.ftl` — The demonstrative doesn't agree with 'taak', which is a common-gender noun ('de taak').
    - Current: `Dit taak`
    - Source: `Delete this task?`
    - Suggest: `Dizze taak`
    - 'Taak' takes 'de', so the demonstrative has to be 'dizze', not 'dit'. Other strings in this file correctly use 'dizze taak'.
- `smartwindow-tasks-history-error-timeout` — `browser/browser/aiWindow.ftl` — The article doesn't agree with 'tiid', which is a common-gender noun ('de tiid').
    - Current: `op it folgjende plande tiid`
    - Source: `The page took too long to respond. This task will try again at its next scheduled time.`
    - Suggest: `op de folgjende plande tiid`
    - 'Tiid' takes the article 'de'. The parallel network-error string correctly says 'op de folgjende plande tiid'.
- `onboarding-aw-finish-setup-button` — `browser/browser/browser.ftl` — Ynstellen { -brand-short-name } → Ynstellen fan { -brand-short-name }
    - Current: `Ynstellen { -brand-short-name }`
    - Source: `label: Finish setup tooltiptext: Finish setting up { -brand-short-name }`
    - Suggest: `Ynstellen fan { -brand-short-name }`
- `taskbar-tabs-spotlight-subtitle` — `browser/browser/newtab/asrouter.ftl` — The adjective has the wrong ending: 'finster' is a neuter noun, so after 'in' the adjective takes no -e.
    - Current: `in ferienfâldige finster`
    - Source: `One click launches your most used sites in a streamlined window with all of { -brand-short-name }’s protections.`
    - Suggest: `in ferienfâldich finster`
    - In Frisian, 'finster' takes the article 'it', which makes it neuter. When a neuter noun follows the indefinite article 'in', the adjective before it has no -e ending (for example 'in grut finster'). So 'ferienfâldige' should be 'ferienfâldich'.
- `newtab-picture-widget-open-menu-button` — `browser/browser/newtab/newtab.ftl` — Mistranslated/misparsed compound: "Ofbylding fan it dei-menu" means "the day menu's picture" instead of "picture of the day menu"; also missing diacritic on "Ôfbylding".
    - Current: `aria-label: Ofbylding fan it dei-menu iepenje`
    - Source: `aria-label: Open picture of the day menu title: Open picture of the day menu`
    - Suggest: `aria-label: Menu Ôfbylding fan de dei iepenje`
    - Source means the menu of the "picture of the day" widget; the Frisian attaches "menu" to "dei", and the Frisian word is spelled "Ôfbylding".
- `sync-signedin-login-failure` — `browser/browser/preferences/preferences.ftl` — om wer te ferbinen { $email } → om { $email } wer te ferbinen
    - Current: `om wer te ferbinen { $email }`
    - Source: `Please sign in to reconnect { $email }`
    - Suggest: `om { $email } wer te ferbinen`
- `accessibility-display-tabbing-order` — `devtools/client/accessibility.ftl` — Typo: 'yndeksx' has a stray trailing 'x'.
    - Current: `tabulaasje-yndeksx`
    - Source: `(value): Show Tabbing Order title: Show tabbing order of elements and their tabbing index.`
    - Suggest: `tabulaasje-yndeks`
    - The en-US says 'tabbing index'. The Frisian word is 'yndeks', and the extra 'x' is a spelling error.
- `accessibility-infobar-keyboard-issue-focusable` — `devtools/shared/highlighters.ftl` — Typo: "Ynterative" is missing a k.
    - Current: `Ynterative`
    - Source: `Interactive elements must be focusable.`
    - Suggest: `Ynteraktive`
    - The correct spelling is "Ynteraktive", which the other strings use.
- `accessibility-infobar-text-label-issue-area` — `devtools/shared/highlighters.ftl` — The Dutch spelling "attribuut" is used instead of the Frisian "attribút".
    - Current: `Brûk it attribuut ‘alt’`
    - Source: `Use “alt” attribute to label “area” elements that have the “href” attribute.`
    - Suggest: `Brûk it attribút ‘alt’`
    - The same sentence and the surrounding strings use "attribút".
- `csp-report-only-eval-violation` — `dom/dom/csp.ftl` — 'soene' is followed by the participle 'blokkearre' instead of the infinitive.
    - Current: `soene it útfieren fan in JavaScript-eval ({ $effectiveDirective }) blokkearre`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a JavaScript eval ({ $effectiveDirective }) from being executed because it violates the following directive: “{ $directive }” (Missing 'unsaf…`
    - Suggest: `soene it útfieren fan in JavaScript-eval ({ $effectiveDirective }) blokkearje`
    - After 'soene' Frisian needs the infinitive 'blokkearje', as in the other report-only strings.
- `csp-report-uri-parse-error` — `dom/dom/csp.ftl` — Wrong verb form 'ferwurkjet' after 'Koe … net', and 'report URI' is reversed to 'URI-rapport' (URI report).
    - Current: `Koe URI-rapport net ferwurkjet`
    - Source: `Content-Security-Policy: couldn’t parse report URI: { $uri }`
    - Suggest: `Koe rapport-URI net ferwurkje`
    - After a modal verb Frisian needs the infinitive 'ferwurkje'. The source term is 'report URI', not 'URI report'.
- `dom-compat-hack-ckeditor4` — `dom/dom/deprecations.ftl` — 'komptabiliteit' is misspelled.
    - Current: `komptabiliteit`
    - Source: `Altered iframe load event timing for compatibility with CKEditor 4’s browser detection`
    - Suggest: `kompatibiliteit`
    - The Frisian word for compatibility is 'kompatibiliteit'.
- `dom-compat-hack-gwt-rich-text-area` — `dom/dom/deprecations.ftl` — 'komptabiliteit' is misspelled.
    - Current: `komptabiliteit`
    - Source: `Altered iframe load event timing for compatibility with GWT RichTextArea’s browser detection`
    - Suggest: `kompatibiliteit`
    - The Frisian word for compatibility is 'kompatibiliteit'.
- `dom-compat-hack-old-ze` — `dom/dom/deprecations.ftl` — Misspelling of 'kompatibiliteit' as 'komptabiliteit'.
    - Current: `komptabiliteit`
    - Source: `Altered iframe load event timing for compatibility with an old version of the ZE rich text editor`
    - Suggest: `kompatibiliteit`
    - 'Compatibility' is 'kompatibiliteit' (as used in the Synology string); 'komptabiliteit' is a typo.
- `dom-compat-hack-old-ze` — `dom/dom/deprecations.ftl` — 'eiketekstbewurker' appears to be a typo for 'riketekstbewurker' (rich text editor).
    - Current: `ZE-eiketekstbewurker`
    - Source: `Altered iframe load event timing for compatibility with an old version of the ZE rich text editor`
    - Suggest: `ZE-riketekstbewurker`
    - The source says 'rich text editor'. 'rich' is 'ryk/rike' in Frisian, and 'eike' looks like 'rike' with the first letter missing.
- `dom-fullscreen-denied-disabled` — `dom/dom/dom.ftl` — API name misspelled as 'Fullscreean'.
    - Current: `Fullscreean-API`
    - Source: `Request for fullscreen was denied because Fullscreen API is disabled by user preference.`
    - Suggest: `Fullscreen-API`
    - The source refers to the Fullscreen API. 'Fullscreean' is a typo.
- `dom-fullscreen-exit-window-focus` — `dom/dom/dom.ftl` — The infinitive is used where the past participle is needed.
    - Current: `Folslein skerm ferlitte,`
    - Source: `Exited fullscreen because a window was focused.`
    - Suggest: `Folslein skerm ferlitten,`
    - "Exited" needs the past participle "ferlitten", as the sibling string dom-fullscreen-element-removed uses.
- `html-parser-encoding-meta-user-defined` — `dom/dom/htmlparser.ftl` — "komptabiliteit" (accounting) is used instead of "kompatibiliteit" (compatibility).
    - Current: `komptabiliteit`
    - Source: `A meta tag was used to declare the character encoding as x-user-defined. This was interpreted as a windows-1252 declaration instead for compatibility with intentionally mis-encoded legacy fonts. This site should migrate…`
    - Suggest: `kompatibiliteit`
    - The source says "compatibility". "Komptabiliteit" means bookkeeping.
- `html-parser-error-almost-standards-doctype-verbose` — `dom/dom/htmlparser.ftl` — "standertdmodus" is misspelled.
    - Current: `standertdmodus`
    - Source: `This page is in Almost Standards Mode. Page layout may be impacted. For Standards Mode use “<!DOCTYPE html>”.`
    - Suggest: `standertmodus`
    - The word has a stray 'd'. The same sentence spells it 'standertmodus' later on.
- `html-parser-error-equals-sign-before-attribute-name` — `dom/dom/htmlparser.ftl` — Typo: 'attibútnamme' is missing an 'r'.
    - Current: `attibútnamme`
    - Source: `Saw “=” when expecting an attribute name. Probable cause: Attribute name missing.`
    - Suggest: `attribútnamme`
    - The word is spelled 'attribútnamme' elsewhere in the same string and throughout the file.
- `html-parser-error-premature-end-of-comment` — `dom/dom/htmlparser.ftl` — The noun "Gebrûk" is used where the imperative verb is needed.
    - Current: `Gebrûk ‘-->’`
    - Source: `Premature end of comment. Use “-->” to end a comment properly.`
    - Suggest: `Brûk ‘-->’`
    - "Use" here is an instruction. The Frisian imperative is "Brûk"; "gebrûk" is the noun "use".
- `html-parser-error-start-select-where-end-select-expected` — `dom/dom/htmlparser.ftl` — The interrogative "wêr" is used where the relative form "wêr't" is needed, and the clause has no verb.
    - Current: `wêr eintag ferwachte`
    - Source: `“select” start tag where end tag expected.`
    - Suggest: `wêr't in eintag ferwachte waard`
    - In Frisian, a relative clause introduced by 'where' takes "wêr't".
- `css-attribute-selector-unexpected-token` — `dom/dom/layout.ftl` — 'selector' is written with the English spelling instead of 'selektor'.
    - Current: `attribuutselector`
    - Source: `Unexpected token in attribute selector: ‘{ $snippet }’.`
    - Suggest: `attribuutselektor`
    - The Frisian spelling is 'selektor', which this file uses elsewhere (e.g. css-attribute-selector-bad-value).
- `css-keyframes-bad-name` — `dom/dom/layout.ftl` — The sentence starts with a lowercase letter.
    - Current: `identifikator foar namme`
    - Source: `Expected identifier for name of @keyframes rule.`
    - Suggest: `Identifikator foar namme`
    - This is a full sentence, and all sibling messages start with a capital letter.
- `css-media-query-unexpected-operator` — `dom/dom/layout.ftl` — 'Unfewachte' is missing an 'r'.
    - Current: `Unfewachte`
    - Source: `Unexpected operator in media list.`
    - Suggest: `Unferwachte`
    - The correct spelling is 'ûnferwacht', which the rest of the file also uses.
- `css-media-query-unexpected-token` — `dom/dom/layout.ftl` — 'Unfewachte' is missing an 'r'.
    - Current: `Unfewachte`
    - Source: `Unexpected token ‘{ $snippet }’ in media list.`
    - Suggest: `Unferwachte`
    - The correct spelling is 'ûnferwacht', which the rest of the file also uses.
- `css-pseudo-class-argument-not-identifier` — `dom/dom/layout.ftl` — 'wer' is missing its accent and 'ydentifikator' is misspelled.
    - Current: `fûn wer ydentifikator`
    - Source: `Expected identifier for pseudo-class parameter but found ‘{ $snippet }’.`
    - Suggest: `fûn wêr identifikator`
    - The sibling strings use 'wêr' and 'identifikator'; 'wer' (again) is a different word.
- `css-pseudo-selector-end-or-user-action` — `dom/dom/layout.ftl` — 'selector' is written with the English spelling instead of 'selektor'.
    - Current: `ein fan selector`
    - Source: `Expected end of selector or a user action pseudo-class after pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `ein fan selektor`
    - The Frisian spelling is 'selektor', which this file uses elsewhere.
- `layout-compositor-animation-warning-transform-svg` — `dom/dom/layout.ftl` — Dutch form "transformaties" instead of Frisian "transformaasjes".
    - Current: `SVG-transformaties`
    - Source: `Animations of ‘transform’ on elements with SVG transforms cannot be run on the compositor`
    - Suggest: `SVG-transformaasjes`
    - Frisian writes "-aasje/-aasjes" (compare "animaasje" in the same string). "-aties" is Dutch.
- `layout-image-map-circle-negative-radius` — `dom/dom/layout.ftl` — Dutch spelling "attribuut" instead of Frisian "attribút".
    - Current: `attribuut`
    - Source: `The “coords” attribute of the <area shape="circle"> tag has a negative radius.`
    - Suggest: `attribút`
    - The Frisian spelling is "attribút", which the same file uses in layout-image-map-rect-bounds-error.
- `layout-image-map-poly-odd-number-of-coords` — `dom/dom/layout.ftl` — Dutch spelling "attribuut" instead of Frisian "attribút".
    - Current: `attribuut`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is missing the last “y” coordinate (the correct format is “x1,y1,x2,y2 …”).`
    - Suggest: `attribút`
    - The Frisian spelling is "attribút", which the same file uses elsewhere.
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — Dutch spelling "attribuut" instead of Frisian "attribút".
    - Current: `attribuut`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `attribút`
    - The Frisian spelling is "attribút", which the same file uses elsewhere.
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — Wrong article: "yndieling" takes "de", not "it".
    - Current: `net yn it ‘x1`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `net yn de ‘x1`
    - "yndieling" is a common-gender noun, so the article "it" is ungrammatical.
- `layout-principal-writing-mode-propagation-warning` — `dom/dom/layout.ftl` — The property name "text-orientation" is misspelled.
    - Current: `text-orientiation`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `text-orientation`
    - This is a CSS property name that must not be translated, and it should be spelled exactly as in the source.
- `pipnss-fips140-slot-description` — `security/manager/security/pipnss/pipnss.ftl` — Plural 'Services' is rendered with singular 'tsjinst'.
    - Current: `kaai en sertifikaat tsjinst`
    - Source: `FIPS 140 Cryptographic, Key and Certificate Services`
    - Suggest: `kaai- en sertifikaattsjinsten`
    - The en-US says 'Cryptographic, Key and Certificate Services' (plural), but the translation uses the singular 'tsjinst'. The plural 'tsjinsten' is what this same file uses in pipnss-slot-description.
- `download-ui-confirm-quit-cancel-downloads` — `toolkit/toolkit/downloads/downloadUI.ftl` — Singular verb+noun in the plural branch
    - Source: `{$downloadsCount ->} [1] If you exit now, 1 download will be canceled. Are you sure you want to exit? [other] If you exit now, { $downloadsCount } downloads will be canceled. Are you sure you want to exit?`
- `profile-missing-message` — `toolkit/toolkit/global/profileStartup.ftl` — The infinitive should be "wurde", not the plural form "wurden".
    - Current: `kin net laden wurden`
    - Source: `Your { -brand-product-name } profile cannot be loaded. It may be missing or inaccessible.`
    - Suggest: `kin net laden wurde`
    - After the modal verb "kin", Frisian needs the infinitive "wurde". "wurden" is a plural or past form and is wrong here.
- `profile-not-encrypted-but-pref-on-message` — `toolkit/toolkit/global/profileStartup.ftl` — "fersiferingsfereaske" uses the participle "fereaske" where a noun ("eask") is needed.
    - Current: `Skeakelje de fersiferingsfereaske út`
    - Source: `Your { -brand-product-name } profile contains unencrypted databases, but this build of { -brand-product-name } is configured to require encryption. { -brand-product-name } cannot migrate existing data automatically. Dis…`
    - Suggest: `Skeakelje de fersiferingseask út`
    - The source means "Disable the encryption requirement", which needs a noun. "fereaske" means "required", not "requirement", so the compound is ungrammatical.

### D. Terminology, register & consistency

- `csp-ignored-because-of-directive` — `dom/dom/csp.ftl` — 'directive' is left in English, while the file translates it as 'ynstruksje'.
    - Current: `de directive fan`
    - Source: `Content-Security-Policy: Ignoring ‘{ $ignored }’ because of ‘{ $directive }’ directive.`
    - Suggest: `de ynstruksje fan`
    - Other csp.ftl strings render 'directive' as 'ynstruksje' (e.g. 'Sandbox-ynstruksje', '-ynstruksje ûntfongen').
- `csp-invalid-sandbox-flag` — `dom/dom/csp.ftl` — The English verb 'parse' is left in, while the rest of the file uses 'ferwurkje'.
    - Current: `net parse`
    - Source: `Content-Security-Policy: Couldn’t parse invalid sandbox flag ‘{ $flag }’`
    - Suggest: `net ferwurkje`
    - The other 'Couldn't parse' strings in csp.ftl are rendered 'Koe … net ferwurkje'. 'parse' is not a Frisian verb.
- `html-parser-error-heading-when-heading-open` — `dom/dom/htmlparser.ftl` — The ordinary English word "Heading" was left untranslated.
    - Current: `Heading kin gjin bern wêze fan in oare heading.`
    - Source: `Heading cannot be a child of another heading.`
    - Suggest: `In kop kin gjin bern wêze fan in oare kop.`
    - In the source, "heading" is plain prose, not a quoted keyword or tag name. The rest of the file translates such terms (begjintag, elemint, sel).

### E. Typography, punctuation & spacing

- `about-logins-import-report-description2` — `browser/browser/aboutLogins.ftl` — pippki-reset-password-confirmation-message · add-exception-invalid-header · monitor-header-content-signed-in · profiler-popup-presets-networking-with-logs-description · perftools-presets-networking-with-logs-description · spotlight-focus-promo-subtitle · firefoxview-tabpickup-description · redirect-warning-with-popup-message · ipprotection-locations-subview-promo.message · ipprotection-message-ba…
    - Source: `Passwords imported to { -brand-short-name }.`
- `smartwindow-tasks-chat-limit-reached` — `browser/browser/aiWindow.ftl` — There is a double space between 'taak' and 'dy’t' in both plural variants.
    - Current: `in taak  dy’t`
    - Source: `{$count ->} [one] You’ve got { $count } active watch task, which is the current limit. To create a new task, go to <a data-l10n-name="tasks">about:smartwindowtasks</a> and delete one you no longer need. [other] You’ve g…`
    - Suggest: `in taak dy’t`
    - The extra space is in the text the user reads and shows up on screen.
- `smartwindow-tasks-page-empty-description` — `browser/browser/aiWindow.ftl` — `smartwindow-tasks-page-empty-description` uses a straight apostrophe
    - Current: `Meitsje in taak oan om prizen of ynhâld op siden dy't jo kieze te folgjen. Jo krije in melding as { -smart-window-brand-name } in oerienkomst fynt.`
    - Source: `Create a task to track prices or content on pages you choose. You’ll get notified when { -smart-window-brand-name } finds a match.`
    - The tree uses ’ 1922 times against 1 straight.
- `smartwindow-tasks-page-empty-description` — `browser/browser/aiWindow.ftl` — This string uses a straight apostrophe in “dy't”, but the locale uses the typographic one.
    - Current: `dy't`
    - Source: `Create a task to track prices or content on pages you choose. You’ll get notified when { -smart-window-brand-name } finds a match.`
    - Suggest: `dy’t`
    - The fy-NL convention is the typographic apostrophe, with 1,645 uses counted across the tree. The sibling string smartwindow-tasks-page-description already writes “dy’t”.
- `main-context-menu-bookmark-page` — `browser/browser/browserContext.ftl` — Added where en-US has none: add-engine-button (both search.ftl and preferences/addEngine.ftl) · quickactions-plugins · main-context-menu-bookmark-page.tooltiptext · main-context-menu-edit-bookmark.tooltiptext.
    - Source: `accesskey: m aria-label: Bookmark Page… tooltiptext: Bookmark page`
- `main-context-menu-bookmark-page-2` — `browser/browser/browserContext.ftl` — Tooltip text has an ellipsis that the source does not have.
    - Current: `tooltiptext: Blêdwizer foar side meitsje…`
    - Source: `aria-label: Bookmark Page… tooltiptext: Bookmark page`
    - Suggest: `tooltiptext: Blêdwizer foar side meitsje`
    - en-US tooltiptext is "Bookmark page" without ellipsis; only the aria-label has one.
- `main-context-menu-edit-bookmark-2` — `browser/browser/browserContext.ftl` — Tooltip adds an ellipsis that the source does not have.
    - Current: `tooltiptext: Blêdwizer bewurkje…`
    - Source: `aria-label: Edit Bookmark… tooltiptext: Edit bookmark`
    - Suggest: `tooltiptext: Blêdwizer bewurkje`
    - The en-US tooltiptext is "Edit bookmark" without ellipsis (only the aria-label has one).
- `html-parser-error-eof-after-lt` — `dom/dom/htmlparser.ftl` — There is a double space before the quoted ‘<’.
    - Current: `nei  ‘<’`
    - Source: `End of file after “<”.`
    - Suggest: `nei ‘<’`
    - Users can see the doubled space in the error message.
- `html-parser-error-lt-in-attribute-name` — `dom/dom/htmlparser.ftl` — Stray space before the full stop.
    - Current: `attribútnamme .`
    - Source: `“<” in attribute name. Probable cause: “>” missing immediately before.`
    - Suggest: `attribútnamme.`
    - A space before a sentence-ending full stop is a typographic error.
- `html-parser-error-nested-comment` — `dom/dom/htmlparser.ftl` — This string uses curly double quotes instead of the locale's curly single quotes.
    - Current: `“<!--”`
    - Source: `Saw “<!--” within a comment. Probable cause: Nested comment (not allowed).`
    - Suggest: `‘<!--’`
    - The locale convention is curly-single quotes, and every other string in this file uses ‘…’.
- `css-unknown-property` — `dom/dom/layout.ftl` — Opening quote is a right single quotation mark instead of a left one.
    - Current: `’{ $snippet }’`
    - Source: `Unknown property ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses curly single quotes ‘…’, and every other string in this file opens with ‘.
- `layout-compositor-animation-warning-content-too-large` — `dom/dom/layout.ftl` — Stray space after the opening bracket and a missing closing bracket.
    - Current: `( grutter as ({ $viewportLimitWidth }, { $viewportLimitHeight }) of`
    - Source: `Animation cannot be run on the compositor because the frame size ({ $frameWidth }, { $frameHeight }) is too large relative to the viewport (larger than ({ $viewportLimitWidth }, { $viewportLimitHeight })) or larger than…`
    - Suggest: `(grutter as ({ $viewportLimitWidth }, { $viewportLimitHeight })) of`
    - The source closes both brackets, "…))". The target leaves one open and adds a space inside it.
- `profile-selection-list-item` — `toolkit/toolkit/global/profileSelection.ftl` — A plain hyphen is used where the source has a dash; the locale's house dash is the en dash.
    - Current: `’ - Paad`
    - Source: `tooltiptext: Profile: ‘{ $name }’ — Path: ‘{ $path }’`
    - Suggest: `’ – Paad`
    - The source uses a dash as a separator. fy-NL conventions use the en dash, not a hyphen.

---

## 4. Appendix

### Dismissed by hand (37)

- `about-glean-metrics-table-settings-histograms-left-padding` — `toolkit/toolkit/about/aboutGlean.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; reason unclear
- `about-networking-ssl-tokens-restored` — `toolkit/toolkit/about/aboutNetworking.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; likely reason (inferred): The finding was likely wrong: this tree uses "ûnthâld" for "storage" (e.g. "Lokale ûnthâld" for Local Storage), so the original was already acceptable.
- `browser-neterror-short-desc-net-interrupt` — `browser/browser/aboutNetError.ftl` — pontoon-rejected (2026-12-14): rejected in Pontoon: FuCRYUMI0a4YWn6RR8XbLCpsI2M: <p>Old one was fine and correct.</p>
- `certificate-viewer-extended-key-usages` — `toolkit/toolkit/about/certviewer.ftl` — pontoon-rejected (2026-11-16): rejected in Pontoon without comment; reason unclear
- `certificate-viewer-key-usages` — `toolkit/toolkit/about/certviewer.ftl` — pontoon-rejected (2026-11-16): rejected in Pontoon without comment; reason unclear
- `changes-inline-stylesheet-label` — `devtools/client/changes.ftl` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; reason unclear
- `data-collection-run-studies` — `browser/browser/preferences/preferences.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; reason unclear
- `decoder-doctor-decode-error-message` — `browser/browser/browser.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `decoder-doctor-decode-warning-message` — `browser/browser/browser.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `dom-slow-addon-script-dialog-checkbox` — `dom/dom/dialogs.ftl` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; likely reason (inferred): The original's 'script' spelling matches the companion dialog message (warn text for the same dialog), which also uses 'script', so the suggestion would have made the dialog inconsistent.
- `dom-slow-addon-script-dialog-message` — `dom/dom/dialogs.ftl` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; likely reason (inferred): The finding's premise is wrong: the related dialog string (the checkbox) uses 'útwreidingsscript', not 'skript', so the original's 'script' is already consistent.
- `expand-sidebar-on-hover` — `browser/browser/sidebar.ftl` — Sidebar — sydbalke vs sidebalke: sidebar-resize-splitter, sidebar-open-tools-from-sidebar, expand-sidebar-on-hover, sidebar-context-menu-unpin-extension (sidebar.ftl); sidebar-customization-callout-callout-button, -dismiss-button, sidebar-callout-survey- (featureCallout.ftl); genai-onboarding-description (genai.ftl); pdfjs-views-manager-sidebar (viewer.ftl)
- `fxa-menu-sync-status-off` — `browser/browser/appmenu.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; likely reason (inferred): The original was probably already fine: the capitalised "Ut" follows the title-case "Off" in the source, and this tree writes capital Ú without its accent elsewhere ("Utwreidingen"), so lowercasing it to "út" wasn't wanted.
- `ipprotection-button-turn-vpn-off-1` — `browser/browser/ipProtection.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; likely reason (inferred): Likely deliberate: strings in this batch consistently leave the accent off a capital first letter (Utskeakelje, Ofbylding, Unbetroubere, Untdek), so adding Ú breaks that pattern.
- `ipprotection-connection-status-blocked-error-description-1` — `browser/browser/ipProtection.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `markup-context-menu-break-on-node-removal` — `devtools/client/inspector.ftl` — pontoon-rejected (2026-12-15): rejected in Pontoon: FuCRYUMI0a4YWn6RR8XbLCpsI2M: <p>‘Node’ should not be translated being an English term.</p>
- `newtab-picture-header-date` — `browser/browser/newtab/newtab.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; likely reason (inferred): Likely deliberate: strings in this batch consistently leave the accent off a capital first letter (Ofbylding, Utskeakelje, Unbetroubere, Untdek), so adding Ô breaks that pattern.
- `newtab-picture-menu-show-photo2` — `browser/browser/newtab/newtab.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; likely reason (inferred): Likely deliberate: strings in this batch consistently leave the accent off a capital first letter (Ofbylding, Utskeakelje, Unbetroubere, Untdek), so adding Ô breaks that pattern.
- `newtab-picture-show-button2` — `browser/browser/newtab/newtab.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; likely reason (inferred): Likely deliberate: strings in this batch consistently leave the accent off a capital first letter (Ofbylding, Utskeakelje, Unbetroubere, Untdek), so adding Ô breaks that pattern.
- `newtab-privacy-message-promo-monitor-1` — `browser/browser/newtab/newtab.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `newtab-shortcuts-highlight-title` — `browser/browser/newtab/newtab.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; reason unclear
- `onboarding-new-tabs-subtitle` — `browser/browser/newtab/onboarding.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `policy-DisableMacOSUserPolicies` — `browser/browser/policies/policies-descriptions.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `profiles-delete-profile-failed-message` — `toolkit/toolkit/about/aboutProfiles.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `protections-panel-not-found-label` — `browser/browser/protectionsPanel.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; reason unclear
- `protections-vpn-banner-content` — `browser/browser/protections.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; reason unclear
- `restart-required-unsaved-work-answer` — `browser/browser/aboutRestartRequired.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; reason unclear
- `sanitize-button-clearing` — `browser/browser/sanitize.ftl` — pontoon-rejected (2026-11-16): rejected in Pontoon without comment; reason unclear
- `sec-error-no-slot-selected` — `toolkit/toolkit/neterror/nsserrors.ftl` — pontoon-rejected (2026-11-16): rejected in Pontoon without comment; reason unclear
- `security-technical-broken-encryption` — `browser/browser/pageInfo.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; likely reason (inferred): Likely deliberate: strings in this batch consistently leave the accent off a capital first letter (Unbetroubere, Utskeakelje, Ofbylding, Untdek), so adding Û breaks that pattern.
- `sidebar-context-menu-unpin-extension` — `browser/browser/sidebar.ftl` — Sidebar — sydbalke vs sidebalke: sidebar-resize-splitter, sidebar-open-tools-from-sidebar, expand-sidebar-on-hover, sidebar-context-menu-unpin-extension (sidebar.ftl); sidebar-customization-callout-callout-button, -dismiss-button, sidebar-callout-survey- (featureCallout.ftl); genai-onboarding-description (genai.ftl); pdfjs-views-manager-sidebar (viewer.ftl)
- `sidebar-open-tools-from-sidebar` — `browser/browser/sidebar.ftl` — Sidebar — sydbalke vs sidebalke: sidebar-resize-splitter, sidebar-open-tools-from-sidebar, expand-sidebar-on-hover, sidebar-context-menu-unpin-extension (sidebar.ftl); sidebar-customization-callout-callout-button, -dismiss-button, sidebar-callout-survey- (featureCallout.ftl); genai-onboarding-description (genai.ftl); pdfjs-views-manager-sidebar (viewer.ftl)
- `sidebar-resize-splitter` — `browser/browser/sidebar.ftl` — Sidebar — sydbalke vs sidebalke: sidebar-resize-splitter, sidebar-open-tools-from-sidebar, expand-sidebar-on-hover, sidebar-context-menu-unpin-extension (sidebar.ftl); sidebar-customization-callout-callout-button, -dismiss-button, sidebar-callout-survey- (featureCallout.ftl); genai-onboarding-description (genai.ftl); pdfjs-views-manager-sidebar (viewer.ftl)
- `sidebar-syncedtabs-context-copy-tab-group-links` — `browser/browser/sidebar.ftl` — pontoon-rejected (2026-12-15): rejected in Pontoon: FuCRYUMI0a4YWn6RR8XbLCpsI2M: <p>‘nei’ feels more appropriate than ‘in’</p>
- `spotlight-public-wifi-vpn-body` — `browser/browser/newtab/asrouter.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `storage-tree-labels-local-storage` — `devtools/client/storage.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `warn-disk-space-quit` — `browser/installer/nsisstrings.ftl` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; reason unclear

_One line each in `locales/fy-NL/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (106)

- `PermissionsPolicyUnsupportedFeatureName` — `dom/chrome/security/security.properties` — auto-suggest (2026-11-13, string e4a3977e): unreliable finding: The inconsistency is with another file I can't see, and 'Machtigingenbelied' is a valid compound in itself.
- `about-about-note` — `toolkit/toolkit/about/aboutAbout.ftl` — auto-suggest (2026-11-13, string a2d1b9ac): unreliable finding: 'se wearden nedich hawwe' (they need values) is a loose but acceptable rendering of requiring query strings; the change is stylistic.
- `about-logins-confirm-delete-all-sync-dialog-message` — `browser/browser/aboutLogins.ftl` — auto-suggest (2026-11-30, string 0b304706): unreliable finding: 'smyt it fan { -brand-short-name }' can be read as 'throws it off/from', with 'fan' as a preposition rather than a missing particle. The parallel string can't be checked here, so I can't confirm a defect.
- `about-logins-import-report-error` — `browser/browser/aboutLogins.ftl` — auto-suggest (2026-11-30, string 6f320b6d): unreliable finding: The finding has no readable summary or quote, so no specific defect can be confirmed.
- `about-networking-dns-lookup-button` — `toolkit/toolkit/about/aboutNetworking.ftl` — auto-suggest (2026-11-13, string fda9ad3a): unreliable finding: 'Omsette' (convert) is a plausible rendering of resolving a host name to an address; the alternative is a terminology preference.
- `about-pdf-dropzone-error-generic` — `toolkit/toolkit/about/aboutPDF.ftl` — auto-suggest (2026-11-13, string 29e2aa4c): unreliable finding: 'oplaad' may be used as a noun for 'upload'; an error cannot be confirmed.
- `about-processes-inference-process` — `toolkit/toolkit/about/aboutProcesses.ftl` — auto-suggest (2026-11-13, string 3d31c74c): unreliable finding: 'Konklúzje' is a reasonable translation of 'inference'; keeping the English term would be a style choice.
- `about-reader-font-weight-light` — `toolkit/toolkit/about/aboutReader.ftl` — auto-suggest (2026-11-13, string afe6897f): Frisian 'ljocht' means both bright and not heavy, like Dutch 'licht', so it is correct as a font-weight label.
- `about-reader-load-error` — `toolkit/toolkit/about/aboutReader.ftl` — auto-suggest (2026-11-13, string 6417d230): unreliable finding: The current wording is grammatical in a compact error-message style; the suggestion is a rewording preference.
- `about-telemetry-events-section` — `toolkit/toolkit/about/aboutTelemetry.ftl` — auto-suggest (2026-11-13, string b9fd65a9): unreliable finding: 'Eveneminten' is a plausible rendering of technical events; choosing 'Barrens' is a stylistic preference.
- `about-telemetry-no-search-results-all` — `toolkit/toolkit/about/aboutTelemetry.ftl` — auto-suggest (2026-11-13, string 3d422b07): unreliable finding: 'yn watfoar seksje' can be read as 'in any section'; the finding can't be confirmed as an error.
- `about-webauthn-auth-info-preferred-platform-uv-attempts` — `toolkit/toolkit/about/aboutWebauthn.ftl` — auto-suggest (2026-11-13, string 1410029f): unreliable finding: The source itself is ambiguous about what 'Preferred' modifies, and no specific error is shown.
- `about-webauthn-confirm-deletion-label` — `toolkit/toolkit/about/aboutWebauthn.ftl` — auto-suggest (2026-11-13, string f78abc98): unreliable finding: 'Jo geane fuortsmite:' (gean + infinitive) is natural Frisian for 'you are about to delete'; the suggestion is stylistic.
- `about-webrtc-dropped-frames-label` — `toolkit/toolkit/about/aboutWebrtc.ftl` — auto-suggest (2026-11-13, string 45593bf0): unreliable finding: 'Ferlerne frames' is an acceptable rendering of dropped frames; the claimed collision cannot be verified as a defect here.
- `about-webrtc-ice-restart-count-label` — `toolkit/toolkit/about/aboutWebrtc.ftl` — auto-suggest (2026-11-13, string 4f448a73): unreliable finding: The label is understandable as is; the suggested change is a stylistic rewording.
- `about-webrtc-max-padding-bytes-sec` — `toolkit/toolkit/about/aboutWebrtc.ftl` — auto-suggest (2026-11-13, string e4cdd785): Frisian 'opfolling' derives from 'opfolje' (fill up), i.e. filling/padding like Dutch 'opvulling', not 'succession'.
- `aboutdialog-update-downloading` — `browser/browser/aboutDialog.ftl` — auto-suggest (2026-11-05, string 6e268c55): The translation uses the en dash (–), which is the measured fy-NL house dash (en 95 vs em 26).
- `add-exception-valid-long` — `security/manager/security/certificates/certManager.ftl` — auto-suggest (2026-11-05, string 0a1083c4): The double space between sentences is also present in the en-US source.
- `addon-detail-homepage-label` — `toolkit/toolkit/about/aboutAddons.ftl` — auto-suggest (2026-11-13, string 83a8899b): unreliable finding: Both Startside and Begjinside are used in the tree; nothing shows which one is the established term.
- `autofill-delete-payment-method-os-prompt-windows` — `toolkit/toolkit/formautofill/formAutofill.ftl` — auto-suggest (2026-11-05, string 6c642735): "bewarre betellingsgegevens" is an adequate rendering of "stored payment method information"; no meaning is changed.
- `browser-window-restore-down-button` — `browser/browser/browser.ftl` — auto-suggest (2026-11-30, string a4e16a4d): unreliable finding: The calque is an understandable rendering of 'Restore Down'; replacing it is a rewording/preference, not a confirmed error.
- `cert-error-inadequate-cert-type` — `toolkit/toolkit/neterror/certError.ftl` — auto-suggest (2026-11-13, string e33246ee): unreliable finding: 'net brûkt wurde mei' is regular Frisian subordinate-clause verb order; the finding quotes nothing specific.
- `cert-error-trust-expired-issuer` — `toolkit/toolkit/neterror/certError.ftl` — auto-suggest (2026-11-13, string 37e8a7b1): unreliable finding: 'útjousertifikaat' is a valid compound; the suggestion is a preference.
- `cert-error-trust-untrusted-issuer` — `toolkit/toolkit/neterror/certError.ftl` — auto-suggest (2026-11-13, string b46b36ec): unreliable finding: 'útjousertifikaat' is a valid compound; the suggestion is a preference.
- `certificate-viewer-tab-ca` — `toolkit/toolkit/about/certviewer.ftl` — auto-suggest (2026-11-13, string 2ca6f651): unreliable finding: 'Organisaasjes' is a loose but understandable rendering for the CA tab; changing it is a preference.
- `config-pref-reset-button` — `mobile/android/mobile/android/aboutConfig.ftl` — auto-suggest (2026-11-13, string b40164ed): unreliable finding: 'Werinisjalisearje' is an acceptable rendering of 'Reset'; the suggested change is a preference.
- `console-timer-start` — `mobile/android/mobile/android/geckoViewConsole.ftl` — auto-suggest (2026-11-06, string 26e481e9): For 'starte' the Frisian past participle is 'start', so 'timer start' already means 'timer started'.
- `content-analysis-title` — `toolkit/toolkit/about/aboutSupport.ftl` — auto-suggest (2026-11-06, string c8afba9e): Standard Frisian spelling is 'analyze' (cf. 'analyzearje'), so 'Ynhâldsanalyze' is correct.
- `customize-mode-downloads-button-autohide` — `browser/browser/customizeMode.ftl` — auto-suggest (2026-11-13, string 83092e65): unreliable finding: Elliptical 'wannear leech' is a normal compact UI label form; the rewrite is stylistic.
- `customize-mode-overflow-list-description` — `browser/browser/customizeMode.ftl` — auto-suggest (2026-11-13, string 95ff2d39): unreliable finding: 'hjirnei ta' is valid Frisian for 'to here'; 'hjirhinne' is a stylistic alternative.
- `customkeys-dev-storage` — `browser/browser/customkeys.ftl` — auto-suggest (2026-11-13, string ca9de157): unreliable finding: I can't confirm that 'Unthâld' differs from the existing fy-NL devtools term for Storage; it may be the established term.
- `debugger-editor-disable-breakpoints-on-line` — `devtools/client/debugger.ftl` — auto-suggest (2026-12-14, string d8bfffb5): unreliable finding: The sibling strings that supposedly use 'Brekpunt' can't be checked, and keeping the English 'breakpoint' is a plausible deliberate choice in the debugger.
- `debugger-editor-enable-breakpoints-on-line` — `devtools/client/debugger.ftl` — auto-suggest (2026-12-14, string 4ebbb239): unreliable finding: The sibling strings that supposedly use 'Brekpunt' can't be checked, and keeping the English 'breakpoint' is a plausible deliberate choice in the debugger.
- `debugger-editor-remove-breakpoints-on-line` — `devtools/client/debugger.ftl` — auto-suggest (2026-12-14, string fb8d9a23): unreliable finding: The sibling strings that supposedly use 'Brekpunt' can't be checked, and keeping the English 'breakpoint' is a plausible deliberate choice in the debugger.
- `default-browser-prompt-message-pin` — `browser/browser/defaultBrowserNotification.ftl` — auto-suggest (2026-11-13, string e9afb489): unreliable finding: Frisian compounds often use 'hant-' (e.g. 'hantekening'), so I can't confirm that 'hantberik' is a misspelling.
- `delete-profile-autofill` — `browser/browser/profiles.ftl` — auto-suggest (2026-11-13, string ade01672): unreliable finding: Betelmetoaden is a valid Frisian compound; the claimed other term cannot be verified here.
- `delete-user-cert-impact` — `security/manager/security/certificates/certManager.ftl` — auto-suggest (2026-11-13, string 15833eb6): unreliable finding: Frisian spelling writes initial i-sounds with y (e.g. 'ynformaasje'), so 'ydentifisearjen' is plausibly correct.
- `download-private-browsing-delete2` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-13, string db0c52e1): unreliable finding: 'fan priveefinsters út' is a normal Frisian circumposition (like Dutch 'vanuit'), so the 'út' is not clearly stray.
- `extension-controlled-enable` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-13, string 4306db3f): unreliable finding: The finding only lists string IDs and names no defect, and I see no typography problem in this translation.
- `fp-neterror-offline-intro-2` — `toolkit/toolkit/neterror/netError.ftl` — auto-suggest (2026-11-30, string a57a99fc): unreliable finding: The finding is only a garbled list of unrelated string IDs and states no checkable defect.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/fy-NL/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (61)

- `addon-confirm-install-some-unsigned-message` — `browser/browser/addonNotifications.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `downloads-files-not-downloaded` — `browser/browser/downloads.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `genai-settings-chat-gemini-links` — `browser/browser/genai.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `genai-shortcuts-selected-warning` — `browser/browser/genai.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `genai-shortcuts-selected-warning-generic` — `browser/browser/genai.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `firefoxview-spotlight-promo-primarybutton` — `browser/browser/newtab/asrouter.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `fxa-menu-message-sync-devices-secondary-text2` — `browser/browser/newtab/asrouter.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `mr2022-onboarding-pin-image-alt` — `browser/browser/newtab/onboarding.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `return-to-amo-addon-title` — `browser/browser/newtab/onboarding.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `places-locked-prompt` — `browser/browser/places.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `security-browsing-protection` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `protections-panel-cross-site-tracking-cookies` — `browser/browser/protectionsPanel.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `safeb-blocked-addon-page-short-desc` — `browser/browser/safebrowsing/blockedSite.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `safeb-blocked-unwanted-page-title` — `browser/browser/safebrowsing/blockedSite.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `screenshots-generic-error-title` — `browser/browser/screenshots.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `tabbrowser-confirm-caretbrowsing-message` — `browser/browser/tabbrowser.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `tabbrowser-empty-private-tab-title` — `browser/browser/tabbrowser.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `about-debugging-setup-intro` — `devtools/client/aboutdebugging.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `css-compatibility-default-message` — `devtools/client/tooltips.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `inactive-css-not-grid-or-flex-container-or-multicol-container` — `devtools/client/tooltips.ftl` — raised by `legacy`, withdrawn 2026-09-03

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (721)

- `browser-neterror-short-desc-net-reset` — `browser/browser/aboutNetError.ftl` — fixed 2026-12-21
- `browser-neterror-short-desc-unknown-protocol-found` — `browser/browser/aboutNetError.ftl` — fixed 2026-12-21
- `about-unloads-column-weight` — `browser/browser/aboutUnloads.ftl` — fixed 2026-12-21
- `ai-smart-form-fill-other-tabs-heading` — `browser/browser/aiWindow.ftl` — fixed 2026-12-21
- `smartwindow-onboarding-memories-description` — `browser/browser/aiWindow.ftl` — fixed 2026-12-21
- `urlbar-result-sports-status-final` — `browser/browser/browser.ftl` — fixed 2026-12-21
- `sidebar-bookmarks-context-menu-delete-bookmark2` — `browser/browser/sidebar.ftl` — fixed 2026-12-21
- `tabbrowser-manager-current-window-tab-group-collapsed` — `browser/browser/tabbrowser.ftl` — fixed 2026-12-21
- `tabbrowser-manager-current-window-tab-group-collapsed` — `browser/browser/tabbrowser.ftl` — fixed 2026-12-21
- `animation-inspector-css-animation-name` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-21
- `animation-inspector-css-transition-name` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-21
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-21
- `animation-inspector-tooltip-duration` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-21
- `debugger-editor-jump-to-generated-location` — `devtools/client/debugger.ftl` — fixed 2026-12-21
- `debugger-editor-jump-to-original-location` — `devtools/client/debugger.ftl` — fixed 2026-12-21
- `memory-dominator-tree-state-fetching-full` — `devtools/client/memory.ftl` — fixed 2026-12-21
- `memory-heap-field-shallow-size` — `devtools/client/memory.ftl` — fixed 2026-12-21
- `network-request-list-start-performance-analysis` — `devtools/client/netmonitor.ftl` — fixed 2026-12-21
- `SpeculationRulesPrefetchDocumentBytesExceeded` — `dom/chrome/dom/dom.properties` — fixed 2026-12-21
- `a11y-role-highlight` — `dom/dom/accessible.ftl` — fixed 2026-12-21
- `dom-connection-failure` — `dom/dom/dom.ftl` — fixed 2026-12-21
- `dom-form-validation-step-mismatch` — `dom/dom/form-validation.ftl` — fixed 2026-12-21
- `dom-form-validation-text-too-long` — `dom/dom/form-validation.ftl` — fixed 2026-12-21
- `about-networking-ssl-tokens-tokens-size` — `toolkit/toolkit/about/aboutNetworking.ftl` — fixed 2026-12-21
- `about-processes-column-cpu-total-tab2` — `toolkit/toolkit/about/aboutProcesses.ftl` — fixed 2026-12-21
- `about-processes-column-memory-resident-tab2` — `toolkit/toolkit/about/aboutProcesses.ftl` — fixed 2026-12-21
- `certificate-viewer-directory-name` — `toolkit/toolkit/about/certviewer.ftl` — fixed 2026-12-21
- `notification-disable-when-closed` — `toolkit/toolkit/global/alert.ftl` — fixed 2026-12-21
- `keyboard-key-end` — `toolkit/toolkit/global/keys.ftl` — fixed 2026-12-21
- `keyboard-key-right` — `toolkit/toolkit/global/keys.ftl` — fixed 2026-12-21
- `neterror-short-desc-basic-http-auth-disabled` — `toolkit/toolkit/neterror/netError.ftl` — fixed 2026-12-21
- `neterror-short-desc-connection-failure` — `toolkit/toolkit/neterror/netError.ftl` — fixed 2026-12-21
- `neterror-short-desc-corrupted-content` — `toolkit/toolkit/neterror/netError.ftl` — fixed 2026-12-21
- `neterror-short-desc-deceptive-blocked` — `toolkit/toolkit/neterror/netError.ftl` — fixed 2026-12-21
- `neterror-short-desc-is-printing` — `toolkit/toolkit/neterror/netError.ftl` — fixed 2026-12-21
- `neterror-short-desc-malware-blocked` — `toolkit/toolkit/neterror/netError.ftl` — fixed 2026-12-21
- `neterror-short-desc-xfo-blocked` — `toolkit/toolkit/neterror/netError.ftl` — fixed 2026-12-21
- `about-logins-import-report-page-title` — `browser/browser/aboutLogins.ftl` — fixed 2026-12-02
- `error-try-again` — `browser/browser/aboutRobots.ftl` — fixed 2026-12-02
- `about-unloads-column-sortweight` — `browser/browser/aboutUnloads.ftl` — fixed 2026-12-02
