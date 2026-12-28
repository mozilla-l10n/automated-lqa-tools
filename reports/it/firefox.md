# Firefox l10n QA — it

| | |
|---|---|
| **Generated** | 2026-12-28 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `118010a06852` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `4997043ee311` |
| **Previous run** | 2026-12-22 @ `2c40629392b6` |
| **Mode** | incremental |
| **Strings reviewed this run** | 23 of 19,237 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for it: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md) · [Mozilla accounts](mozilla_accounts.md)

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
| Files | 375 |
| Strings | 19,237 |
| Missing strings | 0 |
| Obsolete strings | 4 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 8 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 0 |
| Text quoting a UI label that no longer matches | 1 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 0 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

The locale is complete against the en-US source.

### Files with no en-US counterpart

- `browser/branding/enterprise/brand.ftl`
- `browser/branding/enterprise/brand.properties`
- `browser/browser/enterprise/enterprise-policies-descriptions.ftl`
- `browser/chrome/overrides/enterprise.properties`
- `dom/chrome/enterprise.properties`
- `toolkit/crashreporter/crashreporter-enterprise.ftl`
- `toolkit/toolkit/enterprise/enterprise.ftl`
- `toolkit/toolkit/enterprise/felt.ftl`

_178 strings. These files exist in the locale tree but not in the en-US reference — they are maintained elsewhere. The model review is a comparison against en-US, so it skips them entirely; only the checks that need no reference ran. Nothing reported from these files means nothing was looked for, not that they are clean._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 1289, `straight-double` 25 | **curly-double** |
| apostrophe | `typographic` 2136, `straight` 12 | **typographic** |
| ellipsis | `char` 470 | **char** |
| dash | `em` 59, `en` 19 | **em** |
| nbsp | `total` 15, `before-punctuation` 4, `space-before-punctuation` 6 | _mixed_ |
| register | `informal` 772, `formal` 73 | **informal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (0)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 0 |
| 3 | Degraded language (grammar, spelling, terminology) | 0 |
| 4 | Cosmetic (typography, spacing) | 0 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

_Nothing in this category._

### C. Grammar, agreement & spelling

_Nothing in this category._

### D. Terminology, register & consistency

_Nothing in this category._

### E. Typography, punctuation & spacing

_Nothing in this category._

---

## 4. Appendix

### Dismissed by hand (9)

- `about-logging-preset-vpn-description` — `toolkit/toolkit/about/aboutLogging.ftl` — Correct as is
- `about-private-browsing-spotlight-basics-strict-tracking` — `browser/browser/aboutPrivateBrowsing.ftl` — Stronger is not more effective
- `about-sync-log-empty` — `toolkit/services/aboutSyncLog.ftl` — Clearer as is
- `default-browser-guidance-notification-body-instruction-win10` — `browser/browser/defaultBrowserNotification.ftl` — That's the OS string.
- `imported-safari-reading-list` — `browser/browser/migration.ftl` — Elenco lettura is correct
- `migration-imported-safari-reading-list` — `browser/browser/migrationWizard.ftl` — Elenco lettura is correct
- `noDomMutationBreakpoints` — `devtools/client/debugger.properties` — Element is there
- `noDomMutationBreakpoints.notice` — `devtools/client/debugger.properties` — Element is there
- `ssl-error-missing-extended-master-secret` — `toolkit/toolkit/neterror/nsserrors.ftl` — “Extension” is there

_One line each in `locales/it/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (0)

_Nothing closed by the fixer._

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/it/dismissed.txt` brings the finding back now._

### Suppressed as false positives (2)

- **`it-crittare`** (1) — `crittare` and its forms (`critta`, `crittato`) are the correct Italian verb for "to encrypt" — not a typo for `criptare`. Confirmed by the maintainer. Scoped to spelling findings so a mistranslation in the same string still reports.
    - `credit-card-save-doorhanger-description`
- **`it-disegnata`** (1) — `disegnata` in about-private-browsing-focus-promo-text is deliberate wording, confirmed by the maintainer.
    - `about-private-browsing-focus-promo-text`

_Suppressions live in `locales/it/suppressions.yaml`. Removing a rule brings its findings back._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (123)

- `site-permissions-name-persist-data-on-shutdown` — `browser/browser/sitePermissions.ftl` — fixed 2026-12-22
- `site-permissions-name-register-protocol-handler` — `browser/browser/sitePermissions.ftl` — fixed 2026-12-22
- `accessibility-simulation-deuteranopia` — `devtools/client/accessibility.ftl` — fixed 2026-12-22
- `snapshot.state.saving-census.full` — `devtools/client/memory.properties` — fixed 2026-12-22
- `csp-hostname-might-be-keyword` — `dom/dom/csp.ftl` — fixed 2026-12-22
- `csp-ignoring-invalid-report-group` — `dom/dom/csp.ftl` — fixed 2026-12-22
- `csp-upgrade-insecure-request` — `dom/dom/csp.ftl` — fixed 2026-12-22
- `dom-deprecated-testing-attribute` — `dom/dom/deprecations.ftl` — fixed 2026-12-22
- `dom-deprecated-testing-method` — `dom/dom/deprecations.ftl` — fixed 2026-12-22
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — fixed 2026-12-22
- `html-parser-encoding-meta-user-defined` — `dom/dom/htmlparser.ftl` — fixed 2026-12-22
- `html-parser-error-not-semicolon-terminated` — `dom/dom/htmlparser.ftl` — fixed 2026-12-22
- `css-class-selector-not-identifier` — `dom/dom/layout.ftl` — fixed 2026-12-22
- `css-keyframes-bad-name` — `dom/dom/layout.ftl` — fixed 2026-12-22
- `css-unknown-at-rule` — `dom/dom/layout.ftl` — fixed 2026-12-22
- `layout-compositor-animation-warning-opacity-frame-inactive` — `dom/dom/layout.ftl` — fixed 2026-12-22
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — fixed 2026-12-22
- `about-studies-list-no-studies` — `toolkit/toolkit/about/aboutStudies.ftl` — fixed 2026-12-22
- `profile-selection-list-item` — `toolkit/toolkit/global/profileSelection.ftl` — fixed 2026-12-22
- `perm-fullscreen-exited` — `browser/browser/permissions.ftl` — fixed 2026-12-21
- `perm-fullscreen-prompt-canceled` — `browser/browser/permissions.ftl` — fixed 2026-12-21
- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — fixed 2026-12-21
- `memory-toolbar-record-call-stacks-tooltip` — `devtools/client/memory.ftl` — fixed 2026-12-21
- `a11y-android-role-radiomenuitem` — `dom/dom/accessible.ftl` — fixed 2026-12-21
- `policy-CompressionDictionaryTransportEnabled` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-14
- `preferences-doh-advanced-button-off` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-14
- `preferences-doh-advanced-button-on` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-14
- `sidebar-bookmarks-context-menu-delete-bookmark2` — `browser/browser/sidebar.ftl` — fixed 2026-12-14
- `animation-inspector-css-animation-name` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-14
- `animation-inspector-css-transition-name` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-14
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-14
- `animation-inspector-tooltip-end-delay` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-14
- `debugger-ignore-source` — `devtools/client/debugger.ftl` — fixed 2026-12-14
- `debugger-tab-unignore-source` — `devtools/client/debugger.ftl` — fixed 2026-12-14
- `debugger-unignore-source` — `devtools/client/debugger.ftl` — fixed 2026-12-14
- `network-request-list-copy-as-curl` — `devtools/client/netmonitor.ftl` — fixed 2026-12-14
- `network-request-list-copy-as-curl-posix` — `devtools/client/netmonitor.ftl` — fixed 2026-12-14
- `network-request-list-copy-as-curl-windows` — `devtools/client/netmonitor.ftl` — fixed 2026-12-14
- `network-request-list-copy-as-fetch` — `devtools/client/netmonitor.ftl` — fixed 2026-12-14
- `trustpanel-connection-not-secure-description` — `browser/browser/browser.ftl` — fixed 2026-12-02
