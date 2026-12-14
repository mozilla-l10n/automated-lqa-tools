# Firefox l10n QA — it

| | |
|---|---|
| **Generated** | 2026-12-14 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `292f03ca723b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `a5f12639758c` |
| **Previous run** | 2026-12-07 @ `a2dc8d6e821d` |
| **Mode** | incremental |
| **Strings reviewed this run** | 261 of 18,741 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for it: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md) · [Mozilla accounts](mozilla_accounts.md)

---

## Changes in this run

### 🆕 New findings (5)

- `perm-fullscreen-exited` — `browser/browser/permissions.ftl` — Typo: “schermo interno” (internal screen) instead of “schermo intero” (full screen).
    - Current: `Modalità schermo interno (DOM)`
    - Source: `Exited DOM fullscreen: permission requests should not be issued while in DOM fullscreen.`
    - Suggest: `Modalità schermo intero (DOM)`
    - en-US says “DOM fullscreen”; “interno” is a misspelling of “intero”, which the same string uses correctly later.
- `perm-fullscreen-prompt-canceled` — `browser/browser/permissions.ftl` — Sentence ends with a stray comma instead of a period.
    - Current: `schermo intero (DOM),`
    - Source: `Canceled pending permission requests: permission requests should not be issued before entering DOM fullscreen.`
    - Suggest: `schermo intero (DOM).`
    - This is a full sentence, and the trailing comma is clearly a typo for the closing period, not a choice about final punctuation.
- `a11y-android-role-radiomenuitem` — `dom/dom/accessible.ftl` — The Italian role name leaves out "menu", so screen readers announce a radio button option instead of a radio menu item.
    - Current: `elemento pulsante di opzione`
    - Source: `radio menu item`
    - Suggest: `elemento del menu con pulsante di opzione`
    - The en-US is "radio menu item", a menu item with radio behaviour. The sister string check menu item is rendered "elemento del menu con segno di spunta", but this one drops "del menu". As written, the role reads as an ordinary radio option rather than a menu item.
- `memory-toolbar-record-call-stacks-tooltip` — `devtools/client/memory.ftl` — "allocated" is mistranslated as "chiamato" (called).
    - Current: `quando un oggetto viene chiamato`
    - Source: `title: Toggle the recording of the call stack of when an object was allocated. Subsequent snapshots will be able to group and label objects by call stacks, but only with those objects created after toggling this option.…`
    - Suggest: `quando un oggetto viene allocato`
    - The en-US says the call stack is recorded when an object was allocated. Italian "chiamato" means "called", which is a different technical concept. The same file uses "allocato" elsewhere.
- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — "Generating aggregate report…" is translated as "saving" (Registrazione) rather than "generating".
    - Current: `Registrazione report aggregato…`
    - Source: `Generating aggregate report…`
    - Suggest: `Generazione rapporto aggregato…`
    - The en-US says "Generating", not "Saving", so the translation describes a different operation. Its sibling strings also use "rapporto" (e.g. "Generazione rapporto dominatori…", "Registrazione rapporto…"), and this is the only one that says "report".

### ✅ Fixed since the last run (15)

- `policy-CompressionDictionaryTransportEnabled` — `browser/browser/policies/policies-descriptions.ftl` — The two verbs in this string are in different forms: the infinitive "Attivare" and the imperative "disattiva".
    - Current: `Attivare o disattiva`
    - Source: `Enable or disable HTTP compression dictionaries.`
    - Suggest: `Attiva o disattiva`
    - The phrase pairs two coordinated verbs that should be in the same form. The infinitive "Attivare" next to the imperative "disattiva" is ungrammatical. Both should be imperative to match the other policy descriptions.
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
- `sidebar-bookmarks-context-menu-delete-bookmark2` — `browser/browser/sidebar.ftl` — The singular "Delete Bookmark" is translated with the plural "segnalibri", so the menu item reads "Delete Bookmarks".
    - Current: `Elimina segnalibri`
    - Source: `accesskey: D label: Delete Bookmark`
    - Suggest: `Elimina segnalibro`
    - The en-US label deletes the single bookmark the user right-clicked. "segnalibri" is plural and wrongly suggests the item deletes several bookmarks.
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
| Files | 367 |
| Strings | 18,741 |
| Missing strings | 2 |
| Obsolete strings | 234 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 12 |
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

**2 strings** are not translated yet, concentrated in:

- `browser/browser/aiWindowContent.ftl` — 1
- `dom/chrome/dom/dom.properties` — 1

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Files with no en-US counterpart

- `browser/branding/enterprise/brand.ftl`
- `browser/branding/enterprise/brand.properties`
- `browser/browser/enterprise/enterprise-policies-descriptions.ftl`
- `browser/browser/enterprise/enterprise.ftl`
- `browser/browser/enterprise/felt.ftl`
- `browser/chrome/overrides/enterprise.properties`
- `devtools/client/components.ftl`
- `dom/chrome/enterprise.properties`
- `security/manager/security/pipnss/pipnss.ftl`
- `toolkit/crashreporter/crashreporter-enterprise.ftl`
- `toolkit/toolkit/enterprise/enterprise.ftl`
- `toolkit/toolkit/enterprise/felt.ftl`

_273 strings. These files exist in the locale tree but not in the en-US reference — they are maintained elsewhere. The model review is a comparison against en-US, so it skips them entirely; only the checks that need no reference ran. Nothing reported from these files means nothing was looked for, not that they are clean._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 1015, `straight-double` 25 | **curly-double** |
| apostrophe | `typographic` 1981, `straight` 6 | **typographic** |
| ellipsis | `char` 468 | **char** |
| dash | `em` 60, `en` 19 | **em** |
| nbsp | `total` 15, `before-punctuation` 4, `space-before-punctuation` 6 | _mixed_ |
| register | `informal` 771, `formal` 69 | **informal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (5)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 3 |
| 3 | Degraded language (grammar, spelling, terminology) | 1 |
| 4 | Cosmetic (typography, spacing) | 1 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — "Generating aggregate report…" is translated as "saving" (Registrazione) rather than "generating".
    - Current: `Registrazione report aggregato…`
    - Source: `Generating aggregate report…`
    - Suggest: `Generazione rapporto aggregato…`
    - The en-US says "Generating", not "Saving", so the translation describes a different operation. Its sibling strings also use "rapporto" (e.g. "Generazione rapporto dominatori…", "Registrazione rapporto…"), and this is the only one that says "report".
- `memory-toolbar-record-call-stacks-tooltip` — `devtools/client/memory.ftl` — "allocated" is mistranslated as "chiamato" (called).
    - Current: `quando un oggetto viene chiamato`
    - Source: `title: Toggle the recording of the call stack of when an object was allocated. Subsequent snapshots will be able to group and label objects by call stacks, but only with those objects created after toggling this option.…`
    - Suggest: `quando un oggetto viene allocato`
    - The en-US says the call stack is recorded when an object was allocated. Italian "chiamato" means "called", which is a different technical concept. The same file uses "allocato" elsewhere.
- `a11y-android-role-radiomenuitem` — `dom/dom/accessible.ftl` — The Italian role name leaves out "menu", so screen readers announce a radio button option instead of a radio menu item.
    - Current: `elemento pulsante di opzione`
    - Source: `radio menu item`
    - Suggest: `elemento del menu con pulsante di opzione`
    - The en-US is "radio menu item", a menu item with radio behaviour. The sister string check menu item is rendered "elemento del menu con segno di spunta", but this one drops "del menu". As written, the role reads as an ordinary radio option rather than a menu item.

### C. Grammar, agreement & spelling

- `perm-fullscreen-exited` — `browser/browser/permissions.ftl` — Typo: “schermo interno” (internal screen) instead of “schermo intero” (full screen).
    - Current: `Modalità schermo interno (DOM)`
    - Source: `Exited DOM fullscreen: permission requests should not be issued while in DOM fullscreen.`
    - Suggest: `Modalità schermo intero (DOM)`
    - en-US says “DOM fullscreen”; “interno” is a misspelling of “intero”, which the same string uses correctly later.

### D. Terminology, register & consistency

_Nothing in this category._

### E. Typography, punctuation & spacing

- `perm-fullscreen-prompt-canceled` — `browser/browser/permissions.ftl` — Sentence ends with a stray comma instead of a period.
    - Current: `schermo intero (DOM),`
    - Source: `Canceled pending permission requests: permission requests should not be issued before entering DOM fullscreen.`
    - Suggest: `schermo intero (DOM).`
    - This is a full sentence, and the trailing comma is clearly a typo for the closing period, not a choice about final punctuation.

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

### Fixed to date (99)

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
