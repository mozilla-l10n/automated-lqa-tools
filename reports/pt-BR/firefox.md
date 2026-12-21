# Firefox l10n QA — pt-BR

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `5a97c93e7c1b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3a1edb37dd02` |
| **Previous run** | 2026-12-14 @ `292f03ca723b` |
| **Mode** | incremental |
| **Strings reviewed this run** | 803 of 18,875 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for pt-BR: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (31)

- `csp-report-uri-not-http` — `dom/dom/csp.ftl` — The verb "ser" is missing after "deve", which makes the sentence ungrammatical.
    - Current: `deve uma URI HTTP ou HTTPS`
    - Source: `Content-Security-Policy: The report URI ({ $uri }) should be an HTTP or HTTPS URI.`
    - Suggest: `deve ser uma URI HTTP ou HTTPS`
    - "should be an HTTP or HTTPS URI" needs "deve ser"; "deve uma URI" means "owes a URI" or is just broken.
- `csp-unsupported-directive` — `dom/dom/csp.ftl` — "Directiva" is the European Portuguese spelling, not pt-BR.
    - Current: `Directiva não suportada`
    - Source: `Content-Security-Policy: Not supporting directive ‘{ $directive }’. Directive and values will be ignored.`
    - Suggest: `Diretiva não suportada`
    - pt-BR spells it "diretiva", and the same string and the rest of the file already use that spelling.
- `csp-report-only-trusted-types-policy-violation` — `dom/dom/csp.ftl` — There is a double space between "Trusted Types" and "porque" in the displayed text.
    - Current: `Trusted Types  porque`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block creating a Trusted Types policy because it violates the following directive: “{ $directive }“`
    - Suggest: `Trusted Types porque`
    - The extra space shows up in the message users read; the matching non-Report-Only string has a single space.
- `csp-ignored-because-of-directive` — `dom/dom/csp.ftl` — "directiva" is the European Portuguese spelling; pt-BR uses "diretiva".
    - Current: `directiva`
    - Source: `Content-Security-Policy: Ignoring ‘{ $ignored }’ because of ‘{ $directive }’ directive.`
    - Suggest: `diretiva`
    - pt-BR spelling is "diretiva". The other strings in this file already use "diretiva".
- `csp-ignoring-strict-dynamic` — `dom/dom/csp.ftl` — "source" is translated as "código" (code), and "Ignoring" as the imperative "Ignorar".
    - Current: `Ignorar código`
    - Source: `Content-Security-Policy: Ignoring source “{ $source }” (Only supported within script-src).`
    - Suggest: `Ignorando origem`
    - In CSP, "source" means a source expression or origin, not code. Sibling strings render it as "origem" or "fonte" and use "Ignorando" for "Ignoring".
- `dom-deprecated-css-container-rule-single-condition` — `dom/dom/deprecations.ftl` — A space was added inside the code identifier CSSContainerRule.conditions.
    - Current: `CSSContainerRule. conditions`
    - Source: `CSSContainerRule.containerName and CSSContainerRule.containerQuery don’t support multiple conditions. Use CSSContainerRule.conditions instead.`
    - Suggest: `CSSContainerRule.conditions`
    - The en-US names the API property CSSContainerRule.conditions. The added space breaks the identifier that developers need to look up.
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — "Containing elements" is rendered as elements that make up the document rather than elements that contain it.
    - Current: `dos elementos que compõem o documento`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `dos elementos que contêm o documento`
    - The source refers to the document's ancestor container elements (iframes) that must allow fullscreen. "Que compõem" means elements that form the document's content, which misstates the reason for the denial.
- `html-parser-encoding-meta-user-defined` — `dom/dom/htmlparser.ftl` — "legacy fonts" was translated as "fontes legais" (legal or cool fonts) instead of legacy fonts.
    - Current: `fontes legais`
    - Source: `A meta tag was used to declare the character encoding as x-user-defined. This was interpreted as a windows-1252 declaration instead for compatibility with intentionally mis-encoded legacy fonts. This site should migrate…`
    - Suggest: `fontes legadas`
    - Here "legacy" means old or obsolete, but "legais" means legal or cool in pt-BR. That is a false-friend mistranslation.
- `html-parser-error-lt-slash-gt` — `dom/dom/htmlparser.ftl` — The adjective does not agree with the feminine noun "tag".
    - Current: `tag de fechamento incorreto`
    - Source: `Saw “</>”. Probable causes: Unescaped “<” (escape as “&lt;”) or mistyped end tag.`
    - Suggest: `tag de fechamento incorreta`
    - "Tag" is feminine in pt-BR ("a tag"), so the adjective has to be "incorreta".
- `dom-fullscreen-denied-moved-document` — `dom/dom/dom.ftl` — The translation says the element moved the document, but the source means the element moved to a different document.
    - Current: `o elemento que requisitou moveu o documento`
    - Source: `Request for fullscreen was denied because requesting element has moved document.`
    - Suggest: `o elemento que requisitou mudou de documento`
    - In the source, "requesting element has moved document" means the element was moved into another document. The pt-BR makes the element the one that moved the document.
- `html-parser-error-ncr-surrogate` — `dom/dom/htmlparser.ftl` — Uses the European Portuguese spelling "carácter" instead of the pt-BR "caractere".
    - Current: `Referência do carácter`
    - Source: `Character reference expands to a surrogate.`
    - Suggest: `Referência a caractere`
    - pt-BR spells it "caractere", and the rest of this file does too (e.g. "Uma referência a caractere numérico").
- `html-parser-error-lt-gt` — `dom/dom/htmlparser.ftl` — Gender agreement error: "tag" is feminine, so the adjective should be "incorreta".
    - Current: `tag de início incorreto`
    - Source: `Saw “<>”. Probable causes: Unescaped “<” (escape as “&lt;”) or mistyped start tag.`
    - Suggest: `tag de início incorreta`
    - Elsewhere the locale treats "tag" as feminine ("a tag anterior fosse fechada"), so the masculine adjective is ungrammatical.
- `html-parser-error-quote-before-attribute-name` — `dom/dom/htmlparser.ftl` — Number agreement error: "aspas" is plural, so the participle should be "Encontradas".
    - Current: `Encontrada aspas`
    - Source: `Saw a quote when expecting an attribute name. Probable cause: “=” missing immediately before.`
    - Suggest: `Encontradas aspas`
    - "aspas" is a feminine plural noun, so the participle must agree in number.
- `html-parser-error-quote-in-attribute-name` — `dom/dom/htmlparser.ftl` — Number agreement error: singular article "da" used with the plural "aspas".
    - Current: `falta da aspas correspondente`
    - Source: `Quote in attribute name. Probable cause: Matching quote missing somewhere earlier.`
    - Suggest: `falta das aspas correspondentes`
    - "aspas" is plural, so both the article and the adjective must be plural as well.
- `html-parser-error-bad-start-tag-in-noscript-in-head` — `dom/dom/htmlparser.ftl` — The adjective "incorreto" does not agree with the feminine noun "tag".
    - Current: `incorreto`
    - Source: `Bad start tag “{ $name }” in “noscript” in “head”.`
    - Suggest: `incorreta`
    - In pt-BR "tag" is feminine. This file uses it that way throughout, e.g. "uma tag de fechamento" and "encontrada". So the adjective describing it must be feminine: "Tag de início … incorreta".
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — The English word "attribute" was left in after the translated "atributo", so the word appears twice.
    - Current: `O atributo “coords” attribute do tag`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `O atributo “coords” do tag`
    - The en-US says 'The “coords” attribute of the…'. The Portuguese already has 'O atributo', so the extra English 'attribute' is a leftover that breaks the sentence.
- `layout-compositor-animation-warning-opacity-frame-inactive` — `dom/dom/layout.ftl` — Straight single quotes are used around 'opacity' where the source and the related strings use curly ones.
    - Current: `'opacity'`
    - Source: `Animation cannot be run on the compositor because the frame was not marked active for ‘opacity’ animation`
    - Suggest: `‘opacity’`
    - The en-US uses ‘opacity’ with typographic quotes. The sibling string for transform keeps ‘transform’ with curly quotes in the translation, but this one does not.
- `layout-compositor-animation-warning-has-current-color` — `dom/dom/layout.ftl` — Straight single quotes are used around 'current-color', while ‘background-color’ in the same sentence has curly ones.
    - Current: `'current-color'`
    - Source: `Animations of ‘background-color’ cannot be run on the compositor with ‘current-color’ keyframe.`
    - Suggest: `‘current-color’`
    - The en-US uses ‘current-color’ with typographic quotes. In the same sentence the translation keeps curly quotes for ‘background-color’, so the two are inconsistent.
- `css-attribute-selector-unexpected-token` — `dom/dom/layout.ftl` — There are two spaces between the colon and the quoted snippet, so users see a double space.
    - Current: `atributo:  ‘`
    - Source: `Unexpected token in attribute selector: ‘{ $snippet }’.`
    - Suggest: `atributo: ‘`
    - The en-US has a single space after the colon, and the extra space shows up in the message text.
- `accessibility-pref-scroll-into-view` — `devtools/client/accessibility.ftl` — "Scroll into view" is translated word for word as "Deslizar dentro da visão" ("slide inside the vision"), which doesn't say that the node is scrolled until it is visible.
    - Current: `Deslizar dentro da visão`
    - Source: `label: Scroll into view title: Automatically scroll selected node into view`
    - Suggest: `Rolar até ficar visível`
    - The checkbox scrolls the selected node into the visible area (per the developer comment). "dentro da visão" is an unidiomatic literal rendering of "into view" that leaves the meaning unclear. The usual phrasing is "rolar até ficar visível". The title attribute has the same problem and should become "Rolar automaticamente até o node selecionado ficar visível".
- `profile-missing-message` — `toolkit/toolkit/global/profileStartup.ftl` — The verbs don't match: the infinitive "existir" is followed by the indicative "está" after "pode".
    - Current: `Ele pode não existir ou está inacessível.`
    - Source: `Your { -brand-product-name } profile cannot be loaded. It may be missing or inaccessible.`
    - Suggest: `Ele pode não existir ou estar inacessível.`
    - The en-US "It may be missing or inaccessible" keeps both conditions under "may". In Portuguese both verbs need to be infinitives governed by "pode".
- `profile-selection-list-item` — `toolkit/toolkit/global/profileSelection.ftl` — The tooltip uses straight single quotes where the locale uses curly double quotes.
    - Current: `Perfil '{ $name }' localizado em: '{ $path }'`
    - Source: `tooltiptext: Profile: ‘{ $name }’ — Path: ‘{ $path }’`
    - Suggest: `Perfil “{ $name }” localizado em: “{ $path }”`
    - The locale's convention is curly double quotes, and the en-US source uses typographic quotes, not straight ones.
- `autocomplete-generated-password-will-be-saved` — `toolkit/toolkit/main-window/autocomplete.ftl` — The translation says the password is saved "with your account of this site" instead of "for this website".
    - Current: `salvará a senha com sua conta deste site.`
    - Source: `{ -brand-shorter-name } will save this password for this website.`
    - Suggest: `salvará esta senha para este site.`
    - The source says Firefox will save this password for this website. The translation adds a "your account" idea and drops "this" password, so it reads awkwardly and the meaning drifts.
- `about-processes-column-memory-resident-tab2` — `toolkit/toolkit/about/aboutProcesses.ftl` — "Share" (a portion) was translated as "compartilhamento" (the act of sharing).
    - Current: `mostram uma estimativa de compartilhamento de memória.`
    - Source: `(value): RAM title: Tabs that run together show an estimated share of their memory.`
    - Suggest: `mostram uma parcela estimada de sua memória.`
    - In the source, "estimated share of their memory" means an approximate portion of memory. The translation says "an estimate of memory sharing", which is a different meaning.
- `about-networking-ssl-tokens-cert-subject` — `toolkit/toolkit/about/aboutNetworking.ftl` — The certificate field "Subject" was translated as "Assunto", which means the subject of an email or topic.
    - Current: `Assunto`
    - Source: `Subject`
    - Suggest: `Titular`
    - In a certificate, Subject is the entity the certificate is issued to. pt-BR certificate UI uses "Titular", not "Assunto".
- `about-networking-ssl-tokens-tokens-size` — `toolkit/toolkit/about/aboutNetworking.ftl` — "Saved" (space saved by compression) was translated as "salvo" (saved as in stored).
    - Current: `% salvo)`
    - Source: `(value): { $compressedLength } B ({ $saved }% saved) title: Tokens: { $tokenLength } B. Encoded: { $decompressedLength } → { $compressedLength } B.`
    - Suggest: `% economizado)`
    - The developer comment says $saved is the percentage of space saved by compression. "Salvo" means stored or saved to disk; the right sense is "economizado".
- `autocomplete-login-from-this-website` — `toolkit/toolkit/main-window/autocomplete.ftl` — This standalone label starts with a lowercase letter.
    - Current: `deste site`
    - Source: `From this website`
    - Suggest: `Deste site`
    - It is shown on its own below a saved login. The source is capitalized, and the other labels in the popup start with a capital letter.
- `pipnss-private-slot-description` — `security/manager/security/pipnss/pipnss.ftl` — Number agreement error: the adjective "privada" is singular but modifies the plural noun "Chaves".
    - Current: `Chaves privada do PSM`
    - Source: `PSM Private Keys`
    - Suggest: `Chaves privadas do PSM`
    - "Private Keys" is plural; in Portuguese the adjective must agree with the noun, giving "Chaves privadas".
- `certificate-viewer-title` — `toolkit/toolkit/about/certviewer.ftl` — Translated as "Título", but this field is a person's job title, which Portuguese calls "Cargo".
    - Current: `Título`
    - Source: `Title`
    - Suggest: `Cargo`
    - The developer comment says this is the title of a person within their organisation (e.g. "Manager"). In pt-BR that is "Cargo"; "Título" means a heading or an academic/honorific title.
- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — Example price keeps a bare dollar sign instead of the Brazilian real, contrary to the developer comment's instruction to use local currency.
    - Current: `por menos de $500`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `por menos de R$ 500`
    - The comment asks localizers to use a local currency and price; "$500" reads as US dollars in pt-BR, where the local symbol is R$.
- `smartwindow-tasks-panel-create-at-limit` — `browser/browser/aiWindow.ftl` — "Pause" is rendered as "Interrompa" (stop), inconsistent with "pausada" used for the same action elsewhere in the feature.
    - Current: `Interrompa ou exclua uma`
    - Source: `(value): Create Task title: You’ve reached the limit of active tasks. Pause or delete one to add another.`
    - Suggest: `Pause ou exclua uma`
    - The comment states paused tasks don't count toward the limit; the rest of the feature uses "pausar/pausada" and "Retomar", so "Interrompa" misleads users about which action frees a slot.

### ✅ Fixed since the last run (1)

- `appmenu-tab-hide-controlled` — `browser/browser/appMenuNotifications.ftl` — "hidden tabs": abas ocultadas (appmenu-tab-hide-controlled) vs abas ocultas (all-tabs-menu-hidden-tabs)
    - Current: `abas ocultadas`
    - Source: `buttonaccesskey: K buttonlabel: Keep Tabs Hidden label: Access Your Hidden Tabs secondarybuttonaccesskey: x secondarybuttonlabel: Disable Extension`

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
| Strings | 18,875 |
| Missing strings | 65 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 6 |
| Text quoting a UI label that no longer matches | 4 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 6 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 3 |

### Completeness

**65 strings** are not translated yet, concentrated in:

- `toolkit/toolkit/about/aboutNetworking.ftl` — 18
- `browser/browser/preferences/preferences.ftl` — 11
- `browser/browser/newtab/newtab.ftl` — 10
- `browser/browser/aiWindow.ftl` — 7
- `browser/browser/policies/policies-descriptions.ftl` — 4
- `dom/dom/layout.ftl` — 3
- `dom/chrome/dom/dom.properties` — 2
- `browser/browser/newtab/onboarding.ftl` — 2
- `dom/dom/deprecations.ftl` — 1
- `dom/chrome/layout/layout_errors.properties` — 1
- `toolkit/toolkit/about/aboutLogging.ftl` — 1
- `toolkit/toolkit/about/aboutProcesses.ftl` — 1

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 838, `curly-single` 176, `straight-double` 30 | **curly-double** |
| apostrophe | `typographic` 193, `straight` 116 | _mixed_ |
| ellipsis | `char` 453 | **char** |
| dash | `em` 59, `en` 1 | **em** |
| nbsp | `total` 10, `narrow` 10, `before-punctuation` 5, `space-before-punctuation` 6 | _mixed_ |
| register | `informal` 1684 | **informal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (538)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 11 |
| 2 | Wrong content (says something other than the English) | 208 |
| 3 | Degraded language (grammar, spelling, terminology) | 302 |
| 4 | Cosmetic (typography, spacing) | 17 |

### A. Functional, markup, variables & plurals

- `xpinstall-prompt-install` — `browser/browser/addonNotifications.ftl` — Access key `C` of `xpinstall-prompt-install` is not present in its label
    - Current: `C`
    - Source: `accesskey: C label: Continue to Installation`
    - Suggest: `F`
    - The label is “Avançar para a instalação”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `firefox-relay-offer-legal-notice` — `browser/browser/browser.ftl` — stray space inside the link text: …Aviso de privacidade </label> → …Aviso de privacidade</label>
    - Source: `By clicking “Use email mask”, you agree to the <label data-l10n-name="tos-url">Terms of Service</label> and <label data-l10n-name="privacy-url">Privacy Notice</label>.`
- `urlbar-trust-icon-trackers-blocked-longform-label` — `browser/browser/browser.ftl` — `urlbar-trust-icon-trackers-blocked-longform-label` has plural variant ['zero'], which pt-BR does not have
    - Current: `{$count ->} [zero] Nenhum rastreador bloqueado [one] { $count } rastreador bloqueado [other] { $count } rastreadores bloqueados`
    - Source: `{$count ->} [one] { $count } tracker blocked [other] { $count } trackers blocked`
    - pt-BR has the categories ['one', 'other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `newtab-privacy-message-milestone-month` — `browser/browser/newtab/newtab.ftl` — `newtab-privacy-message-milestone-month` has plural variant ['zero'], which pt-BR does not have
    - Current: `{$count ->} [zero] Nenhum rastreador bloqueado este mês. Um pequeno passo para privacidade. Um grande passo para sua tranquilidade. [one] { $count } rastreador bloqueado este mês. Um pequeno passo para privacidade. Um g…`
    - Source: `{$count ->} [one] { $count } tracker blocked this month. One small step for privacy. One big step for peace of mind. [other] { $count } trackers blocked this month. One small step for privacy. One big step for peace of…`
    - pt-BR has the categories ['one', 'other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `newtab-privacy-message-milestone-total` — `browser/browser/newtab/newtab.ftl` — `newtab-privacy-message-milestone-total` has plural variant ['zero'], which pt-BR does not have
    - Current: `{$count ->} [zero] Nenhum rastreador bloqueado. Um grande avanço para sua privacidade, sempre sob seu controle. [one] { $count } rastreador bloqueado. Um grande avanço para sua privacidade, sempre sob seu controle. [oth…`
    - Source: `{$count ->} [one] { $count } tracker blocked. That’s major progress towards privacy on your terms. [other] { $count } trackers blocked. That’s major progress towards privacy on your terms.`
    - pt-BR has the categories ['one', 'other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `newtab-privacy-message-milestone-week` — `browser/browser/newtab/newtab.ftl` — `newtab-privacy-message-milestone-week` has plural variant ['zero'], which pt-BR does not have
    - Current: `{$count ->} [zero] Nenhum rastreador bloqueado esta semana. Descubra como o { -brand-short-name } protege sua privacidade [one] { $count } rastreador bloqueado esta semana. Descubra como o { -brand-short-name } protege…`
    - Source: `{$count ->} [one] { $count } tracker blocked this week. See what { -brand-short-name } is keeping out of your way [other] { $count } trackers blocked this week. See what { -brand-short-name } is keeping out of your way`
    - pt-BR has the categories ['one', 'other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `newtab-privacy-message-milestone-year` — `browser/browser/newtab/newtab.ftl` — `newtab-privacy-message-milestone-year` has plural variant ['zero'], which pt-BR does not have
    - Current: `{$count ->} [zero] Nenhum rastreador bloqueado este ano. Um ano marcante na proteção da sua privacidade. [one] { $count } rastreador bloqueado este ano. Um ano marcante na proteção da sua privacidade. [other] { $count }…`
    - Source: `{$count ->} [one] { $count } tracker blocked this year. That’s a powerful year of protecting your privacy. [other] { $count } trackers blocked this year. That’s a powerful year of protecting your privacy.`
    - pt-BR has the categories ['one', 'other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `newtab-widget-lists-completed-list` — `browser/browser/newtab/newtab.ftl` — the parentheses of the en-US format are dropped, leaving a bare number. Current: Tarefas concluídas { $number } → Suggest: Concluídas ({ $number })
    - Current: `Tarefas concluídas { $number }`
    - Source: `Completed ({ $number })`
    - Suggest: `Concluídas ({ $number })`
- `security-privacy-status-trackers-label` — `browser/browser/preferences/preferences.ftl` — `security-privacy-status-trackers-label` has plural variant ['zero'], which pt-BR does not have
    - Current: `{$trackerCount ->} [zero] Nenhum rastreador bloqueado no último mês [one] { $trackerCount } rastreador bloqueado no último mês [other] { $trackerCount } rastreadores bloqueados no último mês`
    - Source: `{$trackerCount ->} [one] { $trackerCount } tracker blocked over the last month [other] { $trackerCount } trackers blocked over the last month`
    - pt-BR has the categories ['one', 'other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `protections-vpn-header-content-subscribed` — `browser/browser/protections.ftl` — trailing space inside the link text: >Apple App Store </a> → >Apple App Store</a>
    - Source: `{$count ->} [other] Using the { -mozilla-vpn-brand-name } encrypts all your traffic and hides your location — on up to { $count } devices. Get the most from your subscription — add it from the <a data-l10n-name="playsto…`
- `tou-existing-user-spotlight-body` — `browser/browser/termsofuse.ftl` — stray > character left in the text: …Aviso de privacidade</a> >.<br><br> → remove the >
    - Source: `We’ve introduced a <a data-l10n-name="terms-of-use">Terms of Use</a> and updated our <a data-l10n-name="privacy-notice">Privacy Notice</a>.<br><br> Please take a moment to review and accept. <a data-l10n-name="learn-mor…`
    - Suggest: `>`
- `debugger-unignore-source` — `devtools/client/debugger.ftl` — Access key `U` of `debugger-unignore-source` is not present in its label
    - Current: `U`
    - Source: `accesskey: U label: Unignore source`
    - The label is “Deixar de ignorar fonte”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `perftools-menu-more-actions-copy-for-startup` — `devtools/client/perftools.ftl` — contains two U+200B zero-width spaces ("variáveis ​​de ambiente"). Only invisible-character occurrence in the tree; remove them.
    - Source: `Copy environment variables for startup profiling`
- `inactive-css-no-size-containment-fix` — `devtools/client/tooltips.ftl` — inactive-css-no-size-containment-fix, inactive-css-no-size-containment-fix-1 — devtools/client/tooltips.ftl — stray space captured inside the CSS-keyword element: <strong>inline-table </strong> → <strong>inline-table</strong>
    - Source: `Try setting its <strong>display</strong> property to something else than <strong>none</strong>, <strong>contents</strong>, <strong>table</strong>, or <strong>inline-table</strong> and make sure it’s not within a table o…`
- `inactive-css-no-size-containment-fix-1` — `devtools/client/tooltips.ftl` — inactive-css-no-size-containment-fix, inactive-css-no-size-containment-fix-1 — devtools/client/tooltips.ftl — stray space captured inside the CSS-keyword element: <strong>inline-table </strong> → <strong>inline-table</strong>
    - Source: `Try setting its <strong>display</strong> property to something else than <strong>none</strong>, <strong>contents</strong>, <strong>table</strong>, or <strong>inline-table</strong> and make sure it’s not within a table o…`
- `webconsole-menu-open-url` — `devtools/shared/webconsole.ftl` — Access key `T` of `webconsole-menu-open-url` is not present in its label
    - Current: `T`
    - Source: `accesskey: T label: Open URL in New Tab`
    - The label is “Abrir URL em nova aba”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `webconsole-menu-store-as-global-var` — `devtools/shared/webconsole.ftl` — Access key `S` of `webconsole-menu-store-as-global-var` is not present in its label
    - Current: `S`
    - Source: `accesskey: S label: Store as Global Variable`
    - The label is “Armazenar como variável global”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `about-glean-adhoc-explanation2` — `toolkit/toolkit/about/aboutGlean.ftl` — about-glean-adhoc-explanation, about-glean-adhoc-explanation2 — toolkit/toolkit/about/aboutGlean.ftl — the <i>ad hoc</i> emphasis from en-US is dropped (translated as "mais específicos"). Low impact; restore the italics if the wording is revised.
    - Source: `For more <i>ad hoc</i> testing, you can also determine the current value of a particular piece of instrumentation by opening a devtools console here on <code>about:glean</code> and using the <code>testGetValue()</code>…`
- `about-logging-log-tutorial` — `toolkit/toolkit/about/aboutLogging.ftl` — trailing space inside the link text: >Log de HTTP </a> → >Log de HTTP</a>
    - Source: `See <a data-l10n-name="logging">HTTP Logging</a> for instructions on how to use this tool.`
- `wizard-macos-button-back` — `toolkit/toolkit/global/wizard.ftl` — Access key `B` of `wizard-macos-button-back` is not present in its label
    - Current: `B`
    - Source: `accesskey: B label: Go Back`
    - Suggest: `F`
    - The label is “Voltar”. An access key not in the label cannot be underlined and is unreachable by keyboard.

### B. Mistranslation, reversed meaning, wrong names & brand

- `about-logins-vulnerable-alert-text2` — `browser/browser/aboutLogins.ftl` — en-US hedges ("was likely in a data breach"); pt-BR asserts it and shifts the subject to "um site". Suggest: …usada em outra conta que provavelmente foi afetada por um vazamento de dados.
    - Source: `This password has been used on another account that was likely in a data breach. Reusing credentials puts all your accounts at risk. Change this password.`
- `about-private-browsing-focus-promo-cta` — `browser/browser/aboutPrivateBrowsing.ftl` — en-US "Download". Current: Instale o { -focus-brand-name } → Suggest: Baixe o { -focus-brand-name }
    - Current: `Instale o { -focus-brand-name }`
    - Source: `Download { -focus-brand-name }`
    - Suggest: `Baixe o { -focus-brand-name }`
- `restart-required-why-now-answer` — `browser/browser/aboutRestartRequired.ftl` — "when an update can’t wait until your next restart" rendered as the update needing to be installed before the next restart.
    - Current: `ou quando uma atualização precisa ser instalada antes da próxima vez que reiniciar`
    - Source: `This can happen when another { -brand-short-name } profile or instance updates, or when an update can’t wait until your next restart.`
    - Suggest: `ou quando uma atualização não pode esperar até o próximo reinício`
    - The en-US says the update can't wait until the next restart; the translation asserts it must be installed before the next restart, which changes the stated condition.
- `about-unloads-column-processes` — `browser/browser/aboutUnloads.ftl` — Current: IDs dos processos encarregados pelo conteúdo da aba → Suggest: IDs dos processos que hospedam o conteúdo da aba
    - Current: `IDs dos processos encarregados pelo conteúdo da aba`
    - Source: `(value): Process IDs title: IDs of the processes hosting tab’s content`
    - Suggest: `IDs dos processos que hospedam o conteúdo da aba`
- `aiwindow-feedback-choose-any` — `browser/browser/aiWindow.ftl` — a multi-select prompt read as single choice. Current: Escolha qualquer um que se aplique → Suggest: Escolha todas as opções que se aplicam
    - Current: `Escolha qualquer um que se aplique`
    - Source: `Choose any that apply`
    - Suggest: `Escolha todas as opções que se aplicam`
- `aiwindow-firstrun-memories-title` — `browser/browser/aiWindow.ftl` — the comparative attaches to "helpful", not to the count. Current: Mais respostas úteis, nos seus termos → Suggest: Respostas mais úteis, nos seus termos
    - Current: `Mais respostas úteis, nos seus termos`
    - Source: `More helpful answers, on your terms`
    - Suggest: `Respostas mais úteis, nos seus termos`
- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — Example price keeps a bare dollar sign instead of the Brazilian real, contrary to the developer comment's instruction to use local currency.
    - Current: `por menos de $500`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `por menos de R$ 500`
    - The comment asks localizers to use a local currency and price; "$500" reads as US dollars in pt-BR, where the local symbol is R$.
- `action-log-read-page` — `browser/browser/aiWindowContent.ftl` — the comment says "Read is past tense, to indicate that the action has been completed". Current: Ler o conteúdo da página → Suggest: Leu o conteúdo da página (the siblings action-log-searched-web, -checked-memories are past tense)
    - Current: `Ler o conteúdo da página`
    - Source: `Read page content`
    - Suggest: `Leu o conteúdo da página`
- `extension-default-theme-description` — `browser/browser/appExtensionFields.ftl` — the missing preposition makes the noun list attach to "sistema operacional". Current: Seguir a configuração do sistema operacional de botões, menus e janelas. → Suggest: …do sistema operacional para botões, menus e janelas.
    - Current: `Seguir a configuração do sistema operacional de botões, menus e janelas.`
    - Source: `Follow the operating system setting for buttons, menus, and windows.`
    - Suggest: `…do sistema operacional para botões, menus e janelas.`
- `appmenuitem-banner-update-restart` — `browser/browser/appmenu.ftl` — hardcodes "Firefox" instead of the brand term, and replaces the em dash with a comma. Current: Atualização disponível, reiniciar o Firefox → Suggest: Atualização disponível — reiniciar agora
    - Current: `Atualização disponível, reiniciar o Firefox`
    - Source: `label: Update available — restart now`
    - Suggest: `Atualização disponível — reiniciar agora`
- `turn-on-scheduled-backups-description` — `browser/browser/backupSettings.ftl` — the second condition became a coordinated action. Current: Você pode restaurar se houver um problema ou usar um novo dispositivo. → Suggest: Você pode restaurá-la se houver um problema ou se você tiver um novo dispositivo.
    - Current: `Você pode restaurar se houver um problema ou usar um novo dispositivo.`
    - Source: `{ -brand-short-name } will create a snapshot of your data every 24 hours. You can restore it if there’s a problem or you get a new device.`
    - Suggest: `Você pode restaurá-la se houver um problema ou se você tiver um novo dispositivo.`
- `crashed-subframe-title` — `browser/browser/contentCrash.ftl` — the comment requires this to match crashed-subframe-message minus markup; the wording and clause order differ.
    - Source: `title: Part of this page crashed. To let { -brand-product-name } know about this issue and get it fixed faster, please submit a report.`
    - Suggest: `.title`
- `customkeys-nav-reload-skip-cache` — `browser/browser/customkeys.ftl` — en-US "Override Cache" = bypass. Current: Recarregar (substituir cache) → Suggest: Recarregar (ignorar cache)
    - Current: `Recarregar (substituir cache)`
    - Source: `Reload (Override Cache)`
    - Suggest: `Recarregar (ignorar cache)`
- `firefox-relay-offer-why-to-use-relay-1` — `browser/browser/firefoxRelay.ftl` — the final clause turns "with your email hidden" into "stays safe"; the en-US string is identical to firefox-relay-and-fxa-popup-notification-first-sentence. Suggest aligning with that translation.
    - Source: `Protect your inbox from spam by using a free <label data-l10n-name="firefox-relay-learn-more-url">{ -relay-brand-name } email mask</label> to hide your real address. Emails from <label data-l10n-name="firefox-fxa-and-re…`
- `ip-protection-vpn-upgrade-link` — `browser/browser/ipProtection.ftl` — Wi-Fi → WiFi (9 strings; en-US uses the trademarked hyphenated form): ipprotection-feature-introduction-title-captive-portal, ipprotection-feature-introduction-description-captive-portal, upgrade-vpn-description, ipprotection-bandwidth-upgrade-text, ip-protection-vpn-upgrade-link (.description) — ipProtection.ftl; about-private-browsing-hide-activity-1 — aboutPrivateBrowsing.ftl; spotlight-public…
    - Source: `description: Choose custom VPN locations and add protection to all your apps on up to five devices, whether you’re at home or on public Wi-Fi. label: Get even more protection outside { -brand-short-name } with { -mozill…`
    - Suggest: `WiFi`
- `ipprotection-bandwidth-upgrade-text` — `browser/browser/ipProtection.ftl` — Wi-Fi → WiFi (9 strings; en-US uses the trademarked hyphenated form): ipprotection-feature-introduction-title-captive-portal, ipprotection-feature-introduction-description-captive-portal, upgrade-vpn-description, ipprotection-bandwidth-upgrade-text, ip-protection-vpn-upgrade-link (.description) — ipProtection.ftl; about-private-browsing-hide-activity-1 — aboutPrivateBrowsing.ftl; spotlight-public…
    - Source: `Choose a VPN location and add protection to all your apps on up to 5 devices, whether you’re at home or on public Wi-Fi.`
    - Suggest: `WiFi`
- `ipprotection-feature-introduction-description-captive-portal` — `browser/browser/ipProtection.ftl` — Wi-Fi → WiFi (9 strings; en-US uses the trademarked hyphenated form): ipprotection-feature-introduction-title-captive-portal, ipprotection-feature-introduction-description-captive-portal, upgrade-vpn-description, ipprotection-bandwidth-upgrade-text, ip-protection-vpn-upgrade-link (.description) — ipProtection.ftl; about-private-browsing-hide-activity-1 — aboutPrivateBrowsing.ftl; spotlight-public…
    - Source: `Browse with extra protection by hiding your location, even on public Wi-Fi.`
    - Suggest: `WiFi`
- `ipprotection-feature-introduction-title-captive-portal` — `browser/browser/ipProtection.ftl` — Wi-Fi → WiFi (9 strings; en-US uses the trademarked hyphenated form): ipprotection-feature-introduction-title-captive-portal, ipprotection-feature-introduction-description-captive-portal, upgrade-vpn-description, ipprotection-bandwidth-upgrade-text, ip-protection-vpn-upgrade-link (.description) — ipProtection.ftl; about-private-browsing-hide-activity-1 — aboutPrivateBrowsing.ftl; spotlight-public…
    - Source: `On public Wi-Fi? Try { -brand-product-name }’s built-in VPN.`
    - Suggest: `WiFi`
- `site-rules-status-heading` — `browser/browser/ipProtection.ftl` — "Your rule" translated as "Regra personalizada" (Custom rule).
    - Current: `Regra personalizada`
    - Source: `Your rule`
    - Suggest: `Sua regra`
    - The en-US heading is "Your rule", referring to a user-defined rule; "Regra personalizada" means "Custom rule", a different label.
- `upgrade-vpn-description` — `browser/browser/ipProtection.ftl` — Wi-Fi → WiFi (9 strings; en-US uses the trademarked hyphenated form): ipprotection-feature-introduction-title-captive-portal, ipprotection-feature-introduction-description-captive-portal, upgrade-vpn-description, ipprotection-bandwidth-upgrade-text, ip-protection-vpn-upgrade-link (.description) — ipProtection.ftl; about-private-browsing-hide-activity-1 — aboutPrivateBrowsing.ftl; spotlight-public…
    - Source: `Choose your VPN location, use VPN for all of your apps and up to 5 devices, and stay secure on any network — at home or on public Wi-Fi.`
    - Suggest: `WiFi`
- `upgrade-vpn-title` — `browser/browser/ipProtection.ftl` — en-US "beyond the browser". Current: Tenha proteção extra, além da no navegador → Suggest: Tenha proteção extra, além do navegador
    - Current: `Tenha proteção extra, além da no navegador`
    - Source: `Get extra protection beyond the browser`
    - Suggest: `Tenha proteção extra, além do navegador`
- `menu-bookmarks-all-tabs` — `browser/browser/menubar.ftl` — en-US "Bookmark All Tabs…"; without the object the action is undefined. Current: Adicionar todas as abas… → Suggest: Adicionar todas as abas aos favoritos…
    - Current: `Adicionar todas as abas…`
    - Source: `label: Bookmark All Tabs…`
    - Suggest: `Adicionar todas as abas aos favoritos…`
- `set-default-menu-message-split-layout-title` — `browser/browser/newtab/asrouter.ftl` — the [macos] variant ("Keep { -brand-short-name } at your fingertips") was translated identically to [other], losing the Dock-specific message. Suggest: Tenha o { -brand-short-name } sempre à mão
    - Current: `[macos]`
    - Source: `{$sel_1 ->} [macos] Keep { -brand-short-name } at your fingertips [other] Open all links with { -brand-short-name }`
    - Suggest: `[other]`
- `spotlight-public-wifi-vpn-body` — `browser/browser/newtab/asrouter.ftl` — en-US "coffee shops". Current: aeroportos e restaurantes → Suggest: aeroportos e cafés
    - Current: `aeroportos e restaurantes`
    - Source: `To hide your location and browsing activity, consider a Virtual Private Network. It will help keep you protected when browsing in public places like airports and coffee shops.`
    - Suggest: `aeroportos e cafés`
- `newtab-appearance-explore-more-themes-button` — `browser/browser/newtab/newtab.ftl` — "Explore more themes" and "See more themes" (newtab-appearance-more-themes-button) both became Mais temas. Suggest: Explorar mais temas for the former.
    - Source: `Explore more themes`
    - Suggest: `Mais temas`
- `newtab-clock-city-us-new-york` — `browser/browser/newtab/newtab.ftl` — newtab-clock-city-us-new-york (Nova Iorque) vs newtab-weather-static-city (Cidade de Nova York) — same city, two spellings in one file.
    - Source: `New York`
    - Suggest: `Nova Iorque`
- `newtab-clock-city-us-washington-dc` — `browser/browser/newtab/newtab.ftl` — Current: Washington D.C. → Suggest: Washington, D.C.
    - Current: `Washington D.C.`
    - Source: `Washington, D.C.`
    - Suggest: `Washington, D.C.`
- `newtab-section-follow-highlight-subtitle` — `browser/browser/newtab/newtab.ftl` — Current: Siga o que você se interessa para aparecer mais do que você gosta. → Suggest: Siga seus interesses para ver mais do que você gosta.
    - Current: `Siga o que você se interessa para aparecer mais do que você gosta.`
    - Source: `Follow your interests to see more of what you like.`
    - Suggest: `Siga seus interesses para ver mais do que você gosta.`
- `newtab-sports-widget-delayed` — `browser/browser/newtab/newtab.ftl` — browser/browser/newtab/newtab.ftl — two distinct match statuses both render as Adiado. Suggest: Atrasado for delayed, keep Adiado for postponed. Same collision in newtab-sports-widget-match-aria-label-upcoming-delayed vs -postponed.
    - Source: `Delayed`
    - Suggest: `Adiado`
- `newtab-sports-widget-keep-tabs` — `browser/browser/newtab/newtab.ftl` — the dev comment explains "Keep tabs on" is an idiom for staying updated; it was translated with browser tabs. Current: Mantenha abas sobre a Copa do Mundo → Suggest: Fique por dentro da Copa do Mundo
    - Current: `Mantenha abas sobre a Copa do Mundo`
    - Source: `Keep tabs on the World Cup`
    - Suggest: `Fique por dentro da Copa do Mundo`
- `newtab-sports-widget-message-day-in-play-title` — `browser/browser/newtab/newtab.ftl` — Current: Acompanhe os jogos diariamente com widgets do { -brand-product-name } → Suggest: Mantenha seu dia em jogo com os widgets do { -brand-product-name }
    - Current: `Acompanhe os jogos diariamente com widgets do { -brand-product-name }`
    - Source: `Keep your day in play with { -brand-product-name } widgets`
    - Suggest: `Mantenha seu dia em jogo com os widgets do { -brand-product-name }`
- `newtab-sports-widget-postponed` — `browser/browser/newtab/newtab.ftl` — browser/browser/newtab/newtab.ftl — two distinct match statuses both render as Adiado. Suggest: Atrasado for delayed, keep Adiado for postponed. Same collision in newtab-sports-widget-match-aria-label-upcoming-delayed vs -postponed.
    - Source: `Postponed`
    - Suggest: `Adiado`
- `newtab-sports-widget-round-32` — `browser/browser/newtab/newtab.ftl` — newtab.ftl — Brazilian football terms. Current: Rodada de 16 / Rodada de 32 → Suggest: Oitavas de final / 16 avos de final (the file already uses "Quartas de final"/"Semifinais")
    - Current: `Rodada de 32`
    - Source: `Round of 32`
    - Suggest: `Oitavas de final`
- `newtab-sports-widget-team-name-label-bih` — `browser/browser/newtab/newtab.ftl` — Inconsistent with newtab.ftl: region-name-ba = Bósnia-Herzegovina vs newtab-sports-widget-team-name-label-bih = Bósnia e Herzegovina.
    - Source: `label: Bosnia and Herzegovina`
- `newtab-sports-widget-upcoming` — `browser/browser/newtab/newtab.ftl` — Current: Seguintes → Suggest: Próximos (matches newtab-sports-widget-menu-view-upcoming = "Ver próximos")
    - Current: `Seguintes`
    - Source: `Upcoming`
    - Suggest: `Próximos`
- `newtab-weather-static-city` — `browser/browser/newtab/newtab.ftl` — newtab-clock-city-us-new-york (Nova Iorque) vs newtab-weather-static-city (Cidade de Nova York) — same city, two spellings in one file.
    - Source: `New York City`
    - Suggest: `Nova Iorque`
- `create-backup-screen-1-subtitle` — `browser/browser/newtab/onboarding.ftl` — en-US "in 1–2 minutes". Current: em menos de 2 minutos → Suggest: em 1 a 2 minutos
    - Current: `em menos de 2 minutos`
    - Source: `Automatically protect your passwords, bookmarks, and more in 1–2 minutes.`
    - Suggest: `em 1 a 2 minutos`
- `mr1-onboarding-get-started-primary-button-label` — `browser/browser/newtab/onboarding.ftl` — a button label rendered as a noun. Current: Introdução → Suggest: Começar
    - Current: `Introdução`
    - Source: `Get started`
    - Suggest: `Começar`
- `mr2022-onboarding-welcome-pin-header` — `browser/browser/newtab/onboarding.ftl` — Current: Abra-se uma internet incrível (ungrammatical) → Suggest: Descubra uma internet incrível (the dev comment explicitly allows "discover")
    - Current: `Abra-se uma internet incrível`
    - Source: `Open up an amazing internet`
    - Suggest: `Descubra uma internet incrível`
- `origin-controls-state-temporary-access` — `browser/browser/originControls.ftl` — en-US "for this visit" = for the duration of the visit. Current: dados desta visita → Suggest: dados nesta visita
    - Current: `dados desta visita`
    - Source: `Can read and change data for this visit`
    - Suggest: `dados nesta visita`
- `policy-DisableDefaultBrowserAgent` — `browser/browser/policies/policies-descriptions.ftl` — modifier scope. Current: o agente padrão do navegador → Suggest: o agente de navegador padrão
    - Current: `o agente padrão do navegador`
    - Source: `Prevent the default browser agent from taking any actions. Only applicable to Windows; other platforms don’t have the agent.`
    - Suggest: `o agente de navegador padrão`
- `policy-DisableFirefoxScreenshots` — `browser/browser/policies/policies-descriptions.ftl` — the dev comment says "Firefox Screenshots is the name of the feature, and should not be translated". Current: Desativar o recurso de captura de tela do Firefox. → Suggest: Desativar o recurso Firefox Screenshots.
    - Current: `Desativar o recurso de captura de tela do Firefox.`
    - Source: `Disable the Firefox Screenshots feature.`
    - Suggest: `Desativar o recurso Firefox Screenshots.`
- `policy-DisabledCiphers` — `browser/browser/policies/policies-descriptions.ftl` — the policy disables specific ciphers, not encryption. Current: Desativar criptografia. → Suggest: Desativar cifras.
    - Current: `Desativar criptografia.`
    - Source: `Disable ciphers.`
    - Suggest: `Desativar cifras.`
- `policy-PasswordManagerEnabled2` — `browser/browser/policies/policies-descriptions.ftl` — The internal page is given as about:login, but the source says about:logins.
    - Current: `(about:login)`
    - Source: `Enable or disable saving passwords to the password manager. If disabled, Passwords (about:logins) is also blocked.`
    - Suggest: `(about:logins)`
    - about:logins is a fixed page identifier that must not change. about:login points to a page that does not exist.
- `policy-PostQuantumKeyAgreementEnabled` — `browser/browser/policies/policies-descriptions.ftl` — "key agreement" is acordo de chaves in policy-CNSA2KeyAgreementEnabled. Current: Ativar aceitação de chave pós-quantum para TLS. → Suggest: Ativar acordo de chaves pós-quântico para TLS.
    - Current: `Ativar aceitação de chave pós-quantum para TLS.`
    - Source: `Enable post-quantum key agreement for TLS.`
    - Suggest: `Ativar acordo de chaves pós-quântico para TLS.`
- `colors-text-and-background` — `browser/browser/preferences/colors.ftl` — group header for the two pickers below. Current: Cores padrão (= Default colors) → Suggest: Texto e fundo
    - Current: `Cores padrão`
    - Source: `Text and Background`
    - Suggest: `Texto e fundo`
- `connection-proxy-socks` — `browser/browser/preferences/connection.ftl` — "Host" is not "Domínio" (which is already used for Domain in permissions-doh-col). Current: Domínio SOCKS → Suggest: Servidor SOCKS
    - Current: `Domínio SOCKS`
    - Source: `(value): SOCKS Host accesskey: C`
    - Suggest: `Servidor SOCKS`
- `autofill-address-country` — `browser/browser/preferences/formAutofill.ftl` — en-US distinguishes "Country or Region" from "Country" (autofill-address-country-only); both are País. Suggest: País ou região
    - Source: `Country or Region`
    - Suggest: `País`
- `fxa-qrcode-error-title` — `browser/browser/preferences/fxaPairDevice.ftl` — en-US "Pairing unsuccessful." Current: Conexão falhou. → Suggest: Falha no pareamento.
    - Current: `Conexão falhou.`
    - Source: `Pairing unsuccessful.`
    - Suggest: `Falha no pareamento.`
- `browser-languages-update-error` — `browser/browser/preferences/languages.ftl` — "or try again" rendered as "e tente novamente" (and), changing the alternative into a conjunction.
    - Current: `Verifique a conexão com a internet e tente novamente.`
    - Source: `message: { -brand-short-name } can’t update your languages right now. Check that you are connected to the internet or try again.`
    - Suggest: `Verifique se você está conectado à internet ou tente novamente.`
    - The en-US offers two alternatives ("Check that you are connected to the internet or try again"); the translation joins them with "e".
- `more-from-moz-mozilla-monitor-global-description` — `browser/browser/preferences/moreFromMozilla.ftl` — Current: Receba alertas quando seus dados estiverem em vazamentos de dados. → Suggest: Receba alertas quando seus dados aparecerem em um vazamento.
    - Current: `Receba alertas quando seus dados estiverem em vazamentos de dados.`
    - Source: `Get alerts when your data has been in a breach.`
    - Suggest: `Receba alertas quando seus dados aparecerem em um vazamento.`
- `home-prefs-highlights-option-most-recent-download` — `browser/browser/preferences/preferences.ftl` — home-prefs-highlights-option-most-recent-download (.label) — preferences.ftl / newtab.ftl — en-US is singular. Current: Downloads mais recentes → Suggest: Download mais recente
    - Current: `Downloads mais recentes`
    - Source: `label: Most recent download`
    - Suggest: `Download mais recente`
- `newsletter-sign-up-link` — `browser/browser/preferences/preferences.ftl` — The button that signs up for the newsletter is translated as "create an account".
    - Current: `Criar uma conta`
    - Source: `label: Sign up`
    - Suggest: `Inscrever-se`
    - In the newsletter settings section, "Sign up" means subscribing to the newsletter. "Criar uma conta" means creating an account, which is a different action.
- `permissions-header3` — `browser/browser/preferences/preferences.ftl` — en-US "Manage what websites can access…". Current: Gerencie quais sites podem acessar, controlar ou acionar. → Suggest: Gerencie o que os sites podem acessar, controlar ou acionar.
    - Current: `Gerencie quais sites podem acessar, controlar ou acionar.`
    - Source: `description: Manage what websites can access, control, or trigger. label: Permissions`
    - Suggest: `Gerencie o que os sites podem acessar, controlar ou acionar.`
- `preferences-ai-controls-tab-group-suggestions-control` — `browser/browser/preferences/preferences.ftl` — en-US "Get suggestions to name and organize your tabs." Current: Receber sugestões de nome e organizar suas abas. → Suggest: Receba sugestões para nomear e organizar suas abas.
    - Current: `Receber sugestões de nome e organizar suas abas.`
    - Source: `description: Get suggestions to name and organize your tabs. label: Tab group suggestions`
    - Suggest: `Receba sugestões para nomear e organizar suas abas.`
- `referrals-section-header2` — `browser/browser/preferences/preferences.ftl` — The description drops the object "someone" from "Invite someone to choose the browser…".
    - Current: `description: Convidar a usar o navegador que põe a privacidade em primeiro lugar.`
    - Source: `description: Invite someone to choose the browser that puts privacy first. label: Share { -brand-product-name }`
    - Suggest: `description: Convide alguém a escolher o navegador que põe a privacidade em primeiro lugar.`
    - en-US reads "Invite someone to choose the browser that puts privacy first"; the translation omits "someone" and replaces "choose" with "use", leaving an incomplete sentence without a direct object.
- `sync-engine-tabs2` — `browser/browser/preferences/preferences.ftl` — “Open tabs” is translated as the verb “Abrir abas” instead of the noun phrase “Abas abertas”.
    - Current: `Abrir abas`
    - Source: `accesskey: t label: Open tabs tooltiptext: Open tabs from your other devices`
    - Suggest: `Abas abertas`
    - The developer comment says this is a modified noun (tabs that are open). The label and the tooltip (“Abrir abas de seus outros dispositivos”) both read as a command to open tabs. Here they should name the open tabs synced from other devices, e.g. “Abas abertas em seus outros dispositivos”.
- `tab-context-close-duplicate-tabs-alt` — `browser/browser/tabContextMenu.ftl` — “Duplicate Tabs” (tabs that are duplicates) is translated as the verb “Duplicar abas” (duplicate the tabs).
    - Current: `Duplicar abas`
    - Source: `accesskey: x label: Duplicate Tabs`
    - Suggest: `Abas duplicadas`
    - This item sits under “Close Multiple” and closes tabs that are duplicates. “Duplicar abas” reads as an action that creates duplicates, which is the wrong meaning.
- `tab-group-editor-action-copy-links` — `browser/browser/tabbrowser.ftl` — “em grupo” reads as “collectively/as a group” rather than “the links belonging to the group”.
    - Current: `Copiar { $linkCount } links em grupo`
    - Source: `label: {$linkCount ->} [1] Copy link in group [other] Copy { $linkCount } links in group`
    - Suggest: `Copiar { $linkCount } links do grupo`
    - The en-US means copying the links contained in the tab group. In Portuguese “em grupo” usually means doing something together or as a group. “do grupo” (also “Copiar link do grupo” for the singular) says plainly that the links come from the group.
- `existing-user-tou-message` — `browser/browser/termsofuse.ftl` — en-US "take a moment". Current: Dê uma pausa para revisar e aceitar. → Suggest: Reserve um momento para revisar e aceitar.
    - Current: `Dê uma pausa para revisar e aceitar.`
    - Source: `<strong>Update</strong> We’ve introduced a { -brand-short-name } <a data-l10n-name="terms-of-use-link">Terms of Use</a> and updated our <a data-l10n-name="privacy-notice-link">Privacy Notice</a>. Please take a moment to…`
    - Suggest: `Reserve um momento para revisar e aceitar.`
- _…and 145 more; see `state/` for the full list._

### C. Grammar, agreement & spelling

- `active-policies-tab` — `browser/browser/aboutPolicies.ftl` — active-policies-tab, active-policies-tab-title (.title) — aboutPolicies.ftl — "diretivas" is plural: Ativa → Ativas
    - Current: `Ativa`
    - Source: `Active`
    - Suggest: `Ativas`
- `active-policies-tab-title` — `browser/browser/aboutPolicies.ftl` — active-policies-tab, active-policies-tab-title (.title) — aboutPolicies.ftl — "diretivas" is plural: Ativa → Ativas
    - Current: `Ativa`
    - Source: `title: Active`
    - Suggest: `Ativas`
- `restart-required-unsaved-work-answer` — `browser/browser/aboutRestartRequired.ftl` — Verb form error: "irá reabri" should be "irá reabrir".
    - Current: `O { -brand-short-name } irá reabri as abas`
    - Source: `Possibly, and we know that’s frustrating. { -brand-short-name } will reopen your tabs, but unsaved work inside webpages, like text in a form, may not be restored. Private Windows won’t reopen to protect your privacy.`
    - Suggest: `O { -brand-short-name } irá reabrir as abas`
    - The infinitive after "irá" must be "reabrir"; "reabri" is a misspelling/wrong form.
- `crashed-report-sent` — `browser/browser/aboutTabCrashed.ftl` — Relato do falha → Relato da falha
    - Current: `Relato do falha`
    - Source: `Crash report already submitted; thank you for helping make { -brand-short-name } better!`
    - Suggest: `Relato da falha`
- `about-unloads-no-unloadable-tab` — `browser/browser/aboutUnloads.ftl` — abas a ser descarregadas → abas a serem descarregadas
    - Current: `abas a ser descarregadas`
    - Source: `There are no unloadable tabs.`
    - Suggest: `abas a serem descarregadas`
- `addon-confirm-install-some-unsigned-message` — `browser/browser/addonNotifications.ftl` — addon-confirm-install-message, addon-confirm-install-unsigned-message, addon-confirm-install-some-unsigned-message, addon-install-error-file-access, addon-local-install-error-file-access — addonNotifications.ftl — missing definite article before the brand term: em { -brand-short-name } → no { -brand-short-name }; porque { -brand-short-name } não pode modificar → porque o { -brand-short-name } não…
    - Current: `em { -brand-short-name }`
    - Source: `{$addonCount ->} [other] Caution: This site would like to install { $addonCount } add-ons in { -brand-short-name }, some of which are unverified. Proceed at your own risk.`
    - Suggest: `no { -brand-short-name }`
- `addon-confirm-install-unsigned-message` — `browser/browser/addonNotifications.ftl` — addon-confirm-install-message, addon-confirm-install-unsigned-message, addon-confirm-install-some-unsigned-message, addon-install-error-file-access, addon-local-install-error-file-access — addonNotifications.ftl — missing definite article before the brand term: em { -brand-short-name } → no { -brand-short-name }; porque { -brand-short-name } não pode modificar → porque o { -brand-short-name } não…
    - Current: `em { -brand-short-name }`
    - Source: `{$addonCount ->} [1] Caution: This site would like to install an unverified add-on in { -brand-short-name }. Proceed at your own risk. [other] Caution: This site would like to install { $addonCount } unverified add-ons…`
    - Suggest: `no { -brand-short-name }`
- `addon-confirm-install-unsigned-message` — `browser/browser/addonNotifications.ftl` — extensão não-verificada / extensões não-verificadas → não verificada / não verificadas (addon-install-error-not-signed is already correct)
    - Current: `extensões não-verificadas`
    - Source: `{$addonCount ->} [1] Caution: This site would like to install an unverified add-on in { -brand-short-name }. Proceed at your own risk. [other] Caution: This site would like to install { $addonCount } unverified add-ons…`
    - Suggest: `não verificada`
- `xpinstall-prompt-message` — `browser/browser/addonNotifications.ftl` — Tenha certeza se confia neste site → Tenha certeza de que confia neste site (the -unknown sibling is correct)
    - Current: `Tenha certeza se confia neste site`
    - Source: `You are attempting to install an add-on from { $host }. Make sure you trust this site before continuing.`
    - Suggest: `Tenha certeza de que confia neste site`
- `ai-window-learn-from-browsing-activity` — `browser/browser/aiFeatures.ftl` — matches the paired option "Aprender com conversas": Aprender da navegação em → Aprender com a navegação em
    - Current: `Aprender da navegação em`
    - Source: `label: Learn from browsing in Classic and { -smart-window-brand-name }`
    - Suggest: `Aprender com a navegação em`
- `ai-window-memories-section-v2` — `browser/browser/aiFeatures.ftl` — Gender agreement error: "armazenados" refers to the feminine "memórias".
    - Current: `são armazenados localmente`
    - Source: `description: { -brand-short-name } can learn from your activity to create memories. They’re used to help tailor your experience and are stored locally on your device. label: Memories`
    - Suggest: `são armazenadas localmente`
    - The subject is "memórias" (feminine plural), and the earlier participle "Usadas" is already feminine, so "armazenados" must be "armazenadas".
- `smart-window-model-custom-name` — `browser/browser/aiFeatures.ftl` — aiFeatures.ftl — Examplo: → Exemplo: (2 instances)
    - Current: `Examplo:`
    - Source: `label: Model name placeholder: Example: glm4`
    - Suggest: `Exemplo:`
- `aiwindow-firstrun-memories-subtitle` — `browser/browser/aiWindow.ftl` — -smart-window-brand-name gender — browser/browser/aiWindow.ftl — the term is feminine in pt-BR ("Janela inteligente"), but ~9 strings use masculine articles: aiwindow-firstrun-title, -model-subtitle, -memories-subtitle, -memories-relevance-body, -memories-choose-label, -memories-checkbox-chats, -memories-no-create, -default-title, aiwindow-history-menu-settings. appmenuitem-new-ai-window and fxa-…
    - Source: `{ -smart-window-brand-name } can learn from your chats, browsing, or both to create memories. They make answers more helpful over time.`
    - Suggest: `Elas tornam`
- `aiwindow-firstrun-title` — `browser/browser/aiWindow.ftl` — -smart-window-brand-name gender — browser/browser/aiWindow.ftl — the term is feminine in pt-BR ("Janela inteligente"), but ~9 strings use masculine articles: aiwindow-firstrun-title, -model-subtitle, -memories-subtitle, -memories-relevance-body, -memories-choose-label, -memories-checkbox-chats, -memories-no-create, -default-title, aiwindow-history-menu-settings. appmenuitem-new-ai-window and fxa-…
    - Source: `Welcome to { -smart-window-brand-name }`
    - Suggest: `Elas tornam`
- `aiwindow-history-menu-settings` — `browser/browser/aiWindow.ftl` — -smart-window-brand-name gender — browser/browser/aiWindow.ftl — the term is feminine in pt-BR ("Janela inteligente"), but ~9 strings use masculine articles: aiwindow-firstrun-title, -model-subtitle, -memories-subtitle, -memories-relevance-body, -memories-choose-label, -memories-checkbox-chats, -memories-no-create, -default-title, aiwindow-history-menu-settings. appmenuitem-new-ai-window and fxa-…
    - Source: `{ -smart-window-brand-name } settings`
    - Suggest: `Elas tornam`
- `appmenuitem-new-ai-window` — `browser/browser/aiWindow.ftl` — -smart-window-brand-name gender — browser/browser/aiWindow.ftl — the term is feminine in pt-BR ("Janela inteligente"), but ~9 strings use masculine articles: aiwindow-firstrun-title, -model-subtitle, -memories-subtitle, -memories-relevance-body, -memories-choose-label, -memories-checkbox-chats, -memories-no-create, -default-title, aiwindow-history-menu-settings. appmenuitem-new-ai-window and fxa-…
    - Source: `label: New { -smart-window-brand-name } value: New { -smart-window-brand-name }`
    - Suggest: `Elas tornam`
- `fxa-signout-dialog-body-aiwindow` — `browser/browser/aiWindow.ftl` — -smart-window-brand-name gender — browser/browser/aiWindow.ftl — the term is feminine in pt-BR ("Janela inteligente"), but ~9 strings use masculine articles: aiwindow-firstrun-title, -model-subtitle, -memories-subtitle, -memories-relevance-body, -memories-choose-label, -memories-checkbox-chats, -memories-no-create, -default-title, aiwindow-history-menu-settings. appmenuitem-new-ai-window and fxa-…
    - Source: `Synced data will remain in your account. Open { -smart-window-brand-name } will switch to Classic Windows.`
    - Suggest: `Elas tornam`
- `smartwindow-onboarding-memories-none-description` — `browser/browser/aiWindow.ftl` — Subject–verb agreement error: singular "Aparece" with the plural subject "menos sugestões personalizadas".
    - Current: `Aparece menos sugestões personalizadas`
    - Source: `You’ll see fewer tailored suggestions and may need to repeat details across chats.`
    - Suggest: `Aparecerão menos sugestões personalizadas`
    - The subject "sugestões" is plural, so the verb must be plural ("Aparecem" or "Aparecerão"). As written, the sentence is ungrammatical.
- `action-log-searching-web-with-exa` — `browser/browser/aiWindowContent.ftl` — an in-progress action as infinitive: Pesquisar na web com <a…>Exa</a> → Pesquisando na web com <a…>Exa</a> (cf. action-log-searching-web)
    - Source: `Searching the web with <a data-l10n-name="exa-link">Exa</a>`
- `appmenuitem-monitor-title2` — `browser/browser/appmenu.ftl` — Esteja à frente de roubo de identidade → Fique à frente do roubo de identidade
    - Current: `Esteja à frente de roubo de identidade`
    - Source: `Stay Ahead of Identity Theft`
    - Suggest: `Fique à frente do roubo de identidade`
- `identity-description-active-loaded-insecure` — `browser/browser/browser.ftl` — identity-description-insecure, identity-description-active-loaded-insecure — browser.ftl — only the head noun pluralizes: cartões de créditos → cartões de crédito
    - Current: `cartões de créditos`
    - Source: `Information you share with this site could be viewed by others (like passwords, messages, credit cards, etc.).`
    - Suggest: `cartões de crédito`
- `identity-description-insecure` — `browser/browser/browser.ftl` — identity-description-insecure, identity-description-active-loaded-insecure — browser.ftl — only the head noun pluralizes: cartões de créditos → cartões de crédito
    - Current: `cartões de créditos`
    - Source: `Your connection to this site is not private. Information you submit could be viewed by others (like passwords, messages, credit cards, etc.).`
    - Suggest: `cartões de crédito`
- `menu-share-links` — `browser/browser/browser.ftl` — Typo: "iink" instead of "link" in the singular variant.
    - Current: `[one] { $count } iink`
    - Source: `label: {$count ->} [one] { $count } Link [other] { $count } Links`
    - Suggest: `[one] { $count } link`
    - The en-US says "Link"; the pt-BR singular variant contains a misspelling "iink".
- `pointerlock-warning-no-domain` — `browser/browser/browser.ftl` — the sibling pointerlock-warning-domain uses the imperative: Pressionar Esc → Pressione Esc
    - Current: `Pressionar Esc`
    - Source: `This document has control of your pointer. Press Esc to take back control.`
    - Suggest: `Pressione Esc`
- `redirect-warning-with-popup-message` — `browser/browser/browser.ftl` — redirect-warning-with-popup-message ([other]) — browser.ftl — missing conjunction (the [1] variant has it): impediu redirecionamentos { $popupCount } aberturas de janelas → impediu redirecionamentos e { $popupCount } aberturas de janelas
    - Current: `impediu redirecionamentos { $popupCount } aberturas de janelas`
    - Source: `{$popupCount ->} [0] { -brand-short-name } prevented this site from redirecting. [1] { -brand-short-name } prevented this site from opening a pop-up window and redirecting. [other] { -brand-short-name } prevented this s…`
    - Suggest: `impediu redirecionamentos e { $popupCount } aberturas de janelas`
- `trustpanel-connection-not-secure-description` — `browser/browser/browser.ftl` — The phrase "proteger de ser roubadas" is ungrammatical: the object pronoun is missing and the infinitive does not agree with its plural subject.
    - Current: `para ajudar a proteger de ser roubadas`
    - Source: `Avoid entering info like passwords or credit cards to help protect them from being stolen.`
    - Suggest: `para ajudar a protegê-las de serem roubadas`
    - The en-US says "help protect them from being stolen". In Portuguese, "proteger" needs an object pronoun here ("protegê-las", referring to the feminine plural "informações"). The infinitive must also be plural to agree with them ("serem roubadas"). As written, the sentence is broken.
- `trustpanel-etp-description-disabled` — `browser/browser/browser.ftl` — o máximo possivel → possível
    - Current: `o máximo possivel`
    - Source: `{ -brand-product-name } thinks companies should follow you less. We block as many trackers as we can when you turn on protections.`
    - Suggest: `possível`
- `main-context-menu-open-link-mini-window` — `browser/browser/browserContext.ftl` — The prefix "mini" should be joined to the noun: "minijanela", not "mini janela".
    - Current: `mini janela`
    - Source: `accesskey: M label: Open in Mini Window`
    - Suggest: `minijanela`
    - Under the Acordo Ortográfico, the prefix mini- is written together with the following word (hyphenated only before h or i), so "mini janela" is misspelled.
- `content-sharing-modal-generic-error-2` — `browser/browser/contentSharing.ftl` — missing space: Tente novamentemais tarde. → Tente novamente mais tarde.
    - Current: `Tente novamentemais tarde.`
    - Source: `heading: Something went wrong message: We couldn’t create your shared page this time. Try again later.`
    - Suggest: `Tente novamente mais tarde.`
- `contextual-manager-export-passwords-dialog-message` — `browser/browser/contextual-manager.ftl` — recomendamos excluir, para que outros → recomendamos excluir o arquivo para que outras pessoas
    - Current: `recomendamos excluir, para que outros`
    - Source: `After you export, we recommend deleting it so others who may use this device can’t see your passwords.`
    - Suggest: `recomendamos excluir o arquivo para que outras pessoas`
- `contextual-manager-passwords-remove-login-card-message` — `browser/browser/contextual-manager.ftl` — Isto não pode ser defeito. → desfeito
    - Current: `Isto não pode ser defeito.`
    - Source: `You can’t undo this.`
    - Suggest: `desfeito`
- `customkeys-file-focus-search` — `browser/browser/customkeys.ftl` — duplicated article: Foco na a barra de pesquisa → Foco na barra de pesquisa
    - Current: `Foco na a barra de pesquisa`
    - Source: `Focus the Search Bar`
    - Suggest: `Foco na barra de pesquisa`
- `default-browser-guidance-notification-title` — `browser/browser/defaultBrowserNotification.ftl` — same file — stacked bare infinitives: Concluir definir o { -brand-short-name } como padrão → Conclua a definição do { -brand-short-name } como padrão
    - Current: `Concluir definir o { -brand-short-name } como padrão`
    - Source: `Finish making { -brand-short-name } your default`
    - Suggest: `Conclua a definição do { -brand-short-name } como padrão`
- `default-browser-prompt-message-pin` — `browser/browser/defaultBrowserNotification.ftl` — default-browser-prompt-message-pin, -pin-msix, -pin-mac — defaultBrowserNotification.ftl — missing object pronouns: torne seu navegador padrão e fixe na barra de tarefas → torne-o seu navegador padrão e fixe-o na barra de tarefas
    - Current: `torne seu navegador padrão e fixe na barra de tarefas`
    - Source: `Keep { -brand-short-name } at your fingertips — make it your default browser and pin it to your taskbar.`
    - Suggest: `torne-o seu navegador padrão e fixe-o na barra de tarefas`
- `bookmark-overlay-keyword-caption-label-2` — `browser/browser/editBookmarkOverlay.ftl` — the sibling caption uses "Use": Usar uma única palavra-chave → Use uma única palavra-chave
    - Current: `Usar uma única palavra-chave`
    - Source: `Use a single keyword to open bookmarks directly from the address bar`
    - Suggest: `Use uma única palavra-chave`
- `webext-quarantine-confirmation-line-2` — `browser/browser/extensionsUI.ftl` — em sites com restrição pela { -vendor-short-name } → em sites restritos pela { -vendor-short-name }
    - Current: `em sites com restrição pela { -vendor-short-name }`
    - Source: `Allow this extension if you trust it to read and change your data on sites restricted by { -vendor-short-name }.`
    - Suggest: `em sites restritos pela { -vendor-short-name }`
- `firefoxview-tabpickup-password-locked-description` — `browser/browser/firefoxView.ftl` — dropped subject: precisa inserir → você precisa inserir
    - Current: `precisa inserir`
    - Source: `To grab your tabs, you’ll need to enter the Primary Password for { -brand-short-name }.`
    - Suggest: `você precisa inserir`
- `link-preview-generation-error-missing-data-v2` — `browser/browser/genai.ftl` — link-preview-generation-error-missing-data-v2, link-preview-settings-key-points (.label), link-preview-optin-message, link-preview-key-points-header, link-preview-key-points-disclaimer, link-preview-setup-faster-next-time — genai.ftl — pontos chave / Pontos chave → pontos-chave / Pontos-chave (6 instances)
    - Current: `Pontos chave`
    - Source: `{ -brand-short-name } can’t generate key points for this webpage.`
- `link-preview-key-points-disclaimer` — `browser/browser/genai.ftl` — link-preview-generation-error-missing-data-v2, link-preview-settings-key-points (.label), link-preview-optin-message, link-preview-key-points-header, link-preview-key-points-disclaimer, link-preview-setup-faster-next-time — genai.ftl — pontos chave / Pontos chave → pontos-chave / Pontos-chave (6 instances)
    - Current: `Pontos chave`
    - Source: `Key points are AI-generated and may have mistakes.`
- `link-preview-key-points-header` — `browser/browser/genai.ftl` — link-preview-generation-error-missing-data-v2, link-preview-settings-key-points (.label), link-preview-optin-message, link-preview-key-points-header, link-preview-key-points-disclaimer, link-preview-setup-faster-next-time — genai.ftl — pontos chave / Pontos chave → pontos-chave / Pontos-chave (6 instances)
    - Current: `Pontos chave`
    - Source: `Key points`
- `link-preview-optin-message` — `browser/browser/genai.ftl` — link-preview-generation-error-missing-data-v2, link-preview-settings-key-points (.label), link-preview-optin-message, link-preview-key-points-header, link-preview-key-points-disclaimer, link-preview-setup-faster-next-time — genai.ftl — pontos chave / Pontos chave → pontos-chave / Pontos-chave (6 instances)
    - Current: `Pontos chave`
    - Source: `{ -brand-short-name } uses AI to read the beginning of the page and generate a few key points. To prioritize your privacy, this happens on your device.`
- `link-preview-settings-key-points` — `browser/browser/genai.ftl` — link-preview-generation-error-missing-data-v2, link-preview-settings-key-points (.label), link-preview-optin-message, link-preview-key-points-header, link-preview-key-points-disclaimer, link-preview-setup-faster-next-time — genai.ftl — pontos chave / Pontos chave → pontos-chave / Pontos-chave (6 instances)
    - Current: `Pontos chave`
    - Source: `label: Allow AI to read the beginning of the page and generate key points`
- `link-preview-setup-faster-next-time` — `browser/browser/genai.ftl` — link-preview-generation-error-missing-data-v2, link-preview-settings-key-points (.label), link-preview-optin-message, link-preview-key-points-header, link-preview-key-points-disclaimer, link-preview-setup-faster-next-time — genai.ftl — pontos chave / Pontos chave → pontos-chave / Pontos-chave (6 instances)
    - Current: `Pontos chave`
    - Source: `You’ll see key points more quickly next time.`
- `ip-protection-site-rule-invalid-error` — `browser/browser/ipProtection.ftl` — "endereço do site válido" uses the definite article where a general phrase is needed, so it reads awkwardly.
    - Current: `endereço do site válido`
    - Source: `Enter a valid website address.`
    - Suggest: `endereço de site válido`
    - The source means any valid website address, which takes "de site". "do site" means "of the site" and attaches "válido" oddly.
- `ipprotection-message-bandwidth-warning` — `browser/browser/ipProtection.ftl` — ipprotection-message-bandwidth-warning (.message), -mb (.message), ip-protection-bandwidth-warning-infobar-message-90, -90-mb — ipProtection.ftl — GB restante este mês → GB restantes este mês; Tem { $usageLeft } GB restante → Você tem { $usageLeft } GB restantes (the -75 sibling is correct)
    - Current: `GB restante este mês`
    - Source: `heading: Getting close to your VPN limit message: You have { $usageLeft } GB of { $maxUsage } GB left this month.`
    - Suggest: `GB restantes este mês`
- `mini-window-overlay-instructions` — `browser/browser/miniWindow.ftl` — The pronoun "Ele" is masculine, but the noun it refers to ("área" or "mini janela") is feminine.
    - Current: `Ele fica sempre visível`
    - Source: `Drag or click to select an area to move to a Mini Window. It’ll stay on top while you browse.`
    - Suggest: `Ela fica sempre visível`
    - The en-US "It’ll stay on top" refers to the selected area or the Mini Window. Both are feminine in Portuguese ("uma área", "uma mini janela"), so the pronoun has to be "Ela".
- `cfr-doorhanger-doh-body` — `browser/browser/newtab/asrouter.ftl` — suas requisição de DNS → suas requisições de DNS
    - Current: `suas requisição de DNS`
    - Source: `Your privacy matters. { -brand-short-name } now securely routes your DNS requests whenever possible to a partner service to protect you while you browse.`
    - Suggest: `suas requisições de DNS`
- `mr2022-background-update-toast-text` — `browser/browser/newtab/asrouter.ftl` — anti-rastreamento → antirrastreamento
    - Source: `Try the newest { -brand-short-name } now, upgraded with our strongest anti-tracking protection yet.`
    - Suggest: `antirrastreamento`
- `spotlight-peace-mind-body` — `browser/browser/newtab/asrouter.ftl` — doubled preposition: bloqueia em média de mais de 3.000 rastreadores → bloqueia em média mais de 3.000 rastreadores (the july-jam-body sibling is correct)
    - Current: `bloqueia em média de mais de 3.000 rastreadores`
    - Source: `Every month, { -brand-short-name } blocks an average of over 3,000 trackers per user. Because nothing, especially privacy nuisances like trackers, should stand between you and the good internet.`
    - Suggest: `bloqueia em média mais de 3.000 rastreadores`
- `newtab-download-mobile-highlight-image` — `browser/browser/newtab/newtab.ftl` — more-from-moz-qr-code-firefox-mobile-img (.alt) and newtab-download-mobile-highlight-image (.aria-label) — moreFromMozilla.ftl / newtab.ftl — o { -brand-product-name } de dispositivos móveis → o { -brand-product-name } para dispositivos móveis
    - Current: `o { -brand-product-name } de dispositivos móveis`
    - Source: `aria-label: QR code to download { -brand-product-name } for mobile`
    - Suggest: `o { -brand-product-name } para dispositivos móveis`
- `newtab-privacy-message-promo-relay-1` — `browser/browser/newtab/newtab.ftl` — "confiar" requires "em": para quem você confia → para as pessoas em quem você confia
    - Current: `para quem você confia`
    - Source: `Save your real email for people you trust; use an email mask for sign-ups.`
    - Suggest: `para as pessoas em quem você confia`
- `newtab-section-toast-block` — `browser/browser/newtab/newtab.ftl` — Não aparecerá mais histórias → Não aparecerão mais histórias
    - Current: `Não aparecerá mais histórias`
    - Source: `message: You won’t see stories about { $topic } anymore.`
    - Suggest: `Não aparecerão mais histórias`
- `newtab-topsites-url-validation` — `browser/browser/newtab/newtab.ftl` — É necessário uma URL válida → É necessária uma URL válida
    - Current: `É necessário uma URL válida`
    - Source: `Valid URL required`
    - Suggest: `É necessária uma URL válida`
- `newtab-wallpaper-beach-at-sunrise` — `browser/browser/newtab/newtab.ftl` — duplicated word: Praia ao ao nascer do sol → Praia ao nascer do sol
    - Current: `Praia ao ao nascer do sol`
    - Source: `Beach at sunrise`
    - Suggest: `Praia ao nascer do sol`
- `newtab-wallpaper-blue-flowers` — `browser/browser/newtab/newtab.ftl` — the "a + infinitive" progressive is European Portuguese: flores de pétalas azuis a desabrochar → flores de pétalas azuis desabrochando
    - Current: `flores de pétalas azuis a desabrochar`
    - Source: `Closeup photography of blue-petaled flowers in bloom`
    - Suggest: `flores de pétalas azuis desabrochando`
- `newtab-wallpaper-dark-color` — `browser/browser/newtab/newtab.ftl` — newtab-wallpaper-light-color, newtab-wallpaper-dark-color — newtab.ftl — colors must agree with "Formas": Formas azul, rosa e amarelo / Formas vermelho e azul → Formas em tons de azul, rosa e amarelo / Formas em tons de vermelho e azul (matching the newtab-wallpaper-abstract- pattern)
    - Current: `Formas vermelho e azul`
    - Source: `Red and blue shapes`
    - Suggest: `Formas em tons de azul, rosa e amarelo`
- `newtab-wallpaper-firefox-sitting-hill-dark` — `browser/browser/newtab/newtab.ftl` — Agreement error in "montes roxo escuro"; should be "montes roxo-escuros" or "montes de tom roxo escuro".
    - Current: `Uma raposa sentada sobre montes roxo escuro`
    - Source: `A fox sitting on dark purple hills`
    - Suggest: `Uma raposa sentada sobre montes roxo-escuros`
    - The en-US "dark purple hills" requires an adjective agreeing with the plural noun "montes".
- `newtab-widget-message-copy` — `browser/browser/newtab/newtab.ftl` — intervalos para estivar as pernas → esticar as pernas ("estivar" = to stow cargo)
    - Current: `intervalos para estivar as pernas`
    - Source: `From quick reminders to daily to-dos, focus sessions to stretch breaks — stay on task and on time.`
    - Suggest: `esticar as pernas`
- `fx-backup-confirmation-screen-easy-setup-item-text-3` — `browser/browser/newtab/onboarding.ftl` — métodos de pagamentos → métodos de pagamento
    - Current: `métodos de pagamentos`
    - Source: `Passwords and payments not included`
    - Suggest: `métodos de pagamento`
- `hnt-card-wallpaper-body` — `browser/browser/newtab/onboarding.ftl` — The preposition "em" is missing from the idiom "se sentir em casa".
    - Current: `se sentir casa`
    - Source: `Make this screen feel like home with a background you love.`
    - Suggest: `se sentir em casa`
    - The idiom for "feel like home" is "sentir-se em casa". Without "em", the sentence is ungrammatical.
- _…and 125 more; see `state/` for the full list._

### D. Terminology, register & consistency

- `about-logins-list-item-breach-icon` — `browser/browser/aboutLogins.ftl` — "Site vazado" (about-logins-list-item-breach-icon.title) reads as though the site leaked → Site com vazamento de dados (matching about-logins-list-section-breach)
    - Source: `title: Breached website`
    - Suggest: `Site com vazamento de dados`
- `about-logins-list-section-breach` — `browser/browser/aboutLogins.ftl` — "Site vazado" (about-logins-list-item-breach-icon.title) reads as though the site leaked → Site com vazamento de dados (matching about-logins-list-section-breach)
    - Source: `Breached websites`
    - Suggest: `Site com vazamento de dados`
- `login-item-timeline-action-created` — `browser/browser/aboutLogins.ftl` — the three timeline labels are parallel participles (Atualizada, Usada) except this one: Criação → Criada
    - Current: `Criação`
    - Source: `Created`
    - Suggest: `Criada`
- `about-private-browsing-search-placeholder` — `browser/browser/aboutPrivateBrowsing.ftl` — "Search the web": Pesquisar na web vs Pesquisar na internet — adjacent strings about-private-browsing-search-placeholder/-search-btn.title and newtab-search-box-input/newtab-search-box-text
    - Current: `Pesquisar na web`
    - Source: `Search the web`
    - Suggest: `Pesquisar na internet`
- `restart-required-single-instance-question` — `browser/browser/aboutRestartRequired.ftl` — English word "profiles" left untranslated where the locale uses "perfis".
    - Current: `Não uso vários profiles ou instâncias.`
    - Source: `I don’t use multiple profiles or instances. Why is this happening?`
    - Suggest: `Não uso vários perfis ou instâncias.`
    - en-US "profiles" is rendered "perfis" in the neighboring strings (restart-required-multiple-instances-question/answer); leaving "profiles" is inconsistent English.
- `crashed-request-auto-submit-title` — `browser/browser/aboutTabCrashed.ftl` — "Report"/"Relatar": crashed-request-auto-submit-title uses Informar; the rest of aboutTabCrashed.ftl uses Relatar
    - Source: `Report background tabs`
    - Suggest: `Informar`
- `addon-install-domain-blocked-by-policy` — `browser/browser/addonNotifications.ftl` — "software": xpinstall-prompt, xpinstall-disabled-locked, xpinstall-disabled, xpinstall-disabled-by-policy, addon-domain-blocked-by-policy, addon-install-domain-blocked-by-policy render it as um programa / software / programas
    - Source: `Your organization prevented this site from asking you to install software on your computer.`
- `xpinstall-disabled` — `browser/browser/addonNotifications.ftl` — "software": xpinstall-prompt, xpinstall-disabled-locked, xpinstall-disabled, xpinstall-disabled-by-policy, addon-domain-blocked-by-policy, addon-install-domain-blocked-by-policy render it as um programa / software / programas
    - Source: `Software installation is currently disabled. Click Enable and try again.`
- `xpinstall-disabled-by-policy` — `browser/browser/addonNotifications.ftl` — "software": xpinstall-prompt, xpinstall-disabled-locked, xpinstall-disabled, xpinstall-disabled-by-policy, addon-domain-blocked-by-policy, addon-install-domain-blocked-by-policy render it as um programa / software / programas
    - Source: `Software installation has been disabled by your organization.`
- `xpinstall-prompt` — `browser/browser/addonNotifications.ftl` — "software": xpinstall-prompt, xpinstall-disabled-locked, xpinstall-disabled, xpinstall-disabled-by-policy, addon-domain-blocked-by-policy, addon-install-domain-blocked-by-policy render it as um programa / software / programas
    - Source: `{ -brand-short-name } prevented this site from asking you to install software on your computer.`
- `aiwindow-feedback-include-page-content` — `browser/browser/aiWindow.ftl` — "chat": aiwindow-feedback-include-page-content leaves chat in English; the file uses conversa
    - Source: `Share the pages referenced in this chat`
    - Suggest: `chat`
- `smartwindow-tasks-panel-create-at-limit` — `browser/browser/aiWindow.ftl` — "Pause" is rendered as "Interrompa" (stop), inconsistent with "pausada" used for the same action elsewhere in the feature.
    - Current: `Interrompa ou exclua uma`
    - Source: `(value): Create Task title: You’ve reached the limit of active tasks. Pause or delete one to add another.`
    - Suggest: `Pause ou exclua uma`
    - The comment states paused tasks don't count toward the limit; the rest of the feature uses "pausar/pausada" and "Retomar", so "Interrompa" misleads users about which action frees a slot.
- `profiler-button-dropmarker` — `browser/browser/appmenu.ftl` — profiler-button-dropmarker (.label, .tooltiptext) — painel do profiler → painel do Analisador (as in profiler-popup-button-)
    - Current: `painel do profiler`
    - Source: `label: Open the profiler panel tooltiptext: Open the profiler panel`
    - Suggest: `painel do Analisador`
- `settings-data-backup-toggle-on2` — `browser/browser/backupSettings.ftl` — "backup": backup on the toggles (settings-data-backup-toggle-on2) vs cópia de segurança in the modals (turn-on-scheduled-backups-header, -confirm-button, -encryption-label, enable-backup-encryption-header) and windows-10-eos-global-infobar-primary-button
    - Current: `backup`
    - Source: `label: Turn on backup`
- `identity-etsi` — `browser/browser/browser.ftl` — Regulamento (EU) 2024/1183 → Regulamento (UE) 2024/1183 (União Europeia)
    - Source: `Qualified as specified in Regulation (EU) 2024/1183.`
- `urlbar-placeholder-search-mode-other-bookmarks` — `browser/browser/browser.ftl` — "search terms": urlbar-placeholder-search-mode-other-bookmarks (.placeholder) uses busca, its four siblings use pesquisa
    - Source: `aria-label: Search bookmarks placeholder: Enter search terms`
    - Suggest: `.placeholder`
- `customkeys-conflict-unusable-title` — `browser/browser/customkeys.ftl` — customkeys-conflict-unusable-title, -body — chave (= key/password) for a keyboard key → tecla (customkeys-conflict-confirm-body is correct)
    - Current: `chave`
    - Source: `Key cannot be used`
    - Suggest: `tecla`
- `customkeys-dev-profiler-capture` — `browser/browser/customkeys.ftl` — um profile de desempenho → um perfil de desempenho; customkeys-dev-debugger — Debugger de JavaScript → Depurador de JavaScript
    - Current: `um profile de desempenho`
    - Source: `Capture a Performance Profile`
    - Suggest: `um perfil de desempenho`
- `bookmark-overlay-keyword-2` — `browser/browser/editBookmarkOverlay.ftl` — bookmark-overlay-keyword-2 (.value) — the field is labelled Atalho while its own caption calls it "palavra-chave" → Palavra-chave
    - Current: `Atalho`
    - Source: `accesskey: K value: Keyword`
- `sidebar-customization-callout-1-subtitle` — `browser/browser/featureCallout.ftl` — "AI chatbot": robô de conversa (genai-onboarding-description, sidebar-customization-callout-1-subtitle) vs chatbot de inteligência artificial everywhere else — including the next sentence of genai-onboarding-description itself
    - Current: `robô de conversa`
    - Source: `The { -brand-product-name } sidebar gives you quick access to your browsing history, tabs from other devices, and an AI chatbot — all without leaving your main view.`
- `firefoxview-syncedtabs-adddevice-primarybutton` — `browser/browser/firefoxView.ftl` — para celular → para dispositivos móveis (as in the two sibling promos)
    - Current: `para celular`
    - Source: `Try { -brand-product-name } for mobile`
    - Suggest: `para dispositivos móveis`
- `genai-chatbot-summarize-footer-generic-subtitle` — `browser/browser/genai.ftl` — "sidebar": genai-chatbot-summarize-footer-generic-subtitle uses barra lateral; every other string uses painel lateral
    - Source: `Add an AI chatbot to the { -brand-short-name } sidebar to quickly summarize pages.`
    - Suggest: `barra lateral`
- `genai-input-ask-provider` — `browser/browser/genai.ftl` — "Ask { $provider }": Consultar (genai-menu-ask-provider, genai-input-ask-provider, genai-shortcut-button) vs Perguntar ao (genai-menu-ask-provider-2)
    - Current: `Consultar`
    - Source: `placeholder: Ask { $provider }…`
- `genai-shortcut-button` — `browser/browser/genai.ftl` — "Ask { $provider }": Consultar (genai-menu-ask-provider, genai-input-ask-provider, genai-shortcut-button) vs Perguntar ao (genai-menu-ask-provider-2)
    - Current: `Consultar`
    - Source: `aria-label: Ask { $provider }`
- `july-jam-body` — `browser/browser/newtab/asrouter.ftl` — july-jam-body (asrouter.ftl) and mr2022-onboarding-get-started-primary-subtitle (onboarding.ftl) address the user as vocês (plural) while the rest of the tree uses singular você
    - Source: `Every month, { -brand-short-name } blocks an average of 3,000+ trackers per user, giving you safe, speedy access to the good internet.`
- `windows-10-eos-sync-callout-privacy-screen-1-title` — `browser/browser/newtab/asrouter.ftl` — bloqueia mineração de criptomoedas → bloqueia mineradores de criptomoedas (cryptominers are agents; preferences.ftl uses "mineradores de criptomoedas")
    - Current: `bloqueia mineração de criptomoedas`
    - Source: `{ -brand-product-name } blocks cryptominers, social media trackers, and fingerprinters.`
    - Suggest: `bloqueia mineradores de criptomoedas`
- `newtab-search-box-input` — `browser/browser/newtab/newtab.ftl` — "Search the web": Pesquisar na web vs Pesquisar na internet — adjacent strings about-private-browsing-search-placeholder/-search-btn.title and newtab-search-box-input/newtab-search-box-text
    - Current: `Pesquisar na web`
    - Source: `aria-label: Search the web placeholder: Search the web`
    - Suggest: `Pesquisar na internet`
- `desktop-to-mobile-subtitle` — `browser/browser/newtab/onboarding.ftl` — `desktop-to-mobile-subtitle` quotes “Sincronizar com dispositivos móveis” but the string it names, `sync-to-mobile-button-label`, reads “Sincronização com dispositivos móveis”
    - Current: `Capture o código QR para instalar o { -brand-product-name } para dispositivos móveis. Após instalar, selecione “Sincronizar com dispositivos móveis” para acessar suas senhas, favoritos e muito mais em qualquer lugar.`
    - Source: `Scan the QR code to download { -brand-product-name } for mobile. Once installed, select “Sync to mobile” to access your passwords, bookmarks, and more on the go.`
    - Suggest: `Sincronização com dispositivos móveis`
    - In the source this string quotes “Sync to mobile”, which is exactly the value of `sync-to-mobile-button-label` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `mr2022-onboarding-get-started-primary-subtitle` — `browser/browser/newtab/onboarding.ftl` — july-jam-body (asrouter.ftl) and mr2022-onboarding-get-started-primary-subtitle (onboarding.ftl) address the user as vocês (plural) while the rest of the tree uses singular você
    - Source: `Our latest version is built around you, making it easier than ever to zip around the web. It’s packed with features we think you’ll adore.`
- `onboarding-live-language-skip-button-label` — `browser/browser/newtab/onboarding.ftl` — Ignorar → Pular (used by the three other "Skip" strings)
    - Current: `Ignorar`
    - Source: `Skip`
    - Suggest: `Pular`
- `onboarding-refresh-gratitude-subtitle` — `browser/browser/newtab/onboarding.ftl` — o único principal navegador → o único grande navegador (as in welcome-back-spotlight-subtitle)
    - Current: `o único principal navegador`
    - Source: `Thank you for using { -brand-short-name }, the only major browser backed by a non-profit. With your support, we’re working to make the internet safer and more accessible for everyone.`
    - Suggest: `o único grande navegador`
- `sync-to-mobile-button-label` — `browser/browser/newtab/onboarding.ftl` — sync-to-mobile-button-label vs desktop-to-mobile-subtitle — the subtitle tells the user to select "Sincronizar com dispositivos móveis" but the button reads "Sincronização com dispositivos móveis"
    - Source: `Sync to mobile`
- `security-view-identity-verifier` — `browser/browser/pageInfo.ftl` — "Verified by": Homologado por: (security-view-identity-verifier.value, pageInfo.ftl) vs Verificado por: (identity-verifier-label, browser.ftl)
    - Current: `Homologado por:`
    - Source: `value: Verified by:`
- `places-sortby-name` — `browser/browser/places.ftl` — "Sort by name": Ordenar pelo nome (places-sortby-name) vs Ordenar por nome (places-view-sortby-name)
    - Current: `Ordenar pelo nome`
    - Source: `accesskey: r label: Sort By Name`
- `appearance-browser-icon-unlocked` — `browser/browser/preferences/browserIcon.ftl` — appearance-browser-icon-unlocked (.message) — "bonus icons" is ícones de bônus here but ícones extras de raposas in appearance-browser-icon-requirement
    - Source: `message: You unlocked all of the bonus icons!`
    - Suggest: `.message`
- `containers-dialog` — `browser/browser/preferences/containers.ftl` — containers-dialog (.buttonlabelaccept) — "Done" is Concluído here and Pronto in containers-panel-create-button
    - Source: `buttonaccesskeyaccept: D buttonlabelaccept: Done`
    - Suggest: `.buttonlabelaccept`
- `autofill-address-prefecture` — `browser/browser/preferences/formAutofill.ftl` — Província collides with autofill-address-province → Prefeitura for the Japanese prefecture field
    - Source: `Prefecture`
    - Suggest: `Prefeitura`
- `browser-languages-error` — `browser/browser/preferences/languages.ftl` — browser-languages-error and browser-language-install-error (.message) — à Internet capitalized; the rest of the tree uses lowercase internet
    - Source: `{ -brand-short-name } can’t update your languages right now. Check that you are connected to the internet or try again.`
- `languages-customize-select-language` — `browser/browser/preferences/languages.ftl` — languages-customize-select-language (.placeholder) — um idioma a adicionar vs um idioma para adicionar in browser-languages-select-language
    - Source: `placeholder: Select a language to add…`
    - Suggest: `.placeholder`
- `permissions-disable-etp` — `browser/browser/preferences/permissions.ftl` — certmgr-add-exception (Adicionar exceção…) vs permissions-disable-etp (Adicionar exceção)
    - Source: `accesskey: E label: Add Exception`
    - Suggest: `Adicionar exceção…`
- `applications-use-os-default` — `browser/browser/preferences/preferences.ftl` — applications-use-os-default (.label, all three PLATFORM variants) — aplicação appears only here; the whole scope uses aplicativo. Same pt-PT term in safeb-blocked-harmful-page-error-desc-override/-no-override and policy-AppAutoUpdate/policy-RequestedLocales
    - Source: `label: {$sel_1 ->} [macos] Use macOS default application [windows] Use Windows default application [other] Use system default application`
    - Suggest: `.label`
- `browser-language-install-error` — `browser/browser/preferences/preferences.ftl` — browser-languages-error and browser-language-install-error (.message) — à Internet capitalized; the rest of the tree uses lowercase internet
    - Source: `message: { -brand-short-name } can’t update your languages right now. Check that you are connected to the internet or try again.`
- `forms-primary-pw-fips-title` — `browser/browser/preferences/preferences.ftl` — forms-primary-pw-fips-title (O FIPS exige) vs pp-change2empty-in-fips-mode (O modo FIPS exige)
    - Source: `You are currently in FIPS mode. FIPS requires a non-empty Primary Password.`
    - Suggest: `O FIPS exige`
- `preferences-ai-controls-block-confirmation-description` — `browser/browser/preferences/preferences.ftl` — melhorias → aprimoramentos de inteligência artificial (as in the rest of the section)
    - Current: `melhorias`
    - Source: `You won’t see new or current AI enhancements in { -brand-short-name }, or pop-ups about them. Afterwards, you can unblock anything you want to keep using.`
    - Suggest: `aprimoramentos de inteligência artificial`
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — `preferences-etp-level-warning-message` quotes “Corrigir problemas em sites” but the string it names, `trustpanel-fix-site-issue-button`, reads “Corrigir problema do site”
    - Current: `heading: Atenção! Alguns sites podem não funcionar como esperado. message: Alguns sites incorporam rastreadores em seus recursos ou conteúdo. Quando o { -brand-short-name } os bloqueia, um site pode não funcionar corret…`
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `Corrigir problema do site`
    - In the source this string quotes “Fix site issue”, which is exactly the value of `trustpanel-fix-site-issue-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `referrals-link2` — `browser/browser/preferences/preferences.ftl` — "Share { -brand-product-name }" is rendered as "Recomendar" here but "Compartilhar" in the app menu and menu bar for the same feature.
    - Current: `label: Recomendar o { -brand-product-name }`
    - Source: `label: Share { -brand-product-name }`
    - Suggest: `label: Compartilhar o { -brand-product-name }`
    - The identical en-US label "Share { -brand-product-name }" is translated "Compartilhar o { -brand-product-name }" in appmenu.ftl and menubar.ftl; the differing verb here breaks terminology consistency for the same referral feature.
- `referrals-section-header2` — `browser/browser/preferences/preferences.ftl` — "Share { -brand-product-name }" is rendered as "Recomendar" here but "Compartilhar" in the app menu and menu bar for the same feature.
    - Current: `label: Recomendar o { -brand-product-name }`
    - Source: `description: Invite someone to choose the browser that puts privacy first. label: Share { -brand-product-name }`
    - Suggest: `label: Compartilhar o { -brand-product-name }`
    - The identical en-US label "Share { -brand-product-name }" with the same developer comment is translated "Compartilhar o { -brand-product-name }" in appmenu.ftl and menubar.ftl; using a different verb in preferences makes the same feature inconsistently named across surfaces.
- `search-suggestions-cant-show-2` — `browser/browser/preferences/preferences.ftl` — search-suggestions-cant-show, search-suggestions-cant-show-2 (.message) — barra de endereço (singular); ~20 other strings use barra de endereços
    - Source: `message: Search suggestions will not be shown in location bar results because you have configured { -brand-short-name } to never remember history.`
- `settings-translations-subpage-download-progress` — `browser/browser/preferences/preferences.ftl` — Transferência em andamento… → Download em andamento… (the file uses "Download"/"Baixar" throughout)
    - Current: `Transferência em andamento…`
    - Source: `Download in progress…`
    - Suggest: `Download em andamento…`
- `edit-profile-page-avatar-header-2` — `browser/browser/profiles.ftl` — profiles.ftl avatar labels — edit-profile-page-avatar-header-2 uses Símbolo where the file uses avatar; sparkle-single-avatar-tooltip says brilho while sparkle-single-avatar says Faísca; video-game-controller-avatar-tooltip says controle de videogame while video-game-controller-avatar says Controlador de videogame; picture-avatar-tooltip says de imagem while picture-avatar says Foto; folder-avata…
    - Source: `label: Avatar`
- `folder-avatar-tooltip` — `browser/browser/profiles.ftl` — profiles.ftl avatar labels — edit-profile-page-avatar-header-2 uses Símbolo where the file uses avatar; sparkle-single-avatar-tooltip says brilho while sparkle-single-avatar says Faísca; video-game-controller-avatar-tooltip says controle de videogame while video-game-controller-avatar says Controlador de videogame; picture-avatar-tooltip says de imagem while picture-avatar says Foto; folder-avata…
    - Source: `tooltiptext: Apply folder avatar`
- `palette-avatar-tooltip` — `browser/browser/profiles.ftl` — profiles.ftl avatar labels — edit-profile-page-avatar-header-2 uses Símbolo where the file uses avatar; sparkle-single-avatar-tooltip says brilho while sparkle-single-avatar says Faísca; video-game-controller-avatar-tooltip says controle de videogame while video-game-controller-avatar says Controlador de videogame; picture-avatar-tooltip says de imagem while picture-avatar says Foto; folder-avata…
    - Source: `tooltiptext: Apply palette avatar`
- `picture-avatar` — `browser/browser/profiles.ftl` — profiles.ftl avatar labels — edit-profile-page-avatar-header-2 uses Símbolo where the file uses avatar; sparkle-single-avatar-tooltip says brilho while sparkle-single-avatar says Faísca; video-game-controller-avatar-tooltip says controle de videogame while video-game-controller-avatar says Controlador de videogame; picture-avatar-tooltip says de imagem while picture-avatar says Foto; folder-avata…
    - Source: `Picture`
- `picture-avatar-tooltip` — `browser/browser/profiles.ftl` — profiles.ftl avatar labels — edit-profile-page-avatar-header-2 uses Símbolo where the file uses avatar; sparkle-single-avatar-tooltip says brilho while sparkle-single-avatar says Faísca; video-game-controller-avatar-tooltip says controle de videogame while video-game-controller-avatar says Controlador de videogame; picture-avatar-tooltip says de imagem while picture-avatar says Foto; folder-avata…
    - Source: `tooltiptext: Apply picture avatar`
- `sparkle-single-avatar` — `browser/browser/profiles.ftl` — profiles.ftl avatar labels — edit-profile-page-avatar-header-2 uses Símbolo where the file uses avatar; sparkle-single-avatar-tooltip says brilho while sparkle-single-avatar says Faísca; video-game-controller-avatar-tooltip says controle de videogame while video-game-controller-avatar says Controlador de videogame; picture-avatar-tooltip says de imagem while picture-avatar says Foto; folder-avata…
    - Source: `Sparkle`
- `sparkle-single-avatar-tooltip` — `browser/browser/profiles.ftl` — profiles.ftl avatar labels — edit-profile-page-avatar-header-2 uses Símbolo where the file uses avatar; sparkle-single-avatar-tooltip says brilho while sparkle-single-avatar says Faísca; video-game-controller-avatar-tooltip says controle de videogame while video-game-controller-avatar says Controlador de videogame; picture-avatar-tooltip says de imagem while picture-avatar says Foto; folder-avata…
    - Source: `tooltiptext: Apply sparkle avatar`
- `video-game-controller-avatar` — `browser/browser/profiles.ftl` — profiles.ftl avatar labels — edit-profile-page-avatar-header-2 uses Símbolo where the file uses avatar; sparkle-single-avatar-tooltip says brilho while sparkle-single-avatar says Faísca; video-game-controller-avatar-tooltip says controle de videogame while video-game-controller-avatar says Controlador de videogame; picture-avatar-tooltip says de imagem while picture-avatar says Foto; folder-avata…
    - Source: `Video game controller`
- `video-game-controller-avatar-tooltip` — `browser/browser/profiles.ftl` — profiles.ftl avatar labels — edit-profile-page-avatar-header-2 uses Símbolo where the file uses avatar; sparkle-single-avatar-tooltip says brilho while sparkle-single-avatar says Faísca; video-game-controller-avatar-tooltip says controle de videogame while video-game-controller-avatar says Controlador de videogame; picture-avatar-tooltip says de imagem while picture-avatar says Foto; folder-avata…
    - Source: `tooltiptext: Apply video game controller avatar`
- `report-broken-site-panel-send-more-info-button` — `browser/browser/reportBrokenSite.ftl` — Envie mais informações → Enviar mais informações (all other buttons in the file use the infinitive)
    - Current: `Envie mais informações`
    - Source: `label: Send more info`
    - Suggest: `Enviar mais informações`
- `reset-search-settings-message` — `browser/browser/search.ftl` — removed-search-engine-message/-message2 (vá em configurações) vs reset-search-settings-message (vá nas configurações)
    - Source: `Due to a technical issue, your default search engine has been changed back to { $newEngine }. To change the default search engine, go to settings.`
    - Suggest: `-message2`
- _…and 56 more; see `state/` for the full list._

### E. Typography, punctuation & spacing

- `webrtc-indicator-menuitem-sharing-browser-with` — `browser/browser/webrtcIndicator.ftl` — `webrtc-indicator-menuitem-sharing-browser-with` uses straight double quotes
    - Current: `Compartilhando uma aba com "{ $streamTitle }"`
    - Source: `label: Sharing a Tab with “{ $streamTitle }”`
    - The locale's quote convention is `curly-double` (838 occurrences).
- `IneligibleResource` — `dom/chrome/security/security.properties` — `IneligibleResource` uses straight double quotes
    - Current: `"%1$S" não é elegível para verificações de integridade, pois não é ativado por CORS nem é same-origin.`
    - Source: `“%1$S” is not eligible for integrity checks since it’s neither CORS-enabled nor same-origin.`
    - The locale's quote convention is `curly-double` (838 occurrences).
- `UnsupportedHashAlg` — `dom/chrome/security/security.properties` — `UnsupportedHashAlg` uses straight double quotes
    - Current: `Algoritmo hash não suportado no atributo 'integrity': "%1$S"`
    - Source: `Unsupported hash algorithm in the integrity attribute: “%1$S”`
    - The locale's quote convention is `curly-double` (838 occurrences).
- `csp-report-only-trusted-types-policy-violation` — `dom/dom/csp.ftl` — There is a double space between "Trusted Types" and "porque" in the displayed text.
    - Current: `Trusted Types  porque`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block creating a Trusted Types policy because it violates the following directive: “{ $directive }“`
    - Suggest: `Trusted Types porque`
    - The extra space shows up in the message users read; the matching non-Report-Only string has a single space.
- `dom-deprecated-css-container-rule-single-condition` — `dom/dom/deprecations.ftl` — A space was added inside the code identifier CSSContainerRule.conditions.
    - Current: `CSSContainerRule. conditions`
    - Source: `CSSContainerRule.containerName and CSSContainerRule.containerQuery don’t support multiple conditions. Use CSSContainerRule.conditions instead.`
    - Suggest: `CSSContainerRule.conditions`
    - The en-US names the API property CSSContainerRule.conditions. The added space breaks the identifier that developers need to look up.
- `css-attribute-selector-unexpected-token` — `dom/dom/layout.ftl` — There are two spaces between the colon and the quoted snippet, so users see a double space.
    - Current: `atributo:  ‘`
    - Source: `Unexpected token in attribute selector: ‘{ $snippet }’.`
    - Suggest: `atributo: ‘`
    - The en-US has a single space after the colon, and the extra space shows up in the message text.
- `layout-compositor-animation-warning-has-current-color` — `dom/dom/layout.ftl` — Straight single quotes are used around 'current-color', while ‘background-color’ in the same sentence has curly ones.
    - Current: `'current-color'`
    - Source: `Animations of ‘background-color’ cannot be run on the compositor with ‘current-color’ keyframe.`
    - Suggest: `‘current-color’`
    - The en-US uses ‘current-color’ with typographic quotes. In the same sentence the translation keeps curly quotes for ‘background-color’, so the two are inconsistent.
- `layout-compositor-animation-warning-opacity-frame-inactive` — `dom/dom/layout.ftl` — Straight single quotes are used around 'opacity' where the source and the related strings use curly ones.
    - Current: `'opacity'`
    - Source: `Animation cannot be run on the compositor because the frame was not marked active for ‘opacity’ animation`
    - Suggest: `‘opacity’`
    - The en-US uses ‘opacity’ with typographic quotes. The sibling string for transform keeps ‘transform’ with curly quotes in the translation, but this one does not.
- `pageInfo_Privacy_None2` — `security/manager/chrome/pippki/pippki.properties` — explicit trailing not present in en-US
    - Source: `Information sent over the Internet without encryption can be seen by other people while it is in transit.`
- `profile-selection-list-item` — `toolkit/toolkit/global/profileSelection.ftl` — The tooltip uses straight single quotes where the locale uses curly double quotes.
    - Current: `Perfil '{ $name }' localizado em: '{ $path }'`
    - Source: `tooltiptext: Profile: ‘{ $name }’ — Path: ‘{ $path }’`
    - Suggest: `Perfil “{ $name }” localizado em: “{ $path }”`
    - The locale's convention is curly double quotes, and the en-US source uses typographic quotes, not straight ones.
- `autocomplete-login-from-this-website` — `toolkit/toolkit/main-window/autocomplete.ftl` — This standalone label starts with a lowercase letter.
    - Current: `deste site`
    - Source: `From this website`
    - Suggest: `Deste site`
    - It is shown on its own below a saved login. The source is capitalized, and the other labels in the popup start with a capital letter.
- `neterror-short-desc-net-offline` — `toolkit/toolkit/neterror/netError.ftl` — Straight single quotes are used around the menu item instead of the locale's curly double quotes.
    - Current: `'Trabalhar offline'`
    - Source: `This document cannot be displayed while offline. To go online, uncheck Work Offline from the File menu.`
    - Suggest: `“Trabalhar offline”`
    - The pt-BR convention is curly double quotes, and straight single quotes break it.

---

## 4. Appendix

### Dismissed by hand (6)

- `about-logins-import-report-added2` — `browser/browser/aboutLogins.ftl` — pontoon-rejected (2026-12-02): rejected in Pontoon without comment; likely reason (inferred): The lowercase looks deliberate: the finding says all three -2 variants use it, and the text follows the number like a continuation ("5 novas senhas adicionadas"), so the reviewer probably considered the original acceptable.
- `newtab-menu-dismiss` — `browser/browser/newtab/newtab.ftl` — newtab.ftl widget terms — "Dismiss": Dispensar (newtab-menu-dismiss) vs Descartar (4 other strings); "Unfollow": Parar de seguir (newtab-section-unfollow-button) vs Deixar de seguir (3 others); "feed": canal de notícias / canal de informações / feed; "break": Intervalo vs pausa in the timer strings; "teams": equipes (newtab-sports-widget-follow-teams-title) vs times everywhere else
- `newtab-section-unfollow-button` — `browser/browser/newtab/newtab.ftl` — newtab.ftl widget terms — "Dismiss": Dispensar (newtab-menu-dismiss) vs Descartar (4 other strings); "Unfollow": Parar de seguir (newtab-section-unfollow-button) vs Deixar de seguir (3 others); "feed": canal de notícias / canal de informações / feed; "break": Intervalo vs pausa in the timer strings; "teams": equipes (newtab-sports-widget-follow-teams-title) vs times everywhere else
- `newtab-sports-widget-follow-teams-title` — `browser/browser/newtab/newtab.ftl` — newtab.ftl widget terms — "Dismiss": Dispensar (newtab-menu-dismiss) vs Descartar (4 other strings); "Unfollow": Parar de seguir (newtab-section-unfollow-button) vs Deixar de seguir (3 others); "feed": canal de notícias / canal de informações / feed; "break": Intervalo vs pausa in the timer strings; "teams": equipes (newtab-sports-widget-follow-teams-title) vs times everywhere else
- `urlbar-dismissal-acknowledgment-weather` — `browser/browser/browser.ftl` — urlbar-dismissal-acknowledgment-weather, urlbar-trending-dismissal-acknowledgment, urlbar-result-dismissal-acknowledgment-market, urlbar-result-dismissal-acknowledgment-all — browser.ftl — postposed plural subject: Não irá mais aparecer sugestões → Não irão mais aparecer sugestões; Não aparecerá mais pesquisas populares → Não aparecerão
- `urlbar-result-dismissal-acknowledgment-market` — `browser/browser/browser.ftl` — urlbar-dismissal-acknowledgment-weather, urlbar-trending-dismissal-acknowledgment, urlbar-result-dismissal-acknowledgment-market, urlbar-result-dismissal-acknowledgment-all — browser.ftl — postposed plural subject: Não irá mais aparecer sugestões → Não irão mais aparecer sugestões; Não aparecerá mais pesquisas populares → Não aparecerão

_One line each in `locales/pt-BR/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (10)

- `about-telemetry-current-data-sidebar` — `toolkit/toolkit/about/aboutTelemetry.ftl` — auto-suggest (2026-11-30, string aa010387): The en-US source "current data" is lowercase as well.
- `autofill-category-organization` — `toolkit/toolkit/formautofill/formAutofill.ftl` — auto-suggest (2026-11-30, string ca2acf21): The en-US source "organization" is lowercase as well.
- `crashreporter-error-no-home-dir` — `toolkit/crashreporter/crashreporter.ftl` — auto-suggest (2026-11-30, string 1c1c4f60): unreliable finding: The finding's text is a truncated list of unrelated string IDs and names no identifiable defect in this translation.
- `inactive-css-resize` — `devtools/client/tooltips.ftl` — auto-suggest (2026-11-30, string 6ce6a9cd): unreliable finding: The finding quotes nothing and gives no rationale; its summary lists unrelated strings, so no defect can be confirmed.
- `migration-list-payment-methods-label` — `browser/browser/migrationWizard.ftl` — auto-suggest (2026-11-30, string f9e67926): The en-US source 'payment methods' is lowercase too, so the lowercase translation matches it.
- `pdfjs-editor-alt-text-mark-decorative-description` — `toolkit/toolkit/pdfviewer/viewer.ftl` — auto-suggest (2026-11-30, string c90c1151): unreliable finding: Apostrophe usage in pt-BR is split (138 typographic vs 106 straight), so the straight apostrophe is not a confirmed defect.
- `quickactions-cmd-private` — `browser/browser/browser.ftl` — auto-suggest (2026-11-30, string 8d20ae1e): en-US "private browsing" is lowercase too; quick-action commands are intentionally lowercase.
- `tabbrowser-tab-label-tab-split-view-right` — `browser/browser/tabbrowser.ftl` — auto-suggest (2026-11-30, string 97711b6d): unreliable finding: The source capitalizes 'Split view right' and the sibling string can't be checked, so the claimed inconsistency can't be confirmed.
- `toolbox-always-on-top-enabled2` — `devtools/client/toolbox.ftl` — auto-suggest (2026-11-30, string c9a09c81): unreliable finding: The finding quotes nothing and gives no rationale; its summary lists unrelated strings, so no defect can be confirmed.
- `update-setting-write-failure-message2` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-30, string 2d6f8553): unreliable finding: The finding gives no defect description, and the quoting of 'Users' cannot be confirmed as wrong because the locale's apostrophe usage is mixed.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/pt-BR/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (4)

- `sec-error-cert-not-in-name-space` — `toolkit/toolkit/neterror/nsserrors.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `firefoxview-history-context-forget-site` — `browser/browser/firefoxView.ftl` — raised by `accesskey`, withdrawn 2026-08-20
- `webconsole-commands-usage-block` — `devtools/shared/webconsole-commands.ftl` — raised by `legacy`, withdrawn 2026-08-20
- `neterror-proxy-connect-failure-contact-admin` — `toolkit/toolkit/neterror/netError.ftl` — raised by `legacy`, withdrawn 2026-08-20

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (218)

- `appmenu-tab-hide-controlled` — `browser/browser/appMenuNotifications.ftl` — fixed 2026-12-21
- `restore-page-problem-desc` — `browser/browser/aboutSessionRestore.ftl` — fixed 2026-12-07
- `crashed-multiple-offer-help-message` — `browser/browser/aboutTabCrashed.ftl` — fixed 2026-12-07
- `crashed-single-offer-help-message` — `browser/browser/aboutTabCrashed.ftl` — fixed 2026-12-07
- `default-browser-agent-task-description` — `browser/browser/backgroundtasks/defaultagent.ftl` — fixed 2026-12-07
- `bookmarks-tools-toolbar-visibility-menuitem` — `browser/browser/browser.ftl` — fixed 2026-12-07
- `urlbar-view-context-menu-search-in-window` — `browser/browser/browser.ftl` — fixed 2026-12-07
- `main-context-menu-pdfjs-save-page` — `browser/browser/browserContext.ftl` — fixed 2026-12-07
- `main-context-menu-pdfjs-save-page` — `browser/browser/browserContext.ftl` — fixed 2026-12-07
- `main-context-menu-pdfjs-save-page2` — `browser/browser/browserContext.ftl` — fixed 2026-12-07
- `main-context-menu-pdfjs-save-page2` — `browser/browser/browserContext.ftl` — fixed 2026-12-07
- `contextual-manager-passwords-no-passwords-message` — `browser/browser/contextual-manager.ftl` — fixed 2026-12-07
- `pin-tabs-callout-1-subtitle` — `browser/browser/featureCallout.ftl` — fixed 2026-12-07
- `pin-tabs-callout-2-subtitle` — `browser/browser/featureCallout.ftl` — fixed 2026-12-07
- `pin-tabs-callout-2-subtitle` — `browser/browser/featureCallout.ftl` — fixed 2026-12-07
- `genai-settings-chat-lechat-links` — `browser/browser/genai.ftl` — fixed 2026-12-07
- `ipprotection-connection-status-blocked-error-title-1` — `browser/browser/ipProtection.ftl` — fixed 2026-12-07
- `ipprotection-feature-introduction-link-text-captive-portal-1` — `browser/browser/ipProtection.ftl` — fixed 2026-12-07
- `ipprotection-site-settings-callout-subtitle` — `browser/browser/ipProtection.ftl` — fixed 2026-12-07
- `menu-application-hide-other` — `browser/browser/menubar.ftl` — fixed 2026-12-07
- `windows-10-eos-callout-addons-title` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-12-07
- `newtab-discovery-empty-section-topstories-loading` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-07
- `newtab-discovery-empty-section-topstories-loading` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-07
- `newtab-report-ads-reason-seen-it-too-many-times` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-07
- `newtab-shortcuts-highlight-title` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-07
- `newtab-wallpaper-sky-with-pink-clouds` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-07
- `smartwindow-sidebar-auto-open-callout-accepted-subtitle` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-07
- `tab-groups-onboarding-feature-callout-title` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-07
- `page-info-frame` — `browser/browser/pageInfo.ftl` — fixed 2026-12-07
- `page-info-page` — `browser/browser/pageInfo.ftl` — fixed 2026-12-07
- `policy-DisableForgetButton` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-07
- `policy-DisableProfileRefresh` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-07
- `policy-DisableProfileRefresh2` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-07
- `policy-DisableProfileRefresh2` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-07
- `policy-Extensions` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-07
- `policy-Extensions` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-07
- `policy-GenerativeAI` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-07
- `policy-HardwareAcceleration` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-07
- `policy-OfferToSaveLogins` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-07
- `connection-proxy-noproxy-localhost-desc-2` — `browser/browser/preferences/connection.ftl` — fixed 2026-12-07
