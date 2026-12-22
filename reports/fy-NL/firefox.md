# Firefox l10n QA — fy-NL

| | |
|---|---|
| **Generated** | 2026-12-22 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `2c40629392b6` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `dcdacdad551d` |
| **Previous run** | 2026-12-21 @ `5a97c93e7c1b` |
| **Mode** | incremental |
| **Strings reviewed this run** | 12 of 18,931 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for fy-NL: [Firefox for Android](android.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (2)

- `dom-svg-attribute-parse-warning` — `dom/dom/dom.ftl` — 'attribuut' is the Dutch spelling; the Frisian word is 'attribút'.
    - Current: `attribuut`
    - Source: `Unexpected value { $value } parsing { $attribute } attribute.`
    - Suggest: `attribút`
    - In Frisian the word is spelled 'attribút', which is also how the locale writes it in the MathML layout strings. 'attribuut' is Dutch.
- `mathml-length-parsing-error` — `dom/dom/layout.ftl` — The preposition 'fan' is missing between 'ferwurkjen' and its object.
    - Current: `Flater yn ferwurkjen MathML-attribútwearde`
    - Source: `Error in parsing MathML attribute value ‘{ $value }’ as length.  Attribute ignored.`
    - Suggest: `Flater yn ferwurkjen fan MathML-attribútwearde`
    - 'Error in parsing MathML attribute value' needs 'fan' to be grammatical, as in the sibling strings ('Flater yn ferwurkjen fan de wearde …').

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
| Strings | 18,931 |
| Missing strings | 101 |
| Obsolete strings | 0 |
| Files absent from the locale | 1 |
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

**101 strings** are not translated yet, concentrated in:

- `browser/browser/customWidgets.ftl` — 45
- `browser/browser/aiWindow.ftl` — 16
- `browser/browser/newtab/newtab.ftl` — 14
- `browser/browser/ipProtection.ftl` — 6
- `browser/browser/sidebar.ftl` — 5
- `devtools/client/toolbox.ftl` — 4
- `browser/browser/aiFeatures.ftl` — 4
- `dom/dom/layout.ftl` — 2
- `toolkit/toolkit/firefoxlabs/features.ftl` — 2
- `devtools/client/debugger.ftl` — 1
- `toolkit/toolkit/about/aboutLogging.ftl` — 1
- `browser/browser/aiWindowContent.ftl` — 1

**Files absent from the locale:**

- `browser/browser/customWidgets.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-single` 1090, `straight-double` 26, `curly-double` 17 | **curly-single** |
| apostrophe | `typographic` 1927, `straight` 1 | **typographic** |
| ellipsis | `char` 459 | **char** |
| dash | `em` 12, `en` 96 | **en** |
| nbsp | `total` 4, `before-punctuation` 2, `space-before-punctuation` 6 | _mixed_ |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (86)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 1 |
| 2 | Wrong content (says something other than the English) | 28 |
| 3 | Degraded language (grammar, spelling, terminology) | 44 |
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
- `dom-compat-hack-old-ze` — `dom/dom/deprecations.ftl` — 'eiketekstbewurker' appears to be a typo for 'riketekstbewurker' (rich text editor).
    - Current: `ZE-eiketekstbewurker`
    - Source: `Altered iframe load event timing for compatibility with an old version of the ZE rich text editor`
    - Suggest: `ZE-riketekstbewurker`
    - The source says 'rich text editor'. 'rich' is 'ryk/rike' in Frisian, and 'eike' looks like 'rike' with the first letter missing.
- `dom-compat-hack-old-ze` — `dom/dom/deprecations.ftl` — Misspelling of 'kompatibiliteit' as 'komptabiliteit'.
    - Current: `komptabiliteit`
    - Source: `Altered iframe load event timing for compatibility with an old version of the ZE rich text editor`
    - Suggest: `kompatibiliteit`
    - 'Compatibility' is 'kompatibiliteit' (as used in the Synology string); 'komptabiliteit' is a typo.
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
- `dom-svg-attribute-parse-warning` — `dom/dom/dom.ftl` — 'attribuut' is the Dutch spelling; the Frisian word is 'attribút'.
    - Current: `attribuut`
    - Source: `Unexpected value { $value } parsing { $attribute } attribute.`
    - Suggest: `attribút`
    - In Frisian the word is spelled 'attribút', which is also how the locale writes it in the MathML layout strings. 'attribuut' is Dutch.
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
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — Wrong article: "yndieling" takes "de", not "it".
    - Current: `net yn it ‘x1`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `net yn de ‘x1`
    - "yndieling" is a common-gender noun, so the article "it" is ungrammatical.
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — Dutch spelling "attribuut" instead of Frisian "attribút".
    - Current: `attribuut`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `attribút`
    - The Frisian spelling is "attribút", which the same file uses elsewhere.
- `layout-principal-writing-mode-propagation-warning` — `dom/dom/layout.ftl` — The property name "text-orientation" is misspelled.
    - Current: `text-orientiation`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `text-orientation`
    - This is a CSS property name that must not be translated, and it should be spelled exactly as in the source.
- `mathml-length-parsing-error` — `dom/dom/layout.ftl` — The preposition 'fan' is missing between 'ferwurkjen' and its object.
    - Current: `Flater yn ferwurkjen MathML-attribútwearde`
    - Source: `Error in parsing MathML attribute value ‘{ $value }’ as length.  Attribute ignored.`
    - Suggest: `Flater yn ferwurkjen fan MathML-attribútwearde`
    - 'Error in parsing MathML attribute value' needs 'fan' to be grammatical, as in the sibling strings ('Flater yn ferwurkjen fan de wearde …').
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
- `smartwindow-tasks-page-empty-description` — `browser/browser/aiWindow.ftl` — This string uses a straight apostrophe in “dy't”, but the locale uses the typographic one.
    - Current: `dy't`
    - Source: `Create a task to track prices or content on pages you choose. You’ll get notified when { -smart-window-brand-name } finds a match.`
    - Suggest: `dy’t`
    - The fy-NL convention is the typographic apostrophe, with 1,645 uses counted across the tree. The sibling string smartwindow-tasks-page-description already writes “dy’t”.
- `smartwindow-tasks-page-empty-description` — `browser/browser/aiWindow.ftl` — `smartwindow-tasks-page-empty-description` uses a straight apostrophe
    - Current: `Meitsje in taak oan om prizen of ynhâld op siden dy't jo kieze te folgjen. Jo krije in melding as { -smart-window-brand-name } in oerienkomst fynt.`
    - Source: `Create a task to track prices or content on pages you choose. You’ll get notified when { -smart-window-brand-name } finds a match.`
    - The tree uses ’ 1927 times against 1 straight.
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
