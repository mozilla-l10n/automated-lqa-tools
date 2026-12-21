# Firefox l10n QA — de

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `5a97c93e7c1b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3a1edb37dd02` |
| **Previous run** | 2026-12-14 @ `292f03ca723b` |
| **Mode** | incremental |
| **Strings reviewed this run** | 751 of 19,181 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for de: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md) · [Mozilla accounts](mozilla_accounts.md)

---

## Changes in this run

### 🆕 New findings (33)

- `csp-report-only-trusted-types-sink-violation` — `dom/dom/csp.ftl` — Report-only message states the assignment was blocked instead of would be blocked.
    - Current: `haben das Zuweisen einer Injektions-Senke blockiert`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block assigning to an injection sink because it violates the following directive: “require-trusted-types-for ’script’“`
    - Suggest: `würden das Zuweisen einer Injektions-Senke blockieren`
    - en-US says 'would block' (Report-Only policy does not block); German says it did block.
- `csp-report-only-style-violation` — `dom/dom/csp.ftl` — Report-only message says a style was blocked (past) and calls it an inline style, unlike the source.
    - Current: `haben die Anwendung eines Inline-Styles ({ $effectiveDirective }) auf { $source } blockiert`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a style ({ $effectiveDirective }) at { $source } from being applied because it violates the following directive: “{ $directive }”`
    - Suggest: `würden die Anwendung eines Styles ({ $effectiveDirective }) auf { $source } blockieren`
    - en-US: 'would block a style ... at { $source }'; German states it was blocked and adds 'Inline', which is a different message.
- `csp-report-only-script-violation` — `dom/dom/csp.ftl` — Report-only message states the script was blocked instead of would be blocked.
    - Current: `haben die Ausführung eines Scripts ({ $effectiveDirective }) auf { $source } blockiert`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `würden die Ausführung eines Scripts ({ $effectiveDirective }) auf { $source } blockieren`
    - en-US says 'would block'; Report-Only policies do not block.
- `csp-report-only-script-violation` — `dom/dom/csp.ftl` — Pronoun 'er' does not agree with neuter 'Script'.
    - Current: `da er gegen`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `da es gegen`
    - 'das Script' is neuter; the non-report-only variant correctly uses 'es'.
- `csp-report-only-worker-violation` — `dom/dom/csp.ftl` — Report-only message states the worker script was blocked instead of would be blocked.
    - Current: `haben die Ausführung eines Worker-Scripts ({ $effectiveDirective }) auf { $source } blockiert`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a worker script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `würden die Ausführung eines Worker-Scripts ({ $effectiveDirective }) auf { $source } blockieren`
    - en-US says 'would block'; Report-Only policies do not block.
- `csp-report-only-worker-violation` — `dom/dom/csp.ftl` — Pronoun 'er' does not agree with neuter 'Worker-Script'.
    - Current: `da er gegen`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a worker script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `da es gegen`
    - 'das Worker-Script' is neuter.
- `csp-report-only-generic-violation` — `dom/dom/csp.ftl` — Modal 'würden' is combined with participle 'blockiert' instead of infinitive.
    - Current: `würden das Laden einer Ressource ({ $effectiveDirective }) auf { $source } blockiert`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block the loading of a resource ({ $effectiveDirective }) at { $source } because it violates the following directive: “{ $directive }”`
    - Suggest: `würden das Laden einer Ressource ({ $effectiveDirective }) auf { $source } blockieren`
    - 'würden' requires the infinitive 'blockieren'.
- `csp-ignoring-sources-for-directive` — `dom/dom/csp.ftl` — Opening quote before the directive name is missing.
    - Current: `Direktive { $directive }'`
    - Source: `Content-Security-Policy: Ignoring srcs for directive ‘{ $directive }’`
    - Suggest: `Direktive '{ $directive }'`
    - Only a closing quote is present; the source quotes the directive on both sides.
- `csp-strict-dynamic-without-hash-or-nonce` — `dom/dom/csp.ftl` — 'ohne' takes the accusative, not the dative/genitive.
    - Current: `ohne gültiger Nonce`
    - Source: `Content-Security-Policy: Keyword ‘strict-dynamic’ within “{ $directive }” with no valid nonce or hash might block all scripts from loading`
    - Suggest: `ohne gültige Nonce`
    - German preposition 'ohne' governs the accusative: 'ohne gültige Nonce'.
- `dom-deprecated-sync-xml-http-request` — `dom/dom/deprecations.ftl` — The plural subject "Synchrone XMLHttpRequests" doesn't agree with the singular verb "sollte" or the singular pronoun "es".
    - Current: `Synchrone XMLHttpRequests am Haupt-Thread sollte`
    - Source: `Synchronous XMLHttpRequest on the main thread is deprecated because of its detrimental effects to the end user’s experience. For more help { $url }`
    - Suggest: `Synchroner XMLHttpRequest am Haupt-Thread sollte`
    - The en-US subject is singular ("Synchronous XMLHttpRequest ... is deprecated"). The German makes the subject plural but keeps the verb "sollte" and the pronoun "es" singular, so the subject and verb don't agree. A singular subject fixes both.
- `dom-fullscreen-denied-not-input-driven` — `dom/dom/dom.ftl` — The do-not-translate identifier Element.requestFullscreen() was replaced with the old prefixed Element.mozRequestFullScreen().
    - Current: `Element.mozRequestFullScreen()`
    - Source: `Request for fullscreen was denied because Element.requestFullscreen() was not called from inside a short running user-generated event handler.`
    - Suggest: `Element.requestFullscreen()`
    - The developer comment says not to translate "Element.requestFullscreen()". The German names a different, outdated API, so developers are pointed to the wrong method.
- `html-parser-encoding-meta-unsupported` — `dom/dom/htmlparser.ftl` — "unsupported" was translated as "ungültige" (invalid).
    - Current: `Eine ungültige Zeichenkodierung`
    - Source: `An unsupported character encoding was declared for the HTML document using a meta tag. The declaration was ignored.`
    - Suggest: `Eine nicht unterstützte Zeichenkodierung`
    - The source says the encoding is unsupported, not that it is invalid. These are different conditions.
- `html-parser-encoding-protocol-unsupported` — `dom/dom/htmlparser.ftl` — "unsupported" was translated as "ungültige" (invalid).
    - Current: `Eine ungültige Zeichenkodierung`
    - Source: `An unsupported character encoding was declared on the transfer protocol level. The declaration was ignored.`
    - Suggest: `Eine nicht unterstützte Zeichenkodierung`
    - The source says the encoding is unsupported, not that it is invalid. These are different conditions.
- `html-parser-error-bad-char-before-attribute-name-lt` — `dom/dom/htmlparser.ftl` — "attribute name" is mistranslated as "Attribut-Wert" (attribute value).
    - Current: `wo ein Attribut-Wert erwartet wurde`
    - Source: `Saw “<” when expecting an attribute name. Probable cause: Missing “>” immediately before.`
    - Suggest: `wo ein Attributname erwartet wurde`
    - The source says "when expecting an attribute name". The German says an attribute value was expected, which points the developer at the wrong problem.
- `html-parser-error-unescaped-ampersand-interpreted-as-character-reference` — `dom/dom/htmlparser.ftl` — Spelling error: "Zechenkette" should be "Zeichenkette".
    - Current: `Zechenkette`
    - Source: `The string following “&” was interpreted as a character reference. (“&” probably should have been escaped as “&amp;”.)`
    - Suggest: `Zeichenkette`
    - Typo for "Zeichenkette" (string).
- `html-parser-error-unescaped-ampersand-interpreted-as-character-reference` — `dom/dom/htmlparser.ftl` — Wrong verb construction: "hätte … kodiert worden sein" is ungrammatical.
    - Current: `hätte wahrscheinlich als “&amp;” kodiert worden sein`
    - Source: `The string following “&” was interpreted as a character reference. (“&” probably should have been escaped as “&amp;”.)`
    - Suggest: `hätte wahrscheinlich als “&amp;” kodiert werden sollen`
    - The source means "should probably have been escaped". The correct German form is "hätte … kodiert werden sollen", the same form the neighbouring string uses.
- `html-parser-error-not-semicolon-terminated` — `dom/dom/htmlparser.ftl` — Wrong gender: the adjective should be feminine to match "Zeichenreferenz".
    - Current: `Benanntes Zeichenreferenz`
    - Source: `Named character reference was not terminated by a semicolon. (Or “&” should have been escaped as “&amp;”.)`
    - Suggest: `Benannte Zeichenreferenz`
    - "Referenz" is feminine, so the adjective must be "Benannte".
- `html-parser-error-lt-gt` — `dom/dom/htmlparser.ftl` — Spelling error: "gechriebenes" should be "geschriebenes".
    - Current: `gechriebenes`
    - Source: `Saw “<>”. Probable causes: Unescaped “<” (escape as “&lt;”) or mistyped start tag.`
    - Suggest: `geschriebenes`
    - The "s" in "geschriebenes" is missing.
- `html-parser-error-ncr-in-c1-range` — `dom/dom/htmlparser.ftl` — Double space between two words of the message text.
    - Current: `Zeichenreferenz  wird`
    - Source: `A numeric character reference expanded to the C1 controls range.`
    - Suggest: `Zeichenreferenz wird`
    - There is an extra space between two words in the text users read.
- `html-parser-error-unclosed-elements` — `dom/dom/htmlparser.ftl` — The German says no elements were open, but the English says there were open elements.
    - Current: `aber keine Elemente waren offen`
    - Source: `End tag “{ $name }” seen, but there were open elements.`
    - Suggest: `aber es gab offene Elemente`
    - The en-US says "but there were open elements". The German reverses this to "but no elements were open", which contradicts the error being reported.
- `html-parser-error-no-space-between-doctype-system-keyword-and-quote` — `dom/dom/htmlparser.ftl` — "quote" here means the quotation mark, not a quotation ("Zitat").
    - Current: `dem Zitat`
    - Source: `No space between the doctype “SYSTEM” keyword and the quote.`
    - Suggest: `dem Anführungszeichen`
    - The error is about a missing space before the quotation mark that opens the identifier. "Zitat" means a quoted passage, which is the wrong meaning here.
- `html-parser-error-no-space-between-doctype-public-keyword-and-quote` — `dom/dom/htmlparser.ftl` — "quote" here means the quotation mark, not a quotation ("Zitat").
    - Current: `dem Zitat`
    - Source: `No space between the doctype “PUBLIC” keyword and the quote.`
    - Suggest: `dem Anführungszeichen`
    - The error is about a missing space before the quotation mark that opens the identifier. "Zitat" means a quoted passage, which is the wrong meaning here.
- `html-parser-error-ncr-out-of-range` — `dom/dom/htmlparser.ftl` — The noun after the hyphen in this compound should be capitalized.
    - Current: `Unicode-bereichs`
    - Source: `Character reference outside the permissible Unicode range.`
    - Suggest: `Unicode-Bereichs`
    - In German hyphenated compounds, a noun after the hyphen keeps its capital letter.
- `html-parser-error-table-seen-while-table-open` — `dom/dom/htmlparser.ftl` — Two typos: "dir" for "die" and "verherige" for "vorherige".
    - Current: `dir verherige`
    - Source: `Start tag for “table” seen but the previous “table” is still open.`
    - Suggest: `die vorherige`
    - The source says 'the previous "table"'; the correct German is "die vorherige".
- `html-parser-error-self-closing` — `dom/dom/htmlparser.ftl` — Typo "Ayntax" instead of "Syntax".
    - Current: `Selbstschließende Ayntax`
    - Source: `Self-closing syntax (“/>”) used on a non-void HTML element. Ignoring the slash and treating as a start tag.`
    - Suggest: `Selbstschließende Syntax`
    - The source says 'Self-closing syntax'; "Ayntax" is a misspelling.
- `accessibility-badges-label` — `devtools/client/accessibility.ftl` — The compound is missing its linking "s".
    - Current: `Barrierefreiheit-Überprüfungen`
    - Source: `Accessibility checks`
    - Suggest: `Barrierefreiheits-Überprüfungen`
    - German compounds with "-heit" need a linking "s". The same file already does this correctly in "Barrierefreiheitsbaum" and "Barrierefreiheitslogo".
- `accessibility-simulation-contrast-loss` — `devtools/client/accessibility.ftl` — The menu item starts with a lowercase letter.
    - Current: `verringerter Kontrast`
    - Source: `Contrast loss`
    - Suggest: `Verringerter Kontrast`
    - This is a menu item on its own, so its first word should be capitalized. All the other simulation items are capitalized ("Keine", "Protanopie…").
- `profile-missing-message` — `toolkit/toolkit/global/profileStartup.ftl` — The brand name is shown in quotes as though it were the profile's name, not as the product the profile belongs to.
    - Current: `Ihr Profil "{ -brand-product-name }" kann nicht geladen werden.`
    - Source: `Your { -brand-product-name } profile cannot be loaded. It may be missing or inaccessible.`
    - Suggest: `Ihr { -brand-product-name }-Profil kann nicht geladen werden.`
    - en-US 'Your { -brand-product-name } profile' means the user's Firefox profile. 'Ihr Profil "Firefox"' reads as a profile named 'Firefox'. Sibling strings use '{ -brand-product-name }-Profil'.
- `profile-selection-list-item` — `toolkit/toolkit/global/profileSelection.ftl` — A hyphen is used as the separator dash instead of an en dash.
    - Current: `" - Pfad:`
    - Source: `tooltiptext: Profile: ‘{ $name }’ — Path: ‘{ $path }’`
    - Suggest: `" – Pfad:`
    - The source uses a dash as the separator, and the locale convention for dashes is the en dash.
- `about-studies-status-enabled` — `toolkit/toolkit/about/aboutStudies.ftl` — The leading question "What’s this?" from the en-US is missing in the German.
    - Current: `{ -brand-short-name } darf von Zeit zu Zeit Studien installieren und laufen lassen.`
    - Source: `What’s this? { -brand-short-name } may install and run studies from time to time.`
    - Suggest: `Was ist das? { -brand-short-name } darf von Zeit zu Zeit Studien installieren und laufen lassen.`
    - The en-US string starts with "What’s this?" (an explanatory prompt or link label). The German leaves it out entirely, so that content never reaches the user.
- `smartwindow-tasks-notification-match-body` — `browser/browser/aiWindow.ftl` — The match notification says the match was found with the page itself, instead of on the page.
    - Current: `hat eine Übereinstimmung mit einer Seite gefunden`
    - Source: `{$pageCount ->} [1] { -smart-window-brand-name } found a match on a page you’re watching. [other] { -smart-window-brand-name } found a match on pages you’re watching.`
    - Suggest: `hat auf einer Seite, die Sie beobachten, eine Übereinstimmung gefunden`
    - The en-US "found a match on a page you're watching" means the user's condition was met on that page. "Übereinstimmung mit einer Seite" means a match against the page itself. The same error appears in the [one] variant and, as "mit Seiten", in the [other] variant; both should use "auf".
- `smartwindow-tasks-form-error-invalid-url` — `browser/browser/aiWindow.ftl` — This error message uses informal "du", but the locale's convention is formal "Sie".
    - Current: `Gib eine gültige URL ein.`
    - Source: `Enter a valid URL.`
    - Suggest: `Geben Sie eine gültige URL ein.`
    - The de locale uses formal address (4235 formal vs 12 informal), and the other error messages in the same form use "Geben Sie …".
- `dynamic-shortcut-tooltip-bookmarks-menu` — `browser/browser/browser.ftl` — "Show your bookmarks" is translated as "Lesezeichen verwalten" (manage bookmarks).
    - Current: `Lesezeichen verwalten`
    - Source: `Show your bookmarks ({ $shortcut })`
    - Suggest: `Lesezeichen anzeigen`
    - The source tooltip says the button shows the bookmarks, and the button opens a menu listing them. "Verwalten" means managing them, which suggests the Library window. That describes a different action.

### ✅ Fixed since the last run (23)

- `policy-ExtensionInstallAllowlist` — `browser/browser/policies/policies-descriptions.ftl` — The sentence is broken: "alle Erweiterungen mit "*"…" is cut off from the relative clause, so it no longer says what the IDs are exempt from.
    - Current: `die vom Blockieren ausgenommen sind, alle Erweiterungen mit "*" in der Blockierliste für Erweiterungen.`
    - Source: `Extension IDs that are exempt from blocking all extensions with “*” in the extension install blocklist.`
    - Suggest: `die vom Blockieren aller Erweiterungen mit "*" in der Blockierliste für Erweiterungen ausgenommen sind.`
    - The en-US says the IDs are exempt from the blocking of all extensions via "*" in the blocklist. The German leaves "alle Erweiterungen…" hanging after the comma, which is ungrammatical and hides that relationship.
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — The verb for "using" is missing, so the sentence tells users to deactivate "Fix site issue" rather than use it.
    - Current: `Versuchen Sie, "Problem mit der Website beheben" oder den Tracking-Schutz für diese Website zu deaktivieren.`
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `Versuchen Sie, "Problem mit der Website beheben" zu verwenden oder den Tracking-Schutz für diese Website zu deaktivieren.`
    - The en-US says "Try using 'Fix site issue' or turning off tracking protection". The German has only the single verb "deaktivieren", so it applies to both items and the instruction becomes wrong.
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
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used as a spaced dash instead of the locale's en dash.
    - Current: `{ $name } - Skript-Animation`
    - Source: `{ $name } — Script Animation`
    - Suggest: `{ $name } – Skript-Animation`
    - The en-US uses a dash, and the locale convention is the en dash.
- `memory-census-display-type` — `devtools/client/memory.ftl` — "Group items by their type" is rendered as "sort" rather than "group".
    - Current: `Einträge nach Typ sortieren`
    - Source: `title: Group items by their type`
    - Suggest: `Einträge nach Typ gruppieren`
    - The en-US says to group items, and this option belongs to the "Group by" selector ("Gruppieren nach:"). Its sibling options use "gruppieren". Sorting and grouping are different operations, so "sortieren" describes the wrong behaviour.
- `memory-snapshot-state-saving-census` — `devtools/client/memory.ftl` — "Saving report…" is rendered as "Save snapshot…": the wrong object, in imperative form.
    - Current: `Abbild speichern…`
    - Source: `Saving report…`
    - Suggest: `Bericht wird gespeichert…`
    - The source refers to a report, not the snapshot (Abbild). It is also a progress status, which the sibling strings render with "wird … " (for example "Abbild wird gelesen…").
- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — "Generating aggregate report…" is rendered as "Snapshot is being saved…".
    - Current: `Abbild wird gespeichert…`
    - Source: `Generating aggregate report…`
    - Suggest: `Zusammenfassender Bericht wird erstellt…`
    - The en-US status says an aggregate report is being generated. The German says the snapshot (Abbild) is being saved, which is a different action on a different object. It is probably a stale translation of an older source string.
- `memory-tree-item-view-individuals-button` — `devtools/client/memory.ftl` — The adjective after the definite plural article "die" has the wrong ending: it should be "enthaltenden", not "enthaltende".
    - Current: `die sie enthaltende Pfade`
    - Source: `title: View individual nodes in this group and their retaining paths`
    - Suggest: `die sie enthaltenden Pfade`
    - After a definite article in the plural, German uses the weak adjective ending -en, so it must be "die … enthaltenden Pfade".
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
- `SpeculationRulesPrefetchDocumentBytesExceeded` — `dom/chrome/dom/dom.properties` — Translation was copied from BodyTooLarge and says the response exceeds the maximum size instead of the page's prefetches exceeding the maximum total size.
    - Current: `da die Antwort die maximal zulässige Größe überschreitet (%2$S)`
    - Source: `The speculation rules prefetch of “%1$S” was canceled because this page’s prefetches exceed the maximum total size (%2$S).`
    - Suggest: `da die Vorabrufe dieser Seite die maximal zulässige Gesamtgröße überschreiten (%2$S)`
    - en-US: 'because this page’s prefetches exceed the maximum total size'. The German says the single response is too large, which is the meaning of the other string.
- `dom-connection-failure` — `dom/dom/dom.ftl` — Missing comma before the infinitive group that depends on the noun 'Versuch'.
    - Current: `Beim Versuch { $url } zu kontaktieren,`
    - Source: `The connection was refused when attempting to contact { $url }.`
    - Suggest: `Beim Versuch, { $url } zu kontaktieren,`
    - An infinitive group that depends on a noun must be set off by commas. The closing comma is there, but the opening one is missing.
- `about-processes-tab-estimate-tooltip` — `toolkit/toolkit/about/aboutProcesses.ftl` — "annähernd" is used as a predicate adjective, which is ungrammatical.
    - Current: `daher ist dieser Wert nur annähernd`
    - Source: `Estimated. Tabs that run together can only be measured as a group, so this figure is approximate.`
    - Suggest: `daher ist dieser Wert nur ein Näherungswert`
    - "annähernd" is an adverb and can't stand alone after "ist". The en-US "this figure is approximate" needs a noun or a complete predicate, for example "nur ein Näherungswert" or "nur annähernd genau".
- `notification-disable-when-closed` — `toolkit/toolkit/global/alert.ftl` — "geschlossen wird" means "is being closed" (the moment of closing) rather than the state "is closed".
    - Current: `geschlossen wird`
    - Source: `Don’t notify me when { -brand-short-name } is closed`
    - Suggest: `geschlossen ist`
    - The comment says the option turns off notifications while the browser is closed, which is a state. "wenn … geschlossen wird" refers to the act of closing instead.
- `neterror-short-desc-csp-blocked` — `toolkit/toolkit/neterror/netError.ftl` — The compound is missing its linking s: "Inhaltsicherheitsrichtlinie" should be "Inhaltssicherheitsrichtlinie".
    - Current: `Inhaltsicherheitsrichtlinie`
    - Source: `This page has a content security policy that prevents it from being loaded in this way.`
    - Suggest: `Inhaltssicherheitsrichtlinie`
    - "Inhalt" takes the linking s in compounds (e.g. Inhaltsverzeichnis), so the correct spelling is Inhaltssicherheitsrichtlinie.
- `psmerr-mitm-detected` — `toolkit/toolkit/neterror/nsserrors.ftl` — "Proxies" is the wrong genitive singular of "Proxy": after "des" it should be "Proxys".
    - Current: `des TLS-Proxies`
    - Source: `Your connection is being intercepted by a TLS proxy. Uninstall it if possible or configure your device to trust its root certificate.`
    - Suggest: `des TLS-Proxys`
    - In German, the English loanword "Proxy" takes -s in the genitive singular ("des Proxys"), and Duden lists the plural as "Proxys" too. "Proxies" is the English plural spelling, used here after a singular article.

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
| Strings | 19,181 |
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

_241 strings. These files exist in the locale tree but not in the en-US reference — they are maintained elsewhere. The model review is a comparison against en-US, so it skips them entirely; only the checks that need no reference ran. Nothing reported from these files means nothing was looked for, not that they are clean._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `straight-double` 893, `curly-double` 137, `german-double` 15, `curly-single` 3 | **straight-double** |
| apostrophe | `typographic` 7, `straight` 129 | **straight** |
| ellipsis | `char` 471 | **char** |
| dash | `em` 19, `en` 80 | **en** |
| nbsp | `total` 6, `before-punctuation` 4, `space-before-punctuation` 6 | _mixed_ |
| register | `informal` 13, `formal` 4461 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (37)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 16 |
| 3 | Degraded language (grammar, spelling, terminology) | 17 |
| 4 | Cosmetic (typography, spacing) | 4 |

### A. Functional, markup, variables & plurals

- `main-context-menu-link-send-to-device` — `browser/browser/browserContext.ftl` — Access key `X` of `main-context-menu-link-send-to-device` is not present in its label
    - Current: `X`
    - Source: `accesskey: n label: Send Link to Device`
    - The label is “Link an Gerät senden”. An access key not in the label cannot be underlined and is unreachable by keyboard.

### B. Mistranslation, reversed meaning, wrong names & brand

- `smartwindow-tasks-notification-match-body` — `browser/browser/aiWindow.ftl` — The match notification says the match was found with the page itself, instead of on the page.
    - Current: `hat eine Übereinstimmung mit einer Seite gefunden`
    - Source: `{$pageCount ->} [1] { -smart-window-brand-name } found a match on a page you’re watching. [other] { -smart-window-brand-name } found a match on pages you’re watching.`
    - Suggest: `hat auf einer Seite, die Sie beobachten, eine Übereinstimmung gefunden`
    - The en-US "found a match on a page you're watching" means the user's condition was met on that page. "Übereinstimmung mit einer Seite" means a match against the page itself. The same error appears in the [one] variant and, as "mit Seiten", in the [other] variant; both should use "auf".
- `dynamic-shortcut-tooltip-bookmarks-menu` — `browser/browser/browser.ftl` — "Show your bookmarks" is translated as "Lesezeichen verwalten" (manage bookmarks).
    - Current: `Lesezeichen verwalten`
    - Source: `Show your bookmarks ({ $shortcut })`
    - Suggest: `Lesezeichen anzeigen`
    - The source tooltip says the button shows the bookmarks, and the button opens a menu listing them. "Verwalten" means managing them, which suggests the Library window. That describes a different action.
- `csp-report-only-script-violation` — `dom/dom/csp.ftl` — Report-only message states the script was blocked instead of would be blocked.
    - Current: `haben die Ausführung eines Scripts ({ $effectiveDirective }) auf { $source } blockiert`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `würden die Ausführung eines Scripts ({ $effectiveDirective }) auf { $source } blockieren`
    - en-US says 'would block'; Report-Only policies do not block.
- `csp-report-only-style-violation` — `dom/dom/csp.ftl` — Report-only message says a style was blocked (past) and calls it an inline style, unlike the source.
    - Current: `haben die Anwendung eines Inline-Styles ({ $effectiveDirective }) auf { $source } blockiert`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a style ({ $effectiveDirective }) at { $source } from being applied because it violates the following directive: “{ $directive }”`
    - Suggest: `würden die Anwendung eines Styles ({ $effectiveDirective }) auf { $source } blockieren`
    - en-US: 'would block a style ... at { $source }'; German states it was blocked and adds 'Inline', which is a different message.
- `csp-report-only-trusted-types-sink-violation` — `dom/dom/csp.ftl` — Report-only message states the assignment was blocked instead of would be blocked.
    - Current: `haben das Zuweisen einer Injektions-Senke blockiert`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block assigning to an injection sink because it violates the following directive: “require-trusted-types-for ’script’“`
    - Suggest: `würden das Zuweisen einer Injektions-Senke blockieren`
    - en-US says 'would block' (Report-Only policy does not block); German says it did block.
- `csp-report-only-worker-violation` — `dom/dom/csp.ftl` — Report-only message states the worker script was blocked instead of would be blocked.
    - Current: `haben die Ausführung eines Worker-Scripts ({ $effectiveDirective }) auf { $source } blockiert`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a worker script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `würden die Ausführung eines Worker-Scripts ({ $effectiveDirective }) auf { $source } blockieren`
    - en-US says 'would block'; Report-Only policies do not block.
- `dom-fullscreen-denied-not-input-driven` — `dom/dom/dom.ftl` — The do-not-translate identifier Element.requestFullscreen() was replaced with the old prefixed Element.mozRequestFullScreen().
    - Current: `Element.mozRequestFullScreen()`
    - Source: `Request for fullscreen was denied because Element.requestFullscreen() was not called from inside a short running user-generated event handler.`
    - Suggest: `Element.requestFullscreen()`
    - The developer comment says not to translate "Element.requestFullscreen()". The German names a different, outdated API, so developers are pointed to the wrong method.
- `html-parser-encoding-meta-unsupported` — `dom/dom/htmlparser.ftl` — "unsupported" was translated as "ungültige" (invalid).
    - Current: `Eine ungültige Zeichenkodierung`
    - Source: `An unsupported character encoding was declared for the HTML document using a meta tag. The declaration was ignored.`
    - Suggest: `Eine nicht unterstützte Zeichenkodierung`
    - The source says the encoding is unsupported, not that it is invalid. These are different conditions.
- `html-parser-encoding-protocol-unsupported` — `dom/dom/htmlparser.ftl` — "unsupported" was translated as "ungültige" (invalid).
    - Current: `Eine ungültige Zeichenkodierung`
    - Source: `An unsupported character encoding was declared on the transfer protocol level. The declaration was ignored.`
    - Suggest: `Eine nicht unterstützte Zeichenkodierung`
    - The source says the encoding is unsupported, not that it is invalid. These are different conditions.
- `html-parser-error-bad-char-before-attribute-name-lt` — `dom/dom/htmlparser.ftl` — "attribute name" is mistranslated as "Attribut-Wert" (attribute value).
    - Current: `wo ein Attribut-Wert erwartet wurde`
    - Source: `Saw “<” when expecting an attribute name. Probable cause: Missing “>” immediately before.`
    - Suggest: `wo ein Attributname erwartet wurde`
    - The source says "when expecting an attribute name". The German says an attribute value was expected, which points the developer at the wrong problem.
- `html-parser-error-no-space-between-doctype-public-keyword-and-quote` — `dom/dom/htmlparser.ftl` — "quote" here means the quotation mark, not a quotation ("Zitat").
    - Current: `dem Zitat`
    - Source: `No space between the doctype “PUBLIC” keyword and the quote.`
    - Suggest: `dem Anführungszeichen`
    - The error is about a missing space before the quotation mark that opens the identifier. "Zitat" means a quoted passage, which is the wrong meaning here.
- `html-parser-error-no-space-between-doctype-system-keyword-and-quote` — `dom/dom/htmlparser.ftl` — "quote" here means the quotation mark, not a quotation ("Zitat").
    - Current: `dem Zitat`
    - Source: `No space between the doctype “SYSTEM” keyword and the quote.`
    - Suggest: `dem Anführungszeichen`
    - The error is about a missing space before the quotation mark that opens the identifier. "Zitat" means a quoted passage, which is the wrong meaning here.
- `html-parser-error-unclosed-elements` — `dom/dom/htmlparser.ftl` — The German says no elements were open, but the English says there were open elements.
    - Current: `aber keine Elemente waren offen`
    - Source: `End tag “{ $name }” seen, but there were open elements.`
    - Suggest: `aber es gab offene Elemente`
    - The en-US says "but there were open elements". The German reverses this to "but no elements were open", which contradicts the error being reported.
- `about-studies-status-enabled` — `toolkit/toolkit/about/aboutStudies.ftl` — The leading question "What’s this?" from the en-US is missing in the German.
    - Current: `{ -brand-short-name } darf von Zeit zu Zeit Studien installieren und laufen lassen.`
    - Source: `What’s this? { -brand-short-name } may install and run studies from time to time.`
    - Suggest: `Was ist das? { -brand-short-name } darf von Zeit zu Zeit Studien installieren und laufen lassen.`
    - The en-US string starts with "What’s this?" (an explanatory prompt or link label). The German leaves it out entirely, so that content never reaches the user.
- `profile-missing-message` — `toolkit/toolkit/global/profileStartup.ftl` — The brand name is shown in quotes as though it were the profile's name, not as the product the profile belongs to.
    - Current: `Ihr Profil "{ -brand-product-name }" kann nicht geladen werden.`
    - Source: `Your { -brand-product-name } profile cannot be loaded. It may be missing or inaccessible.`
    - Suggest: `Ihr { -brand-product-name }-Profil kann nicht geladen werden.`
    - en-US 'Your { -brand-product-name } profile' means the user's Firefox profile. 'Ihr Profil "Firefox"' reads as a profile named 'Firefox'. Sibling strings use '{ -brand-product-name }-Profil'.

### C. Grammar, agreement & spelling

- `containers-delete-alert-history-checkbox` — `browser/browser/preferences/preferences.ftl` — The singular variant attaches the number to "Seite" with a hyphen, so it displays as "(1-Seite)" instead of "(1 Seite)".
    - Current: `({ $pageCount }-Seite)`
    - Source: `{$pageCount ->} [one] Also delete browsing history from this container ({ $pageCount } page) [other] Also delete browsing history from this container ({ $pageCount } pages)`
    - Suggest: `({ $pageCount } Seite)`
    - The en-US says "(1 page)". In German that is "1 Seite". The hyphenated compound "1-Seite" is ungrammatical here and does not match the plural variant "({ $pageCount } Seiten)".
- `accessibility-badges-label` — `devtools/client/accessibility.ftl` — The compound is missing its linking "s".
    - Current: `Barrierefreiheit-Überprüfungen`
    - Source: `Accessibility checks`
    - Suggest: `Barrierefreiheits-Überprüfungen`
    - German compounds with "-heit" need a linking "s". The same file already does this correctly in "Barrierefreiheitsbaum" and "Barrierefreiheitslogo".
- `accessibility-simulation-contrast-loss` — `devtools/client/accessibility.ftl` — The menu item starts with a lowercase letter.
    - Current: `verringerter Kontrast`
    - Source: `Contrast loss`
    - Suggest: `Verringerter Kontrast`
    - This is a menu item on its own, so its first word should be capitalized. All the other simulation items are capitalized ("Keine", "Protanopie…").
- `csp-report-only-generic-violation` — `dom/dom/csp.ftl` — Modal 'würden' is combined with participle 'blockiert' instead of infinitive.
    - Current: `würden das Laden einer Ressource ({ $effectiveDirective }) auf { $source } blockiert`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block the loading of a resource ({ $effectiveDirective }) at { $source } because it violates the following directive: “{ $directive }”`
    - Suggest: `würden das Laden einer Ressource ({ $effectiveDirective }) auf { $source } blockieren`
    - 'würden' requires the infinitive 'blockieren'.
- `csp-report-only-script-violation` — `dom/dom/csp.ftl` — Pronoun 'er' does not agree with neuter 'Script'.
    - Current: `da er gegen`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `da es gegen`
    - 'das Script' is neuter; the non-report-only variant correctly uses 'es'.
- `csp-report-only-worker-violation` — `dom/dom/csp.ftl` — Pronoun 'er' does not agree with neuter 'Worker-Script'.
    - Current: `da er gegen`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a worker script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `da es gegen`
    - 'das Worker-Script' is neuter.
- `csp-strict-dynamic-without-hash-or-nonce` — `dom/dom/csp.ftl` — 'ohne' takes the accusative, not the dative/genitive.
    - Current: `ohne gültiger Nonce`
    - Source: `Content-Security-Policy: Keyword ‘strict-dynamic’ within “{ $directive }” with no valid nonce or hash might block all scripts from loading`
    - Suggest: `ohne gültige Nonce`
    - German preposition 'ohne' governs the accusative: 'ohne gültige Nonce'.
- `dom-deprecated-sync-xml-http-request` — `dom/dom/deprecations.ftl` — The plural subject "Synchrone XMLHttpRequests" doesn't agree with the singular verb "sollte" or the singular pronoun "es".
    - Current: `Synchrone XMLHttpRequests am Haupt-Thread sollte`
    - Source: `Synchronous XMLHttpRequest on the main thread is deprecated because of its detrimental effects to the end user’s experience. For more help { $url }`
    - Suggest: `Synchroner XMLHttpRequest am Haupt-Thread sollte`
    - The en-US subject is singular ("Synchronous XMLHttpRequest ... is deprecated"). The German makes the subject plural but keeps the verb "sollte" and the pronoun "es" singular, so the subject and verb don't agree. A singular subject fixes both.
- `html-parser-error-lt-gt` — `dom/dom/htmlparser.ftl` — Spelling error: "gechriebenes" should be "geschriebenes".
    - Current: `gechriebenes`
    - Source: `Saw “<>”. Probable causes: Unescaped “<” (escape as “&lt;”) or mistyped start tag.`
    - Suggest: `geschriebenes`
    - The "s" in "geschriebenes" is missing.
- `html-parser-error-ncr-out-of-range` — `dom/dom/htmlparser.ftl` — The noun after the hyphen in this compound should be capitalized.
    - Current: `Unicode-bereichs`
    - Source: `Character reference outside the permissible Unicode range.`
    - Suggest: `Unicode-Bereichs`
    - In German hyphenated compounds, a noun after the hyphen keeps its capital letter.
- `html-parser-error-not-semicolon-terminated` — `dom/dom/htmlparser.ftl` — Wrong gender: the adjective should be feminine to match "Zeichenreferenz".
    - Current: `Benanntes Zeichenreferenz`
    - Source: `Named character reference was not terminated by a semicolon. (Or “&” should have been escaped as “&amp;”.)`
    - Suggest: `Benannte Zeichenreferenz`
    - "Referenz" is feminine, so the adjective must be "Benannte".
- `html-parser-error-self-closing` — `dom/dom/htmlparser.ftl` — Typo "Ayntax" instead of "Syntax".
    - Current: `Selbstschließende Ayntax`
    - Source: `Self-closing syntax (“/>”) used on a non-void HTML element. Ignoring the slash and treating as a start tag.`
    - Suggest: `Selbstschließende Syntax`
    - The source says 'Self-closing syntax'; "Ayntax" is a misspelling.
- `html-parser-error-table-seen-while-table-open` — `dom/dom/htmlparser.ftl` — Two typos: "dir" for "die" and "verherige" for "vorherige".
    - Current: `dir verherige`
    - Source: `Start tag for “table” seen but the previous “table” is still open.`
    - Suggest: `die vorherige`
    - The source says 'the previous "table"'; the correct German is "die vorherige".
- `html-parser-error-unescaped-ampersand-interpreted-as-character-reference` — `dom/dom/htmlparser.ftl` — Spelling error: "Zechenkette" should be "Zeichenkette".
    - Current: `Zechenkette`
    - Source: `The string following “&” was interpreted as a character reference. (“&” probably should have been escaped as “&amp;”.)`
    - Suggest: `Zeichenkette`
    - Typo for "Zeichenkette" (string).
- `html-parser-error-unescaped-ampersand-interpreted-as-character-reference` — `dom/dom/htmlparser.ftl` — Wrong verb construction: "hätte … kodiert worden sein" is ungrammatical.
    - Current: `hätte wahrscheinlich als “&amp;” kodiert worden sein`
    - Source: `The string following “&” was interpreted as a character reference. (“&” probably should have been escaped as “&amp;”.)`
    - Suggest: `hätte wahrscheinlich als “&amp;” kodiert werden sollen`
    - The source means "should probably have been escaped". The correct German form is "hätte … kodiert werden sollen", the same form the neighbouring string uses.

### D. Terminology, register & consistency

- `helpus-referrals2` — `browser/browser/aboutDialog.ftl` — "share Firefox" is rendered as "Teilen Sie Firefox" here but as "Firefox empfehlen" in all other referral strings of this batch.
    - Current: `Teilen Sie { -brand-product-name }`
    - Source: `Want to help? <label data-l10n-name="helpus-donateLink">Make a donation</label>, <label data-l10n-name="helpus-shareFirefoxLink">share { -brand-product-name }</label>, or <label data-l10n-name="helpus-getInvolvedLink">g…`
    - Suggest: `empfehlen Sie { -brand-product-name }`
    - The developer comments for the parallel referral strings state that "Share" means recommending/referring the browser; the de tree consistently uses "empfehlen", so "Teilen" (file sharing sense) is inconsistent and misleading.
- `smartwindow-tasks-form-error-invalid-url` — `browser/browser/aiWindow.ftl` — This error message uses informal "du", but the locale's convention is formal "Sie".
    - Current: `Gib eine gültige URL ein.`
    - Source: `Enter a valid URL.`
    - Suggest: `Geben Sie eine gültige URL ein.`
    - The de locale uses formal address (4235 formal vs 12 informal), and the other error messages in the same form use "Geben Sie …".

### E. Typography, punctuation & spacing

- `helpus-referrals2` — `browser/browser/aboutDialog.ftl` — Superfluous comma before "oder" in the enumeration.
    - Current: `Teilen Sie { -brand-product-name }</label>, oder`
    - Source: `Want to help? <label data-l10n-name="helpus-donateLink">Make a donation</label>, <label data-l10n-name="helpus-shareFirefoxLink">share { -brand-product-name }</label>, or <label data-l10n-name="helpus-getInvolvedLink">g…`
    - Suggest: `Teilen Sie { -brand-product-name }</label> oder`
    - German does not use a comma before "oder" joining the last item of a simple enumeration; the comma is a direct carry-over of the English serial comma.
- `csp-ignoring-sources-for-directive` — `dom/dom/csp.ftl` — Opening quote before the directive name is missing.
    - Current: `Direktive { $directive }'`
    - Source: `Content-Security-Policy: Ignoring srcs for directive ‘{ $directive }’`
    - Suggest: `Direktive '{ $directive }'`
    - Only a closing quote is present; the source quotes the directive on both sides.
- `html-parser-error-ncr-in-c1-range` — `dom/dom/htmlparser.ftl` — Double space between two words of the message text.
    - Current: `Zeichenreferenz  wird`
    - Source: `A numeric character reference expanded to the C1 controls range.`
    - Suggest: `Zeichenreferenz wird`
    - There is an extra space between two words in the text users read.
- `profile-selection-list-item` — `toolkit/toolkit/global/profileSelection.ftl` — A hyphen is used as the separator dash instead of an en dash.
    - Current: `" - Pfad:`
    - Source: `tooltiptext: Profile: ‘{ $name }’ — Path: ‘{ $path }’`
    - Suggest: `" – Pfad:`
    - The source uses a dash as the separator, and the locale convention for dashes is the en dash.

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

### Closed by the fixer (17)

- `SecureUpgradeRequest` — `dom/chrome/security/security.properties` — auto-suggest (2026-11-09, string 428f73ae): unreliable finding: An insecure (http) request being upgraded is accurately described as unencrypted; the change is a matter of preference.
- `about-logging-preset-vpn-description` — `toolkit/toolkit/about/aboutLogging.ftl` — auto-suggest (2026-11-09, string f3e49c3c): unreliable finding: The formal imperative is a grammatical, acceptable rendering; the claimed sibling inconsistency cannot be verified and the change would be stylistic.
- `about-pdf-feature-organize-description` — `toolkit/toolkit/about/aboutPDF.ftl` — auto-suggest (2026-11-09, string c6a50e2d): unreliable finding: "Seiten sortieren" is commonly used in German PDF tools for rearranging pages; the meaning is not materially changed.
- `certificate-viewer-title` — `toolkit/toolkit/about/certviewer.ftl` — auto-suggest (2026-12-14, string b7ad16e5): unreliable finding: "Titel" is the usual German label for the X.509 title attribute in certificate viewers; changing it to "Position" is a preference, not a correction.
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

### Fixed to date (105)

- `policy-ExtensionInstallAllowlist` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-21
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-21
- `tabbrowser-manager-current-window-tab-group-expanded` — `browser/browser/tabbrowser.ftl` — fixed 2026-12-21
- `animation-inspector-css-animation-name` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-21
- `animation-inspector-css-transition-name` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-21
- `animation-inspector-no-animation` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-21
- `animation-inspector-no-animation` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-21
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-21
- `memory-census-display-type` — `devtools/client/memory.ftl` — fixed 2026-12-21
- `memory-snapshot-state-saving-census` — `devtools/client/memory.ftl` — fixed 2026-12-21
- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — fixed 2026-12-21
- `memory-tree-item-view-individuals-button` — `devtools/client/memory.ftl` — fixed 2026-12-21
- `network-request-list-copy-as-curl` — `devtools/client/netmonitor.ftl` — fixed 2026-12-21
- `network-request-list-copy-as-curl-posix` — `devtools/client/netmonitor.ftl` — fixed 2026-12-21
- `network-request-list-copy-as-curl-windows` — `devtools/client/netmonitor.ftl` — fixed 2026-12-21
- `network-request-list-open-in-debugger` — `devtools/client/netmonitor.ftl` — fixed 2026-12-21
- `network-request-list-start-performance-analysis` — `devtools/client/netmonitor.ftl` — fixed 2026-12-21
- `SpeculationRulesPrefetchDocumentBytesExceeded` — `dom/chrome/dom/dom.properties` — fixed 2026-12-21
- `dom-connection-failure` — `dom/dom/dom.ftl` — fixed 2026-12-21
- `about-processes-tab-estimate-tooltip` — `toolkit/toolkit/about/aboutProcesses.ftl` — fixed 2026-12-21
- `notification-disable-when-closed` — `toolkit/toolkit/global/alert.ftl` — fixed 2026-12-21
- `neterror-short-desc-csp-blocked` — `toolkit/toolkit/neterror/netError.ftl` — fixed 2026-12-21
- `psmerr-mitm-detected` — `toolkit/toolkit/neterror/nsserrors.ftl` — fixed 2026-12-21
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
