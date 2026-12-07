# Firefox l10n QA — it

| | |
|---|---|
| **Generated** | 2026-12-07 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `a2dc8d6e821d` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `1bf4d2ca5683` |
| **Previous run** | 2026-12-02 @ `4e2b4346c9a7` |
| **Mode** | incremental |
| **Strings reviewed this run** | 450 of 18,223 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for it: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md) · [Mozilla accounts](mozilla_accounts.md)

---

## Changes in this run

### 🆕 New findings (15)

- `sidebar-bookmarks-context-menu-delete-bookmark2` — `browser/browser/sidebar.ftl` — The singular "Delete Bookmark" is translated with the plural "segnalibri", so the menu item reads "Delete Bookmarks".
    - Current: `Elimina segnalibri`
    - Source: `accesskey: D label: Delete Bookmark`
    - Suggest: `Elimina segnalibro`
    - The en-US label deletes the single bookmark the user right-clicked. "segnalibri" is plural and wrongly suggests the item deletes several bookmarks.
- `preferences-doh-advanced-button-on` — `browser/browser/preferences/preferences.ftl` — 'DNS over HTTPS' is left in English here, but the rest of the DoH section uses 'DNS su HTTPS'.
    - Current: `DNS over HTTPS è attivo.`
    - Source: `description: DNS over HTTPS is on. label: Advanced settings`
    - Suggest: `DNS su HTTPS è attivo.`
    - The same feature is called 'DNS su HTTPS' in other strings on this panel: the heading, the region reason and the extension notice. The mixed English form in the same surface is inconsistent.
- `preferences-doh-advanced-button-off` — `browser/browser/preferences/preferences.ftl` — 'DNS over HTTPS' is left in English here, but the heading right next to it says 'DNS su HTTPS è disattivato'.
    - Current: `DNS over HTTPS è disattivato.`
    - Source: `description: DNS over HTTPS is off. label: Advanced settings`
    - Suggest: `DNS su HTTPS è disattivato.`
    - The heading preferences-doh-status-item-off-reasons and the other DoH strings use 'DNS su HTTPS'. This description should match.
- `policy-CompressionDictionaryTransportEnabled` — `browser/browser/policies/policies-descriptions.ftl` — The two verbs in this string are in different forms: the infinitive "Attivare" and the imperative "disattiva".
    - Current: `Attivare o disattiva`
    - Source: `Enable or disable HTTP compression dictionaries.`
    - Suggest: `Attiva o disattiva`
    - The phrase pairs two coordinated verbs that should be in the same form. The infinitive "Attivare" next to the imperative "disattiva" is ungrammatical. Both should be imperative to match the other policy descriptions.
- `animation-inspector-tooltip-end-delay` — `devtools/client/animation-inspector.ftl` — "End delay" is rendered as "Fine ritardo" (end of the delay) instead of a delay applied after the animation ends.
    - Current: `Fine ritardo`
    - Source: `End delay: { $endDelay }`
    - Suggest: `Ritardo finale`
    - endDelay is the delay that comes after the animation ends. "Fine ritardo" reads as "end of the delay", which is a different concept.
- `animation-inspector-css-animation-name` — `devtools/client/animation-inspector.ftl` — Uses an en dash where the source and the locale convention use an em dash.
    - Current: `{ $name } – Animazione CSS`
    - Source: `{ $name } — CSS Animation`
    - Suggest: `{ $name } — Animazione CSS`
    - The locale convention is the em dash (—), and the source uses an em dash here too.
- `animation-inspector-css-transition-name` — `devtools/client/animation-inspector.ftl` — Uses an en dash where the source and the locale convention use an em dash.
    - Current: `{ $name } – Transizione CSS`
    - Source: `{ $name } — CSS Transition`
    - Suggest: `{ $name } — Transizione CSS`
    - The locale convention is the em dash (—), and the source uses an em dash here too.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — Uses an en dash where the source and the locale convention use an em dash.
    - Current: `{ $name } – Animazione script`
    - Source: `{ $name } — Script Animation`
    - Suggest: `{ $name } — Animazione script`
    - The locale convention is the em dash (—), and the source uses an em dash here too.
- `debugger-ignore-source` — `devtools/client/debugger.ftl` — Singular "source" is rendered as plural "sorgenti".
    - Current: `Ignora sorgenti`
    - Source: `accesskey: I label: Ignore source`
    - Suggest: `Ignora sorgente`
    - The en-US "Ignore source" refers to the single selected source; "sorgenti" is the plural of "sorgente".
- `debugger-unignore-source` — `devtools/client/debugger.ftl` — Singular "source" is rendered as plural "sorgenti".
    - Current: `Includi sorgenti`
    - Source: `accesskey: U label: Unignore source`
    - Suggest: `Includi sorgente`
    - The en-US "Unignore source" refers to a single source; "sorgenti" is plural.
- `debugger-tab-unignore-source` — `devtools/client/debugger.ftl` — Singular "source" is rendered as plural "sorgenti".
    - Current: `Includi sorgenti`
    - Source: `accesskey: I label: Unignore source`
    - Suggest: `Includi sorgente`
    - The en-US "Unignore source" in the tab context menu refers to the single source shown in that tab; "sorgenti" is plural.
- `network-request-list-copy-as-curl` — `devtools/client/netmonitor.ftl` — "Copy as cURL" is rendered as "Copia con cURL" (copy with cURL) instead of "Copia come cURL".
    - Current: `Copia con cURL`
    - Source: `accesskey: C label: Copy as cURL`
    - Suggest: `Copia come cURL`
    - The action copies the request as a cURL command; it does not copy it by means of cURL. The same submenu uses "Copia come" for PowerShell and HAR.
- `network-request-list-copy-as-curl-windows` — `devtools/client/netmonitor.ftl` — "Copy as cURL (Windows)" is rendered with "con" (with) instead of "come" (as).
    - Current: `Copia con cURL (Windows)`
    - Source: `accesskey: C label: Copy as cURL (Windows)`
    - Suggest: `Copia come cURL (Windows)`
    - The request is copied as a cURL command. The other "Copy as" items in this menu use "Copia come".
- `network-request-list-copy-as-curl-posix` — `devtools/client/netmonitor.ftl` — "Copy as cURL (POSIX)" is rendered with "con" (with) instead of "come" (as).
    - Current: `Copia con cURL (POSIX)`
    - Source: `accesskey: X label: Copy as cURL (POSIX)`
    - Suggest: `Copia come cURL (POSIX)`
    - The request is copied as a cURL command. The other "Copy as" items in this menu use "Copia come".
- `network-request-list-copy-as-fetch` — `devtools/client/netmonitor.ftl` — "Copy as Fetch" is rendered as "Copia con Fetch" (copy with Fetch) instead of "Copia come Fetch".
    - Current: `Copia con Fetch`
    - Source: `accesskey: F label: Copy as Fetch`
    - Suggest: `Copia come Fetch`
    - The request is copied as a fetch() call, not copied by means of Fetch. The sibling items use "Copia come".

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
| Files | 362 |
| Strings | 18,223 |
| Missing strings | 0 |
| Obsolete strings | 71 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 10 |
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
- `browser/browser/enterprise/enterprise.ftl`
- `browser/browser/enterprise/felt.ftl`
- `browser/chrome/overrides/enterprise.properties`
- `dom/chrome/enterprise.properties`
- `toolkit/crashreporter/crashreporter-enterprise.ftl`
- `toolkit/toolkit/enterprise/enterprise.ftl`
- `toolkit/toolkit/enterprise/felt.ftl`

_232 strings. These files exist in the locale tree but not in the en-US reference — they are maintained elsewhere. The model review is a comparison against en-US, so it skips them entirely; only the checks that need no reference ran. Nothing reported from these files means nothing was looked for, not that they are clean._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 1003, `straight-double` 25 | **curly-double** |
| apostrophe | `typographic` 1886, `straight` 6 | **typographic** |
| ellipsis | `char` 439 | **char** |
| dash | `em` 57, `en` 22 | _mixed_ |
| nbsp | `total` 12, `before-punctuation` 4, `space-before-punctuation` 6 | _mixed_ |
| register | `informal` 764, `formal` 52 | **informal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (15)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 6 |
| 3 | Degraded language (grammar, spelling, terminology) | 6 |
| 4 | Cosmetic (typography, spacing) | 3 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

- `sidebar-bookmarks-context-menu-delete-bookmark2` — `browser/browser/sidebar.ftl` — The singular "Delete Bookmark" is translated with the plural "segnalibri", so the menu item reads "Delete Bookmarks".
    - Current: `Elimina segnalibri`
    - Source: `accesskey: D label: Delete Bookmark`
    - Suggest: `Elimina segnalibro`
    - The en-US label deletes the single bookmark the user right-clicked. "segnalibri" is plural and wrongly suggests the item deletes several bookmarks.
- `animation-inspector-tooltip-end-delay` — `devtools/client/animation-inspector.ftl` — "End delay" is rendered as "Fine ritardo" (end of the delay) instead of a delay applied after the animation ends.
    - Current: `Fine ritardo`
    - Source: `End delay: { $endDelay }`
    - Suggest: `Ritardo finale`
    - endDelay is the delay that comes after the animation ends. "Fine ritardo" reads as "end of the delay", which is a different concept.
- `debugger-ignore-source` — `devtools/client/debugger.ftl` — Singular "source" is rendered as plural "sorgenti".
    - Current: `Ignora sorgenti`
    - Source: `accesskey: I label: Ignore source`
    - Suggest: `Ignora sorgente`
    - The en-US "Ignore source" refers to the single selected source; "sorgenti" is the plural of "sorgente".
- `debugger-tab-unignore-source` — `devtools/client/debugger.ftl` — Singular "source" is rendered as plural "sorgenti".
    - Current: `Includi sorgenti`
    - Source: `accesskey: I label: Unignore source`
    - Suggest: `Includi sorgente`
    - The en-US "Unignore source" in the tab context menu refers to the single source shown in that tab; "sorgenti" is plural.
- `debugger-unignore-source` — `devtools/client/debugger.ftl` — Singular "source" is rendered as plural "sorgenti".
    - Current: `Includi sorgenti`
    - Source: `accesskey: U label: Unignore source`
    - Suggest: `Includi sorgente`
    - The en-US "Unignore source" refers to a single source; "sorgenti" is plural.
- `network-request-list-copy-as-curl` — `devtools/client/netmonitor.ftl` — "Copy as cURL" is rendered as "Copia con cURL" (copy with cURL) instead of "Copia come cURL".
    - Current: `Copia con cURL`
    - Source: `accesskey: C label: Copy as cURL`
    - Suggest: `Copia come cURL`
    - The action copies the request as a cURL command; it does not copy it by means of cURL. The same submenu uses "Copia come" for PowerShell and HAR.
- `network-request-list-copy-as-curl-posix` — `devtools/client/netmonitor.ftl` — "Copy as cURL (POSIX)" is rendered with "con" (with) instead of "come" (as).
    - Current: `Copia con cURL (POSIX)`
    - Source: `accesskey: X label: Copy as cURL (POSIX)`
    - Suggest: `Copia come cURL (POSIX)`
    - The request is copied as a cURL command. The other "Copy as" items in this menu use "Copia come".
- `network-request-list-copy-as-curl-windows` — `devtools/client/netmonitor.ftl` — "Copy as cURL (Windows)" is rendered with "con" (with) instead of "come" (as).
    - Current: `Copia con cURL (Windows)`
    - Source: `accesskey: C label: Copy as cURL (Windows)`
    - Suggest: `Copia come cURL (Windows)`
    - The request is copied as a cURL command. The other "Copy as" items in this menu use "Copia come".
- `network-request-list-copy-as-fetch` — `devtools/client/netmonitor.ftl` — "Copy as Fetch" is rendered as "Copia con Fetch" (copy with Fetch) instead of "Copia come Fetch".
    - Current: `Copia con Fetch`
    - Source: `accesskey: F label: Copy as Fetch`
    - Suggest: `Copia come Fetch`
    - The request is copied as a fetch() call, not copied by means of Fetch. The sibling items use "Copia come".

### C. Grammar, agreement & spelling

- `policy-CompressionDictionaryTransportEnabled` — `browser/browser/policies/policies-descriptions.ftl` — The two verbs in this string are in different forms: the infinitive "Attivare" and the imperative "disattiva".
    - Current: `Attivare o disattiva`
    - Source: `Enable or disable HTTP compression dictionaries.`
    - Suggest: `Attiva o disattiva`
    - The phrase pairs two coordinated verbs that should be in the same form. The infinitive "Attivare" next to the imperative "disattiva" is ungrammatical. Both should be imperative to match the other policy descriptions.

### D. Terminology, register & consistency

- `preferences-doh-advanced-button-off` — `browser/browser/preferences/preferences.ftl` — 'DNS over HTTPS' is left in English here, but the heading right next to it says 'DNS su HTTPS è disattivato'.
    - Current: `DNS over HTTPS è disattivato.`
    - Source: `description: DNS over HTTPS is off. label: Advanced settings`
    - Suggest: `DNS su HTTPS è disattivato.`
    - The heading preferences-doh-status-item-off-reasons and the other DoH strings use 'DNS su HTTPS'. This description should match.
- `preferences-doh-advanced-button-on` — `browser/browser/preferences/preferences.ftl` — 'DNS over HTTPS' is left in English here, but the rest of the DoH section uses 'DNS su HTTPS'.
    - Current: `DNS over HTTPS è attivo.`
    - Source: `description: DNS over HTTPS is on. label: Advanced settings`
    - Suggest: `DNS su HTTPS è attivo.`
    - The same feature is called 'DNS su HTTPS' in other strings on this panel: the heading, the region reason and the extension notice. The mixed English form in the same surface is inconsistent.

### E. Typography, punctuation & spacing

- `animation-inspector-css-animation-name` — `devtools/client/animation-inspector.ftl` — Uses an en dash where the source and the locale convention use an em dash.
    - Current: `{ $name } – Animazione CSS`
    - Source: `{ $name } — CSS Animation`
    - Suggest: `{ $name } — Animazione CSS`
    - The locale convention is the em dash (—), and the source uses an em dash here too.
- `animation-inspector-css-transition-name` — `devtools/client/animation-inspector.ftl` — Uses an en dash where the source and the locale convention use an em dash.
    - Current: `{ $name } – Transizione CSS`
    - Source: `{ $name } — CSS Transition`
    - Suggest: `{ $name } — Transizione CSS`
    - The locale convention is the em dash (—), and the source uses an em dash here too.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — Uses an en dash where the source and the locale convention use an em dash.
    - Current: `{ $name } – Animazione script`
    - Source: `{ $name } — Script Animation`
    - Suggest: `{ $name } — Animazione script`
    - The locale convention is the em dash (—), and the source uses an em dash here too.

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

### Fixed to date (84)

- `trustpanel-connection-not-secure-description` — `browser/browser/browser.ftl` — fixed 2026-12-02
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-02
- `webconsole-filtered-messages-by-text-tooltip` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `webconsole-selfxss-message` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `nsis-file-error` — `browser/installer/override.ftl` — fixed 2026-11-30
- `dom-manifest-id-is-invalid` — `dom/dom/manifest.ftl` — fixed 2026-11-09
- `dom-manifest-id-not-same-origin` — `dom/dom/manifest.ftl` — fixed 2026-11-09
- `dom-manifest-image-repeated-purposes` — `dom/dom/manifest.ftl` — fixed 2026-11-09
- `dom-manifest-scope-not-same-origin` — `dom/dom/manifest.ftl` — fixed 2026-11-09
- `dom-manifest-scope-url-invalid` — `dom/dom/manifest.ftl` — fixed 2026-11-09
- `restart-required-single-instance-answer-2` — `browser/browser/aboutRestartRequired.ftl` — fixed 2026-10-30
- `urlbar-result-menu-remove-top-site` — `browser/browser/browser.ftl` — fixed 2026-10-30
- `taskbar-tabs-social-callout-subtitle` — `browser/browser/featureCallout.ftl` — fixed 2026-10-30
- `ip-protection-site-rules-button` — `browser/browser/ipProtection.ftl` — fixed 2026-10-30
- `ip-protection-site-rules-edit-button` — `browser/browser/ipProtection.ftl` — fixed 2026-10-30
- `toolbar-button-mini-window` — `browser/browser/miniWindow.ftl` — fixed 2026-10-30
- `newtab-stocks-search-hint` — `browser/browser/newtab/newtab.ftl` — fixed 2026-10-30
- `newtab-wallpaper-firefox-hills-light` — `browser/browser/newtab/newtab.ftl` — fixed 2026-10-30
- `newtab-wallpaper-firefox-sitting-hill-dark` — `browser/browser/newtab/newtab.ftl` — fixed 2026-10-30
- `preferences-ai-controls-sidebar-chatbot-group-3` — `browser/browser/preferences/preferences.ftl` — fixed 2026-10-30
- `item-cookies-site-data-description2` — `browser/browser/sanitize.ftl` — fixed 2026-10-30
- `jsonlScopeName` — `devtools/client/netmonitor.properties` — fixed 2026-10-30
- `about-sync-log-count` — `toolkit/services/aboutSyncLog.ftl` — fixed 2026-10-30
- `detail-contributions-button` — `toolkit/toolkit/about/aboutAddons.ftl` — fixed 2026-10-30
- `neterror-search-cta-search-button` — `toolkit/toolkit/neterror/netError.ftl` — fixed 2026-10-30
- `toolbar-switcher-customizable-label-v2` — `browser/browser/aiWindow.ftl` — fixed 2026-10-19
- `tab-groups-onboarding-saved-groups-title-3` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-10-19
- `sync-syncing-across-devices-heading-3` — `browser/browser/preferences/preferences.ftl` — fixed 2026-10-19
- `existing-user-privacy-notice-update-message` — `browser/browser/termsofuse.ftl` — fixed 2026-08-21
- `select-translations-panel-try-another-language-label` — `browser/browser/translations.ftl` — fixed 2026-08-21
- `noDomMutationBreakpoints` — `devtools/client/debugger.properties` — fixed 2026-08-21
- `noDomMutationBreakpoints.notice` — `devtools/client/debugger.properties` — fixed 2026-08-21
- `toolbox-local-mode-notice` — `devtools/client/toolbox.ftl` — fixed 2026-08-21
- `aiwindow-firstrun-memories-privacy-title` — `browser/browser/aiWindow.ftl` — fixed 2026-07-26
- `action-log-searching-tabs` — `browser/browser/aiWindowContent.ftl` — fixed 2026-07-26
- `appmenuitem-banner-update-unsupported` — `browser/browser/appmenu.ftl` — fixed 2026-07-26
- `enable-devtools-popup-description2` — `browser/browser/browser.ftl` — fixed 2026-07-26
- `confirmation-hint-pin-tab-description` — `browser/browser/confirmationHints.ftl` — fixed 2026-07-26
- `customkeys-conflict-confirm-body` — `browser/browser/customkeys.ftl` — fixed 2026-07-26
- `perplexity-callout-theme-1-subtitle-2` — `browser/browser/featureCallout.ftl` — fixed 2026-07-26
