# Firefox l10n QA — en-GB

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `5a97c93e7c1b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3a1edb37dd02` |
| **Previous run** | 2026-12-14 @ `292f03ca723b` |
| **Mode** | incremental |
| **Strings reviewed this run** | 724 of 18,940 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for en-GB: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (41)

- `csp-report-invalid-uri` — `dom/dom/csp.ftl` — Straight double quotes used where the source and locale convention use curly quotes.
    - Current: `"{ $uri }"`
    - Source: `Content-Security-Policy: Tried to send report to invalid URI: “{ $uri }”`
    - Suggest: `“{ $uri }”`
    - en-US uses “…”; en-GB consistently uses curly double quotes (597 vs 58).
- `csp-report-uri-parse-error` — `dom/dom/csp.ftl` — Straight apostrophe used where the source and locale convention use a typographic apostrophe.
    - Current: `couldn't`
    - Source: `Content-Security-Policy: couldn’t parse report URI: { $uri }`
    - Suggest: `couldn’t`
    - en-US has ’; locale overwhelmingly uses typographic apostrophes.
- `csp-upgrade-insecure-request` — `dom/dom/csp.ftl` — Straight single quotes used instead of curly single quotes.
    - Current: `'{ $url }' to use '{ $scheme }'`
    - Source: `Content-Security-Policy: Upgrading insecure request ‘{ $url }’ to use ‘{ $scheme }’`
    - Suggest: `‘{ $url }’ to use ‘{ $scheme }’`
    - en-US uses ‘…’; locale convention is typographic quotes.
- `csp-block-all-mixed-content` — `dom/dom/csp.ftl` — Straight single quotes used instead of curly single quotes.
    - Current: `'{ $url }'`
    - Source: `Content-Security-Policy: Blocking insecure request ‘{ $url }’.`
    - Suggest: `‘{ $url }’`
    - en-US uses ‘…’; locale convention is typographic quotes.
- `csp-unknown-directive` — `dom/dom/csp.ftl` — Straight apostrophe and single quotes used instead of typographic ones.
    - Current: `Couldn't process unknown directive '{ $directive }'`
    - Source: `Content-Security-Policy: Couldn’t process unknown directive ‘{ $directive }’`
    - Suggest: `Couldn’t process unknown directive ‘{ $directive }’`
    - en-US uses ’ and ‘…’; locale convention is typographic.
- `csp-unsupported-directive` — `dom/dom/csp.ftl` — Straight single quotes used instead of curly single quotes.
    - Current: `'{ $directive }'`
    - Source: `Content-Security-Policy: Not supporting directive ‘{ $directive }’. Directive and values will be ignored.`
    - Suggest: `‘{ $directive }’`
    - en-US uses ‘…’; locale convention is typographic quotes.
- `csp-ignoring-directive-without-values` — `dom/dom/csp.ftl` — Closing quote is a left single quotation mark instead of a right one.
    - Current: `‘{ $directive }‘`
    - Source: `Content-Security-Policy: Ignoring ‘{ $directive }’ since it does not contain any parameters.`
    - Suggest: `‘{ $directive }’`
    - en-US closes with ’; the en-GB uses an opening mark ‘ at the end.
- `csp-ignoring-sources-for-directive` — `dom/dom/csp.ftl` — Straight single quotes used instead of curly single quotes.
    - Current: `'{ $directive }'`
    - Source: `Content-Security-Policy: Ignoring srcs for directive ‘{ $directive }’`
    - Suggest: `‘{ $directive }’`
    - en-US uses ‘…’; locale convention is typographic quotes.
- `csp-ignoring-directive-from-meta` — `dom/dom/csp.ftl` — Straight single quotes used instead of curly single quotes.
    - Current: `'{ $directive }'`
    - Source: `Content-Security-Policy: Ignoring source ‘{ $directive }’ (Not supported when delivered via meta element).`
    - Suggest: `‘{ $directive }’`
    - en-US uses ‘…’; locale convention is typographic quotes.
- `csp-invalid-source` — `dom/dom/csp.ftl` — Straight apostrophe used where the source and the locale use a typographic apostrophe.
    - Current: `Couldn't`
    - Source: `Content-Security-Policy: Couldn’t parse invalid source { $source }`
    - Suggest: `Couldn’t`
    - The en-US has ’ and this locale uses typographic apostrophes almost everywhere (1121 vs 56). csp-invalid-sandbox-flag in the same file correctly keeps “Couldn’t”.
- `csp-invalid-port` — `dom/dom/csp.ftl` — Straight apostrophe used where the source and the locale use a typographic apostrophe.
    - Current: `Couldn't`
    - Source: `Content-Security-Policy: Couldn’t parse port in { $source }`
    - Suggest: `Couldn’t`
    - The en-US has ’ and the locale convention is typographic apostrophes. This is also inconsistent with csp-invalid-sandbox-flag in the same file.
- `csp-invalid-host` — `dom/dom/csp.ftl` — Straight apostrophe used where the source and the locale use a typographic apostrophe.
    - Current: `Couldn't`
    - Source: `Content-Security-Policy: Couldn’t parse invalid host { $host }`
    - Suggest: `Couldn’t`
    - The en-US has ’ and the locale convention is typographic apostrophes. This is also inconsistent with csp-invalid-sandbox-flag in the same file.
- `csp-hostname-might-be-keyword` — `dom/dom/csp.ftl` — Straight single quotes replace the curly single quotes around the keyword placeholder.
    - Current: `'{ $keyword }'`
    - Source: `Content-Security-Policy: Interpreting { $hostname } as a hostname, not a keyword. If you intended this to be a keyword, use ‘{ $keyword }’ (wrapped in single quotes).`
    - Suggest: `‘{ $keyword }’`
    - The en-US wraps the keyword in ‘ ’. The other CSP strings in this file keep the curly quotes, and the locale uses typographic quotes.
- `dom-deprecated-lenient-this` — `dom/dom/deprecations.ftl` — Straight double quotes are used around “this” where the source and the locale convention use curly quotes.
    - Current: `"this"`
    - Source: `Ignoring get or set of property that has [LenientThis] because the “this” object is incorrect.`
    - Suggest: `“this”`
    - The en-US has “this” in curly quotes. The en-GB locale uses curly double quotes in most strings (597 curly against 58 straight).
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — A straight apostrophe and straight double quotes are used where the source and the locale convention use typographic ones.
    - Current: `document's containing elements is not an iframe or does not have an "allowfullscreen" attribute`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute`
    - The en-US uses ’ and “”. The en-GB locale uses typographic apostrophes and curly double quotes in most strings. The untranslated literal allowfullscreen stays unchanged; only its quote marks change.
- `layout-image-map-rect-bounds-error` — `dom/dom/layout.ftl` — Straight double quotes are used instead of the curly quotes found in the source and in the locale's convention.
    - Current: `The "coords" attribute of the <area shape="rect"> tag is not in the "left,top,right,bottom" format.`
    - Source: `The “coords” attribute of the <area shape="rect"> tag is not in the “left,top,right,bottom” format.`
    - Suggest: `The “coords” attribute of the <area shape="rect"> tag is not in the “left,top,right,bottom” format.`
    - en-US uses “ ” around the prose-quoted terms, and en-GB uses curly double quotes consistently (597 vs 58). The attribute quotes in shape="rect" are markup and must stay straight.
- `layout-image-map-circle-wrong-number-of-coords` — `dom/dom/layout.ftl` — Straight double quotes are used instead of the curly quotes found in the source and in the locale's convention.
    - Current: `The "coords" attribute of the <area shape="circle"> tag is not in the "center-x,center-y,radius" format.`
    - Source: `The “coords” attribute of the <area shape="circle"> tag is not in the “center-x,center-y,radius” format.`
    - Suggest: `The “coords” attribute of the <area shape="circle"> tag is not in the “center-x,center-y,radius” format.`
    - en-US uses curly quotes around the prose-quoted terms, and en-GB uses curly double quotes consistently. The markup attribute quotes stay straight, and center-x is a literal format token that stays unchanged.
- `layout-image-map-circle-negative-radius` — `dom/dom/layout.ftl` — Straight double quotes are used instead of curly quotes around “coords”.
    - Current: `The "coords" attribute`
    - Source: `The “coords” attribute of the <area shape="circle"> tag has a negative radius.`
    - Suggest: `The “coords” attribute`
    - en-US uses curly quotes here, and en-GB uses curly double quotes consistently.
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — Straight double quotes are used instead of the curly quotes found in the source and in the locale's convention.
    - Current: `The "coords" attribute of the <area shape="poly"> tag is not in the "x1,y1,x2,y2 …" format.`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - en-US uses curly quotes around the prose-quoted terms, and en-GB uses curly double quotes consistently. The markup attribute quotes stay straight.
- `layout-image-map-poly-odd-number-of-coords` — `dom/dom/layout.ftl` — Straight double quotes are used instead of the curly quotes found in the source and in the locale's convention.
    - Current: `The "coords" attribute of the <area shape="poly"> tag is missing the last "y" coordinate (the correct format is "x1,y1,x2,y2 …").`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is missing the last “y” coordinate (the correct format is “x1,y1,x2,y2 …”).`
    - Suggest: `The “coords” attribute of the <area shape="poly"> tag is missing the last “y” coordinate (the correct format is “x1,y1,x2,y2 …”).`
    - en-US uses curly quotes around the prose-quoted terms, and en-GB uses curly double quotes consistently. The markup attribute quotes stay straight.
- `css-declaration-expected` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected declaration but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’. The straight quotes are a regression from the source.
- `css-unknown-property` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Unknown property ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-value-parsing-error` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Error in parsing value for ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-unknown-at-rule` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Unrecognized at-rule or error parsing at-rule ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-namespace-unexpected-token` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Unexpected token within @namespace: ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-unknown-font-face-descriptor` — `dom/dom/layout.ftl` — This string uses straight single quotes, while its sibling @view-transition string keeps the curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Unknown descriptor ‘{ $snippet }’ in @font-face rule.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and css-unknown-view-transition-descriptor in the same file uses ‘…’.
- `css-class-selector-not-identifier` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected identifier for class selector but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-type-selector-not-type` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'*' but found '{ $snippet }'`
    - Source: `Expected element name or ‘*’ but found ‘{ $snippet }’.`
    - Suggest: `‘*’ but found ‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-unknown-namespace-prefix` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Unknown namespace prefix ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-attribute-name-expected` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected identifier for attribute name but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-attribute-name-or-namespace-expected` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected attribute name or namespace but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-attribute-selector-no-bar` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'\|' but found '{ $snippet }'`
    - Source: `Expected ‘\|’ but found ‘{ $snippet }’.`
    - Suggest: `‘\|’ but found ‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-attribute-selector-unexpected-token` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Unexpected token in attribute selector: ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-attribute-selector-bad-value` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected identifier or string for value in attribute selector but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-pseudo-selector-bad-name` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected identifier for pseudo-class or pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-pseudo-selector-end-or-user-action` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected end of selector or a user action pseudo-class after pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-pseudo-selector-unknown` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Unknown pseudo-class or pseudo-element ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-pseudo-class-argument-not-identifier` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected identifier for pseudo-class parameter but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-media-query-expected-feature-name` — `dom/dom/layout.ftl` — Straight single quotes are used around the placeholder where the source and the sibling strings use curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Expected media feature name but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The en-US uses ‘{ $snippet }’, and the neighbouring en-GB strings in the same file, such as css-media-query-unexpected-token, keep the curly quotes. The locale uses typographic quotes throughout.
- `accessibility-infobar-text-label-issue-dialog` — `devtools/shared/highlighters.ftl` — 'Dialogs' was changed to 'Dialogues', but in this devtools string it names the HTML/ARIA dialog element and role, which is a technical term.
    - Current: `Dialogues should be labelled.`
    - Source: `Dialogs should be labeled.`
    - Suggest: `Dialogs should be labelled.`
    - This accessibility audit message refers to the `dialog` element and role. In British computing usage the UI dialog is normally spelt 'dialog', and 'dialogue' means conversation, so the change over-corrects a technical term.
- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — The example in the placeholder keeps the US spelling "Lasagna" instead of the usual British "Lasagne".
    - Current: `Lasagna recipe appears on blog home.`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `Lasagne recipe appears on blog home.`
    - The developer comment asks for the examples to be adapted to the locale, and the currency has already been changed to £. In British English the dish is usually spelled "lasagne", so leaving the US spelling is an incomplete adaptation.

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
| Text quoting a UI label that no longer matches | 2 |
| Source-language spellings left unchanged | 2 |
| Access keys not in their label | 0 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 48 |

### Completeness

The locale is complete against the en-US source.

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 720, `curly-single` 130, `straight-double` 68 | **curly-double** |
| apostrophe | `typographic` 1234, `straight` 53 | **typographic** |
| ellipsis | `char` 455, `ascii` 1 | **char** |
| dash | `em` 93, `en` 4 | **em** |
| nbsp | `total` 5, `before-punctuation` 2, `space-before-punctuation` 6 | _mixed_ |

---

## 2. Systemic items (decisions, not line items)

- **typography — 48 strings** — 48 strings. These deviate from the convention the rest of the tree follows. Whether to normalize them is one decision.
    - Affected: `BlockMixedActiveContent`, `BlockMixedDisplayContent`, `DontAskAgain`, `FullscreenDeniedContainerNotAllowed`, `ImageMapCircleNegativeRadius`, `ImageMapCircleWrongNumberOfCoords`, `ImageMapPolyOddNumberOfCoords`, `ImageMapPolyWrongNumberOfCoords`, `ImageMapRectBoundsError`, `IneligibleResource`, `LenientThisWarning`, `LoadingMixedActiveContent2` …and 33 more

---

## 3. Open findings (59)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 5 |
| 2 | Wrong content (says something other than the English) | 7 |
| 3 | Degraded language (grammar, spelling, terminology) | 7 |
| 4 | Cosmetic (typography, spacing) | 40 |

### A. Functional, markup, variables & plurals

- `about-logins-confirm-remove-all-sync-dialog-message3` — `browser/browser/aboutLogins.ftl` — The [1] singular variant uses plural "passwords" instead of the singular "the password" of the source.
    - Current: `[1] This will remove the passwords saved to`
    - Source: `{$count ->} [1] This will remove the password saved to { -brand-short-name } on all your synced devices. This will also remove any breach alerts that appear here. You cannot undo this action. [other] This will remove al…`
    - Suggest: `[1] This will remove the password saved to`
    - The en-US [1] case reads "This will remove the password saved to…"; the singular plural form must stay singular in the count=1 variant.
- `urlbar-result-menu-remove-top-site` — `browser/browser/browser.ftl` — Access key changed from uppercase "T" to lowercase "t", which no longer matches the source's access key.
    - Current: `accesskey: t`
    - Source: `(value): Remove this top site accesskey: T`
    - Suggest: `accesskey: T`
    - The en-US access key is "T"; en-GB has no reason to alter the access key since the label text "Remove this top site" is identical.

### B. Mistranslation, reversed meaning, wrong names & brand

- `backup-file-moz-browser-restore-step-1` — `browser/browser/backupSettings.ftl` — The instruction points the user to "Settings > Synchronisation", but the settings pane is labelled "Sync" in this locale, so the referenced item does not exist.
    - Current: `go to Settings > Synchronisation`
    - Source: `Open the application menu ☰ and go to Settings > Sync`
    - Suggest: `go to Settings > Sync`
    - pane-sync-title3 in browser/browser/preferences/preferences.ftl is localised as "Sync", and login-intro-instructions-fxa-settings in browser/browser/aboutLogins.ftl already refers to the pane as "Settings > Sync"; a literal UI path must match the label it points at.
- `backup-file-other-browser-restore-step-2` — `browser/browser/backupSettings.ftl` — Same broken UI-path reference: "Settings > Synchronisation" does not match the "Sync" settings pane label used in this locale.
    - Current: `open the application menu ☰ and go to Settings > Synchronisation`
    - Source: `Start { -brand-short-name }, open the application menu ☰ and go to Settings > Sync`
    - Suggest: `open the application menu ☰ and go to Settings > Sync`
    - pane-sync-title3 in browser/browser/preferences/preferences.ftl is localised as "Sync"; the quoted navigation path must reproduce the label the user will actually see.
- `newtab-customize-panel-back-button` — `browser/browser/newtab/newtab.ftl` — "Customize" in the panel name is a UI reference that should not have been changed by the -ise adaptation if the panel label is Customize; but the localized form is inconsistent with the rest of the locale's handling of this label.
    - Current: `Back to Customise`
    - Source: `aria-label: Back to Customize title: Back to Customize`
    - Suggest: `Back to Customize`
    - The string refers to the Customize panel by name; the panel's own label in en-GB newtab.ftl is "Customize", so renaming it here breaks the reference.
- `policy-AllowFileSelectionDialogs` — `browser/browser/policies/policies-descriptions.ftl` — UI term "dialog" spelled "dialogues" here, against the tree's dominant "dialog".
    - Current: `Allow file selection dialogues.`
    - Source: `Allow file selection dialogs.`
    - Suggest: `Allow file selection dialogs.`
    - The en-GB tree uses "dialog" for the UI-window sense about 388 times against 22 "dialogue" (e.g. toolkit/toolkit/global/handlerDialog.ftl, browser/browser/sanitize.ftl, browser/browser/tabbrowser.ftl). "Dialogue" is the conversation sense in British English and is not the established term here.
- `policy-UseSystemPrintDialog` — `browser/browser/policies/policies-descriptions.ftl` — "print dialogue" conflicts with "print dialog" used in the locale's printing files.
    - Current: `Print using the system print dialogue.`
    - Source: `Print using the system print dialog.`
    - Suggest: `Print using the system print dialog.`
    - toolkit/toolkit/printing/printUI.ftl and toolkit/chrome/global/printdialog.properties in this same tree use "print dialog" for the identical concept, so this string diverges from the locale's own printing terminology.
- `shopping-avatar-tooltip` — `browser/browser/profiles.ftl` — The same shopping icon is called a "basket" in its label and alt text but a "trolley" in its tooltip.
    - Current: `Apply shopping trolley avatar`
    - Source: `tooltiptext: Apply shopping cart avatar`
    - Suggest: `Apply shopping basket avatar`
    - In the same file, shopping-avatar and shopping-avatar-alt both render en-US "Shopping cart" as "Shopping basket", and the locale uses "shopping baskets" for "shopping carts" in browser/browser/sanitize.ftl (item-cookies-site-data-description) and browser/browser/protectionsPanel.ftl (protections-panel-cookie-banner-view-cookie-clear-warning). "Trolley" is an isolated departure describing the same…
- `statePartiallyChecked` — `dom/chrome/accessibility/AccessFu.properties` — Accessibility state name "checked" wrongly changed to "ticked".
    - Current: `partially ticked`
    - Source: `partially checked`
    - Suggest: `partially checked`
    - "Checked" is the standard ARIA/accessibility state term (aria-checked) reported by screen readers and is identical in en-GB; substituting "ticked" changes established terminology and breaks consistency with other checkbox state strings.
- `check` — `dom/chrome/accessibility/unix/accessible.properties` — The checkbox action is adapted to "Tick"/"Untick" in the parallel mac file but left as "Check"/"Uncheck" here.
    - Current: `check = Check`
    - Source: `Check`
    - Suggest: `check = Tick`
    - For the identical string IDs, dom/chrome/accessibility/mac/accessible.properties uses "Tick"/"Untick", and the locale uses "tick" for checkbox actions elsewhere (AccessFu.properties "tick button", "tick menu item"; dom.properties "Please tick this box"). The unix/win platform files are the odd ones out for the same UI action.
- `check` — `dom/chrome/accessibility/win/accessible.properties` — The checkbox action is adapted to "Tick"/"Untick" in the parallel mac file but left as "Check"/"Uncheck" here.
    - Current: `check = Check`
    - Source: `Check`
    - Suggest: `check = Tick`
    - Same inconsistency as the unix file: mac/accessible.properties renders these very IDs as "Tick"/"Untick", and AccessFu.properties uses "tick button"/"tick menu item", so the win file diverges from the locale's own choice for the same action.

### C. Grammar, agreement & spelling

- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — The example in the placeholder keeps the US spelling "Lasagna" instead of the usual British "Lasagne".
    - Current: `Lasagna recipe appears on blog home.`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `Lasagne recipe appears on blog home.`
    - The developer comment asks for the examples to be adapted to the locale, and the currency has already been changed to £. In British English the dish is usually spelled "lasagne", so leaving the US spelling is an incomplete adaptation.
- `sync-syncing-across-devices-heading-3` — `browser/browser/preferences/preferences.ftl` — "Data syncing" rendered as "Data synchronising", which is ungrammatical; the noun form "synchronisation" is required.
    - Current: `Data synchronising on this device`
    - Source: `Data syncing on this device`
    - Suggest: `Data synchronisation on this device`
    - The en-US "Data syncing on this device" uses "syncing" as a gerund noun; "Data synchronising" is not grammatical English. The locale elsewhere uses "synchronisation" for this noun use (e.g. "Synchronisation is OFF").
- `discopane-intro3` — `toolkit/toolkit/about/aboutAddons.ftl` — "software programmes" uses the broadcast/schedule sense; British English spells computer programs "programs".
    - Current: `so much more. These small software programmes are often developed by a third party.`
    - Source: `Extensions and themes let you customize { -brand-product-name }. They can boost privacy, enhance productivity, improve media, change the way { -brand-product-name } looks, and so much more. These small software programs…`
    - Suggest: `so much more. These small software programs are often developed by a third party.`
    - Same as discopane-intro: en-GB uses "program" for computer software, and this locale does so consistently elsewhere in toolkit (extensions.ftl, certError.ftl, nsserrors.ftl).
- `region-name-fk` — `toolkit/toolkit/intl/regionNames.ftl` — US-only "(Islas Malvinas)" gloss retained on the Falkland Islands entry.
    - Current: `Falkland Islands (Islas Malvinas)`
    - Suggest: `Falkland Islands`
    - The parenthetical Argentine name is a US State Department naming convention. British English usage, including UK government and UK-facing software, uses the bare "Falkland Islands"; presenting the disputed name as an alternative title is a variant-specific defect rather than a faithful mirror of a neutral source.

### D. Terminology, register & consistency

- `downloads-unblock-tip` — `browser/browser/downloads.ftl` — The en-US word "alternate" is kept where British English uses "alternative".
    - Current: `alternate download source`
    - Source: `You can search for an alternate download source or try again later.`
    - Suggest: `alternative download source`
    - In British English "alternate" mainly means "every other" or "taking turns"; the sense of "another option" is expressed with "alternative", so the en-US usage reads as unadapted.
- `genai-chatbot-summarize-sidebar-generic-subtitle` — `browser/browser/genai.ftl` — `genai-chatbot-summarize-sidebar-generic-subtitle` quotes “Summarise Page” but the string it names, `genai-chatbot-summarize-button`, reads “Summarise page”
    - Current: `Right-click the sparkles button in the sidebar and choose “Summarise Page”. The first time, you’ll also choose an AI chatbot.`
    - Source: `Right-click the sparkles button in the sidebar and choose “Summarize Page”. The first time, you’ll also choose an AI chatbot.`
    - Suggest: `Summarise page`
    - In the source this string quotes “Summarize Page”, which is exactly the value of `genai-chatbot-summarize-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `genai-chatbot-summarize-sidebar-provider-subtitle` — `browser/browser/genai.ftl` — `genai-chatbot-summarize-sidebar-provider-subtitle` quotes “Summarise Page” but the string it names, `genai-chatbot-summarize-button`, reads “Summarise page”
    - Current: `Right-click on your AI chatbot in the sidebar and choose “Summarise Page”.`
    - Source: `Right-click on your AI chatbot in the sidebar and choose “Summarize Page”.`
    - Suggest: `Summarise page`
    - In the source this string quotes “Summarize Page”, which is exactly the value of `genai-chatbot-summarize-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `accessibility-infobar-text-label-issue-dialog` — `devtools/shared/highlighters.ftl` — 'Dialogs' was changed to 'Dialogues', but in this devtools string it names the HTML/ARIA dialog element and role, which is a technical term.
    - Current: `Dialogues should be labelled.`
    - Source: `Dialogs should be labeled.`
    - Suggest: `Dialogs should be labelled.`
    - This accessibility audit message refers to the `dialog` element and role. In British computing usage the UI dialog is normally spelt 'dialog', and 'dialogue' means conversation, so the change over-corrects a technical term.
- `recommended-theme-1` — `toolkit/toolkit/about/aboutAddons.ftl` — Product name "Firefox Color" was spelling-adapted to "Firefox Colour", against the explicit developer comment.
    - Current: `Build your own theme with Firefox Colour.`
    - Source: `Feeling creative? <a data-l10n-name="link">Build your own theme with Firefox Color.</a>`
    - Suggest: `Build your own theme with Firefox Color.`
    - The developer comment above this string states the "Firefox Color" name itself should not be translated; it is the name of a Mozilla product.

### E. Typography, punctuation & spacing

- `csp-block-all-mixed-content` — `dom/dom/csp.ftl` — Straight single quotes used instead of curly single quotes.
    - Current: `'{ $url }'`
    - Source: `Content-Security-Policy: Blocking insecure request ‘{ $url }’.`
    - Suggest: `‘{ $url }’`
    - en-US uses ‘…’; locale convention is typographic quotes.
- `csp-hostname-might-be-keyword` — `dom/dom/csp.ftl` — Straight single quotes replace the curly single quotes around the keyword placeholder.
    - Current: `'{ $keyword }'`
    - Source: `Content-Security-Policy: Interpreting { $hostname } as a hostname, not a keyword. If you intended this to be a keyword, use ‘{ $keyword }’ (wrapped in single quotes).`
    - Suggest: `‘{ $keyword }’`
    - The en-US wraps the keyword in ‘ ’. The other CSP strings in this file keep the curly quotes, and the locale uses typographic quotes.
- `csp-ignoring-directive-from-meta` — `dom/dom/csp.ftl` — Straight single quotes used instead of curly single quotes.
    - Current: `'{ $directive }'`
    - Source: `Content-Security-Policy: Ignoring source ‘{ $directive }’ (Not supported when delivered via meta element).`
    - Suggest: `‘{ $directive }’`
    - en-US uses ‘…’; locale convention is typographic quotes.
- `csp-ignoring-directive-without-values` — `dom/dom/csp.ftl` — Closing quote is a left single quotation mark instead of a right one.
    - Current: `‘{ $directive }‘`
    - Source: `Content-Security-Policy: Ignoring ‘{ $directive }’ since it does not contain any parameters.`
    - Suggest: `‘{ $directive }’`
    - en-US closes with ’; the en-GB uses an opening mark ‘ at the end.
- `csp-ignoring-sources-for-directive` — `dom/dom/csp.ftl` — Straight single quotes used instead of curly single quotes.
    - Current: `'{ $directive }'`
    - Source: `Content-Security-Policy: Ignoring srcs for directive ‘{ $directive }’`
    - Suggest: `‘{ $directive }’`
    - en-US uses ‘…’; locale convention is typographic quotes.
- `csp-invalid-host` — `dom/dom/csp.ftl` — Straight apostrophe used where the source and the locale use a typographic apostrophe.
    - Current: `Couldn't`
    - Source: `Content-Security-Policy: Couldn’t parse invalid host { $host }`
    - Suggest: `Couldn’t`
    - The en-US has ’ and the locale convention is typographic apostrophes. This is also inconsistent with csp-invalid-sandbox-flag in the same file.
- `csp-invalid-port` — `dom/dom/csp.ftl` — Straight apostrophe used where the source and the locale use a typographic apostrophe.
    - Current: `Couldn't`
    - Source: `Content-Security-Policy: Couldn’t parse port in { $source }`
    - Suggest: `Couldn’t`
    - The en-US has ’ and the locale convention is typographic apostrophes. This is also inconsistent with csp-invalid-sandbox-flag in the same file.
- `csp-invalid-source` — `dom/dom/csp.ftl` — Straight apostrophe used where the source and the locale use a typographic apostrophe.
    - Current: `Couldn't`
    - Source: `Content-Security-Policy: Couldn’t parse invalid source { $source }`
    - Suggest: `Couldn’t`
    - The en-US has ’ and this locale uses typographic apostrophes almost everywhere (1121 vs 56). csp-invalid-sandbox-flag in the same file correctly keeps “Couldn’t”.
- `csp-report-invalid-uri` — `dom/dom/csp.ftl` — Straight double quotes used where the source and locale convention use curly quotes.
    - Current: `"{ $uri }"`
    - Source: `Content-Security-Policy: Tried to send report to invalid URI: “{ $uri }”`
    - Suggest: `“{ $uri }”`
    - en-US uses “…”; en-GB consistently uses curly double quotes (597 vs 58).
- `csp-report-uri-parse-error` — `dom/dom/csp.ftl` — Straight apostrophe used where the source and locale convention use a typographic apostrophe.
    - Current: `couldn't`
    - Source: `Content-Security-Policy: couldn’t parse report URI: { $uri }`
    - Suggest: `couldn’t`
    - en-US has ’; locale overwhelmingly uses typographic apostrophes.
- `csp-unknown-directive` — `dom/dom/csp.ftl` — Straight apostrophe and single quotes used instead of typographic ones.
    - Current: `Couldn't process unknown directive '{ $directive }'`
    - Source: `Content-Security-Policy: Couldn’t process unknown directive ‘{ $directive }’`
    - Suggest: `Couldn’t process unknown directive ‘{ $directive }’`
    - en-US uses ’ and ‘…’; locale convention is typographic.
- `csp-unsupported-directive` — `dom/dom/csp.ftl` — Straight single quotes used instead of curly single quotes.
    - Current: `'{ $directive }'`
    - Source: `Content-Security-Policy: Not supporting directive ‘{ $directive }’. Directive and values will be ignored.`
    - Suggest: `‘{ $directive }’`
    - en-US uses ‘…’; locale convention is typographic quotes.
- `csp-upgrade-insecure-request` — `dom/dom/csp.ftl` — Straight single quotes used instead of curly single quotes.
    - Current: `'{ $url }' to use '{ $scheme }'`
    - Source: `Content-Security-Policy: Upgrading insecure request ‘{ $url }’ to use ‘{ $scheme }’`
    - Suggest: `‘{ $url }’ to use ‘{ $scheme }’`
    - en-US uses ‘…’; locale convention is typographic quotes.
- `dom-deprecated-lenient-this` — `dom/dom/deprecations.ftl` — Straight double quotes are used around “this” where the source and the locale convention use curly quotes.
    - Current: `"this"`
    - Source: `Ignoring get or set of property that has [LenientThis] because the “this” object is incorrect.`
    - Suggest: `“this”`
    - The en-US has “this” in curly quotes. The en-GB locale uses curly double quotes in most strings (597 curly against 58 straight).
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — A straight apostrophe and straight double quotes are used where the source and the locale convention use typographic ones.
    - Current: `document's containing elements is not an iframe or does not have an "allowfullscreen" attribute`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute`
    - The en-US uses ’ and “”. The en-GB locale uses typographic apostrophes and curly double quotes in most strings. The untranslated literal allowfullscreen stays unchanged; only its quote marks change.
- `css-attribute-name-expected` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected identifier for attribute name but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-attribute-name-or-namespace-expected` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected attribute name or namespace but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-attribute-selector-bad-value` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected identifier or string for value in attribute selector but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-attribute-selector-no-bar` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'\|' but found '{ $snippet }'`
    - Source: `Expected ‘\|’ but found ‘{ $snippet }’.`
    - Suggest: `‘\|’ but found ‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-attribute-selector-unexpected-token` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Unexpected token in attribute selector: ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-class-selector-not-identifier` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected identifier for class selector but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-declaration-expected` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected declaration but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’. The straight quotes are a regression from the source.
- `css-media-query-expected-feature-name` — `dom/dom/layout.ftl` — Straight single quotes are used around the placeholder where the source and the sibling strings use curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Expected media feature name but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The en-US uses ‘{ $snippet }’, and the neighbouring en-GB strings in the same file, such as css-media-query-unexpected-token, keep the curly quotes. The locale uses typographic quotes throughout.
- `css-namespace-unexpected-token` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Unexpected token within @namespace: ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-pseudo-class-argument-not-identifier` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected identifier for pseudo-class parameter but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-pseudo-selector-bad-name` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected identifier for pseudo-class or pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-pseudo-selector-end-or-user-action` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Expected end of selector or a user action pseudo-class after pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-pseudo-selector-unknown` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Unknown pseudo-class or pseudo-element ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-type-selector-not-type` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'*' but found '{ $snippet }'`
    - Source: `Expected element name or ‘*’ but found ‘{ $snippet }’.`
    - Suggest: `‘*’ but found ‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-unknown-at-rule` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Unrecognized at-rule or error parsing at-rule ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-unknown-font-face-descriptor` — `dom/dom/layout.ftl` — This string uses straight single quotes, while its sibling @view-transition string keeps the curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Unknown descriptor ‘{ $snippet }’ in @font-face rule.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and css-unknown-view-transition-descriptor in the same file uses ‘…’.
- `css-unknown-namespace-prefix` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Unknown namespace prefix ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-unknown-property` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Unknown property ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `css-value-parsing-error` — `dom/dom/layout.ftl` — This string uses straight single quotes where the source has curly ones.
    - Current: `'{ $snippet }'`
    - Source: `Error in parsing value for ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The locale uses typographic quotes, and other strings in this file keep ‘…’.
- `layout-image-map-circle-negative-radius` — `dom/dom/layout.ftl` — Straight double quotes are used instead of curly quotes around “coords”.
    - Current: `The "coords" attribute`
    - Source: `The “coords” attribute of the <area shape="circle"> tag has a negative radius.`
    - Suggest: `The “coords” attribute`
    - en-US uses curly quotes here, and en-GB uses curly double quotes consistently.
- `layout-image-map-circle-wrong-number-of-coords` — `dom/dom/layout.ftl` — Straight double quotes are used instead of the curly quotes found in the source and in the locale's convention.
    - Current: `The "coords" attribute of the <area shape="circle"> tag is not in the "center-x,center-y,radius" format.`
    - Source: `The “coords” attribute of the <area shape="circle"> tag is not in the “center-x,center-y,radius” format.`
    - Suggest: `The “coords” attribute of the <area shape="circle"> tag is not in the “center-x,center-y,radius” format.`
    - en-US uses curly quotes around the prose-quoted terms, and en-GB uses curly double quotes consistently. The markup attribute quotes stay straight, and center-x is a literal format token that stays unchanged.
- `layout-image-map-poly-odd-number-of-coords` — `dom/dom/layout.ftl` — Straight double quotes are used instead of the curly quotes found in the source and in the locale's convention.
    - Current: `The "coords" attribute of the <area shape="poly"> tag is missing the last "y" coordinate (the correct format is "x1,y1,x2,y2 …").`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is missing the last “y” coordinate (the correct format is “x1,y1,x2,y2 …”).`
    - Suggest: `The “coords” attribute of the <area shape="poly"> tag is missing the last “y” coordinate (the correct format is “x1,y1,x2,y2 …”).`
    - en-US uses curly quotes around the prose-quoted terms, and en-GB uses curly double quotes consistently. The markup attribute quotes stay straight.
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — Straight double quotes are used instead of the curly quotes found in the source and in the locale's convention.
    - Current: `The "coords" attribute of the <area shape="poly"> tag is not in the "x1,y1,x2,y2 …" format.`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - en-US uses curly quotes around the prose-quoted terms, and en-GB uses curly double quotes consistently. The markup attribute quotes stay straight.
- `layout-image-map-rect-bounds-error` — `dom/dom/layout.ftl` — Straight double quotes are used instead of the curly quotes found in the source and in the locale's convention.
    - Current: `The "coords" attribute of the <area shape="rect"> tag is not in the "left,top,right,bottom" format.`
    - Source: `The “coords” attribute of the <area shape="rect"> tag is not in the “left,top,right,bottom” format.`
    - Suggest: `The “coords” attribute of the <area shape="rect"> tag is not in the “left,top,right,bottom” format.`
    - en-US uses “ ” around the prose-quoted terms, and en-GB uses curly double quotes consistently (597 vs 58). The attribute quotes in shape="rect" are markup and must stay straight.

---

## 4. Appendix

### Dismissed by hand (1)

- `migration-wizard-import-browser-no-browsers` — `browser/browser/migrationWizard.ftl` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; reason unclear

_One line each in `locales/en-GB/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (0)

_Nothing closed by the fixer._

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/en-GB/dismissed.txt` brings the finding back now._

### Suppressed as false positives (12)

- **`en-GB-backwards-forwards`** (4) — "Backwards" and "Forwards" are the en-GB house forms for the en-US "Back" and "Forward", in navigation labels and accessibility descriptions alike. See conventions.md.
    - `customkeys-nav-forward`, `safeb-palm-accept-label`, `tabHistory.goBack`, `back`
- **`en-GB-post-code`** (1) — "Post Code" is the deliberate en-GB rendering of the en-US "Postal Code"; "Postcode" must not be suggested in its place. See conventions.md.
    - `autofill-address-postal-code`
- **`en-GB-sync-short-form-accepted`** (4) — The mirror image: the short "sync" is equally accepted, so the short and spelled-out forms sitting side by side is not an inconsistency to report. Scoped to category B so a genuine mistranslation of a string that happens to mention sync still reports. See conventions.md.
    - `about-logins-confirm-remove-all-sync-dialog-message3`, `appmenu-remote-tabs-sign-into-sync`, `appmenu-remote-tabs-turn-on-sync`, `fxa-menu-message-backup-sync-secondary-text`
- **`en-GB-sync-variant-spelling`** (2) — `variant_spelling` counts the tree and reports the minority form, so it reads the strings that kept "syncing" as a missed substitution. Both forms are accepted here, so the split is not a defect. See conventions.md.
    - `prefs-syncing-off`, `prefs-syncing-on`
- **`en-GB-web-site-two-words`** (1) — "web site" / "web sites" is the en-GB house form; a suggestion to close it up to the en-US "website" must never be accepted. See conventions.md.
    - `permissions-exceptions-https-only-desc`

_Suppressions live in `locales/en-GB/suppressions.yaml`. Removing a rule brings its findings back._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (17)

- `ip-protection-site-rule-website-field` — `browser/browser/ipProtection.ftl` — fixed 2026-12-02
- `dom-slow-script-dialog-dont-ask-again` — `dom/dom/dialogs.ftl` — fixed 2026-12-02
- `dom-manifest-invalid-type` — `dom/dom/manifest.ftl` — fixed 2026-12-02
- `main-context-menu-inspect-a11y-properties2` — `browser/browser/browserContext.ftl` — fixed 2026-10-19
- `urlbar-searchmode-dropmarker2` — `browser/browser/browser.ftl` — fixed 2026-09-14
- `urlbar-popup-blocked2` — `browser/browser/browser.ftl` — fixed 2026-08-27
- `mr2022-onboarding-colorway-description-dreamer` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-08-27
- `SEC_ERROR_LIBPKIX_INTERNAL` — `security/manager/chrome/pipnss/nsserrors.properties` — fixed 2026-08-27
- `rights-intro-point-1` — `toolkit/toolkit/about/aboutRights.ftl` — fixed 2026-08-27
- `fp-certerror-revoked-why-dangerous-body` — `toolkit/toolkit/neterror/certError.ftl` — fixed 2026-08-27
- `helpus-referrals2` — `browser/browser/aboutDialog.ftl` — fixed 2026-08-24
- `permissions-exceptions-https-only-desc` — `browser/browser/preferences/permissions.ftl` — fixed 2026-08-21
- `preferences-data-migration-description` — `browser/browser/preferences/preferences.ftl` — fixed 2026-08-21
- `rights-webservices-term-6` — `toolkit/toolkit/about/aboutRights.ftl` — fixed 2026-08-20
- `rights-webservices-term-6` — `toolkit/toolkit/about/aboutRights.ftl` — fixed 2026-08-20
- `abuse-report-messagebar-aborted` — `toolkit/toolkit/about/abuseReports.ftl` — fixed 2026-08-20
- `abuse-report-messagebar-aborted` — `toolkit/toolkit/about/abuseReports.ftl` — fixed 2026-08-20
