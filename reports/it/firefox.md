# Firefox l10n QA — it

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `5a97c93e7c1b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3a1edb37dd02` |
| **Previous run** | 2026-12-14 @ `292f03ca723b` |
| **Mode** | incremental |
| **Strings reviewed this run** | 808 of 19,262 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for it: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md) · [Mozilla accounts](mozilla_accounts.md)

---

## Changes in this run

### 🆕 New findings (19)

- `csp-upgrade-insecure-request` — `dom/dom/csp.ftl` — The translation says the scheme is used in place of the URL, but the source says the request at the URL is upgraded to use the scheme.
    - Current: `Aggiornamento richiesta non sicura utilizzando “{ $scheme }” al posto di “{ $url }”`
    - Source: `Content-Security-Policy: Upgrading insecure request ‘{ $url }’ to use ‘{ $scheme }’`
    - Suggest: `Aggiornamento della richiesta non sicura “{ $url }” per utilizzare “{ $scheme }”`
    - In en-US, '{ $url }' is the request being upgraded and '{ $scheme }' (e.g. https) is the scheme it switches to. The Italian makes the scheme a replacement for the whole URL, which is not what happens.
- `csp-ignoring-invalid-report-group` — `dom/dom/csp.ftl` — The closing quote after report-to is an opening curly quote (“) instead of a closing one (”).
    - Current: `“report-to“`
    - Source: `Content-Security-Policy: Ignoring report-to directive group ‘{ $group }’ with invalid token ‘{ $character }’.`
    - Suggest: `“report-to”`
    - The locale uses curly double quotes, opened with “ and closed with ”. Here the quote is closed with “. The en-US doesn't have this problem, since it uses single quotes in this string.
- `csp-hostname-might-be-keyword` — `dom/dom/csp.ftl` — The phrase meant to say "wrapped in single quotes" comes out as "con il simbolo del primo come delimitatore", which makes no sense.
    - Current: `con il simbolo del primo come delimitatore`
    - Source: `Content-Security-Policy: Interpreting { $hostname } as a hostname, not a keyword. If you intended this to be a keyword, use ‘{ $keyword }’ (wrapped in single quotes).`
    - Suggest: `racchiuso tra apici singoli`
    - The en-US says to use the keyword "wrapped in single quotes". The Italian talks about "the symbol of the first" as delimiter, so a developer cannot tell that single quotes are needed.
- `dom-deprecated-testing-method` — `dom/dom/deprecations.ftl` — The method is called an interface.
    - Current: `è un’interfaccia utilizzata solo a scopo di test`
    - Source: `TestingDeprecatedInterface.deprecatedMethod() is a testing-only method and this is its testing deprecation message.`
    - Suggest: `è un metodo utilizzato solo a scopo di test`
    - The source says "is a testing-only method". The translation says "interface", copied from the interface string.
- `dom-deprecated-testing-attribute` — `dom/dom/deprecations.ftl` — The attribute is called an interface.
    - Current: `è un’interfaccia utilizzata solo a scopo di test`
    - Source: `TestingDeprecatedInterface.deprecatedAttribute is a testing-only attribute and this is its testing deprecation message.`
    - Suggest: `è un attributo utilizzato solo a scopo di test`
    - The source says "is a testing-only attribute". The translation says "interface", copied from the interface string.
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — The singular verb makes the document the subject, so it reads as elements the document contains, not elements that contain the document.
    - Current: `degli elementi che contiene il documento`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `degli elementi che contengono il documento`
    - The source says "the document’s containing elements", meaning the elements that contain the document. Because "contiene" is singular, its subject has to be "il documento", which gives the opposite relationship.
- `html-parser-encoding-meta-user-defined` — `dom/dom/htmlparser.ftl` — The past participle doesn't agree with its feminine subject "La richiesta".
    - Current: `La richiesta è stato interpretata`
    - Source: `A meta tag was used to declare the character encoding as x-user-defined. This was interpreted as a windows-1252 declaration instead for compatibility with intentionally mis-encoded legacy fonts. This site should migrate…`
    - Suggest: `La richiesta è stata interpretata`
    - "richiesta" is feminine, so the auxiliary participle must be "stata", not "stato". As written, the phrase mixes masculine and feminine forms.
- `html-parser-error-not-semicolon-terminated` — `dom/dom/htmlparser.ftl` — The message ends with a stray comma instead of a period.
    - Current: `al posto di “&”),`
    - Source: `Named character reference was not terminated by a semicolon. (Or “&” should have been escaped as “&amp;”.)`
    - Suggest: `al posto di “&”).`
    - This is a complete sentence and the en-US closes it with a period. The Italian ends with a comma after the closing parenthesis, which is clearly a typing slip, not a style choice.
- `layout-compositor-animation-warning-opacity-frame-inactive` — `dom/dom/layout.ftl` — The Italian names the failed animation as “transform”, but this warning is about an opacity animation.
    - Current: `Impossibile eseguire l’animazione di “transform” sul programma di composizione`
    - Source: `Animation cannot be run on the compositor because the frame was not marked active for ‘opacity’ animation`
    - Suggest: `Impossibile eseguire l’animazione sul programma di composizione`
    - The en-US says only “Animation cannot be run…” and then says it is not marked active for ‘opacity’ animation. Saying “transform” looks like it was copied from the transform version of this string, and it tells the developer the wrong animation type.
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — The English word “format” was left at the end, so “formato” and “format” both appear.
    - Current: `“x1, y1, x2, y2 …” format.`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `“x1, y1, x2, y2 …”.`
    - The sentence already says “non è nel formato”. The trailing English “format” is a leftover from the source and makes the Italian ungrammatical.
- `css-keyframes-bad-name` — `dom/dom/layout.ftl` — The CSS at-rule name is changed from @keyframes to @keyframe.
    - Current: `@keyframe`
    - Source: `Expected identifier for name of @keyframes rule.`
    - Suggest: `@keyframes`
    - The en-US names the CSS at-rule @keyframes. It's a code identifier, so it has to stay exactly as written. The target drops the final 's', which names an at-rule that doesn't exist.
- `css-class-selector-not-identifier` — `dom/dom/layout.ftl` — The comma before "invece" is missing, unlike every parallel error message.
    - Current: `selettore di classe invece`
    - Source: `Expected identifier for class selector but found ‘{ $snippet }’.`
    - Suggest: `selettore di classe, invece`
    - All the other "Previsto…, invece è stato rilevato…" strings in the same file put a comma before "invece". This one has no comma, so the two clauses run together.
- `css-unknown-at-rule` — `dom/dom/layout.ftl` — The sentence starts with a lowercase letter.
    - Current: `at-rule non riconosciuto`
    - Source: `Unrecognized at-rule or error parsing at-rule ‘{ $snippet }’.`
    - Suggest: `At-rule non riconosciuto`
    - The en-US starts with a capital letter and so do all the sibling error messages. "at-rule" is a descriptive term, not a code keyword that must keep its case.
- `accessibility-simulation-deuteranopia` — `devtools/client/accessibility.ftl` — The colour word "green" was left in English inside the Italian label.
    - Current: `cecità green`
    - Source: `Deuteranopia (no green)`
    - Suggest: `cecità verde`
    - The en-US "no green" should be rendered in Italian, the same way the sibling strings use "cecità rosso" and "cecità blu". "green" is an untranslated English word, not a brand or a keyword.
- `profile-selection-list-item` — `toolkit/toolkit/global/profileSelection.ftl` — En dash used as separator where the source and the locale convention use an em dash.
    - Current: `” – Percorso`
    - Source: `tooltiptext: Profile: ‘{ $name }’ — Path: ‘{ $path }’`
    - Suggest: `” — Percorso`
    - The en-US source uses an em dash (—) between the profile name and path, and the locale's established dash convention is em dash; the translation uses an en dash (–).
- `about-studies-list-no-studies` — `toolkit/toolkit/about/aboutStudies.ftl` — Wrong form of the determiner before a word starting with s + consonant: it should be “alcuno studio”, not “alcun studio”.
    - Current: `alcun studio`
    - Source: `You have not participated in any studies.`
    - Suggest: `alcuno studio`
    - In Italian, “alcuno” only drops to “alcun” where the article would be “un”. Before s + consonant the article is “uno” (“uno studio”), so the correct form is “alcuno studio”.
- `snapshot.state.saving-census.full` — `devtools/client/memory.properties` — "Generating" is translated as "Registrazione" (recording/saving), not "Generazione".
    - Current: `Registrazione rapporto aggregato…`
    - Source: `Generating aggregate report…`
    - Suggest: `Generazione rapporto aggregato…`
    - The en-US "Generating aggregate report…" describes building the report. The same source string in memory.ftl is correctly rendered "Generazione rapporto aggregato…".
- `site-permissions-name-persist-data-on-shutdown` — `browser/browser/sitePermissions.ftl` — This permission name uses the imperative "Conserva", but every other permission name in the list uses the infinitive.
    - Current: `Conserva i dati dei siti alla chiusura`
    - Source: `Keep site data when closing`
    - Suggest: `Conservare i dati dei siti alla chiusura`
    - Other permission names in this list use the infinitive (Accedere, Salvare, Aprire, Installare). The imperative breaks the pattern.
- `site-permissions-name-register-protocol-handler` — `browser/browser/sitePermissions.ftl` — This permission name uses the imperative "Chiedi", but every other permission name in the list uses the infinitive.
    - Current: `Chiedi se aprire i link alle app`
    - Source: `Ask to open app links`
    - Suggest: `Chiedere se aprire i link alle app`
    - The comment describes something the site may do ("the site may ask to open app links"), and other permission names use the infinitive. The imperative reads as an instruction to the user.

### ✅ Fixed since the last run (5)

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
| Files | 376 |
| Strings | 19,262 |
| Missing strings | 1 |
| Obsolete strings | 37 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 11 |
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

**1 strings** are not translated yet, concentrated in:

- `browser/browser/sidebar.ftl` — 1

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Files with no en-US counterpart

- `browser/branding/enterprise/brand.ftl`
- `browser/branding/enterprise/brand.properties`
- `browser/browser/customWidgets.ftl`
- `browser/browser/enterprise/enterprise-policies-descriptions.ftl`
- `browser/browser/enterprise/enterprise.ftl`
- `browser/browser/enterprise/felt.ftl`
- `browser/chrome/overrides/enterprise.properties`
- `dom/chrome/enterprise.properties`
- `toolkit/crashreporter/crashreporter-enterprise.ftl`
- `toolkit/toolkit/enterprise/enterprise.ftl`
- `toolkit/toolkit/enterprise/felt.ftl`

_286 strings. These files exist in the locale tree but not in the en-US reference — they are maintained elsewhere. The model review is a comparison against en-US, so it skips them entirely; only the checks that need no reference ran. Nothing reported from these files means nothing was looked for, not that they are clean._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 1285, `straight-double` 25 | **curly-double** |
| apostrophe | `typographic` 2154, `straight` 12 | **typographic** |
| ellipsis | `char` 474 | **char** |
| dash | `em` 59, `en` 20 | _mixed_ |
| nbsp | `total` 15, `before-punctuation` 4, `space-before-punctuation` 6 | _mixed_ |
| register | `informal` 776, `formal` 73 | **informal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (19)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 9 |
| 3 | Degraded language (grammar, spelling, terminology) | 5 |
| 4 | Cosmetic (typography, spacing) | 5 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

- `accessibility-simulation-deuteranopia` — `devtools/client/accessibility.ftl` — The colour word "green" was left in English inside the Italian label.
    - Current: `cecità green`
    - Source: `Deuteranopia (no green)`
    - Suggest: `cecità verde`
    - The en-US "no green" should be rendered in Italian, the same way the sibling strings use "cecità rosso" and "cecità blu". "green" is an untranslated English word, not a brand or a keyword.
- `snapshot.state.saving-census.full` — `devtools/client/memory.properties` — "Generating" is translated as "Registrazione" (recording/saving), not "Generazione".
    - Current: `Registrazione rapporto aggregato…`
    - Source: `Generating aggregate report…`
    - Suggest: `Generazione rapporto aggregato…`
    - The en-US "Generating aggregate report…" describes building the report. The same source string in memory.ftl is correctly rendered "Generazione rapporto aggregato…".
- `csp-hostname-might-be-keyword` — `dom/dom/csp.ftl` — The phrase meant to say "wrapped in single quotes" comes out as "con il simbolo del primo come delimitatore", which makes no sense.
    - Current: `con il simbolo del primo come delimitatore`
    - Source: `Content-Security-Policy: Interpreting { $hostname } as a hostname, not a keyword. If you intended this to be a keyword, use ‘{ $keyword }’ (wrapped in single quotes).`
    - Suggest: `racchiuso tra apici singoli`
    - The en-US says to use the keyword "wrapped in single quotes". The Italian talks about "the symbol of the first" as delimiter, so a developer cannot tell that single quotes are needed.
- `csp-upgrade-insecure-request` — `dom/dom/csp.ftl` — The translation says the scheme is used in place of the URL, but the source says the request at the URL is upgraded to use the scheme.
    - Current: `Aggiornamento richiesta non sicura utilizzando “{ $scheme }” al posto di “{ $url }”`
    - Source: `Content-Security-Policy: Upgrading insecure request ‘{ $url }’ to use ‘{ $scheme }’`
    - Suggest: `Aggiornamento della richiesta non sicura “{ $url }” per utilizzare “{ $scheme }”`
    - In en-US, '{ $url }' is the request being upgraded and '{ $scheme }' (e.g. https) is the scheme it switches to. The Italian makes the scheme a replacement for the whole URL, which is not what happens.
- `dom-deprecated-testing-attribute` — `dom/dom/deprecations.ftl` — The attribute is called an interface.
    - Current: `è un’interfaccia utilizzata solo a scopo di test`
    - Source: `TestingDeprecatedInterface.deprecatedAttribute is a testing-only attribute and this is its testing deprecation message.`
    - Suggest: `è un attributo utilizzato solo a scopo di test`
    - The source says "is a testing-only attribute". The translation says "interface", copied from the interface string.
- `dom-deprecated-testing-method` — `dom/dom/deprecations.ftl` — The method is called an interface.
    - Current: `è un’interfaccia utilizzata solo a scopo di test`
    - Source: `TestingDeprecatedInterface.deprecatedMethod() is a testing-only method and this is its testing deprecation message.`
    - Suggest: `è un metodo utilizzato solo a scopo di test`
    - The source says "is a testing-only method". The translation says "interface", copied from the interface string.
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — The singular verb makes the document the subject, so it reads as elements the document contains, not elements that contain the document.
    - Current: `degli elementi che contiene il documento`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `degli elementi che contengono il documento`
    - The source says "the document’s containing elements", meaning the elements that contain the document. Because "contiene" is singular, its subject has to be "il documento", which gives the opposite relationship.
- `css-keyframes-bad-name` — `dom/dom/layout.ftl` — The CSS at-rule name is changed from @keyframes to @keyframe.
    - Current: `@keyframe`
    - Source: `Expected identifier for name of @keyframes rule.`
    - Suggest: `@keyframes`
    - The en-US names the CSS at-rule @keyframes. It's a code identifier, so it has to stay exactly as written. The target drops the final 's', which names an at-rule that doesn't exist.
- `layout-compositor-animation-warning-opacity-frame-inactive` — `dom/dom/layout.ftl` — The Italian names the failed animation as “transform”, but this warning is about an opacity animation.
    - Current: `Impossibile eseguire l’animazione di “transform” sul programma di composizione`
    - Source: `Animation cannot be run on the compositor because the frame was not marked active for ‘opacity’ animation`
    - Suggest: `Impossibile eseguire l’animazione sul programma di composizione`
    - The en-US says only “Animation cannot be run…” and then says it is not marked active for ‘opacity’ animation. Saying “transform” looks like it was copied from the transform version of this string, and it tells the developer the wrong animation type.

### C. Grammar, agreement & spelling

- `html-parser-encoding-meta-user-defined` — `dom/dom/htmlparser.ftl` — The past participle doesn't agree with its feminine subject "La richiesta".
    - Current: `La richiesta è stato interpretata`
    - Source: `A meta tag was used to declare the character encoding as x-user-defined. This was interpreted as a windows-1252 declaration instead for compatibility with intentionally mis-encoded legacy fonts. This site should migrate…`
    - Suggest: `La richiesta è stata interpretata`
    - "richiesta" is feminine, so the auxiliary participle must be "stata", not "stato". As written, the phrase mixes masculine and feminine forms.
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — The English word “format” was left at the end, so “formato” and “format” both appear.
    - Current: `“x1, y1, x2, y2 …” format.`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `“x1, y1, x2, y2 …”.`
    - The sentence already says “non è nel formato”. The trailing English “format” is a leftover from the source and makes the Italian ungrammatical.
- `about-studies-list-no-studies` — `toolkit/toolkit/about/aboutStudies.ftl` — Wrong form of the determiner before a word starting with s + consonant: it should be “alcuno studio”, not “alcun studio”.
    - Current: `alcun studio`
    - Source: `You have not participated in any studies.`
    - Suggest: `alcuno studio`
    - In Italian, “alcuno” only drops to “alcun” where the article would be “un”. Before s + consonant the article is “uno” (“uno studio”), so the correct form is “alcuno studio”.

### D. Terminology, register & consistency

- `site-permissions-name-persist-data-on-shutdown` — `browser/browser/sitePermissions.ftl` — This permission name uses the imperative "Conserva", but every other permission name in the list uses the infinitive.
    - Current: `Conserva i dati dei siti alla chiusura`
    - Source: `Keep site data when closing`
    - Suggest: `Conservare i dati dei siti alla chiusura`
    - Other permission names in this list use the infinitive (Accedere, Salvare, Aprire, Installare). The imperative breaks the pattern.
- `site-permissions-name-register-protocol-handler` — `browser/browser/sitePermissions.ftl` — This permission name uses the imperative "Chiedi", but every other permission name in the list uses the infinitive.
    - Current: `Chiedi se aprire i link alle app`
    - Source: `Ask to open app links`
    - Suggest: `Chiedere se aprire i link alle app`
    - The comment describes something the site may do ("the site may ask to open app links"), and other permission names use the infinitive. The imperative reads as an instruction to the user.

### E. Typography, punctuation & spacing

- `csp-ignoring-invalid-report-group` — `dom/dom/csp.ftl` — The closing quote after report-to is an opening curly quote (“) instead of a closing one (”).
    - Current: `“report-to“`
    - Source: `Content-Security-Policy: Ignoring report-to directive group ‘{ $group }’ with invalid token ‘{ $character }’.`
    - Suggest: `“report-to”`
    - The locale uses curly double quotes, opened with “ and closed with ”. Here the quote is closed with “. The en-US doesn't have this problem, since it uses single quotes in this string.
- `html-parser-error-not-semicolon-terminated` — `dom/dom/htmlparser.ftl` — The message ends with a stray comma instead of a period.
    - Current: `al posto di “&”),`
    - Source: `Named character reference was not terminated by a semicolon. (Or “&” should have been escaped as “&amp;”.)`
    - Suggest: `al posto di “&”).`
    - This is a complete sentence and the en-US closes it with a period. The Italian ends with a comma after the closing parenthesis, which is clearly a typing slip, not a style choice.
- `css-class-selector-not-identifier` — `dom/dom/layout.ftl` — The comma before "invece" is missing, unlike every parallel error message.
    - Current: `selettore di classe invece`
    - Source: `Expected identifier for class selector but found ‘{ $snippet }’.`
    - Suggest: `selettore di classe, invece`
    - All the other "Previsto…, invece è stato rilevato…" strings in the same file put a comma before "invece". This one has no comma, so the two clauses run together.
- `css-unknown-at-rule` — `dom/dom/layout.ftl` — The sentence starts with a lowercase letter.
    - Current: `at-rule non riconosciuto`
    - Source: `Unrecognized at-rule or error parsing at-rule ‘{ $snippet }’.`
    - Suggest: `At-rule non riconosciuto`
    - The en-US starts with a capital letter and so do all the sibling error messages. "at-rule" is a descriptive term, not a code keyword that must keep its case.
- `profile-selection-list-item` — `toolkit/toolkit/global/profileSelection.ftl` — En dash used as separator where the source and the locale convention use an em dash.
    - Current: `” – Percorso`
    - Source: `tooltiptext: Profile: ‘{ $name }’ — Path: ‘{ $path }’`
    - Suggest: `” — Percorso`
    - The en-US source uses an em dash (—) between the profile name and path, and the locale's established dash convention is em dash; the translation uses an en dash (–).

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

### Fixed to date (104)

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
