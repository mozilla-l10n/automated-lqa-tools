# Firefox l10n QA — sk

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `5a97c93e7c1b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3a1edb37dd02` |
| **Previous run** | 2026-12-14 @ `292f03ca723b` |
| **Mode** | incremental |
| **Strings reviewed this run** | 814 of 18,940 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for sk: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (43)

- `csp-report-uri-parse-error` — `dom/dom/csp.ftl` — "couldn't parse report URI" is translated as "couldn't process the report", so the URI isn't mentioned.
    - Current: `Nebolo možné spracovať správu:`
    - Source: `Content-Security-Policy: couldn’t parse report URI: { $uri }`
    - Suggest: `Nebolo možné spracovať URI správy:`
    - The en-US and the developer comment are about the report URI failing to parse, not the report itself.
- `csp-ignoring-invalid-report-group` — `dom/dom/csp.ftl` — "report-to directive group" is translated as "skupina príkazov" (group of commands), and report-to is dropped.
    - Current: `Ignoruje sa skupina príkazov ‘{ $group }’`
    - Source: `Content-Security-Policy: Ignoring report-to directive group ‘{ $group }’ with invalid token ‘{ $character }’.`
    - Suggest: `Ignoruje sa skupina ‘{ $group }’ direktívy report-to`
    - The source names the report-to directive. "Príkazy" means commands and is not the term used for directives elsewhere in this file.
- `csp-strict-dynamic-without-hash-or-nonce` — `dom/dom/csp.ftl` — "with no valid nonce or hash" is translated as "with an invalid nonce and hash".
    - Current: `s neplatným nonce a hash`
    - Source: `Content-Security-Policy: Keyword ‘strict-dynamic’ within “{ $directive }” with no valid nonce or hash might block all scripts from loading`
    - Suggest: `bez platného nonce alebo hashu`
    - The source covers the case where there is no valid nonce or hash, including when they are absent. The translation only describes having an invalid nonce and an invalid hash.
- `csp-upgrade-insecure-request` — `dom/dom/csp.ftl` — "insecure request" is translated as "nebezpečná" (dangerous), not "nezabezpečená" (unsecured).
    - Current: `Mení sa nebezpečná požiadavka`
    - Source: `Content-Security-Policy: Upgrading insecure request ‘{ $url }’ to use ‘{ $scheme }’`
    - Suggest: `Mení sa nezabezpečená požiadavka`
    - "Insecure" means not secured, as in csp-block-all-mixed-content ("nezabezpečená požiadavka"). "Nebezpečná" means dangerous, which is a different claim.
- `csp-report-invalid-uri` — `dom/dom/csp.ftl` — Straight double quotes are used where the locale convention is curly double quotes.
    - Current: `"{ $uri }"`
    - Source: `Content-Security-Policy: Tried to send report to invalid URI: “{ $uri }”`
    - Suggest: `“{ $uri }”`
    - The locale convention is curly double quotes, and the source uses “ ”.
- `csp-report-only-generic-violation` — `dom/dom/csp.ftl` — The closing quotation mark is an opening-style “ instead of ”.
    - Current: `“{ $directive }“`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block the loading of a resource ({ $effectiveDirective }) at { $source } because it violates the following directive: “{ $directive }”`
    - Suggest: `“{ $directive }”`
    - The source closes with ” and so does the matching non-report-only string. This one ends with the wrong mark.
- `csp-ignoring-directive-without-values` — `dom/dom/csp.ftl` — The closing single quote is ‘ instead of ’.
    - Current: `‘{ $directive }‘`
    - Source: `Content-Security-Policy: Ignoring ‘{ $directive }’ since it does not contain any parameters.`
    - Suggest: `‘{ $directive }’`
    - The source closes with ’. The translation uses an opening-style quote at both ends.
- `dom-deprecated-window-controllers` — `dom/dom/deprecations.ftl` — The feminine pronoun "ju" doesn't agree with anything; the subject "Používanie" is neuter and the API names have no gender.
    - Current: `Nepoužívajte ju na detekciu UA.`
    - Source: `window.controllers/Controllers is deprecated. Do not use it for UA detection.`
    - Suggest: `Nepoužívajte ho na detekciu UA.`
    - The second sentence refers back to window.controllers/Controllers (en-US "it"). "ju" is feminine accusative, but nothing in the first sentence is feminine. This is an agreement error.
- `dom-fullscreen-denied-mouse-event-only-left-button` — `dom/dom/dom.ftl` — The adverb "zvnútra" is wrongly written as two words.
    - Current: `z vnútra`
    - Source: `Request for fullscreen was denied because Element.requestFullscreen() was called from inside a mouse event handler not triggered by left mouse button.`
    - Suggest: `zvnútra`
    - In Slovak the adverb meaning "from inside" is written as one word, "zvnútra".
- `dom-deprecated-testing-method` — `dom/dom/deprecations.ftl` — A space was added inside the code identifier deprecatedMethod().
    - Current: `deprecatedMethod ()`
    - Source: `TestingDeprecatedInterface.deprecatedMethod() is a testing-only method and this is its testing deprecation message.`
    - Suggest: `deprecatedMethod()`
    - The en-US gives the method call as TestingDeprecatedInterface.deprecatedMethod() with no space. A code identifier should be copied exactly.
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — The translation drops "containing", so it says any element of the document instead of the elements that contain the document.
    - Current: `minimálne jeden prvok dokumentu nie je iframe`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `minimálne jeden z prvkov obsahujúcich dokument nie je iframe`
    - The en-US says "one of the document's containing elements", meaning the frames that contain the document. "jeden prvok dokumentu" means any element inside the document, which is a different and misleading condition.
- `dom-fullscreen-denied-moved-document` — `dom/dom/dom.ftl` — The translation says the element moved the document, but the source means the element moved to another document.
    - Current: `prvok, ktorý o to požiadal, presunul dokument`
    - Source: `Request for fullscreen was denied because requesting element has moved document.`
    - Suggest: `prvok, ktorý o to požiadal, bol presunutý do iného dokumentu`
    - The en-US 'requesting element has moved document' means the element now belongs to a different document. The sk says the element moved the document, which is a different statement.
- `dom-fullscreen-exit-window-focus` — `dom/dom/dom.ftl` — The word 'preto' ('therefore') is used where 'pretože' ('because') is needed, so cause and effect are reversed.
    - Current: `bol ukončený, preto v popredí`
    - Source: `Exited fullscreen because a window was focused.`
    - Suggest: `bol ukončený, pretože v popredí`
    - The source says fullscreen ended because a window was focused. With 'preto' the sk says fullscreen ended, therefore a window is in the foreground.
- `html-parser-encoding-speculation-fail-meta` — `dom/dom/htmlparser.ftl` — 'Reparsed' is translated as 'upravený' ('modified') instead of 'parsed again'.
    - Current: `Začiatok dokumentu bol upravený`
    - Source: `The start of the document was reparsed, because there were non-ASCII characters before the meta tag that declared the encoding. The meta should be the first child of head without non-ASCII comments before.`
    - Suggest: `Začiatok dokumentu bol spracovaný znova`
    - The start of the document is parsed again, not modified. The sibling string speculation-fail-2022 correctly uses 'spracovaný znova'.
- `html-parser-encoding-speculation-fail-xml` — `dom/dom/htmlparser.ftl` — 'Reparsed' is translated as 'upravený' ('modified') instead of 'parsed again'.
    - Current: `Začiatok dokumentu bol upravený`
    - Source: `The start of the document was reparsed, because there were non-ASCII characters in the part of the document that was unsuccessfully searched for a meta tag before falling back to the XML declaration syntax. A meta tag a…`
    - Suggest: `Začiatok dokumentu bol spracovaný znova`
    - The start of the document is parsed again, not modified. The sibling string speculation-fail-2022 correctly uses 'spracovaný znova'.
- `html-parser-encoding-no-decl` — `dom/dom/htmlparser.ftl` — A comma is missing, so the three alternatives read as 'in the HTTP header by means of a meta tag'.
    - Current: `v hlavičke HTTP Content-Type pomocou značky meta`
    - Source: `The character encoding of the document was not declared, so the encoding was guessed from content. The character encoding needs to be declared in the Content-Type HTTP header, using a meta tag, or using a byte order mar…`
    - Suggest: `v hlavičke HTTP Content-Type, pomocou značky meta`
    - The source lists three separate ways to declare the encoding: the HTTP header, a meta tag, or a BOM. Without the comma, the sk merges the first two.
- `html-parser-encoding-detector-reload` — `dom/dom/htmlparser.ftl` — A comma is missing, so the three alternatives read as 'in the HTTP header by means of a meta tag'.
    - Current: `v hlavičke HTTP Content-Type pomocou značky meta`
    - Source: `The character encoding of the document was not declared, and the encoding was guessable from content only late. This caused the document to be reloaded. The character encoding needs to be declared in the Content-Type HT…`
    - Suggest: `v hlavičke HTTP Content-Type, pomocou značky meta`
    - The source lists three separate ways to declare the encoding: the HTTP header, a meta tag, or a BOM. Without the comma, the sk merges the first two.
- `html-parser-encoding-error-frame` — `dom/dom/htmlparser.ftl` — A comma is missing, so the three alternatives read as 'in the HTTP header by means of a meta tag'.
    - Current: `v hlavičke HTTP Content-Type pomocou značky meta`
    - Source: `The byte stream was erroneous according to the character encoding that was inherited from the parent document. The character encoding needs to be declared in the Content-Type HTTP header, using a meta tag, or using a by…`
    - Suggest: `v hlavičke HTTP Content-Type, pomocou značky meta`
    - The source lists three separate ways to declare the encoding: the HTTP header, a meta tag, or a BOM. Without the comma, the sk merges the first two.
- `html-parser-error-not-semicolon-terminated` — `dom/dom/htmlparser.ftl` — "Semicolon" is translated as "dvojbodka" (colon) instead of "bodkočiarka".
    - Current: `ukončená dvojbodkou`
    - Source: `Named character reference was not terminated by a semicolon. (Or “&” should have been escaped as “&amp;”.)`
    - Suggest: `ukončená bodkočiarkou`
    - The en-US says the reference was not terminated by a semicolon (;). "Dvojbodka" is a colon (:), so the message names the wrong character.
- `html-parser-error-unquoted-attribute-start-lt` — `dom/dom/htmlparser.ftl` — The adjective "uzatvárací" is used where the participle "uzatvárajúci" is needed.
    - Current: `uzatvárací túto značku`
    - Source: `“<” at the start of an unquoted attribute value. Probable cause: Missing “>” immediately before.`
    - Suggest: `uzatvárajúci túto značku`
    - "Uzatvárací" is a plain adjective and cannot take an object such as "túto značku". It needs the participle "uzatvárajúci", which the sibling string html-parser-error-unquoted-attribute-lt already uses.
- `html-parser-error-unquoted-attribute-start-equals` — `dom/dom/htmlparser.ftl` — "Duplicate" is left out, and straight single quotes are used instead of the curly-double quotes used everywhere else.
    - Current: `zatúlaný znak 'rovná sa'`
    - Source: `“=” at the start of an unquoted attribute value. Probable cause: Stray duplicate equals sign.`
    - Suggest: `zatúlaný duplicitný znak “=”`
    - The en-US gives the cause as a stray duplicate equals sign. The translation drops "duplicate", which makes the cause less precise. It also wraps the term in straight single quotes, unlike the “=” notation used in the rest of the file.
- `html-parser-error-heading-when-heading-open` — `dom/dom/htmlparser.ftl` — “Heading” is translated as “Hlavička” (header) instead of “Nadpis” (heading).
    - Current: `Hlavička nemôže byť potomkom inej hlavičky.`
    - Source: `Heading cannot be a child of another heading.`
    - Suggest: `Nadpis nemôže byť potomkom iného nadpisu.`
    - The error is about heading elements (h1–h6). “Hlavička” means header or head, which is a different HTML concept.
- `html-parser-error-no-select-in-table-scope` — `dom/dom/htmlparser.ftl` — The translation says “select” is not allowed in a table, but the source says no “select” element is open in table scope.
    - Current: `Prvok “select” nie je povolený v prvku tabuľky.`
    - Source: `No “select” in table scope.`
    - Suggest: `V rozsahu tabuľky sa nenachádza žiadny prvok “select”.`
    - The en-US reports that the parser found no open select element in table scope. The sk turns this into a rule that select is forbidden inside tables, which is a different error.
- `html-parser-error-deep-tree` — `dom/dom/htmlparser.ftl` — The translation drops “deep”, so it says the tree will be reduced to 513 elements instead of flattened to a depth of 513 elements.
    - Current: `Bude zúžený na 513 prvkov.`
    - Source: `The document tree is too deep. The tree will be flattened to be 513 elements deep.`
    - Suggest: `Bude sploštený na hĺbku 513 prvkov.`
    - The source limits the nesting depth to 513 levels. The sk reads as if the total number of elements becomes 513.
- `layout-principal-writing-mode-propagation-warning` — `dom/dom/layout.ftl` — Closing quote after “The Principal Writing Mode” is an opening curly quote instead of a closing one.
    - Current: `“The Principal Writing Mode“`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `“The Principal Writing Mode”`
    - Every other quotation in the string uses “…”; here the closing mark is “ instead of ”.
- `layout-principal-writing-mode-propagation-warning` — `dom/dom/layout.ftl` — Double space between “CSS” and “writing-mode” in the displayed text.
    - Current: `CSS  “writing-mode”`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `CSS “writing-mode”`
    - Users see the extra space in the console message. The source has a single space here.
- `layout-compositor-animation-warning-non-scaling-stroke` — `dom/dom/layout.ftl` — “non-scaling-stroke elements” is rendered as “elements without scaling”, which drops the stroke.
    - Current: `prvky bez zmeny mierky`
    - Source: `Animations of ‘transform’ on content containing non-scaling-stroke elements cannot be run on the compositor`
    - Suggest: `prvky s ťahom bez zmeny mierky (non-scaling-stroke)`
    - The source refers to elements that use a non-scaling stroke (vector-effect: non-scaling-stroke), not to elements that don't scale. The translation names a different condition.
- `layout-image-map-rect-bounds-error` — `dom/dom/layout.ftl` — Uses straight double quotes where the locale uses curly double quotes.
    - Current: `Atribút "coords" príkazu <area shape="rect"> nie je vo formáte "left,top,right,bottom".`
    - Source: `The “coords” attribute of the <area shape="rect"> tag is not in the “left,top,right,bottom” format.`
    - Suggest: `Atribút “coords” príkazu <area shape="rect"> nie je vo formáte “left,top,right,bottom”.`
    - The locale convention is curly double quotes, and the sibling strings in this file use “…”. The attribute value inside the HTML tag keeps its straight quotes.
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — Uses straight double quotes where the locale uses curly double quotes.
    - Current: `Atribút "coords" príkazu <area shape="poly"> nie je v požadovanom formáte "x1,y1,x2,y2 …".`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `Atribút “coords” príkazu <area shape="poly"> nie je v požadovanom formáte “x1,y1,x2,y2 …”.`
    - The locale convention is curly double quotes, and the sibling strings in this file use “…”.
- `css-pseudo-selector-end-or-user-action` — `dom/dom/layout.ftl` — The closing quote after the snippet placeholder is missing.
    - Current: `'{ $snippet }.`
    - Source: `Expected end of selector or a user action pseudo-class after pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `'{ $snippet }'.`
    - The source puts the snippet in quotes. The translation opens a quote but never closes it, unlike every sibling string.
- `css-attribute-selector-bad-value` — `dom/dom/layout.ftl` — 'v atribúte selektor' is ungrammatical and reverses the noun relationship; it should be 'v selektore atribútu'.
    - Current: `v atribúte selektor`
    - Source: `Expected identifier or string for value in attribute selector but found ‘{ $snippet }’.`
    - Suggest: `v selektore atribútu`
    - The source says 'in attribute selector'. The Slovak puts 'selektor' in the nominative after a locative noun, which is grammatically wrong. Sibling strings use 'v selektore atribútu'.
- `security-check-load-uri-error` — `dom/dom/security.ftl` — The impersonal 'nemožno načítať' makes the content the thing that can't be loaded, when the source says the content may not load the target.
    - Current: `nemožno načítať alebo odkazovať na`
    - Source: `Security Error: Content at { $source } may not load or link to { $target }.`
    - Suggest: `nemôže načítať alebo odkazovať na`
    - en-US: 'Content at { $source } may not load or link to { $target }' – the content is the subject doing the loading. 'Obsah … nemožno načítať' reads as 'the content cannot be loaded'. The sibling string security-check-same-origin-error correctly uses 'nemôže načítať'.
- `accessibility-infobar-text-label-issue-figure` — `devtools/shared/highlighters.ftl` — 'Figures' (HTML figure elements) is translated as 'Čísla' (numbers).
    - Current: `Čísla s voliteľnými titulkami`
    - Source: `Figures with optional captions should be labeled.`
    - Suggest: `Obrázky s voliteľnými popismi`
    - The check is about HTML <figure> elements with optional captions (figcaption), not numbers. Also, 'titulky' usually means subtitles, not captions.
- `css-media-query-expected-feature-name` — `dom/dom/layout.ftl` — Straight single quotes around the snippet, where the source and the sibling CSS messages use ‘ ’.
    - Current: `'{ $snippet }'`
    - Source: `Expected media feature name but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The source uses typographic quotes ‘…’, and so does the neighbouring string css-media-query-unexpected-token. This one uses straight ASCII quotes.
- `accessibility-enable-disabled-by-pref` — `devtools/client/accessibility.ftl` — Wrong preposition: a preference located in settings is "v nastaveniach", not "na nastaveniach".
    - Current: `predvoľby na nastaveniach súkromia`
    - Source: `Accessibility service can not be turned on. It is turned off via accessibility services privacy preference.`
    - Suggest: `predvoľby v nastaveniach súkromia`
    - In Slovak, something inside the settings is expressed with "v" + locative ("v nastaveniach"); "na nastaveniach" is ungrammatical in this context.
- `profile-locked-title` — `toolkit/toolkit/global/profileStartup.ftl` — "Close" is translated as "Restart" in the title and button label that close the running application.
    - Current: `Reštartovať { -brand-product-name }`
    - Source: `Close { -brand-product-name }`
    - Suggest: `Zavrieť { -brand-product-name }`
    - The en-US says "Close { -brand-product-name }". The developer comment says this string is also the label of the button that closes the running copy of the application. "Reštartovať" means "Restart", so the button is labelled with the wrong action.
- `smartwindow-tasks-panel-empty-description` — `browser/browser/aiWindow.ftl` — The plural "zmeny" doesn't agree with the singular feminine pronoun "ju" later in the sentence.
    - Current: `Opíšte zmeny, ktoré chcete sledovať`
    - Source: `Describe a change to watch for on pages you choose. { -smart-window-brand-name } will notify you when it finds it.`
    - Suggest: `Opíšte zmenu, ktorú chcete sledovať`
    - The en-US says "Describe a change" (singular), and the Slovak sentence later uses "ju" (singular feminine) to refer back to it. The plural "zmeny, ktoré" creates a number-agreement error.
- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — The placeholder runs "Príklady:" and both examples together on one line, but the developer comment asks for each on its own line.
    - Current: `Príklady: Nové slúchadlá JBL Tune 670NC do 50 dolárov (nerepasované). Recept na lasagne sa nachádza na domovskej stránke blogu.`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `Príklady: Nové slúchadlá JBL Tune 670NC do 50 dolárov (nerepasované). Recept na lasagne sa nachádza na domovskej stránke blogu.`
    - The developer comment says the placeholder's line breaks are kept on display and that "Examples:" and each example must be on separate lines. The en-US has three lines, but the sk text has none of these line breaks, so the examples will run together.
- `smartwindow-tasks-page-blocked-title` — `browser/browser/aiWindow.ftl` — The translation leaves out "tasks", so it says the Smart Window itself is blocked instead of its tasks.
    - Current: `{ -smart-window-brand-name } sú blokované`
    - Source: `{ -smart-window-brand-name } tasks are blocked in AI controls`
    - Suggest: `Úlohy v { -smart-window-brand-name } sú blokované`
    - The en-US says "{ -smart-window-brand-name } tasks are blocked in AI controls". The sk drops "Úlohy" (tasks), so it now says the whole feature is blocked. The other strings in this file render the phrase as "Úlohy v { -smart-window-brand-name }".
- `smartwindow-tasks-form-error-max-urls` — `browser/browser/aiWindow.ftl` — "Watch" (monitor) is translated as "pozrieť si" (view/look at), which gives the limit message a different meaning.
    - Current: `Môžete si pozrieť maximálne`
    - Source: `{$maxUrls ->} [one] You can watch up to { $maxUrls } page. Delete it to add another. [other] You can watch up to { $maxUrls } pages. Delete one to add another.`
    - Suggest: `Môžete sledovať maximálne`
    - Here "watch up to N pages" means monitoring pages. The rest of the feature uses "sledovať" for this. "Môžete si pozrieť" means "you can view/look at", which misstates what the limit applies to. The same wording appears in all plural variants.
- `xpath-bad-bang` — `dom/dom/xslt.ftl` — Straight single quotes used around ‘!’ instead of typographic quotes.
    - Current: `'!'`
    - Source: `XPath parse failure: ‘!’ unexpected, negation is not():`
    - Suggest: `‘!’`
    - The en-US uses typographic quotes ‘!’ and the sk locale predominantly uses curly quotes; straight apostrophes deviate from the convention.
- `whypaused-assert` — `devtools/shared/debugger-paused-reasons.ftl` — Wrong case after the preposition "na": the accusative "aserciu" is used where the locative "asercii" is needed.
    - Current: `Pozastavené na aserciu`
    - Source: `Paused on assertion`
    - Suggest: `Pozastavené na asercii`
    - "Paused on assertion" describes a location (where execution stopped). Here "na" needs the locative "na asercii", like "pozastavené na zarážke". The accusative "na aserciu" is ungrammatical in this context.
- `onboarding-many-tabs-subtitle` — `browser/browser/newtab/onboarding.ftl` — The opening question uses an infinitive ("Nechať otvorených veľa kariet?"), so it reads as an offer to leave tabs open instead of asking whether the user keeps many tabs open.
    - Current: `Nechať otvorených veľa kariet?`
    - Source: `Keep a lot of tabs open? Try your tabs on the side for a more streamlined view. Or keep it classic with tabs on the top. Switch anytime.`
    - Suggest: `Máte otvorených veľa kariet?`
    - The en-US "Keep a lot of tabs open?" is short for "Do you keep a lot of tabs open?" and asks about the user's habit. The Slovak infinitive question means "Should many tabs be left open?", which is a different question.

### ✅ Fixed since the last run (92)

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
- `ipp-activator-breakage-turn-off-warning` — `browser/browser/ipProtection.ftl` — The “turn off” warning was translated as the “sign in” variant, adding an instruction the source does not give.
    - Current: `Skúste sa prihlásiť alebo vypnúť VPN počas používania tejto webovej stránky.`
    - Source: `<strong>This website may not work with a VPN.</strong> Try turning VPN off while you use this website.`
    - Suggest: `Skúste vypnúť VPN počas používania tejto webovej stránky.`
    - en-US for this id is only “Try turning VPN off while you use this website.”; the sign-in suggestion belongs to ipp-activator-breakage-sign-in-warning, so both sk strings are now identical.
- `ipprotection-summer-promo-offramp-generic-description-default-browser-users-no-upgrade` — `browser/browser/ipProtection.ftl` — "more than 20 locations" is rendered as "až 20 ďalších lokalít" (up to 20 additional locations).
    - Current: `až 20 ďalších lokalít`
    - Source: `Use your { $maxUsage } GB and more than 20 locations for extra privacy to make your browsing harder to trace back to you.`
    - Suggest: `viac ako 20 lokalít`
    - The en-US says the user gets more than 20 locations. The Slovak says "up to 20 additional locations", which gives a different number: an upper limit of 20, or 20 on top of some other set, instead of more than 20 in total.
- `toolbar-button-mini-window` — `browser/browser/miniWindow.ftl` — "Miniatúrne" is wrongly capitalized mid-phrase, and every other Mini Window string uses lowercase.
    - Current: `Použiť Miniatúrne okno`
    - Source: `label: Mini Window tooltiptext: Use Mini Window`
    - Suggest: `Použiť miniatúrne okno`
    - Slovak doesn't capitalize common nouns or adjectives in the middle of a phrase. The rest of the file uses lowercase "miniatúrne okno".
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
- `newtab-sports-widget-follow-teams-title` — `browser/browser/newtab/newtab.ftl` — The translation drops "up to": it tells users to follow exactly N teams, not at most N.
    - Current: `Sledujte { $number } tímov`
    - Source: `{$number ->} [other] Follow up to { $number } teams`
    - Suggest: `Sledujte až { $number } tímov`
    - The source says "Follow up to { $number } teams", and the developer comment confirms $number is the maximum number of teams the user can follow. The Slovak reads as "Follow N teams". The same fix (add "až" or "najviac") applies to the one and few variants.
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
- `update-setting-write-failure-message2` — `browser/browser/preferences/preferences.ftl` — "Full control to this file" is weakened to "correct permissions", the file is no longer mentioned, and the sentence ends with a stray comma.
    - Current: `udelením správnych oprávnení pre skupinu Používatelia,`
    - Source: `{ -brand-short-name } encountered an error and didn’t save this change. Note that changing this update setting requires permission to write to the file below. You or a system administrator may be able to resolve the err…`
    - Suggest: `udelením úplného prístupu k tomuto súboru skupine Používatelia.`
    - The en-US gives a specific instruction: grant the Users group full control of this file. The Slovak only says to grant "correct permissions" to the group, which is vague and drops the file. The sentence also ends with a comma where it should end with a period.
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
- `sidebar-syncedtabs-context-copy-tab-group-links` — `browser/browser/sidebar.ftl` — The singular variants say "copy link into the group" instead of "copy the link in the group".
    - Current: `Kopírovať odkaz do skupiny`
    - Source: `label: {$linkCount ->} [1] Copy link in group [other] Copy { $linkCount } links in group`
    - Suggest: `Kopírovať odkaz v skupine`
    - The en-US "Copy link in group" copies the link that belongs to the tab group. "do skupiny" means "into the group", which describes the opposite direction. The few/other variants correctly use "v skupine".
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
- `contextMenuSearch` — `browser/chrome/browser/browser.properties` — Straight ASCII quotes where the rest of the file uses typographic quotes
    - Current: `Vyhľadať "%2$S" na webe pomocou %1$S`
    - Source: `Search %1$S for “%2$S”`
    - Suggest: `Vyhľadať „%2$S“ na webe pomocou %1$S`
    - The parallel string gnomeSearchProviderSearchWeb in the same file uses “%S”, and the en-US source uses curly quotes here too.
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
- `dialogTitleEdit` — `browser/chrome/browser/places/bookmarkProperties.properties` — Straight ASCII quotes where the file and locale use typographic quotes
    - Current: `Vlastnosti "%S"`
    - Source: `Properties for “%S”`
    - Suggest: `Vlastnosti „%S“`
    - The adjacent dialogTitleEditBookmark uses curly quotes (“%S”), as does the en-US source here; the straight quotes in this string are inconsistent within the same dialog family.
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
- `animation-inspector-script-animation-unnamed` — `devtools/client/animation-inspector.ftl` — "Script Animation" is rendered as "Skript animácie" (the script of an animation) instead of an animation driven by a script.
    - Current: `Skript animácie`
    - Source: `Script Animation`
    - Suggest: `Skriptová animácia`
    - en-US labels an animation created by a script. The Slovak names a script belonging to an animation, which is the wrong head noun.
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
- `storage-table-type-localstorage-hint` — `devtools/client/storage.ftl` — “local storage” rendered as “Miestne úložisko” while the tree label uses “Lokálne úložisko”.
    - Current: `Miestne úložisko môžete zobraziť a upraviť zvolením servera.`
    - Source: `View and edit the local storage by selecting a host. <a data-l10n-name="learn-more-link">Learn more</a>`
    - Suggest: `Lokálne úložisko môžete zobraziť a upraviť zvolením servera.`
    - storage-tree-labels-local-storage and startup.properties use “Lokálne úložisko”; the hint for the same storage type uses a different term in the same panel.
- `toolbox-local-mode-notice` — `devtools/client/toolbox.ftl` — `toolbox-local-mode-notice` quotes “Lokálneho režimu” but the string it names, `options-local-mode-label`, reads “Lokálny režim”
    - Current: `Tento dokument je možné načítať aj z “{ $url }” pomocou “Lokálneho režimu” vo Vývojárskych nástrojoch, ktorý je možné povoliť v paneli nastavení.`
    - Source: `This document could also be loaded from “{ $url }” using DevTools “Local Mode”, which can be enabled in the settings panel.`
    - Suggest: `Lokálny režim`
    - In the source this string quotes “Local Mode”, which is exactly the value of `options-local-mode-label` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- _…and 32 more._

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
| Strings | 18,940 |
| Missing strings | 0 |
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
| Access keys not in their label | 0 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 44 |

### Completeness

The locale is complete against the en-US source.

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 706, `curly-single` 116, `straight-double` 78, `german-double` 11 | **curly-double** |
| apostrophe | `typographic` 130, `straight` 68 | _mixed_ |
| ellipsis | `char` 457 | **char** |
| dash | `em` 32, `en` 74 | _mixed_ |
| nbsp | `total` 152, `before-punctuation` 11, `space-before-punctuation` 7 | **total** |

---

## 2. Systemic items (decisions, not line items)

- **typography — 44 strings** — 44 strings. These deviate from the convention the rest of the tree follows. Whether to normalize them is one decision.
    - Affected: `ImageMapPolyWrongNumberOfCoords`, `ImageMapRectBoundsError`, `LenientThisWarning`, `MediaLoadSourceMissingSrc`, `MediaLoadUnsupportedMimeType`, `MediaLoadUnsupportedTypeAttribute`, `MimeNotCss`, `MimeNotCssWarn`, `about-httpsonly-explanation-continue`, `about-httpsonly-explanation-unavailable2`, `about-httpsonly-title-alert`, `badApp` …and 32 more

---

## 3. Open findings (77)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 17 |
| 2 | Wrong content (says something other than the English) | 35 |
| 3 | Degraded language (grammar, spelling, terminology) | 11 |
| 4 | Cosmetic (typography, spacing) | 14 |

### A. Functional, markup, variables & plurals

- `home-prefs-highlights-option-most-recent-download` — `browser/browser/preferences/preferences.ftl` — Singular “Most recent download” rendered as a plural “Recent downloads”.
    - Current: `Nedávne sťahovania`
    - Source: `label: Most recent download`
    - Suggest: `Posledné stiahnutie`
    - The option shows only the single most recent download; the plural changes what the row claims to display.
- `reset-primary-password-text` — `security/manager/security/pippki/pippki.ftl` — "Reset" rendered as "change", collapsing the distinction with the Change Password dialog.
    - Current: `Ak zmeníte svoje hlavné heslo, všetky uložené heslá, údaje formulárov, osobné certifikáty a súkromné kľúče budú vymazané. Naozaj chcete zmeniť svoje hlavné heslo?`
    - Source: `If you reset your Primary Password, all your stored web and e-mail passwords, personal certificates, and private keys will be forgotten. Are you sure you want to reset your Primary Password?`
    - Suggest: `Ak obnovíte (vynulujete) svoje hlavné heslo, všetky uložené webové a e‑mailové heslá, osobné certifikáty a súkromné kľúče budú zabudnuté. Naozaj chcete obnoviť svoje hlavné heslo?`
    - The dialog is "Reset Primary Password", a destructive operation, while "zmeniť" is what the separate Change Password dialog does (pippki-pw-change-ok uses the same verb). A user reading the sk is told that merely changing the password destroys stored data.
- `restartTitle` — `toolkit/chrome/mozapps/profile/profileSelection.properties` — Dialog title says “Restart” where en-US says “Close”.
    - Current: `Reštartovať %S`
    - Source: `Close %S`
    - Suggest: `Zavrieť %S`
    - en-US is “Close %S”; the dialog's body text tells the user to close the existing process, so the title telling them to restart contradicts the instruction below it.
- `app-basics-update-dir` — `toolkit/toolkit/about/aboutSupport.ftl` — The “Update Folder/Directory” row is labelled as the installation folder instead.
    - Current: `Priečinok, kde je aplikácia nainštalovaná`
    - Source: `{$sel_1 ->} [linux] Update Directory [other] Update Folder`
    - Suggest: `Priečinok aktualizácií`
    - en-US is “Update Directory”/“Update Folder” and the developer comment is explicit: “This message refers to the folder used to store updates on the device, as in 'Folder for updates'. 'Update' is a noun, not a verb.” The sk says “Folder where the application is installed”, which names a different path; both PLATFORM variants are affected.
- `fission-status-enabled-by-default` — `toolkit/toolkit/about/aboutSupport.ftl` — “Enabled by default” rendered as “Enabled in safe mode”.
    - Current: `Povolené v núdzovom režime`
    - Source: `Enabled by default`
    - Suggest: `Predvolene povolené`
    - en-US “Enabled by default”; sk says “Enabled in safe mode”, an unrelated condition. The sibling string fission-status-disabled-by-default is correctly “Predvolene zakázané”, so the Fission status readout contradicts itself.
- `graphics-crash-guards-title` — `toolkit/toolkit/about/aboutSupport.ftl` — A section heading listing features disabled by Crash Guard was turned into a command to disable Crash Guard.
    - Current: `Zakázať funkcie Crash Guard`
    - Source: `Crash Guard Disabled Features`
    - Suggest: `Funkcie zakázané ochranou Crash Guard`
    - en-US “Crash Guard Disabled Features” names the features that Crash Guard has disabled; the sk imperative “Disable Crash Guard features” both changes the part of speech and reverses the subject of the action in a read-only diagnostics table.
- `roundtrip-latency` — `toolkit/toolkit/about/aboutSupport.ftl` — “standard deviation” rendered as “deviation from the standard” (and misspelled).
    - Current: `Obojsmerné oneskorenie (odchýľka od štandardu)`
    - Source: `Roundtrip latency (standard deviation)`
    - Suggest: `Obojsmerné oneskorenie (smerodajná odchýlka)`
    - “Standard deviation” is the statistical measure (smerodajná odchýlka), not a deviation from some standard; additionally “odchýľka” is a misspelling of “odchýlka”.
- `sandbox-sys-call-age` — `toolkit/toolkit/about/aboutSupport.ftl` — Column header “Seconds Ago” rendered as the sentence “A few seconds ago”.
    - Current: `Pred pár sekundami`
    - Source: `Seconds Ago`
    - Suggest: `Pred (sekúnd)`
    - This labels a column holding the age of each rejected syscall in seconds; the sk asserts a specific vague age instead of naming the unit.
- `about-telemetry-current-store` — `toolkit/toolkit/about/aboutTelemetry.ftl` — “Current Store” rendered as “Current data”, colliding with another label.
    - Current: `Aktuálne údaje:`
    - Source: `Current Store:`
    - Suggest: `Aktuálne úložisko:`
    - “Store” is the Telemetry store being displayed, not the data itself; the sk text is identical to about-telemetry-show-current-data (“Aktuálne údaje”), so two different controls on the page read the same.
- `about-telemetry-keyed-scalar-section` — `toolkit/toolkit/about/aboutTelemetry.ftl` — “Keyed Scalars” rendered as “Key/important scalars”.
    - Current: `Kľúčové skaláre`
    - Source: `Keyed Scalars`
    - Suggest: `Skaláre s kľúčom`
    - “Keyed” means “having a key”, not “key/important”. The same file renders “Keyed Histograms” correctly as “Histogramy s kľúčom”, so the two sibling sections are inconsistent.
- `about-telemetry-keys-header` — `toolkit/toolkit/about/aboutTelemetry.ftl` — Column header “Property” translated as “Key”.
    - Current: `Kľúč`
    - Source: `Property`
    - Suggest: `Vlastnosť`
    - The en-US text of this header is “Property”, not “Key”; the sk also collides with the keyed-data terminology used elsewhere on the page.
- `about-telemetry-page-subtitle` — `toolkit/toolkit/about/aboutTelemetry.ftl` — Two of the four listed data categories are dropped.
    - Current: `údaje o výkonnosti a využívaní funkcií`
    - Source: `This page shows the information about performance, hardware, usage and customizations collected by Telemetry. This information is submitted to { $telemetryServerOwner } to help improve { -brand-full-name }.`
    - Suggest: `údaje o výkonnosti, hardvéri, používaní a prispôsobeniach`
    - en-US lists “performance, hardware, usage and customizations”; the sk mentions only performance and feature usage, narrowing the stated scope of what Telemetry collects.
- `about-telemetry-page-subtitle` — `toolkit/toolkit/about/aboutTelemetry.ftl` — The sk claims the telemetry data is submitted anonymously; the source makes no such claim.
    - Current: `anonymne odosielané`
    - Source: `This page shows the information about performance, hardware, usage and customizations collected by Telemetry. This information is submitted to { $telemetryServerOwner } to help improve { -brand-full-name }.`
    - Suggest: `odosielané`
    - en-US: “This information is submitted to { $telemetryServerOwner } to help improve { -brand-full-name }.” The sk adds “anonymne” (anonymously), a privacy guarantee about what the product does with collected data that the source does not make.
- `certificate-viewer-dns-name` — `toolkit/toolkit/about/certviewer.ftl` — “DNS Name” rendered as “DNS record”.
    - Current: `Záznam DNS`
    - Source: `DNS Name`
    - Suggest: `Názov DNS`
    - The field holds a DNS name from the certificate's subject alternative names, not a DNS resource record; the neighbouring “Other Name”/“Iný názov” shows the expected rendering of “Name”.
- `certificate-viewer-inc-country` — `toolkit/toolkit/about/certviewer.ftl` — “Inc. Country” and “Country” are both rendered “Krajina”.
    - Current: `Krajina`
    - Source: `Inc. Country`
    - Suggest: `Krajina zápisu spoločnosti`
    - The developer comment explains “Inc. means Incorporated, e.g GitHub is incorporated in Delaware”; the sk drops the distinction, so two different certificate fields display under an identical label (the sibling inc-locality and inc-state-province do keep it).
- `url-classifier-content-classifier-force-third-party` — `toolkit/toolkit/about/url-classifier.ftl` — “Force third-party to top frame” rendered as forcing a third party to be displayed.
    - Current: `Vynútiť zobrazenie tretej strany na hlavnom rámci`
    - Source: `Force third-party to top frame`
    - Suggest: `Vynútiť vyhodnotenie ako tretej strany voči hlavnému rámcu`
    - The developer comment says the checkbox forces the request “to be treated as third-party relative to the top-level page”; the sk “vynútiť zobrazenie” claims something is displayed rather than classified.
- `url-classifier-provider-back-off-time` — `toolkit/toolkit/about/url-classifier.ftl` — “Back-off time” rendered as “return time”.
    - Current: `Čas návratu`
    - Source: `Back-off time`
    - Suggest: `Čas čakania pred ďalším pokusom`
    - Back-off is the delay imposed before retrying an update; “čas návratu” (time of return) names something else in a row that sits between last/next update time.
- `contentanalysis-slow-agent-dialog-body-clipboard` — `toolkit/toolkit/contentanalysis/contentanalysis.ftl` — Paste operation described as copying.
    - Current: `{ $agent } kontroluje kopírovaný obsah v súlade s pravidlami správy údajov vo vašej organizácii.`
    - Source: `{ $agent } is reviewing what you pasted against your organization’s data policies. This may take a moment.`
    - Suggest: `{ $agent } kontroluje obsah, ktorý ste prilepili, v súlade s pravidlami správy údajov vo vašej organizácii.`
    - en-US: “is reviewing what you pasted”; the separate -clipboard-copy string covers copying. As translated the paste dialog says content was copied.
- `contentanalysis-slow-agent-dialog-body-dropped-text` — `toolkit/toolkit/contentanalysis/contentanalysis.ftl` — Dropped text described as copied content.
    - Current: `{ $agent } kontroluje kopírovaný obsah v súlade s pravidlami správy údajov vo vašej organizácii. Môže to chvíľu trvať.`
    - Source: `{ $agent } is reviewing the text you dropped against your organization’s data policies. This may take a moment.`
    - Suggest: `{ $agent } kontroluje text, ktorý ste pretiahli, v súlade s pravidlami správy údajov vo vašej organizácii. Môže to chvíľu trvať.`
    - en-US: “is reviewing the text you dropped”; the comment states this is shown on drag-and-drop. The sk text (identical to the clipboard variant) names the wrong operation.
- `btp-warning-tracker-purged` — `toolkit/toolkit/global/antiTracking.ftl` — Says the site was purged rather than the site's stored state.
    - Current: `Server “{ $siteHost }” bol nedávno vymazaný, pretože bol klasifikovaný ako sledovač odchodov.`
    - Source: `The state of “{ $siteHost }” was recently purged because it was detected as a bounce tracker.`
    - Suggest: `Stav servera “{ $siteHost }” bol nedávno vymazaný, pretože bol klasifikovaný ako sledovač odchodov.`
    - en-US: “The state of “{ $siteHost }” was recently purged”; the sibling string correctly uses “jeho stav bude vymazaný”. As written it claims the site itself was deleted.
- `webext-perms-description-browsingData` — `toolkit/toolkit/global/extensionPermissions.ftl` — Permission described as “read” browsing data instead of “clear” it.
    - Current: `Čítať nedávnu históriu prehliadania, cookies a súvisiace údaje`
    - Source: `Clear recent browsing history, cookies, and related data`
    - Suggest: `Vymazať nedávnu históriu prehliadania, cookies a súvisiace údaje`
    - en-US: “Clear recent browsing history, cookies, and related data”. The permission actually lets an extension delete this data; the Slovak tells the user it only reads it.
- `permission-dialog-description-app` — `toolkit/toolkit/global/handlerDialog.ftl` — “this site” rendered as “this file”, duplicating the -file-app string.
    - Current: `Chcete povoliť tomuto súboru otvoriť odkaz { $scheme } pomocou aplikácie { $appName }?`
    - Source: `Allow this site to open the { $scheme } link with { $appName }?`
    - Suggest: `Chcete povoliť tejto stránke otvoriť odkaz { $scheme } pomocou aplikácie { $appName }?`
    - en-US: “Allow this site to open the { $scheme } link with { $appName }?”. The sk is identical to permission-dialog-description-file-app, so the site variant of the permission prompt names the wrong requester.
- `moz-breadcrumb-group-nav` — `toolkit/toolkit/global/mozBreadcrumbGroup.ftl` — “Breadcrumbs” rendered as “consistent navigation”.
    - Current: `Konzistentná navigácia`
    - Source: `aria-label: Breadcrumbs`
    - Suggest: `Navigačná cesta`
    - The comment explains this labels a breadcrumb trail showing the current location in a hierarchy; “konzistentná navigácia” says something else and gives screen-reader users no clue about the control.
- `language-name-cr` — `toolkit/toolkit/intl/languageNames.ftl` — Cree is named “Creole”.
    - Current: `Kreolčina`
    - Source: `Cree`
    - Suggest: `Krí (kríjčina)`
    - The code cr/en-US “Cree” is the Algonquian language; “Kreolčina” is Creole, a different language entirely.
- `language-name-su` — `toolkit/toolkit/intl/languageNames.ftl` — Sundanese named as “Sudanese”.
    - Current: `Sudánčina`
    - Source: `Sundanese`
    - Suggest: `Sundčina`
    - en-US “Sundanese” (su) is the language of West Java; “Sudánčina” refers to Sudan, naming the wrong thing.
- `cert-error-untrusted-issuer` — `toolkit/toolkit/neterror/certError.ftl` — Double negation reverses the meaning: “no longer untrustworthy”.
    - Current: `certifikačnou autoritou, ktorá už nie je nedôveryhodná`
    - Source: `{ -brand-short-name } blocked your visit to this site because the certificate provided for { $hostname } was issued by a certificate authority that isn’t trusted anymore.`
    - Suggest: `certifikačnou autoritou, ktorá už nie je dôveryhodná`
    - en-US: “issued by a certificate authority that isn’t trusted anymore”. As written the Slovak says the CA is no longer untrusted, i.e. the opposite of the reason for blocking the site.
- `certerror-mitm-title` — `toolkit/toolkit/neterror/certError.ftl` — Title drops the fact that software is interfering with the connection.
    - Current: `{ -brand-short-name } nemôže nadviazať zabezpečené pripojenie s touto stránkou`
    - Source: `Software is Preventing { -brand-short-name } From Safely Connecting to This Site`
    - Suggest: `Softvér bráni aplikácii { -brand-short-name } v bezpečnom pripojení k tejto stránke`
    - en-US: “Software is Preventing { -brand-short-name } From Safely Connecting to This Site”. The whole point of the MITM error page — that third-party software is the cause — is lost in the title.
- `csp-xfo-blocked-long-desc` — `toolkit/toolkit/neterror/certError.ftl` — The refusal is attributed to the browser instead of the site.
    - Current: `Kvôli ochrane vašej bezpečnosti nemôže { -brand-short-name } zobraziť stránku zo servera { $hostname }, pretože táto je vložená do inej stránky.`
    - Source: `To protect your security, { $hostname } will not allow { -brand-short-name } to display the page if another site has embedded it. To see this page, you need to open it in a new window.`
    - Suggest: `Kvôli ochrane vašej bezpečnosti server { $hostname } nedovolí aplikácii { -brand-short-name } zobraziť túto stránku, ak ju vložila iná stránka.`
    - en-US: “{ $hostname } will not allow { -brand-short-name } to display the page…”. The sk says the browser cannot display it, hiding that the site is the one imposing the restriction.
- `fp-certerror-untrusted-issuer-why-dangerous-body` — `toolkit/toolkit/neterror/certError.ftl` — Double negation reverses the meaning: “no longer untrustworthy”.
    - Current: `ktorá už nie je nedôveryhodná.`
    - Source: `{ -brand-short-name } is warning you about this site because the certificate provided for { $hostname } was issued by a certificate authority that isn’t trusted anymore.`
    - Suggest: `ktorá už nie je dôveryhodná.`
    - en-US: “issued by a certificate authority that isn’t trusted anymore”. The Slovak states the CA is no longer untrusted, contradicting the warning it is explaining.
- `sec-error-crl-not-yet-valid` — `toolkit/toolkit/neterror/nsserrors.ftl` — Certificate revocation list rendered as key revocation list.
    - Current: `Zoznam odvolania kľúčov tohto certifikátu zatiaľ nie je platný.`
    - Source: `The certificate revocation list for this certificate is not yet valid.`
    - Suggest: `Zoznam odvolania certifikátov pre tento certifikát zatiaľ nie je platný.`
    - en-US distinguishes KRL (sec-error-krl-not-yet-valid) from CRL; the sk duplicates the KRL wording, so the CRL error names the wrong list.
- `sec-error-incompatible-pkcs11` — `toolkit/toolkit/neterror/nsserrors.ftl` — “violates the spec” rendered as “violates a parameter”.
    - Current: `Ovládač PKCS #11 porušuje nekompatibilným spôsobom parameter.`
    - Source: `PKCS #11 driver violates the spec in an incompatible way.`
    - Suggest: `Ovládač PKCS #11 porušuje špecifikáciu nekompatibilným spôsobom.`
    - en-US: “PKCS #11 driver violates the spec in an incompatible way”; “parameter” names something the source never mentions.
- `pdfjs-document-properties-page-size-name-letter` — `toolkit/toolkit/pdfviewer/viewer.ftl` — Paper-format name “Letter” translated as the common noun “List”.
    - Current: `List`
    - Source: `Letter`
    - Suggest: `Letter`
    - This is the paper size name shown next to A3/A4/Legal, which are left untranslated here and the printing UI uses “US Letter”; “List” reads as “sheet” rather than naming the format.

### B. Mistranslation, reversed meaning, wrong names & brand

- `smartwindow-tasks-form-error-max-urls` — `browser/browser/aiWindow.ftl` — "Watch" (monitor) is translated as "pozrieť si" (view/look at), which gives the limit message a different meaning.
    - Current: `Môžete si pozrieť maximálne`
    - Source: `{$maxUrls ->} [one] You can watch up to { $maxUrls } page. Delete it to add another. [other] You can watch up to { $maxUrls } pages. Delete one to add another.`
    - Suggest: `Môžete sledovať maximálne`
    - Here "watch up to N pages" means monitoring pages. The rest of the feature uses "sledovať" for this. "Môžete si pozrieť" means "you can view/look at", which misstates what the limit applies to. The same wording appears in all plural variants.
- `smartwindow-tasks-page-blocked-title` — `browser/browser/aiWindow.ftl` — The translation leaves out "tasks", so it says the Smart Window itself is blocked instead of its tasks.
    - Current: `{ -smart-window-brand-name } sú blokované`
    - Source: `{ -smart-window-brand-name } tasks are blocked in AI controls`
    - Suggest: `Úlohy v { -smart-window-brand-name } sú blokované`
    - The en-US says "{ -smart-window-brand-name } tasks are blocked in AI controls". The sk drops "Úlohy" (tasks), so it now says the whole feature is blocked. The other strings in this file render the phrase as "Úlohy v { -smart-window-brand-name }".
- `onboarding-many-tabs-subtitle` — `browser/browser/newtab/onboarding.ftl` — The opening question uses an infinitive ("Nechať otvorených veľa kariet?"), so it reads as an offer to leave tabs open instead of asking whether the user keeps many tabs open.
    - Current: `Nechať otvorených veľa kariet?`
    - Source: `Keep a lot of tabs open? Try your tabs on the side for a more streamlined view. Or keep it classic with tabs on the top. Switch anytime.`
    - Suggest: `Máte otvorených veľa kariet?`
    - The en-US "Keep a lot of tabs open?" is short for "Do you keep a lot of tabs open?" and asks about the user's habit. The Slovak infinitive question means "Should many tabs be left open?", which is a different question.
- `accessibility-infobar-text-label-issue-figure` — `devtools/shared/highlighters.ftl` — 'Figures' (HTML figure elements) is translated as 'Čísla' (numbers).
    - Current: `Čísla s voliteľnými titulkami`
    - Source: `Figures with optional captions should be labeled.`
    - Suggest: `Obrázky s voliteľnými popismi`
    - The check is about HTML <figure> elements with optional captions (figcaption), not numbers. Also, 'titulky' usually means subtitles, not captions.
- `csp-ignoring-invalid-report-group` — `dom/dom/csp.ftl` — "report-to directive group" is translated as "skupina príkazov" (group of commands), and report-to is dropped.
    - Current: `Ignoruje sa skupina príkazov ‘{ $group }’`
    - Source: `Content-Security-Policy: Ignoring report-to directive group ‘{ $group }’ with invalid token ‘{ $character }’.`
    - Suggest: `Ignoruje sa skupina ‘{ $group }’ direktívy report-to`
    - The source names the report-to directive. "Príkazy" means commands and is not the term used for directives elsewhere in this file.
- `csp-report-uri-parse-error` — `dom/dom/csp.ftl` — "couldn't parse report URI" is translated as "couldn't process the report", so the URI isn't mentioned.
    - Current: `Nebolo možné spracovať správu:`
    - Source: `Content-Security-Policy: couldn’t parse report URI: { $uri }`
    - Suggest: `Nebolo možné spracovať URI správy:`
    - The en-US and the developer comment are about the report URI failing to parse, not the report itself.
- `csp-strict-dynamic-without-hash-or-nonce` — `dom/dom/csp.ftl` — "with no valid nonce or hash" is translated as "with an invalid nonce and hash".
    - Current: `s neplatným nonce a hash`
    - Source: `Content-Security-Policy: Keyword ‘strict-dynamic’ within “{ $directive }” with no valid nonce or hash might block all scripts from loading`
    - Suggest: `bez platného nonce alebo hashu`
    - The source covers the case where there is no valid nonce or hash, including when they are absent. The translation only describes having an invalid nonce and an invalid hash.
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — The translation drops "containing", so it says any element of the document instead of the elements that contain the document.
    - Current: `minimálne jeden prvok dokumentu nie je iframe`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `minimálne jeden z prvkov obsahujúcich dokument nie je iframe`
    - The en-US says "one of the document's containing elements", meaning the frames that contain the document. "jeden prvok dokumentu" means any element inside the document, which is a different and misleading condition.
- `dom-fullscreen-denied-moved-document` — `dom/dom/dom.ftl` — The translation says the element moved the document, but the source means the element moved to another document.
    - Current: `prvok, ktorý o to požiadal, presunul dokument`
    - Source: `Request for fullscreen was denied because requesting element has moved document.`
    - Suggest: `prvok, ktorý o to požiadal, bol presunutý do iného dokumentu`
    - The en-US 'requesting element has moved document' means the element now belongs to a different document. The sk says the element moved the document, which is a different statement.
- `dom-fullscreen-exit-window-focus` — `dom/dom/dom.ftl` — The word 'preto' ('therefore') is used where 'pretože' ('because') is needed, so cause and effect are reversed.
    - Current: `bol ukončený, preto v popredí`
    - Source: `Exited fullscreen because a window was focused.`
    - Suggest: `bol ukončený, pretože v popredí`
    - The source says fullscreen ended because a window was focused. With 'preto' the sk says fullscreen ended, therefore a window is in the foreground.
- `html-parser-encoding-speculation-fail-meta` — `dom/dom/htmlparser.ftl` — 'Reparsed' is translated as 'upravený' ('modified') instead of 'parsed again'.
    - Current: `Začiatok dokumentu bol upravený`
    - Source: `The start of the document was reparsed, because there were non-ASCII characters before the meta tag that declared the encoding. The meta should be the first child of head without non-ASCII comments before.`
    - Suggest: `Začiatok dokumentu bol spracovaný znova`
    - The start of the document is parsed again, not modified. The sibling string speculation-fail-2022 correctly uses 'spracovaný znova'.
- `html-parser-encoding-speculation-fail-xml` — `dom/dom/htmlparser.ftl` — 'Reparsed' is translated as 'upravený' ('modified') instead of 'parsed again'.
    - Current: `Začiatok dokumentu bol upravený`
    - Source: `The start of the document was reparsed, because there were non-ASCII characters in the part of the document that was unsuccessfully searched for a meta tag before falling back to the XML declaration syntax. A meta tag a…`
    - Suggest: `Začiatok dokumentu bol spracovaný znova`
    - The start of the document is parsed again, not modified. The sibling string speculation-fail-2022 correctly uses 'spracovaný znova'.
- `html-parser-error-deep-tree` — `dom/dom/htmlparser.ftl` — The translation drops “deep”, so it says the tree will be reduced to 513 elements instead of flattened to a depth of 513 elements.
    - Current: `Bude zúžený na 513 prvkov.`
    - Source: `The document tree is too deep. The tree will be flattened to be 513 elements deep.`
    - Suggest: `Bude sploštený na hĺbku 513 prvkov.`
    - The source limits the nesting depth to 513 levels. The sk reads as if the total number of elements becomes 513.
- `html-parser-error-heading-when-heading-open` — `dom/dom/htmlparser.ftl` — “Heading” is translated as “Hlavička” (header) instead of “Nadpis” (heading).
    - Current: `Hlavička nemôže byť potomkom inej hlavičky.`
    - Source: `Heading cannot be a child of another heading.`
    - Suggest: `Nadpis nemôže byť potomkom iného nadpisu.`
    - The error is about heading elements (h1–h6). “Hlavička” means header or head, which is a different HTML concept.
- `html-parser-error-no-select-in-table-scope` — `dom/dom/htmlparser.ftl` — The translation says “select” is not allowed in a table, but the source says no “select” element is open in table scope.
    - Current: `Prvok “select” nie je povolený v prvku tabuľky.`
    - Source: `No “select” in table scope.`
    - Suggest: `V rozsahu tabuľky sa nenachádza žiadny prvok “select”.`
    - The en-US reports that the parser found no open select element in table scope. The sk turns this into a rule that select is forbidden inside tables, which is a different error.
- `html-parser-error-not-semicolon-terminated` — `dom/dom/htmlparser.ftl` — "Semicolon" is translated as "dvojbodka" (colon) instead of "bodkočiarka".
    - Current: `ukončená dvojbodkou`
    - Source: `Named character reference was not terminated by a semicolon. (Or “&” should have been escaped as “&amp;”.)`
    - Suggest: `ukončená bodkočiarkou`
    - The en-US says the reference was not terminated by a semicolon (;). "Dvojbodka" is a colon (:), so the message names the wrong character.
- `html-parser-error-unquoted-attribute-start-equals` — `dom/dom/htmlparser.ftl` — "Duplicate" is left out, and straight single quotes are used instead of the curly-double quotes used everywhere else.
    - Current: `zatúlaný znak 'rovná sa'`
    - Source: `“=” at the start of an unquoted attribute value. Probable cause: Stray duplicate equals sign.`
    - Suggest: `zatúlaný duplicitný znak “=”`
    - The en-US gives the cause as a stray duplicate equals sign. The translation drops "duplicate", which makes the cause less precise. It also wraps the term in straight single quotes, unlike the “=” notation used in the rest of the file.
- `layout-compositor-animation-warning-non-scaling-stroke` — `dom/dom/layout.ftl` — “non-scaling-stroke elements” is rendered as “elements without scaling”, which drops the stroke.
    - Current: `prvky bez zmeny mierky`
    - Source: `Animations of ‘transform’ on content containing non-scaling-stroke elements cannot be run on the compositor`
    - Suggest: `prvky s ťahom bez zmeny mierky (non-scaling-stroke)`
    - The source refers to elements that use a non-scaling stroke (vector-effect: non-scaling-stroke), not to elements that don't scale. The translation names a different condition.
- `security-check-load-uri-error` — `dom/dom/security.ftl` — The impersonal 'nemožno načítať' makes the content the thing that can't be loaded, when the source says the content may not load the target.
    - Current: `nemožno načítať alebo odkazovať na`
    - Source: `Security Error: Content at { $source } may not load or link to { $target }.`
    - Suggest: `nemôže načítať alebo odkazovať na`
    - en-US: 'Content at { $source } may not load or link to { $target }' – the content is the subject doing the loading. 'Obsah … nemožno načítať' reads as 'the content cannot be loaded'. The sibling string security-check-same-origin-error correctly uses 'nemôže načítať'.
- `profile-locked-title` — `toolkit/toolkit/global/profileStartup.ftl` — "Close" is translated as "Restart" in the title and button label that close the running application.
    - Current: `Reštartovať { -brand-product-name }`
    - Source: `Close { -brand-product-name }`
    - Suggest: `Zavrieť { -brand-product-name }`
    - The en-US says "Close { -brand-product-name }". The developer comment says this string is also the label of the button that closes the running copy of the application. "Reštartovať" means "Restart", so the button is labelled with the wrong action.

### C. Grammar, agreement & spelling

- `smartwindow-tasks-panel-empty-description` — `browser/browser/aiWindow.ftl` — The plural "zmeny" doesn't agree with the singular feminine pronoun "ju" later in the sentence.
    - Current: `Opíšte zmeny, ktoré chcete sledovať`
    - Source: `Describe a change to watch for on pages you choose. { -smart-window-brand-name } will notify you when it finds it.`
    - Suggest: `Opíšte zmenu, ktorú chcete sledovať`
    - The en-US says "Describe a change" (singular), and the Slovak sentence later uses "ju" (singular feminine) to refer back to it. The plural "zmeny, ktoré" creates a number-agreement error.
- `accessibility-enable-disabled-by-pref` — `devtools/client/accessibility.ftl` — Wrong preposition: a preference located in settings is "v nastaveniach", not "na nastaveniach".
    - Current: `predvoľby na nastaveniach súkromia`
    - Source: `Accessibility service can not be turned on. It is turned off via accessibility services privacy preference.`
    - Suggest: `predvoľby v nastaveniach súkromia`
    - In Slovak, something inside the settings is expressed with "v" + locative ("v nastaveniach"); "na nastaveniach" is ungrammatical in this context.
- `whypaused-assert` — `devtools/shared/debugger-paused-reasons.ftl` — Wrong case after the preposition "na": the accusative "aserciu" is used where the locative "asercii" is needed.
    - Current: `Pozastavené na aserciu`
    - Source: `Paused on assertion`
    - Suggest: `Pozastavené na asercii`
    - "Paused on assertion" describes a location (where execution stopped). Here "na" needs the locative "na asercii", like "pozastavené na zarážke". The accusative "na aserciu" is ungrammatical in this context.
- `dom-deprecated-window-controllers` — `dom/dom/deprecations.ftl` — The feminine pronoun "ju" doesn't agree with anything; the subject "Používanie" is neuter and the API names have no gender.
    - Current: `Nepoužívajte ju na detekciu UA.`
    - Source: `window.controllers/Controllers is deprecated. Do not use it for UA detection.`
    - Suggest: `Nepoužívajte ho na detekciu UA.`
    - The second sentence refers back to window.controllers/Controllers (en-US "it"). "ju" is feminine accusative, but nothing in the first sentence is feminine. This is an agreement error.
- `dom-fullscreen-denied-mouse-event-only-left-button` — `dom/dom/dom.ftl` — The adverb "zvnútra" is wrongly written as two words.
    - Current: `z vnútra`
    - Source: `Request for fullscreen was denied because Element.requestFullscreen() was called from inside a mouse event handler not triggered by left mouse button.`
    - Suggest: `zvnútra`
    - In Slovak the adverb meaning "from inside" is written as one word, "zvnútra".
- `html-parser-encoding-detector-reload` — `dom/dom/htmlparser.ftl` — A comma is missing, so the three alternatives read as 'in the HTTP header by means of a meta tag'.
    - Current: `v hlavičke HTTP Content-Type pomocou značky meta`
    - Source: `The character encoding of the document was not declared, and the encoding was guessable from content only late. This caused the document to be reloaded. The character encoding needs to be declared in the Content-Type HT…`
    - Suggest: `v hlavičke HTTP Content-Type, pomocou značky meta`
    - The source lists three separate ways to declare the encoding: the HTTP header, a meta tag, or a BOM. Without the comma, the sk merges the first two.
- `html-parser-encoding-error-frame` — `dom/dom/htmlparser.ftl` — A comma is missing, so the three alternatives read as 'in the HTTP header by means of a meta tag'.
    - Current: `v hlavičke HTTP Content-Type pomocou značky meta`
    - Source: `The byte stream was erroneous according to the character encoding that was inherited from the parent document. The character encoding needs to be declared in the Content-Type HTTP header, using a meta tag, or using a by…`
    - Suggest: `v hlavičke HTTP Content-Type, pomocou značky meta`
    - The source lists three separate ways to declare the encoding: the HTTP header, a meta tag, or a BOM. Without the comma, the sk merges the first two.
- `html-parser-encoding-no-decl` — `dom/dom/htmlparser.ftl` — A comma is missing, so the three alternatives read as 'in the HTTP header by means of a meta tag'.
    - Current: `v hlavičke HTTP Content-Type pomocou značky meta`
    - Source: `The character encoding of the document was not declared, so the encoding was guessed from content. The character encoding needs to be declared in the Content-Type HTTP header, using a meta tag, or using a byte order mar…`
    - Suggest: `v hlavičke HTTP Content-Type, pomocou značky meta`
    - The source lists three separate ways to declare the encoding: the HTTP header, a meta tag, or a BOM. Without the comma, the sk merges the first two.
- `html-parser-error-unquoted-attribute-start-lt` — `dom/dom/htmlparser.ftl` — The adjective "uzatvárací" is used where the participle "uzatvárajúci" is needed.
    - Current: `uzatvárací túto značku`
    - Source: `“<” at the start of an unquoted attribute value. Probable cause: Missing “>” immediately before.`
    - Suggest: `uzatvárajúci túto značku`
    - "Uzatvárací" is a plain adjective and cannot take an object such as "túto značku". It needs the participle "uzatvárajúci", which the sibling string html-parser-error-unquoted-attribute-lt already uses.
- `css-attribute-selector-bad-value` — `dom/dom/layout.ftl` — 'v atribúte selektor' is ungrammatical and reverses the noun relationship; it should be 'v selektore atribútu'.
    - Current: `v atribúte selektor`
    - Source: `Expected identifier or string for value in attribute selector but found ‘{ $snippet }’.`
    - Suggest: `v selektore atribútu`
    - The source says 'in attribute selector'. The Slovak puts 'selektor' in the nominative after a locative noun, which is grammatically wrong. Sibling strings use 'v selektore atribútu'.

### D. Terminology, register & consistency

- `csp-upgrade-insecure-request` — `dom/dom/csp.ftl` — "insecure request" is translated as "nebezpečná" (dangerous), not "nezabezpečená" (unsecured).
    - Current: `Mení sa nebezpečná požiadavka`
    - Source: `Content-Security-Policy: Upgrading insecure request ‘{ $url }’ to use ‘{ $scheme }’`
    - Suggest: `Mení sa nezabezpečená požiadavka`
    - "Insecure" means not secured, as in csp-block-all-mixed-content ("nezabezpečená požiadavka"). "Nebezpečná" means dangerous, which is a different claim.

### E. Typography, punctuation & spacing

- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — The placeholder runs "Príklady:" and both examples together on one line, but the developer comment asks for each on its own line.
    - Current: `Príklady: Nové slúchadlá JBL Tune 670NC do 50 dolárov (nerepasované). Recept na lasagne sa nachádza na domovskej stránke blogu.`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `Príklady: Nové slúchadlá JBL Tune 670NC do 50 dolárov (nerepasované). Recept na lasagne sa nachádza na domovskej stránke blogu.`
    - The developer comment says the placeholder's line breaks are kept on display and that "Examples:" and each example must be on separate lines. The en-US has three lines, but the sk text has none of these line breaks, so the examples will run together.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — A plain hyphen is used where the source has a dash between the name and the label.
    - Current: `{ $name } - skriptová animácia`
    - Source: `{ $name } — Script Animation`
    - Suggest: `{ $name } – skriptová animácia`
    - The en-US uses a dash (—) as a separator. A hyphen surrounded by spaces is the wrong character for this, and the locale otherwise uses en and em dashes.
- `ignoreSrcForDirective` — `dom/chrome/security/csp.properties` — Straight apostrophes are used around the directive name instead of the curly single quotes used in the source and in the neighbouring sk strings.
    - Current: `'%1$S'`
    - Source: `Ignoring srcs for directive ‘%1$S’`
    - Suggest: `‘%1$S’`
    - The en-US uses ‘%1$S’, and the other sk CSP strings in this batch keep curly single quotes. The straight quotes here are inconsistent.
- `csp-ignoring-directive-without-values` — `dom/dom/csp.ftl` — The closing single quote is ‘ instead of ’.
    - Current: `‘{ $directive }‘`
    - Source: `Content-Security-Policy: Ignoring ‘{ $directive }’ since it does not contain any parameters.`
    - Suggest: `‘{ $directive }’`
    - The source closes with ’. The translation uses an opening-style quote at both ends.
- `csp-report-invalid-uri` — `dom/dom/csp.ftl` — Straight double quotes are used where the locale convention is curly double quotes.
    - Current: `"{ $uri }"`
    - Source: `Content-Security-Policy: Tried to send report to invalid URI: “{ $uri }”`
    - Suggest: `“{ $uri }”`
    - The locale convention is curly double quotes, and the source uses “ ”.
- `csp-report-only-generic-violation` — `dom/dom/csp.ftl` — The closing quotation mark is an opening-style “ instead of ”.
    - Current: `“{ $directive }“`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block the loading of a resource ({ $effectiveDirective }) at { $source } because it violates the following directive: “{ $directive }”`
    - Suggest: `“{ $directive }”`
    - The source closes with ” and so does the matching non-report-only string. This one ends with the wrong mark.
- `dom-deprecated-testing-method` — `dom/dom/deprecations.ftl` — A space was added inside the code identifier deprecatedMethod().
    - Current: `deprecatedMethod ()`
    - Source: `TestingDeprecatedInterface.deprecatedMethod() is a testing-only method and this is its testing deprecation message.`
    - Suggest: `deprecatedMethod()`
    - The en-US gives the method call as TestingDeprecatedInterface.deprecatedMethod() with no space. A code identifier should be copied exactly.
- `css-media-query-expected-feature-name` — `dom/dom/layout.ftl` — Straight single quotes around the snippet, where the source and the sibling CSS messages use ‘ ’.
    - Current: `'{ $snippet }'`
    - Source: `Expected media feature name but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The source uses typographic quotes ‘…’, and so does the neighbouring string css-media-query-unexpected-token. This one uses straight ASCII quotes.
- `css-pseudo-selector-end-or-user-action` — `dom/dom/layout.ftl` — The closing quote after the snippet placeholder is missing.
    - Current: `'{ $snippet }.`
    - Source: `Expected end of selector or a user action pseudo-class after pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `'{ $snippet }'.`
    - The source puts the snippet in quotes. The translation opens a quote but never closes it, unlike every sibling string.
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — Uses straight double quotes where the locale uses curly double quotes.
    - Current: `Atribút "coords" príkazu <area shape="poly"> nie je v požadovanom formáte "x1,y1,x2,y2 …".`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `Atribút “coords” príkazu <area shape="poly"> nie je v požadovanom formáte “x1,y1,x2,y2 …”.`
    - The locale convention is curly double quotes, and the sibling strings in this file use “…”.
- `layout-image-map-rect-bounds-error` — `dom/dom/layout.ftl` — Uses straight double quotes where the locale uses curly double quotes.
    - Current: `Atribút "coords" príkazu <area shape="rect"> nie je vo formáte "left,top,right,bottom".`
    - Source: `The “coords” attribute of the <area shape="rect"> tag is not in the “left,top,right,bottom” format.`
    - Suggest: `Atribút “coords” príkazu <area shape="rect"> nie je vo formáte “left,top,right,bottom”.`
    - The locale convention is curly double quotes, and the sibling strings in this file use “…”. The attribute value inside the HTML tag keeps its straight quotes.
- `layout-principal-writing-mode-propagation-warning` — `dom/dom/layout.ftl` — Closing quote after “The Principal Writing Mode” is an opening curly quote instead of a closing one.
    - Current: `“The Principal Writing Mode“`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `“The Principal Writing Mode”`
    - Every other quotation in the string uses “…”; here the closing mark is “ instead of ”.
- `layout-principal-writing-mode-propagation-warning` — `dom/dom/layout.ftl` — Double space between “CSS” and “writing-mode” in the displayed text.
    - Current: `CSS  “writing-mode”`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `CSS “writing-mode”`
    - Users see the extra space in the console message. The source has a single space here.
- `xpath-bad-bang` — `dom/dom/xslt.ftl` — Straight single quotes used around ‘!’ instead of typographic quotes.
    - Current: `'!'`
    - Source: `XPath parse failure: ‘!’ unexpected, negation is not():`
    - Suggest: `‘!’`
    - The en-US uses typographic quotes ‘!’ and the sk locale predominantly uses curly quotes; straight apostrophes deviate from the convention.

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

### Fixed to date (249)

- `fxa-signout-dialog-body-aiwindow` — `browser/browser/aiWindow.ftl` — fixed 2026-12-21
- `popup-warning-exceeded-with-redirect-message` — `browser/browser/browser.ftl` — fixed 2026-12-21
- `ipp-activator-breakage-turn-off-warning` — `browser/browser/ipProtection.ftl` — fixed 2026-12-21
- `ipprotection-summer-promo-offramp-generic-description-default-browser-users-no-upgrade` — `browser/browser/ipProtection.ftl` — fixed 2026-12-21
- `toolbar-button-mini-window` — `browser/browser/miniWindow.ftl` — fixed 2026-12-21
- `cfr-doorhanger-doh-body` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-12-21
- `home-prefs-support-firefox-header-srd` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-21
- `newtab-custom-close-menu-button` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-21
- `newtab-sports-widget-follow-teams-title` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-21
- `newtab-sports-widget-world-cup-champions` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-21
- `newtab-widget-lists-celebration-subhead` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-21
- `onboarding-focused-tabs-subtitle` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-21
- `onboarding-many-tabs-subtitle` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-21
- `panic-button-delete-history` — `browser/browser/panicButton.ftl` — fixed 2026-12-21
- `fonts-langgroup-canadian` — `browser/browser/preferences/fonts.ftl` — fixed 2026-12-21
- `fonts-langgroup-other` — `browser/browser/preferences/fonts.ftl` — fixed 2026-12-21
- `autofill-address-neighborhood` — `browser/browser/preferences/formAutofill.ftl` — fixed 2026-12-21
- `more-from-moz-mozilla-monitor-card` — `browser/browser/preferences/moreFromMozilla.ftl` — fixed 2026-12-21
- `more-from-moz-thunderbird-card` — `browser/browser/preferences/moreFromMozilla.ftl` — fixed 2026-12-21
- `preferences-doh-overview-custom` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-21
- `preferences-doh-radio-custom` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-21
- `preferences-web-appearance-link` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-21
- `update-setting-write-failure-message2` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-21
- `protection-report-page-summary` — `browser/browser/protections.ftl` — fixed 2026-12-21
- `protections-panel-smartblock-desc-label` — `browser/browser/protectionsPanel.ftl` — fixed 2026-12-21
- `sidebar-syncedtabs-context-copy-tab-group-links` — `browser/browser/sidebar.ftl` — fixed 2026-12-21
- `protections-blocking-cookies-trackers` — `browser/browser/siteProtections.ftl` — fixed 2026-12-21
- `protections-blocking-tracking-content` — `browser/browser/siteProtections.ftl` — fixed 2026-12-21
- `tabbrowser-tab-label-tab-split-view-right` — `browser/browser/tabbrowser.ftl` — fixed 2026-12-21
- `webrtc-share-screen-warning` — `browser/browser/webrtcIndicator.ftl` — fixed 2026-12-21
- `contextMenuSearch` — `browser/chrome/browser/browser.properties` — fixed 2026-12-21
- `safebrowsing.reportedAttackSite` — `browser/chrome/browser/browser.properties` — fixed 2026-12-21
- `unblockTypeMalware` — `browser/chrome/browser/downloads/downloads.properties` — fixed 2026-12-21
- `dialogTitleEdit` — `browser/chrome/browser/places/bookmarkProperties.properties` — fixed 2026-12-21
- `malwareBlocked` — `browser/chrome/overrides/appstrings.properties` — fixed 2026-12-21
- `unsafeContentType` — `browser/chrome/overrides/appstrings.properties` — fixed 2026-12-21
- `STATUS_UNINSTALL_MAIN` — `browser/installer/custom.properties` — fixed 2026-12-21
- `about-debugging-browser-version-too-recent` — `devtools/client/aboutdebugging.ftl` — fixed 2026-12-21
- `accessibility-keyboard-issue-focusable` — `devtools/client/accessibility.ftl` — fixed 2026-12-21
- `accessibility-text-label-issue-figure` — `devtools/client/accessibility.ftl` — fixed 2026-12-21
