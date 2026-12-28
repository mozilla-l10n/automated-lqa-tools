# Firefox l10n QA — en-CA

| | |
|---|---|
| **Generated** | 2026-12-28 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `118010a06852` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `4997043ee311` |
| **Previous run** | 2026-12-22 @ `2c40629392b6` |
| **Mode** | incremental |
| **Strings reviewed this run** | 19 of 18,970 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for en-CA: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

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
| Files | 366 |
| Strings | 18,970 |
| Missing strings | 85 |
| Obsolete strings | 0 |
| Files absent from the locale | 1 |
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

**85 strings** are not translated yet, concentrated in:

- `browser/browser/customWidgets.ftl` — 45
- `browser/browser/newtab/newtab.ftl` — 14
- `browser/browser/ipProtection.ftl` — 6
- `browser/browser/sidebar.ftl` — 5
- `devtools/client/toolbox.ftl` — 4
- `browser/browser/aiFeatures.ftl` — 4
- `toolkit/toolkit/firefoxlabs/features.ftl` — 2
- `toolkit/toolkit/places/places.ftl` — 2
- `devtools/client/debugger.ftl` — 1
- `browser/browser/browser.ftl` — 1
- `browser/browser/genai.ftl` — 1

**Files absent from the locale:**

- `browser/browser/customWidgets.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 916, `curly-single` 101, `straight-double` 25 | **curly-double** |
| apostrophe | `typographic` 1227, `straight` 8 | **typographic** |
| ellipsis | `char` 455 | **char** |
| dash | `em` 94, `en` 3 | **em** |
| nbsp | `total` 5, `before-punctuation` 2, `space-before-punctuation` 6 | _mixed_ |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (2)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 0 |
| 3 | Degraded language (grammar, spelling, terminology) | 0 |
| 4 | Cosmetic (typography, spacing) | 2 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

_Nothing in this category._

### C. Grammar, agreement & spelling

_Nothing in this category._

### D. Terminology, register & consistency

_Nothing in this category._

### E. Typography, punctuation & spacing

- `csp-strict-dynamic-without-hash-or-nonce` — `dom/dom/csp.ftl` — The CSP keyword 'strict-dynamic' has been put in double quotes, unlike the other CSP keywords in this file.
    - Current: `“strict-dynamic”`
    - Source: `Content-Security-Policy: Keyword ‘strict-dynamic’ within “{ $directive }” with no valid nonce or hash might block all scripts from loading`
    - Suggest: `‘strict-dynamic’`
    - In CSP syntax, keywords like 'strict-dynamic' are written with single quotes. The locale keeps single quotes on the same kind of keyword elsewhere, for example ‘unsafe-eval’ and ‘wasm-unsafe-eval’ in csp-ignoring-unsafe-eval. Applying the house double-quote style here changes how a literal keyword looks, so the keywords no longer match each other.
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

### Closed by the fixer (13)

- `csp-ignoring-invalid-token` — `dom/dom/csp.ftl` — auto-suggest (2026-12-23, string 89105c8d): unreliable finding: The translation matches en-US exactly, including its single quotes, and quote usage around placeholders in this file is mixed, so this is a consistency preference rather than a confirmed defect.
- `csp-obsolete-block-all-mixed-content` — `dom/dom/csp.ftl` — auto-suggest (2026-12-23, string 737d4eb8): unreliable finding: The translation matches en-US exactly, including its single quotes, and quote usage around placeholders in this file is mixed, so this is a consistency preference rather than a confirmed defect.
- `css-media-query-expected-feature-name` — `dom/dom/layout.ftl` — auto-suggest (2026-12-23, string d47a21dd): unreliable finding: Double curly quotes are the locale's dominant convention, and quote style around snippets in this file is mixed, so the change would be a preference.
- `css-never-matching-host-selector` — `dom/dom/layout.ftl` — auto-suggest (2026-12-23, string c8e0559b): unreliable finding: The translation matches en-US exactly, and snippet quote style in this file is mixed (siblings use both single and double), so this cannot be confirmed as a defect.
- `css-property-inherits-invalid` — `dom/dom/layout.ftl` — auto-suggest (2026-12-23, string 2621fbbf): unreliable finding: The translation matches en-US exactly, and snippet quote style in this file is mixed, so this cannot be confirmed as a defect.
- `css-property-syntax-expected-pipe` — `dom/dom/layout.ftl` — auto-suggest (2026-12-23, string 9204a36b): unreliable finding: The translation matches en-US exactly, and snippet quote style in this file is mixed, so this cannot be confirmed as a defect.
- `css-property-syntax-invalid-name` — `dom/dom/layout.ftl` — auto-suggest (2026-12-23, string 80b37ba7): unreliable finding: The translation matches en-US exactly, and snippet quote style in this file is mixed, so this cannot be confirmed as a defect.
- `css-property-syntax-invalid-name-start` — `dom/dom/layout.ftl` — auto-suggest (2026-12-23, string 12964c57): unreliable finding: The translation matches en-US exactly, and snippet quote style in this file is mixed, so this cannot be confirmed as a defect.
- `css-property-syntax-unclosed-data-type-name` — `dom/dom/layout.ftl` — auto-suggest (2026-12-23, string 220e6ab1): unreliable finding: The translation matches en-US exactly, and snippet quote style in this file is mixed, so this cannot be confirmed as a defect.
- `css-property-syntax-unexpected-eof` — `dom/dom/layout.ftl` — auto-suggest (2026-12-23, string 575f08a4): The single curly quotes are identical to the en-US source, and en-CA uses curly single quotes elsewhere (101 times), so nothing here is wrong.
- `css-property-syntax-unknown-data-type-name` — `dom/dom/layout.ftl` — auto-suggest (2026-12-23, string 3748da2c): The single curly quotes are identical to the en-US source, and en-CA uses curly single quotes elsewhere, so nothing here is wrong.; Same as above: the quotes match the en-US source exactly and are a style en-CA uses.
- `css-property-syntax-unknown-data-type-name` — `dom/dom/layout.ftl` — auto-suggest (2026-12-23, string 3748da2c): The single curly quotes are identical to the en-US source, and en-CA uses curly single quotes elsewhere, so nothing here is wrong.; Same as above: the quotes match the en-US source exactly and are a style en-CA uses.
- `layout-compositor-animation-warning-transform-svg` — `dom/dom/layout.ftl` — auto-suggest (2026-12-23, string 7b408b1e): unreliable finding: Curly double quotes are the majority en-CA convention (916 vs 101), and the findings disagree on what the sibling strings do, so switching to single quotes would only be a style preference.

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
