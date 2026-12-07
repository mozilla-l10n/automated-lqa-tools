# Firefox l10n QA — de

| | |
|---|---|
| **Generated** | 2026-12-07 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `a2dc8d6e821d` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `1bf4d2ca5683` |
| **Previous run** | 2026-12-02 @ `4e2b4346c9a7` |
| **Mode** | incremental |
| **Strings reviewed this run** | 446 of 18,152 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for de: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (15)

- `tabbrowser-manager-current-window-tab-group-expanded` — `browser/browser/tabbrowser.ftl` — The tooltip uses a plain hyphen instead of the locale's en dash separator.
    - Current: `{ $tabGroupName } - aktuelles Fenster`
    - Source: `aria-description: { $tabGroupName } — Tab Group label: { $tabGroupName } tooltiptext: { $tabGroupName } — Current window`
    - Suggest: `{ $tabGroupName } – Aktuelles Fenster`
    - The source uses an em dash, and the locale's convention is the en dash. The aria-description in this message and the collapsed variant both use '–', and the collapsed variant also capitalizes 'Aktuelles'.
- `containers-delete-alert-history-checkbox` — `browser/browser/preferences/preferences.ftl` — The singular variant attaches the number to "Seite" with a hyphen, so it displays as "(1-Seite)" instead of "(1 Seite)".
    - Current: `({ $pageCount }-Seite)`
    - Source: `{$pageCount ->} [one] Also delete browsing history from this container ({ $pageCount } page) [other] Also delete browsing history from this container ({ $pageCount } pages)`
    - Suggest: `({ $pageCount } Seite)`
    - The en-US says "(1 page)". In German that is "1 Seite". The hyphenated compound "1-Seite" is ungrammatical here and does not match the plural variant "({ $pageCount } Seiten)".
- `psmerr-mitm-detected` — `toolkit/toolkit/neterror/nsserrors.ftl` — "Proxies" is the wrong genitive singular of "Proxy": after "des" it should be "Proxys".
    - Current: `des TLS-Proxies`
    - Source: `Your connection is being intercepted by a TLS proxy. Uninstall it if possible or configure your device to trust its root certificate.`
    - Suggest: `des TLS-Proxys`
    - In German, the English loanword "Proxy" takes -s in the genitive singular ("des Proxys"), and Duden lists the plural as "Proxys" too. "Proxies" is the English plural spelling, used here after a singular article.
- `about-processes-tab-estimate-tooltip` — `toolkit/toolkit/about/aboutProcesses.ftl` — "annähernd" is used as a predicate adjective, which is ungrammatical.
    - Current: `daher ist dieser Wert nur annähernd`
    - Source: `Estimated. Tabs that run together can only be measured as a group, so this figure is approximate.`
    - Suggest: `daher ist dieser Wert nur ein Näherungswert`
    - "annähernd" is an adverb and can't stand alone after "ist". The en-US "this figure is approximate" needs a noun or a complete predicate, for example "nur ein Näherungswert" or "nur annähernd genau".
- `certificate-viewer-title` — `toolkit/toolkit/about/certviewer.ftl` — "Titel" suggests an academic or honorary title, but the comment says this field is a job title within an organization.
    - Current: `Titel`
    - Source: `Title`
    - Suggest: `Position`
    - The developer comment says this is "the title of a person within their organization, e.g. 'Manager'". Without context, German "Titel" usually means something like "Dr.". "Position" or "Funktion" gives the intended meaning.
- `animation-inspector-no-animation` — `devtools/client/animation-inspector.ftl` — "No animations were found" is rendered as "no information found".
    - Current: `Keine Informationen für das aktuelle gewählte Element gefunden.`
    - Source: `No animations were found for the current element. Pick another element from the page.`
    - Suggest: `Keine Animationen für das aktuell gewählte Element gefunden.`
    - The en-US and the developer comment are about animations, not information in general.
- `animation-inspector-no-animation` — `devtools/client/animation-inspector.ftl` — The adverb "aktuell" is wrongly inflected as "aktuelle".
    - Current: `aktuelle gewählte`
    - Source: `No animations were found for the current element. Pick another element from the page.`
    - Suggest: `aktuell gewählte`
    - "aktuell" modifies the participle "gewählte" as an adverb, so it takes no inflection ending.
- `animation-inspector-css-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used as a spaced dash instead of the locale's en dash.
    - Current: `{ $name } - CSS-Animation`
    - Source: `{ $name } — CSS Animation`
    - Suggest: `{ $name } – CSS-Animation`
    - The en-US uses a dash, and the locale convention is the en dash; a hyphen is not a dash.
- `animation-inspector-css-transition-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used as a spaced dash instead of the locale's en dash.
    - Current: `{ $name } - CSS-Transition`
    - Source: `{ $name } — CSS Transition`
    - Suggest: `{ $name } – CSS-Transition`
    - The en-US uses a dash, and the locale convention is the en dash.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used as a spaced dash instead of the locale's en dash.
    - Current: `{ $name } - Skript-Animation`
    - Source: `{ $name } — Script Animation`
    - Suggest: `{ $name } – Skript-Animation`
    - The en-US uses a dash, and the locale convention is the en dash.
- `network-request-list-copy-as-curl` — `devtools/client/netmonitor.ftl` — "Copy as cURL" is rendered as copying a cURL address, but the item copies the request as a cURL command.
    - Current: `Als cURL-Adresse kopieren`
    - Source: `accesskey: C label: Copy as cURL`
    - Suggest: `Als cURL-Befehl kopieren`
    - The item puts a cURL command line on the clipboard, not a URL. "cURL-Adresse" calls it an address, which is a different thing.
- `network-request-list-copy-as-curl-windows` — `devtools/client/netmonitor.ftl` — "Copy as cURL (Windows)" is rendered as copying a cURL address instead of a cURL command.
    - Current: `Als cURL-Adresse kopieren (Windows)`
    - Source: `accesskey: C label: Copy as cURL (Windows)`
    - Suggest: `Als cURL-Befehl kopieren (Windows)`
    - The item copies a cURL command for Windows, not an address.
- `network-request-list-copy-as-curl-posix` — `devtools/client/netmonitor.ftl` — "Copy as cURL (POSIX)" is rendered as copying a cURL address instead of a cURL command.
    - Current: `Als cURL-Adresse kopieren (POSIX)`
    - Source: `accesskey: X label: Copy as cURL (POSIX)`
    - Suggest: `Als cURL-Befehl kopieren (POSIX)`
    - The item copies a cURL command for POSIX shells, not an address.
- `network-request-list-open-in-debugger` — `devtools/client/netmonitor.ftl` — The article is missing: "In Debugger öffnen" should be "Im Debugger öffnen".
    - Current: `In Debugger öffnen`
    - Source: `accesskey: D label: Open in Debugger`
    - Suggest: `Im Debugger öffnen`
    - "Debugger" is a masculine noun here and needs the article, so German requires "im" (in dem). "In Debugger" is ungrammatical.
- `network-request-list-start-performance-analysis` — `devtools/client/netmonitor.ftl` — "Performance Analysis" is translated as "Netzwerkanalyse" (network analysis) instead of performance analysis.
    - Current: `Netzwerkanalyse starten`
    - Source: `accesskey: A label: Start Performance Analysis…`
    - Suggest: `Leistungsanalyse starten`
    - The en-US label names the Performance Analysis feature (page load performance statistics). "Netzwerkanalyse" means network analysis, which is a different term for a different concept.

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
| Strings | 18,152 |
| Missing strings | 0 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 10 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 0 |
| Text quoting a UI label that no longer matches | 3 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 1 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

**Files present but identical to en-US:**

- `toolkit/toolkit/about/aboutMozilla.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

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
| quotes | `straight-double` 770, `curly-double` 70, `german-double` 15, `curly-single` 2 | **straight-double** |
| apostrophe | `typographic` 6, `straight` 115 | **straight** |
| ellipsis | `char` 436 | **char** |
| dash | `em` 19, `en` 74 | **en** |
| nbsp | `total` 6, `before-punctuation` 4, `space-before-punctuation` 6 | _mixed_ |
| register | `informal` 12, `formal` 4278 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (19)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 8 |
| 3 | Degraded language (grammar, spelling, terminology) | 6 |
| 4 | Cosmetic (typography, spacing) | 5 |

### A. Functional, markup, variables & plurals

- `main-context-menu-link-send-to-device` — `browser/browser/browserContext.ftl` — Access key `X` of `main-context-menu-link-send-to-device` is not present in its label
    - Current: `X`
    - Source: `accesskey: n label: Send Link to Device`
    - The label is “Link an Gerät senden”. An access key not in the label cannot be underlined and is unreachable by keyboard.

### B. Mistranslation, reversed meaning, wrong names & brand

- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — The verb for "using" is missing, so the sentence tells users to deactivate "Fix site issue" rather than use it.
    - Current: `Versuchen Sie, "Problem mit der Website beheben" oder den Tracking-Schutz für diese Website zu deaktivieren.`
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `Versuchen Sie, "Problem mit der Website beheben" zu verwenden oder den Tracking-Schutz für diese Website zu deaktivieren.`
    - The en-US says "Try using 'Fix site issue' or turning off tracking protection". The German has only the single verb "deaktivieren", so it applies to both items and the instruction becomes wrong.
- `animation-inspector-no-animation` — `devtools/client/animation-inspector.ftl` — "No animations were found" is rendered as "no information found".
    - Current: `Keine Informationen für das aktuelle gewählte Element gefunden.`
    - Source: `No animations were found for the current element. Pick another element from the page.`
    - Suggest: `Keine Animationen für das aktuell gewählte Element gefunden.`
    - The en-US and the developer comment are about animations, not information in general.
- `network-request-list-copy-as-curl` — `devtools/client/netmonitor.ftl` — "Copy as cURL" is rendered as copying a cURL address, but the item copies the request as a cURL command.
    - Current: `Als cURL-Adresse kopieren`
    - Source: `accesskey: C label: Copy as cURL`
    - Suggest: `Als cURL-Befehl kopieren`
    - The item puts a cURL command line on the clipboard, not a URL. "cURL-Adresse" calls it an address, which is a different thing.
- `network-request-list-copy-as-curl-posix` — `devtools/client/netmonitor.ftl` — "Copy as cURL (POSIX)" is rendered as copying a cURL address instead of a cURL command.
    - Current: `Als cURL-Adresse kopieren (POSIX)`
    - Source: `accesskey: X label: Copy as cURL (POSIX)`
    - Suggest: `Als cURL-Befehl kopieren (POSIX)`
    - The item copies a cURL command for POSIX shells, not an address.
- `network-request-list-copy-as-curl-windows` — `devtools/client/netmonitor.ftl` — "Copy as cURL (Windows)" is rendered as copying a cURL address instead of a cURL command.
    - Current: `Als cURL-Adresse kopieren (Windows)`
    - Source: `accesskey: C label: Copy as cURL (Windows)`
    - Suggest: `Als cURL-Befehl kopieren (Windows)`
    - The item copies a cURL command for Windows, not an address.
- `network-request-list-start-performance-analysis` — `devtools/client/netmonitor.ftl` — "Performance Analysis" is translated as "Netzwerkanalyse" (network analysis) instead of performance analysis.
    - Current: `Netzwerkanalyse starten`
    - Source: `accesskey: A label: Start Performance Analysis…`
    - Suggest: `Leistungsanalyse starten`
    - The en-US label names the Performance Analysis feature (page load performance statistics). "Netzwerkanalyse" means network analysis, which is a different term for a different concept.
- `certificate-viewer-title` — `toolkit/toolkit/about/certviewer.ftl` — "Titel" suggests an academic or honorary title, but the comment says this field is a job title within an organization.
    - Current: `Titel`
    - Source: `Title`
    - Suggest: `Position`
    - The developer comment says this is "the title of a person within their organization, e.g. 'Manager'". Without context, German "Titel" usually means something like "Dr.". "Position" or "Funktion" gives the intended meaning.

### C. Grammar, agreement & spelling

- `containers-delete-alert-history-checkbox` — `browser/browser/preferences/preferences.ftl` — The singular variant attaches the number to "Seite" with a hyphen, so it displays as "(1-Seite)" instead of "(1 Seite)".
    - Current: `({ $pageCount }-Seite)`
    - Source: `{$pageCount ->} [one] Also delete browsing history from this container ({ $pageCount } page) [other] Also delete browsing history from this container ({ $pageCount } pages)`
    - Suggest: `({ $pageCount } Seite)`
    - The en-US says "(1 page)". In German that is "1 Seite". The hyphenated compound "1-Seite" is ungrammatical here and does not match the plural variant "({ $pageCount } Seiten)".
- `animation-inspector-no-animation` — `devtools/client/animation-inspector.ftl` — The adverb "aktuell" is wrongly inflected as "aktuelle".
    - Current: `aktuelle gewählte`
    - Source: `No animations were found for the current element. Pick another element from the page.`
    - Suggest: `aktuell gewählte`
    - "aktuell" modifies the participle "gewählte" as an adverb, so it takes no inflection ending.
- `network-request-list-open-in-debugger` — `devtools/client/netmonitor.ftl` — The article is missing: "In Debugger öffnen" should be "Im Debugger öffnen".
    - Current: `In Debugger öffnen`
    - Source: `accesskey: D label: Open in Debugger`
    - Suggest: `Im Debugger öffnen`
    - "Debugger" is a masculine noun here and needs the article, so German requires "im" (in dem). "In Debugger" is ungrammatical.
- `about-processes-tab-estimate-tooltip` — `toolkit/toolkit/about/aboutProcesses.ftl` — "annähernd" is used as a predicate adjective, which is ungrammatical.
    - Current: `daher ist dieser Wert nur annähernd`
    - Source: `Estimated. Tabs that run together can only be measured as a group, so this figure is approximate.`
    - Suggest: `daher ist dieser Wert nur ein Näherungswert`
    - "annähernd" is an adverb and can't stand alone after "ist". The en-US "this figure is approximate" needs a noun or a complete predicate, for example "nur ein Näherungswert" or "nur annähernd genau".
- `psmerr-mitm-detected` — `toolkit/toolkit/neterror/nsserrors.ftl` — "Proxies" is the wrong genitive singular of "Proxy": after "des" it should be "Proxys".
    - Current: `des TLS-Proxies`
    - Source: `Your connection is being intercepted by a TLS proxy. Uninstall it if possible or configure your device to trust its root certificate.`
    - Suggest: `des TLS-Proxys`
    - In German, the English loanword "Proxy" takes -s in the genitive singular ("des Proxys"), and Duden lists the plural as "Proxys" too. "Proxies" is the English plural spelling, used here after a singular article.

### D. Terminology, register & consistency

- `helpus-referrals2` — `browser/browser/aboutDialog.ftl` — "share Firefox" is rendered as "Teilen Sie Firefox" here but as "Firefox empfehlen" in all other referral strings of this batch.
    - Current: `Teilen Sie { -brand-product-name }`
    - Source: `Want to help? <label data-l10n-name="helpus-donateLink">Make a donation</label>, <label data-l10n-name="helpus-shareFirefoxLink">share { -brand-product-name }</label>, or <label data-l10n-name="helpus-getInvolvedLink">g…`
    - Suggest: `empfehlen Sie { -brand-product-name }`
    - The developer comments for the parallel referral strings state that "Share" means recommending/referring the browser; the de tree consistently uses "empfehlen", so "Teilen" (file sharing sense) is inconsistent and misleading.

### E. Typography, punctuation & spacing

- `helpus-referrals2` — `browser/browser/aboutDialog.ftl` — Superfluous comma before "oder" in the enumeration.
    - Current: `Teilen Sie { -brand-product-name }</label>, oder`
    - Source: `Want to help? <label data-l10n-name="helpus-donateLink">Make a donation</label>, <label data-l10n-name="helpus-shareFirefoxLink">share { -brand-product-name }</label>, or <label data-l10n-name="helpus-getInvolvedLink">g…`
    - Suggest: `Teilen Sie { -brand-product-name }</label> oder`
    - German does not use a comma before "oder" joining the last item of a simple enumeration; the comma is a direct carry-over of the English serial comma.
- `tabbrowser-manager-current-window-tab-group-expanded` — `browser/browser/tabbrowser.ftl` — The tooltip uses a plain hyphen instead of the locale's en dash separator.
    - Current: `{ $tabGroupName } - aktuelles Fenster`
    - Source: `aria-description: { $tabGroupName } — Tab Group label: { $tabGroupName } tooltiptext: { $tabGroupName } — Current window`
    - Suggest: `{ $tabGroupName } – Aktuelles Fenster`
    - The source uses an em dash, and the locale's convention is the en dash. The aria-description in this message and the collapsed variant both use '–', and the collapsed variant also capitalizes 'Aktuelles'.
- `animation-inspector-css-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used as a spaced dash instead of the locale's en dash.
    - Current: `{ $name } - CSS-Animation`
    - Source: `{ $name } — CSS Animation`
    - Suggest: `{ $name } – CSS-Animation`
    - The en-US uses a dash, and the locale convention is the en dash; a hyphen is not a dash.
- `animation-inspector-css-transition-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used as a spaced dash instead of the locale's en dash.
    - Current: `{ $name } - CSS-Transition`
    - Source: `{ $name } — CSS Transition`
    - Suggest: `{ $name } – CSS-Transition`
    - The en-US uses a dash, and the locale convention is the en dash.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used as a spaced dash instead of the locale's en dash.
    - Current: `{ $name } - Skript-Animation`
    - Source: `{ $name } — Script Animation`
    - Suggest: `{ $name } – Skript-Animation`
    - The en-US uses a dash, and the locale convention is the en dash.

---

## 4. Appendix

### Dismissed by hand (8)

- `backup-file-moz-browser-restore-step-2-1` — `browser/browser/backupSettings.ftl` — pontoon-rejected (2026-11-03): rejected in Pontoon without comment; reason unclear
- `backup-file-other-browser-restore-step-3-1` — `browser/browser/backupSettings.ftl` — pontoon-rejected (2026-11-03): rejected in Pontoon: d3_a_WJBXT7jM9HiCUG3-gcQQl0: <p>This translation ignores the word "your" in the original string.</p>
- `close-tabs-to-the-end-alt` — `browser/browser/tabContextMenu.ftl` — pontoon-rejected (2026-11-09): rejected in Pontoon without comment; likely reason (inferred): Inferred: the suggestion was identical to the existing translation ("r", the access key only), so it changed nothing and didn't touch the label the finding was about.
- `ip-protection-site-rules-button-1` — `browser/browser/ipProtection.ftl` — pontoon-rejected (2026-11-09): rejected in Pontoon: mZuzEFP7EcmgBBTbvtgJP2LFFTY: <p>This seems to be removing the colon before "oder"</p>; d3_a_WJBXT7jM9HiCUG3-gcQQl0: <p>Yes and this comma shouldn´t be removed there.</p>
- `policy-PasswordManagerEnabled2` — `browser/browser/policies/policies-descriptions.ftl` — pontoon-rejected (2026-11-09): rejected in Pontoon without comment; reason unclear
- `preventedConsoleClear` — `devtools/shared/webconsole.properties` — pontoon-rejected (2026-11-03): rejected in Pontoon: d3_a_WJBXT7jM9HiCUG3-gcQQl0: <p>"Persist Logs" is a plural form in my opinion.</p>
- `translations-panel-revisit-to-label` — `browser/browser/translations.ftl` — pontoon-rejected (2026-11-03): rejected in Pontoon without comment; reason unclear
- `window-lock-private-os-auth-dialog-message-macosx` — `browser/browser/windowLock.ftl` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; reason unclear

_One line each in `locales/de/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (16)

- `SecureUpgradeRequest` — `dom/chrome/security/security.properties` — auto-suggest (2026-11-09, string 428f73ae): unreliable finding: An insecure (http) request being upgraded is accurately described as unencrypted; the change is a matter of preference.
- `about-logging-preset-vpn-description` — `toolkit/toolkit/about/aboutLogging.ftl` — auto-suggest (2026-11-09, string f3e49c3c): unreliable finding: The formal imperative is a grammatical, acceptable rendering; the claimed sibling inconsistency cannot be verified and the change would be stylistic.
- `about-pdf-feature-organize-description` — `toolkit/toolkit/about/aboutPDF.ftl` — auto-suggest (2026-11-09, string c6a50e2d): unreliable finding: "Seiten sortieren" is commonly used in German PDF tools for rearranging pages; the meaning is not materially changed.
- `default-browser-guidance-notification-body-instruction-win10` — `browser/browser/defaultBrowserNotification.ftl` — auto-suggest (2026-11-02, string 47f66f8b): The quoted label refers to the Windows 10 Settings > Default apps entry, which German Windows displays as "Webbrowser", not to Firefox's desktop-entry-generic-name.
- `ipprotection-site-inclusions-callout-title-lapsed-users` — `browser/browser/ipProtection.ftl` — auto-suggest (2026-11-09, string 4223ae8d): unreliable finding: "jetzt gezielt für einzelne Websites" conveys the per-site meaning; the finding itself admits the meaning is close.
- `migration-chrome-windows-password-import-step3` — `browser/browser/migrationWizard.ftl` — auto-suggest (2026-11-02, string fa53790f): The step describes Chrome's own password-export button, not Firefox's downloadFile.label, so matching Firefox's 'Datei speichern unter…' would be wrong.
- `pdf-features-notification` — `toolkit/toolkit/about/pdfFeaturesNotification.ftl` — auto-suggest (2026-11-09, string 7ef34357): unreliable finding: "noch einfacher" already conveys an improvement; adding "jetzt" is a stylistic preference.
- `prefs-syncing-off-3` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-09, string 50c3a023): unreliable finding: "auf dieses Gerät zu übertragen" is an acceptable idiomatic rendering of "get ... on this device".
- `restart-required-fix-answer` — `browser/browser/aboutRestartRequired.ftl` — auto-suggest (2026-11-09, string 794066fb): unreliable finding: "Den aktuellen Stand finden Sie im Bugzilla-Fehler" is a natural, acceptable rendering of following progress; the change would be stylistic.
- `smartwindow-group-tabs-loading` — `browser/browser/autoTabGrouping.ftl` — auto-suggest (2026-11-09, string bc0f7db5): unreliable finding: The German mirrors the English "Checking tabs for useful groups" closely; the claimed misreading is equally present in the source.
- `smartwindow-organize-tabs-button` — `browser/browser/autoTabGrouping.ftl` — auto-suggest (2026-11-09, string 8eed8b91): unreliable finding: "Tabs verwalten" is a plausible German rendering of "Organize Tabs"; preferring "organisieren" is a terminology preference.
- `statePartiallyChecked` — `dom/chrome/accessibility/AccessFu.properties` — auto-suggest (2026-11-09, string d661d6e0): unreliable finding: Cannot confirm which term the de locale uses for the checked state elsewhere; "ausgewählt" is commonly used for checkboxes in German UI.
- `sync-syncing-across-devices-heading-3` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-09, string 58ab2cc1): unreliable finding: As a heading over the list of data types synced on this device, the participle phrasing is an acceptable rendering.
- `toolbox-local-mode-notice` — `devtools/client/toolbox.ftl` — auto-suggest (2026-11-09, string fc9d2a5f): unreliable finding: "Lokalen Modus" is the grammatically required accusative inflection of the label "Lokaler Modus" after "über den", so the UI name remains recognizable.
- `user-context-personal2` — `toolkit/toolkit/global/contextual-identity.ftl` — auto-suggest (2026-11-02, string 92c79088): "Freizeit" is the long-established German Firefox name for the Personal container (paired with "Arbeit" for Work). It is a deliberate localization choice that keeps the private-vs-work contrast, not a mistranslation.
- `xslt-bad-value` — `dom/dom/xslt.ftl` — auto-suggest (2026-11-02, string cfe5ead7): The string is an XSLT attribute-value error and contains no history term, so "Chronik" is irrelevant.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/de/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (43)

- `appmenuitem-new-window` — `browser/browser/appmenu.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `toolbar-button-email-link` — `browser/browser/browser.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `toolbar-button-open-file` — `browser/browser/browser.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `toolbar-button-save-page` — `browser/browser/browser.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `urlbar-result-market-opt-in-description` — `browser/browser/browser.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `urlbar-web-notifications-blocked` — `browser/browser/browser.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `genai-settings-chat-chatgpt-links` — `browser/browser/genai.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `genai-shortcuts-selected-warning` — `browser/browser/genai.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `ipprotection-message-bandwidth-warning-mb` — `browser/browser/ipProtection.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `menu-file-new-window` — `browser/browser/menubar.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `newtab-privacy-trackers-blocked-today` — `browser/browser/newtab/newtab.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `newtab-sports-widget-cancelled` — `browser/browser/newtab/newtab.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `newtab-sports-widget-suspended` — `browser/browser/newtab/newtab.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `containers-card-header2` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `containers-disable-alert-title` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `containers-remove-alert-msg` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `content-blocking-rfp-incompatibility-warning` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `preferences-etp-custom-cookie-behavior-block-all-cross-site-cookies` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `preferences-etp-level-standard` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `preferences-etp-rfp-warning-message` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (82)

- `ai-smart-form-fill-error-description` — `browser/browser/aiWindow.ftl` — fixed 2026-12-02
- `ai-smart-form-fill-no-changes-description` — `browser/browser/aiWindow.ftl` — fixed 2026-12-02
- `main-context-menu-open-link-mini-window` — `browser/browser/browserContext.ftl` — fixed 2026-12-02
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-02
- `error-create-directory-suffix` — `browser/installer/custom.ftl` — fixed 2026-12-02
- `nsis-components-text` — `browser/installer/override.ftl` — fixed 2026-12-02
- `browserconsole-parent-process-title` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `webconsole-editor-toolbar-close-button-tooltip` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `webconsole-filtered-messages-by-text-tooltip` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `webconsole-settings-button-tooltip` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `errDisallowedProcessingInstructionTarget` — `dom/chrome/layout/htmlparser.properties` — fixed 2026-12-02
- `dom-deprecated-mathml-mo-explicit-accent` — `dom/dom/deprecations.ftl` — fixed 2026-12-02
- `dom-edit-context-character-bounds-warning` — `dom/dom/dom.ftl` — fixed 2026-12-02
- `dom-form-validation-bad-input-number` — `dom/dom/form-validation.ftl` — fixed 2026-12-02
- `restart-required-why-now-answer` — `browser/browser/aboutRestartRequired.ftl` — fixed 2026-11-16
- `permissions-allow-app-links` — `browser/browser/preferences/preferences.ftl` — fixed 2026-11-16
- `EditContextCharacterBoundsWarning` — `dom/chrome/dom/dom.properties` — fixed 2026-11-16
- `download-ui-confirm-quit-title` — `toolkit/toolkit/downloads/downloadUI.ftl` — fixed 2026-11-16
- `search-engine-list` — `browser/browser/preferences/preferences.ftl` — fixed 2026-11-09
- `sync-engine-settings2` — `browser/browser/preferences/preferences.ftl` — fixed 2026-11-09
- `sync-engine-tabs2` — `browser/browser/preferences/preferences.ftl` — fixed 2026-11-09
- `tab-context-close-duplicate-tabs-alt` — `browser/browser/tabContextMenu.ftl` — fixed 2026-11-09
- `dom-manifest-scope-not-same-origin` — `dom/dom/manifest.ftl` — fixed 2026-11-09
- `dom-manifest-start-url-should-be-same-origin` — `dom/dom/manifest.ftl` — fixed 2026-11-09
- `newtab-wallpaper-firefox-sky-light` — `browser/browser/newtab/newtab.ftl` — fixed 2026-11-05
- `pdf-features-notification-message` — `toolkit/toolkit/about/pdfFeaturesNotification.ftl` — fixed 2026-11-05
- `restart-required-see-more-button` — `browser/browser/aboutRestartRequired.ftl` — fixed 2026-11-03
- `appmenu-fxa-sign-in-promo-link` — `browser/browser/appmenu.ftl` — fixed 2026-11-03
- `content-analysis-indicator-tooltip` — `browser/browser/browser.ftl` — fixed 2026-11-03
- `ip-protection-description-1` — `browser/browser/ipProtection.ftl` — fixed 2026-11-03
- `ip-protection-site-rules-button-1` — `browser/browser/ipProtection.ftl` — fixed 2026-11-03
- `ipprotection-site-inclusions-callout-description-lapsed-users` — `browser/browser/ipProtection.ftl` — fixed 2026-11-03
- `onboarding-refresh-fro-import-header` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-11-03
- `onboarding-refresh-terms-of-use-with-links` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-11-03
- `speech-recognition-model-download-progress-message` — `browser/browser/permissions.ftl` — fixed 2026-11-03
- `policy-PasswordManagerEnabled2` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-11-03
- `more-from-moz-firefox-enterprise-card` — `browser/browser/preferences/moreFromMozilla.ftl` — fixed 2026-11-03
- `addressbar-skip-result-menu-on-tab` — `browser/browser/preferences/preferences.ftl` — fixed 2026-11-03
- `splitter.label` — `devtools/client/components.properties` — fixed 2026-11-03
- `SpeechRecognitionBlockedByAIControlsWarning` — `dom/chrome/dom/dom.properties` — fixed 2026-11-03
