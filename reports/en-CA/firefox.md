# Firefox l10n QA — en-CA

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `5a97c93e7c1b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3a1edb37dd02` |
| **Previous run** | 2026-12-14 @ `292f03ca723b` |
| **Mode** | incremental |
| **Strings reviewed this run** | 727 of 18,940 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for en-CA: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (15)

- `csp-strict-dynamic-without-hash-or-nonce` — `dom/dom/csp.ftl` — The CSP keyword 'strict-dynamic' has been put in double quotes, unlike the other CSP keywords in this file.
    - Current: `“strict-dynamic”`
    - Source: `Content-Security-Policy: Keyword ‘strict-dynamic’ within “{ $directive }” with no valid nonce or hash might block all scripts from loading`
    - Suggest: `‘strict-dynamic’`
    - In CSP syntax, keywords like 'strict-dynamic' are written with single quotes. The locale keeps single quotes on the same kind of keyword elsewhere, for example ‘unsafe-eval’ and ‘wasm-unsafe-eval’ in csp-ignoring-unsafe-eval. Applying the house double-quote style here changes how a literal keyword looks, so the keywords no longer match each other.
- `csp-obsolete-block-all-mixed-content` — `dom/dom/csp.ftl` — The directive placeholder still has single quotes, while the locale switched the same placeholder to double quotes in the other strings.
    - Current: `‘{ $directive }’`
    - Source: `Content-Security-Policy: Ignoring ‘{ $directive }’ because mixed content display upgrading makes block-all-mixed-content obsolete.`
    - Suggest: `“{ $directive }”`
    - In this file, en-CA changed ‘{ $directive }’ to its house double quotes in csp-unknown-directive, csp-unsupported-directive, csp-ignoring-directive-without-values and other strings. This string was missed, so the file is now inconsistent.
- `csp-ignoring-invalid-token` — `dom/dom/csp.ftl` — The directive and token placeholders still have single quotes, while the locale switched the same placeholders to double quotes in the other strings.
    - Current: `Ignoring directive ‘{ $directive }’ because the token contains invalid characters ‘{ $token }’`
    - Source: `Content-Security-Policy: Ignoring directive ‘{ $directive }’ because the token contains invalid characters ‘{ $token }’`
    - Suggest: `Ignoring directive “{ $directive }” because the token contains invalid characters “{ $token }”`
    - The locale uses double quotes as its house style and has already converted the same placeholder quotes to double quotes in the neighbouring CSP strings. This string was missed.
- `layout-image-map-rect-bounds-error` — `dom/dom/layout.ftl` — The quote that opens the format literal is a closing curly quote, not an opening one.
    - Current: `”left,top,right,bottom”`
    - Source: `The “coords” attribute of the <area shape="rect"> tag is not in the “left,top,right,bottom” format.`
    - Suggest: `“left,top,right,bottom”`
    - The source opens the quote with “. The target uses ”, so the quote marks around the literal don't pair up.
- `layout-compositor-animation-warning-transform-svg` — `dom/dom/layout.ftl` — This string uses double quotes around the CSS property name, but the source and every sibling string use single curly quotes.
    - Current: `“transform”`
    - Source: `Animations of ‘transform’ on elements with SVG transforms cannot be run on the compositor`
    - Suggest: `‘transform’`
    - The source has ‘transform’, and all the other compositor animation warnings in this file keep ‘transform’ and ‘opacity’ in single quotes. Changing only this string makes it inconsistent with the rest.
- `css-property-syntax-expected-pipe` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, unlike the rest of the file which converts them to double quotes.
    - Current: `‘{ $snippet }’`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains components without a pipe between them.`
    - Suggest: `“{ $snippet }”`
    - en-CA consistently renders the en-US single quotes around snippets as curly double quotes in this file (e.g. css-unknown-property), and curly-double is the locale's dominant convention.
- `css-property-syntax-invalid-name-start` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, inconsistent with the double quotes used elsewhere in the file.
    - Current: `‘{ $snippet }’`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains a component name that starts with an invalid character.`
    - Suggest: `“{ $snippet }”`
    - Inconsistent with sibling strings, which convert ‘ ’ to “ ” per the locale's curly-double convention.
- `css-property-syntax-invalid-name` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, inconsistent with the double quotes used elsewhere in the file.
    - Current: `‘{ $snippet }’`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains a component name with an invalid character.`
    - Suggest: `“{ $snippet }”`
    - Inconsistent with sibling strings, which convert ‘ ’ to “ ” per the locale's curly-double convention.
- `css-property-syntax-unclosed-data-type-name` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, inconsistent with the double quotes used elsewhere in the file.
    - Current: `‘{ $snippet }’`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains an unclosed data type name.`
    - Suggest: `“{ $snippet }”`
    - Inconsistent with sibling strings, which convert ‘ ’ to “ ” per the locale's curly-double convention.
- `css-property-syntax-unexpected-eof` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, inconsistent with the double quotes used elsewhere in the file.
    - Current: `‘{ $snippet }’`
    - Source: `@property syntax descriptor ‘{ $snippet }’ is incomplete.`
    - Suggest: `“{ $snippet }”`
    - Inconsistent with sibling strings, which convert ‘ ’ to “ ” per the locale's curly-double convention.
- `css-property-syntax-unknown-data-type-name` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, inconsistent with the double quotes used elsewhere in the file.
    - Current: `‘{ $snippet }’`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains an unknown data type name.`
    - Suggest: `“{ $snippet }”`
    - Inconsistent with sibling strings, which convert ‘ ’ to “ ” per the locale's curly-double convention.
- `css-property-inherits-invalid` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, inconsistent with the double quotes used elsewhere in the file.
    - Current: `‘{ $snippet }’`
    - Source: `@property inherits descriptor ‘{ $snippet }’ does not match specified syntax.`
    - Suggest: `“{ $snippet }”`
    - Inconsistent with sibling strings, which convert ‘ ’ to “ ” per the locale's curly-double convention.
- `css-never-matching-host-selector` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, inconsistent with the double quotes used elsewhere in the file.
    - Current: `‘{ $snippet }’`
    - Source: `:host selector in ‘{ $snippet }’ is not featureless and will never match. Maybe you intended to use :host()?`
    - Suggest: `“{ $snippet }”`
    - Inconsistent with sibling strings, which convert ‘ ’ to “ ” per the locale's curly-double convention.
- `css-property-syntax-unknown-data-type-name` — `dom/dom/layout.ftl` — Single quotes left unadapted around the snippet.
    - Current: `descriptor ‘{ $snippet }’ contains an unknown`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains an unknown data type name.`
    - Suggest: `descriptor “{ $snippet }” contains an unknown`
    - Same quote inconsistency as other css-property-syntax strings.
- `css-media-query-expected-feature-name` — `dom/dom/layout.ftl` — This string puts the snippet in double curly quotes, but every sibling CSS message in this file uses single curly quotes.
    - Current: `“{ $snippet }”`
    - Source: `Expected media feature name but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The en-US uses ‘…’ around quoted CSS snippets. The other en-CA strings in layout.ftl keep that style (css-media-query-unexpected-token, css-border-radius-too-large-dashed/dotted), so this string alone uses a different quote style for the same kind of literal.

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
| Text quoting a UI label that no longer matches | 0 |
| Source-language spellings left unchanged | 1 |
| Access keys not in their label | 0 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

The locale is complete against the en-US source.

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 916, `curly-single` 96, `straight-double` 25 | **curly-double** |
| apostrophe | `typographic` 1222, `straight` 8 | **typographic** |
| ellipsis | `char` 455 | **char** |
| dash | `em` 94, `en` 3 | **em** |
| nbsp | `total` 5, `before-punctuation` 2, `space-before-punctuation` 6 | _mixed_ |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (15)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 0 |
| 3 | Degraded language (grammar, spelling, terminology) | 0 |
| 4 | Cosmetic (typography, spacing) | 15 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

_Nothing in this category._

### C. Grammar, agreement & spelling

_Nothing in this category._

### D. Terminology, register & consistency

_Nothing in this category._

### E. Typography, punctuation & spacing

- `csp-ignoring-invalid-token` — `dom/dom/csp.ftl` — The directive and token placeholders still have single quotes, while the locale switched the same placeholders to double quotes in the other strings.
    - Current: `Ignoring directive ‘{ $directive }’ because the token contains invalid characters ‘{ $token }’`
    - Source: `Content-Security-Policy: Ignoring directive ‘{ $directive }’ because the token contains invalid characters ‘{ $token }’`
    - Suggest: `Ignoring directive “{ $directive }” because the token contains invalid characters “{ $token }”`
    - The locale uses double quotes as its house style and has already converted the same placeholder quotes to double quotes in the neighbouring CSP strings. This string was missed.
- `csp-obsolete-block-all-mixed-content` — `dom/dom/csp.ftl` — The directive placeholder still has single quotes, while the locale switched the same placeholder to double quotes in the other strings.
    - Current: `‘{ $directive }’`
    - Source: `Content-Security-Policy: Ignoring ‘{ $directive }’ because mixed content display upgrading makes block-all-mixed-content obsolete.`
    - Suggest: `“{ $directive }”`
    - In this file, en-CA changed ‘{ $directive }’ to its house double quotes in csp-unknown-directive, csp-unsupported-directive, csp-ignoring-directive-without-values and other strings. This string was missed, so the file is now inconsistent.
- `csp-strict-dynamic-without-hash-or-nonce` — `dom/dom/csp.ftl` — The CSP keyword 'strict-dynamic' has been put in double quotes, unlike the other CSP keywords in this file.
    - Current: `“strict-dynamic”`
    - Source: `Content-Security-Policy: Keyword ‘strict-dynamic’ within “{ $directive }” with no valid nonce or hash might block all scripts from loading`
    - Suggest: `‘strict-dynamic’`
    - In CSP syntax, keywords like 'strict-dynamic' are written with single quotes. The locale keeps single quotes on the same kind of keyword elsewhere, for example ‘unsafe-eval’ and ‘wasm-unsafe-eval’ in csp-ignoring-unsafe-eval. Applying the house double-quote style here changes how a literal keyword looks, so the keywords no longer match each other.
- `css-media-query-expected-feature-name` — `dom/dom/layout.ftl` — This string puts the snippet in double curly quotes, but every sibling CSS message in this file uses single curly quotes.
    - Current: `“{ $snippet }”`
    - Source: `Expected media feature name but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The en-US uses ‘…’ around quoted CSS snippets. The other en-CA strings in layout.ftl keep that style (css-media-query-unexpected-token, css-border-radius-too-large-dashed/dotted), so this string alone uses a different quote style for the same kind of literal.
- `css-never-matching-host-selector` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, inconsistent with the double quotes used elsewhere in the file.
    - Current: `‘{ $snippet }’`
    - Source: `:host selector in ‘{ $snippet }’ is not featureless and will never match. Maybe you intended to use :host()?`
    - Suggest: `“{ $snippet }”`
    - Inconsistent with sibling strings, which convert ‘ ’ to “ ” per the locale's curly-double convention.
- `css-property-inherits-invalid` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, inconsistent with the double quotes used elsewhere in the file.
    - Current: `‘{ $snippet }’`
    - Source: `@property inherits descriptor ‘{ $snippet }’ does not match specified syntax.`
    - Suggest: `“{ $snippet }”`
    - Inconsistent with sibling strings, which convert ‘ ’ to “ ” per the locale's curly-double convention.
- `css-property-syntax-expected-pipe` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, unlike the rest of the file which converts them to double quotes.
    - Current: `‘{ $snippet }’`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains components without a pipe between them.`
    - Suggest: `“{ $snippet }”`
    - en-CA consistently renders the en-US single quotes around snippets as curly double quotes in this file (e.g. css-unknown-property), and curly-double is the locale's dominant convention.
- `css-property-syntax-invalid-name` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, inconsistent with the double quotes used elsewhere in the file.
    - Current: `‘{ $snippet }’`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains a component name with an invalid character.`
    - Suggest: `“{ $snippet }”`
    - Inconsistent with sibling strings, which convert ‘ ’ to “ ” per the locale's curly-double convention.
- `css-property-syntax-invalid-name-start` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, inconsistent with the double quotes used elsewhere in the file.
    - Current: `‘{ $snippet }’`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains a component name that starts with an invalid character.`
    - Suggest: `“{ $snippet }”`
    - Inconsistent with sibling strings, which convert ‘ ’ to “ ” per the locale's curly-double convention.
- `css-property-syntax-unclosed-data-type-name` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, inconsistent with the double quotes used elsewhere in the file.
    - Current: `‘{ $snippet }’`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains an unclosed data type name.`
    - Suggest: `“{ $snippet }”`
    - Inconsistent with sibling strings, which convert ‘ ’ to “ ” per the locale's curly-double convention.
- `css-property-syntax-unexpected-eof` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, inconsistent with the double quotes used elsewhere in the file.
    - Current: `‘{ $snippet }’`
    - Source: `@property syntax descriptor ‘{ $snippet }’ is incomplete.`
    - Suggest: `“{ $snippet }”`
    - Inconsistent with sibling strings, which convert ‘ ’ to “ ” per the locale's curly-double convention.
- `css-property-syntax-unknown-data-type-name` — `dom/dom/layout.ftl` — Uses single curly quotes around the snippet, inconsistent with the double quotes used elsewhere in the file.
    - Current: `‘{ $snippet }’`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains an unknown data type name.`
    - Suggest: `“{ $snippet }”`
    - Inconsistent with sibling strings, which convert ‘ ’ to “ ” per the locale's curly-double convention.
- `css-property-syntax-unknown-data-type-name` — `dom/dom/layout.ftl` — Single quotes left unadapted around the snippet.
    - Current: `descriptor ‘{ $snippet }’ contains an unknown`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains an unknown data type name.`
    - Suggest: `descriptor “{ $snippet }” contains an unknown`
    - Same quote inconsistency as other css-property-syntax strings.
- `layout-compositor-animation-warning-transform-svg` — `dom/dom/layout.ftl` — This string uses double quotes around the CSS property name, but the source and every sibling string use single curly quotes.
    - Current: `“transform”`
    - Source: `Animations of ‘transform’ on elements with SVG transforms cannot be run on the compositor`
    - Suggest: `‘transform’`
    - The source has ‘transform’, and all the other compositor animation warnings in this file keep ‘transform’ and ‘opacity’ in single quotes. Changing only this string makes it inconsistent with the rest.
- `layout-image-map-rect-bounds-error` — `dom/dom/layout.ftl` — The quote that opens the format literal is a closing curly quote, not an opening one.
    - Current: `”left,top,right,bottom”`
    - Source: `The “coords” attribute of the <area shape="rect"> tag is not in the “left,top,right,bottom” format.`
    - Suggest: `“left,top,right,bottom”`
    - The source opens the quote with “. The target uses ”, so the quote marks around the literal don't pair up.

---

## 4. Appendix

### Dismissed by hand (1)

- `recommended-theme-1` — `toolkit/toolkit/about/aboutAddons.ftl` — Firefox Color is the same of the feature

_One line each in `locales/en-CA/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (0)

_Nothing closed by the fixer._

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/en-CA/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (15)

- `urlbar-searchmode-dropmarker2` — `browser/browser/browser.ftl` — fixed 2026-09-14
- `helpus-referrals2` — `browser/browser/aboutDialog.ftl` — fixed 2026-08-24
- `Kilo` — `browser/installer/override.properties` — fixed 2026-08-21
- `document_properties_kb` — `browser/pdfviewer/viewer.properties` — fixed 2026-08-21
- `ImageMapRectBoundsError` — `dom/chrome/layout/layout_errors.properties` — fixed 2026-08-21
- `ImageMapRectBoundsError` — `dom/chrome/layout/layout_errors.properties` — fixed 2026-08-21
- `PINotInProlog` — `dom/chrome/layout/xul.properties` — fixed 2026-08-21
- `about-reader-color-scheme-auto` — `toolkit/toolkit/about/aboutReader.ftl` — fixed 2026-08-21
- `rights-intro-point-1` — `toolkit/toolkit/about/aboutRights.ftl` — fixed 2026-08-21
- `newtab-picture-attribution-license` — `browser/browser/newtab/newtab.ftl` — fixed 2026-08-20
- `media-file-size` — `browser/browser/pageInfo.ftl` — fixed 2026-08-20
- `fontinspector.fontLicense` — `devtools/client/font-inspector.properties` — fixed 2026-08-20
- `fontinspector.fontLicenseInfoUrl` — `devtools/client/font-inspector.properties` — fixed 2026-08-20
- `about-reader-color-scheme-auto` — `toolkit/toolkit/about/aboutReader.ftl` — fixed 2026-08-20
- `download-utils-kilobyte` — `toolkit/toolkit/downloads/downloadUtils.ftl` — fixed 2026-08-20
