# Firefox l10n QA — ru

| | |
|---|---|
| **Generated** | 2026-11-30 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `86333dde1d6e` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3cffe8b4bd13` |
| **Previous run** | 2026-11-23 @ `4f181c236f19` |
| **Mode** | incremental |
| **Strings reviewed this run** | 405 of 17,491 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for ru: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (22)

- `ai-smart-form-fill-review-description` — `browser/browser/aiWindow.ftl` — Stray space before the period in the singular variant.
    - Current: `{ $count } поля .`
    - Source: `{$count ->} [one] We found suggestions for { $count } field. Edit or delete anything that’s not correct. [other] We found suggestions for { $count } fields. Edit or delete anything that’s not correct.`
    - Suggest: `{ $count } поля.`
    - There is a space between the word and the full stop in the [one] variant, which a user will see; the other variants don't have it.
- `ai-smart-form-fill-tab-select-toggle` — `browser/browser/aiWindow.ftl` — Plural 'вкладок' is used for a toggle that controls a single tab.
    - Current: `Переключить выбор вкладок для`
    - Source: `aria-label: Toggle tab selection for “{ $tabTitle }”`
    - Suggest: `Переключить выбор вкладки для`
    - The source refers to the selection of one tab, named by $tabTitle, so the word should be singular: 'вкладки'.
- `ai-smart-form-fill-error-description` — `browser/browser/aiWindow.ftl` — UI label is not in guillemets, unlike the same label in the sibling string.
    - Current: `выберите Заполнять из источников.`
    - Source: `Something went wrong. To try again, select a form field and choose Fill from sources.`
    - Suggest: `выберите «Заполнять из источников».`
    - The locale puts quoted UI labels in guillemets, and ai-smart-form-fill-no-changes-description quotes this same label as «Заполнять из источников».
- `urlbar-result-sports-status-final` — `browser/browser/browser.ftl` — "Final" (the game has ended) is translated as "Финал", which in Russian means the deciding match of a tournament.
    - Current: `Финал`
    - Source: `Final`
    - Suggest: `Завершён`
    - This is a game status label next to "Live", so "Final" here means the game is over. "Финал" names a championship final, which is a different meaning.
- `trustpanel-delete-site-data-button` — `browser/browser/browser.ftl` — The button deletes data for the current site, but the plural "сайтов" suggests data for several sites.
    - Current: `Удалить данные сайтов`
    - Source: `Delete site data`
    - Suggest: `Удалить данные сайта`
    - The button opens the subview titled "Delete site data for { $host }", which this locale already translates with the singular "данные сайта". So the action applies to one site only.
- `translations-panel-companion-button` — `browser/browser/translations.ftl` — "split view" is rendered as "separate window" («в отдельном окне»).
    - Current: `Мгновенные переводы в отдельном окне`
    - Source: `aria-label: Instant translations in split view tooltiptext: Instant translations in split view`
    - Suggest: `Мгновенные переводы в разделении экрана`
    - The developer comment says the tool opens beside the current page in Split View, not in a separate window. Elsewhere in this batch Split View is rendered as «в разделении экрана».
- `report-broken-site-panel-send-info-website-button` — `browser/browser/reportBrokenSite.ftl` — The button label uses the imperfective «Отправлять» where a one-off action needs the perfective «Отправить».
    - Current: `Отправлять информацию через`
    - Source: `label: Send info via { $website }`
    - Suggest: `Отправить информацию через`
    - The button opens a website to send details once. The imperfective form reads like a setting or an ongoing action, and Russian action buttons use the perfective.
- `policy-Authentication2` — `browser/browser/policies/policies-descriptions.ftl` — "Authentication" is rendered as «авторизацию» (authorization), while the same sentence correctly uses «аутентификации».
    - Current: `интегрированную авторизацию`
    - Source: `Configure integrated authentication for websites that support it, and which HTTP authentication schemes are disabled.`
    - Suggest: `интегрированную аутентификацию`
    - en-US says "integrated authentication". Authorization is a different concept from authentication, and the second half of the same string already uses «HTTP-аутентификации», so the string is inconsistent with itself.
- `dom-document-write-ignored` — `dom/dom/dom.ftl` — An adverb followed by a participle is wrongly joined with a hyphen.
    - Current: `асинхронно-загруженного`
    - Source: `A call to document.write() from an asynchronously-loaded external script was ignored.`
    - Suggest: `асинхронно загруженного`
    - In Russian, an adverb ending in -о followed by a participle is written as two separate words, without a hyphen.
- `dom-slow-addon-script-dialog-message` — `dom/dom/dialogs.ftl` — There is a superfluous comma before a single «или» joining two parts of the same sentence.
    - Current: `остановить скрипт сейчас, или продолжить`
    - Source: `A script from the extension “{ $extensionName }” is running on this page, and making { -brand-short-name } unresponsive.  It may be busy, or it may have stopped responding permanently. You can stop the script now, or yo…`
    - Suggest: `остановить скрипт сейчас или продолжить`
    - Russian punctuation rules do not allow a comma before a single, non-repeated «или» that joins two parts of the same sentence.
- `about-logging-preset-ime-description` — `toolkit/toolkit/about/aboutLogging.ftl` — "Log" is read as a noun ("modules of the log") instead of the verb "log the modules".
    - Current: `Модули журнала для диагностики`
    - Source: `Log modules to diagnose keyboard issues, including Input Method Editor (IME)`
    - Suggest: `Журналирование модулей для диагностики`
    - In the en-US, "Log modules to diagnose keyboard issues" describes a preset that logs the listed modules. "Модули журнала" means "modules of the log", which misreads the sentence structure.
- `boxmodel-offset-parent-title` — `devtools/client/boxmodel.ftl` — "Offset parent" (a DOM term for the ancestor element used for positioning) is translated as "the offset of the parent".
    - Current: `Смещение родителя выбранного элемента`
    - Source: `Offset parent of the selected element`
    - Suggest: `Родительский элемент смещения выбранного элемента`
    - The en-US refers to the offsetParent element of the selected node (the comment says the label sits in front of the DOM node that is its offset parent). The Russian says "the offset of the selected element's parent", which describes a different thing.
- `webconsole-commands-start-tracing-to-profiler` — `devtools/shared/webconsole-commands.ftl` — The Profiler tool's name is left in English and then translated as «профайлере» in the same string.
    - Current: `Началась трассировка в Profiler`
    - Source: `Started tracing to the Profiler. The traces will be displayed in the profiler on stop.`
    - Suggest: `Началась трассировка в Профайлер`
    - The same en-US term "Profiler" is rendered two ways within one message: once in English, once in Russian. The locale translates the tool name, so the English form is the inconsistent one.
- `webconsole-time-end` — `devtools/shared/webconsole.ftl` — A hyphen is used as a dash instead of the em dash the locale uses.
    - Current: `мс - таймер`
    - Source: `{ $name }: { $duration }ms - timer ended`
    - Suggest: `мс — таймер`
    - The locale's convention for dashes is the em dash. A spaced hyphen used as a separator should be an em dash in Russian typography.
- `webconsole-evaluation-notification-no-original-variable-mapping` — `devtools/shared/webconsole.ftl` — Code evaluation is rendered as «оценки» (assessment), inconsistent with «Вычисленный» used for evaluation elsewhere in the console.
    - Current: `Результаты оценки`
    - Source: ``Original variables name mapping in the debugger is disabled. Evaluation results might not be accurate. Click the `Show original variables` checkbox in the debugger scopes panel to enable.``
    - Suggest: `Результаты вычисления`
    - In this context, "evaluation" means executing or computing code. The same file translates it as «Вычисленный код» and «Вычисленный результат». «Оценка» means assessment or rating, which is the wrong sense here.
- `webconsole-logpoint-title` — `devtools/shared/webconsole.ftl` — «логгирования» is misspelled with a double «г».
    - Current: `Точки логгирования`
    - Source: `Logpoints from the debugger`
    - Suggest: `Точки логирования`
    - The standard Russian spelling is «логирование», with a single «г».
- `webconsole-menu-store-as-global-var` — `devtools/shared/webconsole.ftl` — "Store" is rendered as «Хранить» (to keep over time) instead of «Сохранить» (to save, a one-time action).
    - Current: `Хранить как глобальную переменную`
    - Source: `accesskey: S label: Store as Global Variable`
    - Suggest: `Сохранить как глобальную переменную`
    - The menu action creates a global variable once. «Хранить» describes keeping something over time, which is wrong for a menu command.
- `webconsole-editor-toolbar-pretty-print-button-tooltip` — `devtools/shared/webconsole.ftl` — The button tooltip has been turned into a noun phrase that means "expression of pretty printing" instead of an action that formats the expression.
    - Current: `Выражение «красивой» печати`
    - Source: `Pretty print expression`
    - Suggest: `Красиво отформатировать выражение`
    - In en-US, "Pretty print expression" is an imperative: the button formats the entered expression. The Russian reads as "an expression of 'pretty' printing", a noun phrase that names something instead of describing what the button does.
- `-firefox-enterprise-brand-name` — `toolkit/toolkit/branding/brandings.ftl` — The instrumental and prepositional case forms are swapped.
    - Current: `[instrumental] корпоративном Firefox [prepositional] корпоративным Firefox`
    - Source: `Firefox Enterprise`
    - Suggest: `[instrumental] корпоративным Firefox [prepositional] корпоративном Firefox`
    - The instrumental form should be «корпоративным» and the prepositional «корпоративном». As it stands, «Подробнее о { -firefox-enterprise-brand-name }» gives the ungrammatical «о корпоративным Firefox».
- `appearance-browser-icon-entry-group` — `browser/browser/preferences/browserIcon.ftl` — The Windows desktop is rendered as «рабочий экран» instead of the standard «рабочий стол».
    - Current: `рабочего экрана`
    - Source: `description: Choose a custom icon for your taskbar, desktop and start menu. label: Browser icon`
    - Suggest: `рабочего стола`
    - The developer comment says this is the Windows desktop. In Windows terminology that is «рабочий стол»; «рабочий экран» is the mobile home-screen term.
- `newtab-section-unfollow-button-label` — `browser/browser/newtab/newtab.ftl` — An en dash is used as a punctuation dash where the locale convention is an em dash.
    - Current: `В подписках – отписаться`
    - Source: `aria-label: Following: Unfollow { $topic }`
    - Suggest: `В подписках — отписаться`
    - The ru convention is the em dash (168 em vs 5 en).
- `experimental-features-ime-search-description` — `toolkit/toolkit/firefoxlabs/features.ftl` — An en dash is used as a punctuation dash where the locale convention is an em dash.
    - Current: `Input Method Editor – редактор`
    - Source: `An IME (Input Method Editor) is a tool that allows you to enter complex symbols, such as those used in East Asian or Indic written languages, using a standard keyboard. Enabling this experiment will keep the address bar…`
    - Suggest: `Input Method Editor — редактор`
    - The ru convention is the em dash, and the same sentence already uses an em dash elsewhere.

### ✅ Fixed since the last run (4)

- `permissions-site-app-links-desc` — `browser/browser/preferences/permissions.ftl` — The instruction uses an infinitive («Удалить») where it needs the formal imperative.
    - Current: `Удалить сайт, чтобы он мог запросить это снова.`
    - Source: `These sites are blocked from asking to open app links, like email (mailto:). Remove a site to allow it to ask again.`
    - Suggest: `Удалите сайт, чтобы он мог запросить это снова.`
    - "Remove a site to allow it to ask again" tells the user what to do. In this sentence the infinitive is ungrammatical, and the locale addresses the user in the formal register.
- `permissions-site-app-links-window` — `browser/browser/preferences/permissions.ftl` — The window title uses a hyphen-minus where the locale uses an em dash.
    - Current: `Настройки - Заблокированные`
    - Source: `style: { permissions-window2.style } title: Settings - Blocked Sites for App Links`
    - Suggest: `Настройки — Заблокированные`
    - The ru locale convention is an em dash. A spaced hyphen here is a typographic error.
- `-firefox-enterprise-brand-name` — `toolkit/toolkit/branding/brandings.ftl` — Product name Firefox Enterprise is translated instead of kept as a brand.
    - Current: `Корпоративный Firefox`
    - Source: `Firefox Enterprise`
    - Suggest: `Firefox Enterprise`
    - Brand/product names are not translated; 'Firefox Enterprise' is a product name, and rendering it as a descriptive phrase changes the brand.
- `experimental-features-ime-search-description` — `toolkit/toolkit/firefoxlabs/features.ftl` — ASCII hyphen inside the gloss
    - Source: `An IME (Input Method Editor) is a tool that allows you to enter complex symbols, such as those used in East Asian or Indic written languages, using a standard keyboard. Enabling this experiment will keep the address bar…`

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
| Files | 347 |
| Strings | 17,491 |
| Missing strings | 0 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 0 |
| Text quoting a UI label that no longer matches | 1 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 167 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 4 |

### Completeness

The locale is complete against the en-US source.

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `guillemet` 1122, `straight-double` 28, `curly-single` 5, `curly-double` 4 | **guillemet** |
| apostrophe | `typographic` 9, `straight` 15 | _mixed_ |
| ellipsis | `char` 419, `ascii` 5 | **char** |
| dash | `em` 136, `en` 7 | **em** |
| nbsp | `total` 5, `before-punctuation` 2, `space-before-punctuation` 7 | _mixed_ |
| register | `informal` 1008, `formal` 3442 | **formal** |

---

## 2. Systemic items (decisions, not line items)

- **accesskey — 167 strings** — 167 strings. The locale kept en-US access keys rather than remapping them to its own labels. Remapping is a single decision for the locale team; it is not tracked as individual defects.
    - Affected: `addon-install-or-update-from-file`, `addressbar-locbar-engines-option-1`, `addressbar-locbar-showrecentsearches-option-2`, `appmenu-theme-installed`, `appmenu-update-available2`, `appmenu-update-manual2`, `autofill-addresses-checkbox-message`, `autofill-addresses-manage-addresses-button`, `autofill-payment-methods-manage-payments-button`, `autofill-payment-methods-require-device-sign-in-checkbox`, `autofill-reauth-payment-methods-checkbox-2`, `bookmark-panel-save-button2` …and 155 more

---

## 3. Open findings (639)

> **Reads as a deliberate edit (1).** The translation makes the product assert something the en-US never said. Whether that was intended cannot be told from the text, which is the problem: a user cannot tell either. Read these first.

- `about-private-browsing-spotlight-basics-subtitle` — `browser/browser/aboutPrivateBrowsing.ftl` — "don’t clear all of your data" reversed into "do not delete any of your data".
    - Current: `не удаляют какие-либо ваши данные`
    - Source: `Private Windows help keep your browsing private from others on this device. They don’t make you anonymous or clear all of your data.`
    - Suggest: `не удаляют все ваши данные`
    - The en-US says private windows do not clear *all* of your data (i.e. some data is cleared); the Russian asserts that no data at all is deleted, which contradicts the product's behaviour.

_Also listed under their own category below._

| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 44 |
| 2 | Wrong content (says something other than the English) | 282 |
| 3 | Degraded language (grammar, spelling, terminology) | 248 |
| 4 | Cosmetic (typography, spacing) | 65 |

### A. Functional, markup, variables & plurals

- `urlbar-input-dismiss-autofill` — `browser/browser/browser.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: i label: Dismiss this suggestion`
- `urlbar-input-remove-from-history` — `browser/browser/browser.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: e label: Remove from history`
- `urlbar-view-context-menu-open-in-container-tab` — `browser/browser/browser.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: i label: Open in New Container Tab`
- `urlbar-view-context-menu-open-in-tab` — `browser/browser/browser.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: w label: Open in New Tab`
- `main-context-menu-link-send-to-mobile` — `browser/browser/browserContext.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: n label: Send Link to Mobile`
- `main-context-menu-send-to-mobile-2` — `browser/browser/browserContext.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: n label: Send to Mobile`
- `fxviewtabrow-send-to-mobile` — `browser/browser/fxviewTabList.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `(value): Send to Mobile accesskey: n`
- `genai-menu-ask-generic-2` — `browser/browser/genai.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: z label: Ask AI Chatbot`
- `genai-menu-ask-provider-2` — `browser/browser/genai.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: z label: Ask { $provider }`
- `genai-menu-ask-smart-window` — `browser/browser/genai.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: z label: Ask…`
- `genai-menu-no-provider-2` — `browser/browser/genai.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: z label: Ask an AI Chatbot`
- `newtab-sports-widget-group-a` — `browser/browser/newtab/newtab.ftl` — Cyrillic А while groups B–L all use Latin letters
    - Source: `Group A`
- `newtab-widget-lists-completed-list` — `browser/browser/newtab/newtab.ftl` — the parentheses of the en-US format are dropped, leaving a bare number
    - Source: `Completed ({ $number })`
- `mr2022-onboarding-live-language-switch-to` — `browser/browser/newtab/onboarding.ftl` — onboarding-live-language-button-label-downloading, onboarding-live-language-installing, mr2022-onboarding-live-language-switch-to — onboarding.ftl — stray square brackets around { $negotiatedLanguage } that are not in en-US (mr2022-onboarding-live-language-continue-in has none)
    - Source: `Switch to { $negotiatedLanguage }`
- `onboarding-live-language-button-label-downloading` — `browser/browser/newtab/onboarding.ftl` — onboarding-live-language-button-label-downloading, onboarding-live-language-installing, mr2022-onboarding-live-language-switch-to — onboarding.ftl — stray square brackets around { $negotiatedLanguage } that are not in en-US (mr2022-onboarding-live-language-continue-in has none)
    - Source: `Downloading the language pack for { $negotiatedLanguage }…`
- `onboarding-live-language-installing` — `browser/browser/newtab/onboarding.ftl` — onboarding-live-language-button-label-downloading, onboarding-live-language-installing, mr2022-onboarding-live-language-switch-to — onboarding.ftl — stray square brackets around { $negotiatedLanguage } that are not in en-US (mr2022-onboarding-live-language-continue-in has none)
    - Source: `Installing the language pack for { $negotiatedLanguage }…`
- `data-collection-backlogged-crash-reports` — `browser/browser/preferences/preferences.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: c description: This helps { -vendor-short-name } diagnose and fix issues with the browser. Reports may include personal or sensitive data. label: Automatically send crash reports`
- `history-shutdown-exceptions` — `browser/browser/preferences/preferences.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: x label: Manage Exceptions`
- `network-proxy-connection-settings2` — `browser/browser/preferences/preferences.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: p description: Changing these settings may cause connections issues label: Configure proxy`
- `preferences-doh-manage-exceptions2` — `browser/browser/preferences/preferences.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: x label: Manage exceptions`
- `preferences-fonts-size` — `browser/browser/preferences/preferences.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: s label: Font size`
- `privacy-panel-breach-alerts` — `browser/browser/preferences/preferences.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: s label: Show breach messages`
- `sitedata-cookies-exceptions3` — `browser/browser/preferences/preferences.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: x description: Choose how specific sites handle cookies and site data. label: Manage exceptions`
- `sitedata-delete-on-close2` — `browser/browser/preferences/preferences.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: c label: Clear cookies and site data every time you close { -brand-short-name }`
- `sitedata-settings3` — `browser/browser/preferences/preferences.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: s label: Clear data for specific sites`
- `update-application-suppress-prompts-2` — `browser/browser/preferences/preferences.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: n label: Show fewer update reminders`
- `windows-launch-on-login-open-new-tab` — `browser/browser/preferences/preferences.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: n label: Also open a new tab`
- `tab-context-close-duplicate-tabs2` — `browser/browser/tabContextMenu.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: x label: Close Duplicates of This Tab`
- `tab-context-close-n-tabs2` — `browser/browser/tabContextMenu.ftl` — The accesskey uses a Cyrillic "С" instead of the Latin "C" from the source, which will not match the Latin label characters.
    - Current: `accesskey: С`
    - Source: `accesskey: C label: {$tabCount ->} [1] Close [other] Close { $tabCount } Tabs`
    - Suggest: `accesskey: C`
    - Per the locale's systemic decision access keys are kept from English; a Cyrillic homoglyph is not the English key and cannot match the label.
- `tab-context-move-split-view` — `browser/browser/tabContextMenu.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: v label: Move Split View to`
- `tab-context-move-tabs2` — `browser/browser/tabContextMenu.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: v label: {$tabCount ->} [1] Move Tab to [other] Move { $tabCount } Tabs to`
- `tab-context-open-in-new-container-tab2` — `browser/browser/tabContextMenu.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: e label: Open in a New Container Tab`
- `tab-context-send-to-device2` — `browser/browser/tabContextMenu.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: n label: Send to Your Devices`
- `tab-context-send-to-mobile` — `browser/browser/tabContextMenu.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: n label: {$tabCount ->} [1] Send to Mobile [other] Send { $tabCount } Tabs to Mobile`
- `tab-context-share-selected-tabs` — `browser/browser/tabContextMenu.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: a label: Create Shareable Link`
- `tab-context-unpin-tab2` — `browser/browser/tabContextMenu.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: p label: Unpin`
- `tab-context-reverse-split-view` — `browser/browser/tabbrowser.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: r label: Reverse Tabs`
- `tabbrowser-context-unmute-tab2` — `browser/browser/tabbrowser.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `accesskey: m label: Unmute`
- `about-glean-about-data-list-item-dictionary` — `toolkit/toolkit/about/aboutGlean.ftl` — the link text is just { -glean-brand-name }, dropping "Dictionary", so the link no longer names its target
    - Source: `To browse the list of data collected by { -glean-brand-name } per application, please consult the <a data-l10n-name="glean-dictionary-link">{ -glean-brand-name } Dictionary</a>.`
- `about-glean-label-for-ping-names` — `toolkit/toolkit/about/aboutGlean.ftl` — the second clause has no predicate at all ("…а по умолчанию для всех остальных метрик пинг metrics"), plus a stray trailing space
    - Source: `Select from the preceding list the ping your instrumentation is in. If it’s in a <a data-l10n-name="custom-ping-link">custom ping</a>, choose that one. Otherwise, the default for <code>event</code> metrics is the <code>…`
- `about-glean-profiler-explanation` — `toolkit/toolkit/about/aboutGlean.ftl` — guillemets wrapped around <q>…</q>, which renders its own quotes → double-quoted text
    - Source: `To see a full view of all recorded metrics, you can use the { -profiler-brand-name }. First you must <a data-l10n-name="firefox-profiler-link">capture a performance profile</a>. Once you capture the profile, select <q>M…`
    - Suggest: `double-quoted text`
- `about-telemetry-no-search-results` — `toolkit/toolkit/about/aboutTelemetry.ftl` — square brackets around { $sectionName } where en-US and the sibling about-telemetry-no-data-to-display use guillemets
    - Current: `{ $sectionName }`
    - Source: `Sorry! There are no results in { $sectionName } for “{ $currentSearchText }”`
- `webauthn-allow` — `toolkit/toolkit/webauthnDialog.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `(value): Allow accesskey: A`
- `webauthn-block` — `toolkit/toolkit/webauthnDialog.ftl` — Access keys. The locale remaps access keys to Cyrillic thoroughly — 998 of 1052 are Cyrillic, and 88% of those appear in their own label. The actionable subset is the 34 access keys still carrying the en-US Latin letter, which a user typing in a Cyrillic layout cannot reach: tab-context-unpin-tab2, tab-context-open-in-new-container-tab2, tab-context-close-duplicate-tabs2, tab-context-move-tabs2,…
    - Source: `(value): Block accesskey: B`

### B. Mistranslation, reversed meaning, wrong names & brand

- `about-logins-confirm-delete-all-dialog-checkbox-label` — `browser/browser/aboutLogins.ftl` — The [one] variant (used for 21, 31, … passwords) uses singular 'пароль' instead of plural 'пароли'.
    - Current: `[one] Да, удалить пароль`
    - Source: `{$count ->} [1] Yes, delete password [other] Yes, delete passwords`
    - Suggest: `[one] Да, удалить пароли`
    - Exact count 1 is handled by [1]; the 'one' category covers 21, 31, etc. No number is shown, so the singular noun incorrectly says a single password is deleted.
- `about-logins-confirm-delete-all-sync-dialog-message` — `browser/browser/aboutLogins.ftl` — The [one] variant (used for 21, 31, … passwords) says 'удалит его' (it) instead of the plural 'их'.
    - Current: `[one] Это действие удалит его`
    - Source: `{$count ->} [1] This deletes it from { -brand-short-name } on every device that syncs your passwords. You can’t undo this. [other] This deletes them from { -brand-short-name } on every device that syncs your passwords.…`
    - Suggest: `[one] Это действие удалит их`
    - Exact count 1 is handled by [1]; the Russian 'one' category covers 21, 31, 101 etc., where en-US uses 'them'. The singular pronoun is wrong for those counts.
- `about-private-browsing-focus-promo-cta` — `browser/browser/aboutPrivateBrowsing.ftl` — a button label as a noun. Current: Скачивание { -focus-brand-name } → Suggest: Скачать { -focus-brand-name }
    - Current: `Скачивание { -focus-brand-name }`
    - Source: `Download { -focus-brand-name }`
    - Suggest: `Скачать { -focus-brand-name }`
- `about-private-browsing-spotlight-basics-activity-seen` — `browser/browser/aboutPrivateBrowsing.ftl` — "Some activity may still be seen by sites…" mistranslated as "Some sites … may track some activity".
    - Current: `Некоторые сайты, поисковые системы, интернет-провайдеры или ваш работодатель могут отслеживать некоторую активность.`
    - Source: `Some activity may still be seen by sites, search engines, internet providers, or your employer.`
    - Suggest: `Некоторая активность всё же может быть видна сайтам, поисковым системам, интернет-провайдерам или вашему работодателю.`
    - In the source "some" qualifies the activity, not the sites, and the verb is "be seen", not "track"; the Russian moves the quantifier and states that these parties actively track the user.
- `about-private-browsing-spotlight-basics-no-sell-data` — `browser/browser/aboutPrivateBrowsing.ftl` — "participating sites" rendered as "сайты участников" (sites of participants) instead of "участвующие сайты".
    - Current: `сайты участников`
    - Source: `{ -brand-short-name } automatically asks participating sites not to sell or share your personal data.`
    - Suggest: `участвующие сайты`
    - Per the developer comment, "participating sites" means websites that honor GPC signals; "сайты участников" names sites belonging to some participants instead.
- `about-private-browsing-spotlight-basics-subtitle` — `browser/browser/aboutPrivateBrowsing.ftl` — "don’t clear all of your data" reversed into "do not delete any of your data".
    - Current: `не удаляют какие-либо ваши данные`
    - Source: `Private Windows help keep your browsing private from others on this device. They don’t make you anonymous or clear all of your data.`
    - Suggest: `не удаляют все ваши данные`
    - The en-US says private windows do not clear *all* of your data (i.e. some data is cleared); the Russian asserts that no data at all is deleted, which contradicts the product's behaviour.
- `restart-required-multiple-instances-answer` — `browser/browser/aboutRestartRequired.ftl` — "the open one can be left on an older version" mistranslated as a permission/action "the open one can be left" addressed to the user.
    - Current: `открытый можно оставить в более старой версии`
    - Source: `If one profile or instance updates while another is still open, the open one can be left on an older version. Restarting keeps everything on the same version.`
    - Suggest: `открытый может остаться на более старой версии`
    - The en-US describes an unwanted outcome (the still-open instance ends up running an older version); the Russian impersonal "можно оставить" says it is permissible to leave it on the older version.
- `restart-required-single-instance-answer-2` — `browser/browser/aboutRestartRequired.ftl` — The Russian makes { -brand-short-name } the operating system being updated instead of the object of the OS update.
    - Current: `при обновлении вашей операционной системы { -brand-short-name }`
    - Source: `This can happen during a long browsing session, or when your operating system updates { -brand-short-name }. Restarting keeps { -brand-short-name } secure and working normally.`
    - Suggest: `когда ваша операционная система обновляет { -brand-short-name }`
    - en-US: "when your operating system updates { -brand-short-name }" — the OS updates Firefox; the translation reads "when updating your operating system Firefox".
- `about-unloads-learn-more` — `browser/browser/aboutUnloads.ftl` — about-unloads-page-title, about-unloads-intro, about-unloads-learn-more — aboutUnloads.ftl — the feature unloads tabs in general. Current: Выгрузка вкладки → Suggest: Выгрузка вкладок
    - Current: `Выгрузка вкладки`
    - Source: `See <a data-l10n-name="doc-link">Tab Unloading</a> to learn more about the feature and this page.`
    - Suggest: `Выгрузка вкладок`
- `about-unloads-page-title` — `browser/browser/aboutUnloads.ftl` — about-unloads-page-title, about-unloads-intro, about-unloads-learn-more — aboutUnloads.ftl — the feature unloads tabs in general. Current: Выгрузка вкладки → Suggest: Выгрузка вкладок
    - Current: `Выгрузка вкладки`
    - Source: `Tab Unloading`
    - Suggest: `Выгрузка вкладок`
- `ai-window-delete-all-memories-message` — `browser/browser/aiFeatures.ftl` — the comment requires the quoted "Learn from…" text to match the two settings labels; the ru quotes «Узнать из…», which matches neither
    - Source: `Existing memories will be deleted. If you don’t want any new memories created, uncheck the options to “Learn from…” in { -smart-window-brand-name } settings.`
- `ai-window-memories-section` — `browser/browser/aiFeatures.ftl` — en-US "can learn from your activity". Current: { -brand-short-name } может учиться на своей работе (learn from its own work) → Suggest: …может учиться на основе вашей активности
    - Current: `{ -brand-short-name } может учиться на своей работе`
    - Source: `description: { -brand-short-name } can learn from your activity to create memories. They’re used to help personalize responses and are stored locally on this device. label: Memories`
    - Suggest: `…может учиться на основе вашей активности`
- `ai-window-memories-section-v2` — `browser/browser/aiFeatures.ftl` — The purpose clause "to create memories" was rendered as a complement of "activity" ("your activity of creating memories").
    - Current: `обучаться на основе ваших действий по созданию воспоминаний`
    - Source: `description: { -brand-short-name } can learn from your activity to create memories. They’re used to help tailor your experience and are stored locally on your device. label: Memories`
    - Suggest: `обучаться на основе ваших действий, чтобы создавать воспоминания`
    - en-US: learns from your activity in order to create memories. The Russian says it learns from your activities of creating memories, which is a different meaning.
- `smart-window-model-gemini` — `browser/browser/aiFeatures.ftl` — The idiom "when you're moving fast" (in a hurry) was translated literally as physically moving at speed.
    - Current: `когда вы быстро движетесь`
    - Source: `description: Quick answers when you’re moving fast. Full name: { $model } by { $ownerName } label: { $shortName }`
    - Suggest: `когда вы спешите`
    - "Moving fast" here means being in a hurry. "быстро движетесь" describes physical motion.
- `smart-window-model-radio-group` — `browser/browser/aiFeatures.ftl` — "Assistant model" rendered as "Модель-помощник", which reverses the modifier relationship.
    - Current: `Модель-помощник`
    - Source: `aria-label: Assistant model`
    - Suggest: `Модель помощника`
    - en-US "Assistant model" means the model used by the assistant (a radio group selecting the assistant's model), not a model that is an assistant.
- `aiwindow-input-model-select-fast-description` — `browser/browser/aiWindow.ftl` — The idiom "when you're moving fast" was translated literally as physical motion.
    - Current: `когда вы быстро движетесь`
    - Source: `Quick answers when you’re moving fast`
    - Suggest: `когда вы спешите`
    - "Moving fast" means being in a hurry, not moving physically.
- `aiwindow-starter-writing-improve` — `browser/browser/aiWindow.ftl` — Current: Улучши правописание (spelling) → Suggest: Улучши текст
    - Current: `Улучши правописание`
    - Source: `Improve writing`
    - Suggest: `Улучши текст`
- `smartwindow-onboarding-default-window` — `browser/browser/aiWindow.ftl` — The brand name is attached to "other apps", so the string reads as "other Firefox apps" instead of "when Firefox starts".
    - Current: `Использовать его при запуске, перезапуске или открытии ссылок из других приложений { -brand-short-name }.`
    - Source: `description: Use it when { -brand-short-name } starts, restarts, or opens links from other apps. label: Start in { -smart-window-brand-name }`
    - Suggest: `Использовать его, когда { -brand-short-name } запускается, перезапускается или открывает ссылки из других приложений.`
    - en-US: use it when Firefox starts, restarts, or opens links from other apps. In the Russian, the brand name modifies "other apps".
- `smartwindow-onboarding-model-gemini-description` — `browser/browser/aiWindow.ftl` — The idiom "when you're moving fast" was translated literally as physical motion.
    - Current: `когда вы быстро движетесь`
    - Source: `Quick answers when you’re moving fast`
    - Suggest: `когда вы спешите`
    - "Moving fast" means being in a hurry, not moving physically.
- `action-log-read-page` — `browser/browser/aiWindowContent.ftl` — the dev comment says "Read is past tense, to indicate that the action has been completed", but the value uses the same aspect as the in-progress action-log-reading-page. Current: Чтение содержимого страницы → Suggest: Содержимое страницы прочитано
    - Current: `Чтение содержимого страницы`
    - Source: `Read page content`
    - Suggest: `Содержимое страницы прочитано`
- `action-log-searching-history` — `browser/browser/aiWindowContent.ftl` — aiWindowContent.ftl and appmenu-search-history (.label) — appmenu.ftl — en-US "Searching history" / "Search history". Current (both): Журнал поиска (= search log) → Suggest: Поиск в журнале
    - Current: `Журнал поиска`
    - Source: `Searching history`
    - Suggest: `Поиск в журнале`
- `smartwindow-nl-retry-group-tabs-message` — `browser/browser/aiWindowContent.ftl` — smartwindow-nl-retry-message, smartwindow-nl-retry-group-tabs-message — aiWindowContent.ftl — the UI "card" became "карта" (map). Suggest: карточке
    - Source: `If you still want to group tabs, choose <strong>Retry</strong> and select which ones in the card that opens.`
- `smartwindow-nl-retry-message` — `browser/browser/aiWindowContent.ftl` — smartwindow-nl-retry-message, smartwindow-nl-retry-group-tabs-message — aiWindowContent.ftl — the UI "card" became "карта" (map). Suggest: карточке
    - Source: `If you still want to close tabs, choose <strong>Retry</strong> and make your selection in the card that opens.`
- `appmenu-help-and-report-header` — `browser/browser/appmenu.ftl` — appmenu.ftl — the "Report" half is dropped. Current: Помощь и поддержка → Suggest: Справка и жалобы
    - Current: `Помощь и поддержка`
    - Source: `title: Help and Report`
    - Suggest: `Справка и жалобы`
- `appmenu-referrals2` — `browser/browser/appmenu.ftl` — Menu label uses «Поделитесь { -brand-product-name }» without the required instrumental case, so the brand name is left in the wrong grammatical form.
    - Current: `Поделитесь { -brand-product-name }`
    - Source: `accesskey: r label: Share { -brand-product-name }`
    - Suggest: `Поделитесь { -brand-product-name(case: "ablative") }`
    - The verb «поделиться» governs the instrumental case («поделиться Firefox'ом» / «поделиться браузером»); the brand term supports a $case parameter per the locale conventions, and omitting it produces an ungrammatical nominative form.
- `appmenu-search-history` — `browser/browser/appmenu.ftl` — The label is translated as "history of searches" when it should mean "search through history".
    - Current: `Журнал поиска`
    - Source: `label: Search History`
    - Suggest: `Поиск по журналу`
    - The developer comment says this item lets you search through the browser's history. "Журнал поиска" names a log of past searches, which is a different thing.
- `appmenuitem-help-and-report` — `browser/browser/appmenu.ftl` — appmenu.ftl — the "Report" half is dropped. Current: Помощь и поддержка → Suggest: Справка и жалобы
    - Current: `Помощь и поддержка`
    - Source: `label: Help and Report`
    - Suggest: `Справка и жалобы`
- `default-browser-notification-privacy-body-text` — `browser/browser/backgroundtasks/defaultagent.ftl` — en-US "Your default changed" is singular. Current: Ваши браузеры по умолчанию изменены. → Suggest: Ваш браузер по умолчанию изменён.
    - Current: `Ваши браузеры по умолчанию изменены.`
    - Source: `Your default changed. Come back to { -brand-short-name } for built-in privacy and protection.`
    - Suggest: `Ваш браузер по умолчанию изменён.`
- `backup-service-error-recovery-failed` — `browser/browser/backupSettings.ftl` — it is the user's data that couldn't be restored, not Firefox. Current heading: Не удалось восстановить { -brand-short-name } → Suggest: { -brand-short-name } не смог выполнить восстановление, and in the message …попробуйте восстановить данные из резервной копии снова
    - Current: `Не удалось восстановить { -brand-short-name }`
    - Source: `heading: { -brand-short-name } couldn’t restore message: Restart { -brand-short-name } and try restoring your backup again.`
    - Suggest: `{ -brand-short-name } не смог выполнить восстановление`
- `press-tab-label` — `browser/browser/browser.ftl` — "tab" here is the Tab key. Current: Нажмите вкладку для выбора: → Suggest: Нажмите Tab для выбора: (cf. urlbar-result-action-before-tabtosearch-web)
    - Current: `Нажмите вкладку для выбора:`
    - Source: `Press tab to select:`
    - Suggest: `Нажмите Tab для выбора:`
- `trustpanel-delete-site-data-button` — `browser/browser/browser.ftl` — The button deletes data for the current site, but the plural "сайтов" suggests data for several sites.
    - Current: `Удалить данные сайтов`
    - Source: `Delete site data`
    - Suggest: `Удалить данные сайта`
    - The button opens the subview titled "Delete site data for { $host }", which this locale already translates with the singular "данные сайта". So the action applies to one site only.
- `urlbar-placeholder-search-mode-other-actions` — `browser/browser/browser.ftl` — Current: Поисковые действия → Suggest: Поиск по действиям (matching the sibling aria-labels)
    - Current: `Поисковые действия`
    - Source: `aria-label: Search actions placeholder: Enter search terms`
    - Suggest: `Поиск по действиям`
- `urlbar-result-sports-status-final` — `browser/browser/browser.ftl` — "Final" (the game has ended) is translated as "Финал", which in Russian means the deciding match of a tournament.
    - Current: `Финал`
    - Source: `Final`
    - Suggest: `Завершён`
    - This is a game status label next to "Live", so "Final" here means the game is over. "Финал" names a championship final, which is a different meaning.
- `main-context-menu-bidi-switch-text` — `browser/browser/browserContext.ftl` — translated identically to main-context-menu-bidi-switch-page, losing the text/page distinction. Same defect in menu-edit-bidi-switch-text-direction (menubar.ftl). Suggest: Переключить направление текста
    - Source: `accesskey: w label: Switch Text Direction`
    - Suggest: `.label`
- `main-context-menu-save-link` — `browser/browser/browserContext.ftl` — en-US "Save Link As…". Current: Сохранить объект как… → Suggest: Сохранить ссылку как…
    - Current: `Сохранить объект как…`
    - Source: `accesskey: k label: Save Link As…`
    - Suggest: `Сохранить ссылку как…`
- `main-context-menu-visual-search-2` — `browser/browser/browserContext.ftl` — the action searches using the image. Current: Поиск изображений с помощью { $engine } → Suggest: Найти это изображение с помощью { $engine }
    - Current: `Поиск изображений с помощью { $engine }`
    - Source: `accesskey: e label: Search Image with { $engine }`
    - Suggest: `Найти это изображение с помощью { $engine }`
- `window-zoom-command` — `browser/browser/browserSets.ftl` — the macOS Window-menu "Zoom" maximizes the window. Current: Изменить масштаб → Suggest: Масштабировать окно
    - Current: `Изменить масштаб`
    - Source: `label: Zoom`
    - Suggest: `Масштабировать окно`
- `clear-data-for-site-cookies` — `browser/browser/clearDataForSite.ftl` — as written the cookies are what sign you out. Suggest: Куки и данные сайтов — их удаление может привести к выходу из аккаунта на сайте
    - Source: `Cookies and site data, which may sign you out of the site`
- `content-sharing-modal-description-signed-in` — `browser/browser/contentSharing.ftl` — Current: Мы сделали страницу со ссылками лёгкой для передачи. → Suggest: Мы создали страницу с вашими ссылками, которой легко поделиться.
    - Current: `Мы сделали страницу со ссылками лёгкой для передачи.`
    - Source: `We made an easy to share page with your links. It can’t be edited or deleted and expires after 7 days.`
    - Suggest: `Мы создали страницу с вашими ссылками, которой легко поделиться.`
- `customize-mode-uidensity` — `browser/browser/customizeMode.ftl` — en-US "Density". Current: Значки (= Icons) → Suggest: Плотность (customize-mode-uidensity-link already uses "плотности окон")
    - Current: `Значки`
    - Source: `label: Density`
    - Suggest: `Плотность`
- `customkeys-search-input` — `browser/browser/customkeys.ftl` — customkeys-search-input (.aria-label, .placeholder) — customkeys.ftl — en-US "Search shortcuts" (dev comment: "Search is a verb"). Current: Значки поисковых систем — "search engine icons", apparently copy-pasted from search-popover in touchbar.ftl; it has nothing to do with the string → Suggest: Поиск сочетаний клавиш
    - Source: `aria-label: Search shortcuts placeholder: Search shortcuts`
    - Suggest: `Поиск сочетаний клавиш`
- `downloads-content-analysis-invalid-agent-signature-error` — `browser/browser/downloads.ftl` — The Russian says the agent couldn't verify a signature, but the source says the agent's own signature failed verification.
    - Current: `{ $agent } не смог проверить подпись`
    - Source: `File was blocked because { $agent } failed signature verification.`
    - Suggest: `{ $agent } не прошёл проверку подписи`
    - The en-US 'failed signature verification' means the agent's signature was checked and failed. 'не смог проверить подпись' makes the agent the one doing the checking, which is a different fact.
- `firefox-relay-opt-in-confirmation-enable-button` — `browser/browser/firefoxRelay.ftl` — en-US "Use email mask" (a button). Current: Используйте псевдонимы электронной почты → Suggest: Использовать псевдоним эл. почты; note firefox-relay-offer-legal-notice quotes this button as «Использовать псевдоним электронной почты», so the two currently disagree
    - Current: `Используйте псевдонимы электронной почты`
    - Source: `accesskey: U label: Use email mask`
    - Suggest: `Использовать псевдоним эл. почты`
- `firefoxview-search-text-box-clear-button` — `browser/browser/firefoxView.ftl` — en-US "Clear". Current: Удалить → Suggest: Очистить
    - Current: `Удалить`
    - Source: `title: Clear`
    - Suggest: `Очистить`
- `firefoxview-syncedtabs-adddevice-header-3` — `browser/browser/firefoxView.ftl` — en-US "Your tabs called." is a playful idiom. Current: Ваши вкладки вызваны. reads as "your tabs have been summoned" → Suggest something idiomatic, e.g. Ваши вкладки на связи. Они на вашем телефоне.
    - Current: `Ваши вкладки вызваны.`
    - Source: `Your tabs called. They’re on your phone.`
    - Suggest: `Ваши вкладки на связи. Они на вашем телефоне.`
- `genai-chatbot-summarize-sidebar-generic-subtitle` — `browser/browser/genai.ftl` — the "sparkles button". Current: по кнопке с блестками → Suggest: с блёстками (and see §3.H for the missing ё)
    - Current: `по кнопке с блестками`
    - Source: `Right-click the sparkles button in the sidebar and choose “Summarize Page”. The first time, you’ll also choose an AI chatbot.`
    - Suggest: `с блёстками`
- `genai-prompts-summarize-page` — `browser/browser/genai.ftl` — "summarize the webpage" rendered as "опиши веб-страницу" (describe the webpage) and "scannable" as "удобочитаемой".
    - Current: `опиши веб-страницу на { $url }`
    - Source: `Please summarize the webpage at { $url } using precise and concise language. Use headers and bulleted lists in the summary, to make it scannable. Maintain the meaning and factual accuracy.`
    - Suggest: `сделай краткую сводку веб-страницы на { $url }`
    - The source asks the model to summarize, not to describe; the prompt's purpose per the comment is a summary at a glance.
- `genai-settings-chat-lechat-links-2` — `browser/browser/genai.ftl` — en-US attributes the documents to "Mistral AI"; the ru drops the vendor (the older -lechat-links keeps it)
    - Source: `By choosing Mistral Vibe, you agree to the Mistral AI <a data-l10n-name="link1">Terms of Service</a> and <a data-l10n-name="link2">Privacy Policy</a>.`
- `link-preview-first-time-setup-message` — `browser/browser/genai.ftl` — "key points" as "ключевые точки" — genai.ftl — a geometric term. Affects link-preview-key-points-header, link-preview-key-points-disclaimer, link-preview-settings-key-points, link-preview-optin-message, link-preview-generation-error-missing-data-v2, link-preview-setup-faster-next-time, link-preview-first-time-setup-message (7 strings) → Suggest: ключевые моменты / основные тезисы
    - Source: `This may take a moment. You’ll see key points more quickly next time.`
    - Suggest: `ключевые моменты`
- `link-preview-generation-error-missing-data-v2` — `browser/browser/genai.ftl` — "key points" as "ключевые точки" — genai.ftl — a geometric term. Affects link-preview-key-points-header, link-preview-key-points-disclaimer, link-preview-settings-key-points, link-preview-optin-message, link-preview-generation-error-missing-data-v2, link-preview-setup-faster-next-time, link-preview-first-time-setup-message (7 strings) → Suggest: ключевые моменты / основные тезисы
    - Source: `{ -brand-short-name } can’t generate key points for this webpage.`
    - Suggest: `ключевые моменты`
- `link-preview-key-points-disclaimer` — `browser/browser/genai.ftl` — "key points" as "ключевые точки" — genai.ftl — a geometric term. Affects link-preview-key-points-header, link-preview-key-points-disclaimer, link-preview-settings-key-points, link-preview-optin-message, link-preview-generation-error-missing-data-v2, link-preview-setup-faster-next-time, link-preview-first-time-setup-message (7 strings) → Suggest: ключевые моменты / основные тезисы
    - Source: `Key points are AI-generated and may have mistakes.`
    - Suggest: `ключевые моменты`
- `link-preview-key-points-header` — `browser/browser/genai.ftl` — "key points" as "ключевые точки" — genai.ftl — a geometric term. Affects link-preview-key-points-header, link-preview-key-points-disclaimer, link-preview-settings-key-points, link-preview-optin-message, link-preview-generation-error-missing-data-v2, link-preview-setup-faster-next-time, link-preview-first-time-setup-message (7 strings) → Suggest: ключевые моменты / основные тезисы
    - Source: `Key points`
    - Suggest: `ключевые моменты`
- `link-preview-optin-message` — `browser/browser/genai.ftl` — "key points" as "ключевые точки" — genai.ftl — a geometric term. Affects link-preview-key-points-header, link-preview-key-points-disclaimer, link-preview-settings-key-points, link-preview-optin-message, link-preview-generation-error-missing-data-v2, link-preview-setup-faster-next-time, link-preview-first-time-setup-message (7 strings) → Suggest: ключевые моменты / основные тезисы
    - Source: `{ -brand-short-name } uses AI to read the beginning of the page and generate a few key points. To prioritize your privacy, this happens on your device.`
    - Suggest: `ключевые моменты`
- `link-preview-settings-key-points` — `browser/browser/genai.ftl` — "key points" as "ключевые точки" — genai.ftl — a geometric term. Affects link-preview-key-points-header, link-preview-key-points-disclaimer, link-preview-settings-key-points, link-preview-optin-message, link-preview-generation-error-missing-data-v2, link-preview-setup-faster-next-time, link-preview-first-time-setup-message (7 strings) → Suggest: ключевые моменты / основные тезисы
    - Source: `label: Allow AI to read the beginning of the page and generate key points`
    - Suggest: `ключевые моменты`
- `link-preview-setup-faster-next-time` — `browser/browser/genai.ftl` — "key points" as "ключевые точки" — genai.ftl — a geometric term. Affects link-preview-key-points-header, link-preview-key-points-disclaimer, link-preview-settings-key-points, link-preview-optin-message, link-preview-generation-error-missing-data-v2, link-preview-setup-faster-next-time, link-preview-first-time-setup-message (7 strings) → Suggest: ключевые моменты / основные тезисы
    - Source: `You’ll see key points more quickly next time.`
    - Suggest: `ключевые моменты`
- `ip-protection-bandwidth-warning-infobar-message-75` — `browser/browser/ipProtection.ftl` — several: ipprotection-summer-promo-offramp-generic-title ("built-in" modifies VPN, not the limits → Лимиты встроенного VPN…); ipprotection-feature-introduction-link-text-privacy-2 and ipprotection-location-selection-callout-description-1 hardcode "5 местоположений" where en-US says "multiple"/"several"; ipprotection-feature-introduction-link-text-captive-portal-1 drops and inverts the "hide where…
    - Source: `<strong>Getting close to your VPN limit.</strong> You have { $usageLeft } GB left. Your data will reset at the start of next month.`
    - Suggest: `Лимиты встроенного VPN…`
- `ip-protection-site-rule-window` — `browser/browser/ipProtection.ftl` — Dialog title for setting a single rule is rendered in the plural.
    - Current: `Установить правила`
    - Source: `title: Set rule`
    - Suggest: `Установить правило`
    - en-US "Set rule" is singular; the dialog sets one rule, and the add button and edit window use the singular «правило».
- `ip-protection-site-rules-list-section-1` — `browser/browser/ipProtection.ftl` — "Website rules" is rendered as the rules of one website, but the list holds rules for many sites.
    - Current: `Правила веб-сайта`
    - Source: `description: Set rules to turn VPN on or off automatically. label: Website rules`
    - Suggest: `Правила для веб-сайтов`
    - This section lists rules for multiple websites. The same term appears elsewhere as «правила для веб-сайтов» (ip-protection-delete-all-site-rules-message).
- `ipprotection-feature-introduction-description-inclusions` — `browser/browser/ipProtection.ftl` — Imperative "Set the VPN on or off" rendered as a third-person statement "Turns VPN on or off".
    - Current: `Включает или выключает VPN для определенных сайтов.`
    - Source: `Help hide your location for <a data-l10n-name="learn-more-vpn">extra privacy</a> as you browse. Set the VPN on or off for certain sites.`
    - Suggest: `Включайте или выключайте VPN для определённых сайтов.`
    - en-US instructs the user to set the VPN on or off for certain sites; the Russian asserts that the feature does it.
- `ipprotection-feature-introduction-link-text-captive-portal-1` — `browser/browser/ipProtection.ftl` — several: ipprotection-summer-promo-offramp-generic-title ("built-in" modifies VPN, not the limits → Лимиты встроенного VPN…); ipprotection-feature-introduction-link-text-privacy-2 and ipprotection-location-selection-callout-description-1 hardcode "5 местоположений" where en-US says "multiple"/"several"; ipprotection-feature-introduction-link-text-captive-portal-1 drops and inverts the "hide where…
    - Source: `Get <a data-l10n-name="learn-more-vpn">extra privacy</a> by choosing from several locations to hide where you browse.`
    - Suggest: `Лимиты встроенного VPN…`
- _…and 235 more; see `state/` for the full list._

### C. Grammar, agreement & spelling

- `about-logins-confirm-remove-all-sync-dialog-message3` — `browser/browser/aboutLogins.ftl` — about-logins-confirm-remove-all-sync-dialog-message3 (all 4 variants) — всех отображаемых здесь предупреждениях о взломе → предупреждений
    - Current: `всех отображаемых здесь предупреждениях о взломе`
    - Source: `{$count ->} [1] This will remove the password saved to { -brand-short-name } on all your synced devices. This will also remove any breach alerts that appear here. You cannot undo this action. [other] This will remove al…`
    - Suggest: `предупреждений`
- `about-logins-copy-password-os-auth-dialog-message-win` — `browser/browser/aboutLogins.ftl` — Missing comma before a subordinate clause or participial phrase: permissions-site-notification-desc, -location-desc, -xr-desc, -camera-desc, -microphone-desc (permissions.ftl, 5 strings; the speaker and cookie siblings do it correctly); startup-cache-dialog-title2 (aboutSupport.ftl); about-logins-copy-password-os-auth-dialog-message-win and contextual-manager-passwords-copy-password-os-auth-dialo…
    - Source: `To copy your password, enter your Windows login credentials. This helps protect the security of your accounts.`
    - Suggest: `-location-desc`
- `about-logins-import-report-modified2` — `browser/browser/aboutLogins.ftl` — about-logins-import-report-modified2 ([many]) — существующих записей обновлены → обновлено
    - Current: `существующих записей обновлены`
    - Source: `{$count ->} [other] <div data-l10n-name="count">{ $count }</div> <div data-l10n-name="details">Existing entries updated</div>`
    - Suggest: `обновлено`
- `active-policies-tab` — `browser/browser/aboutPolicies.ftl` — aboutPolicies.ftl — a predicative short form used as a nav label: Активны → Активные
    - Current: `Активны`
    - Source: `Active`
    - Suggest: `Активные`
- `active-policies-tab-title` — `browser/browser/aboutPolicies.ftl` — aboutPolicies.ftl — a predicative short form used as a nav label: Активны → Активные
    - Current: `Активны`
    - Source: `title: Active`
    - Suggest: `Активные`
- `about-private-browsing-cookie-banners-promo-body` — `browser/browser/aboutPrivateBrowsing.ftl` — от многих уведомлениях о куки → от многих уведомлений о куках
    - Current: `от многих уведомлениях о куки`
    - Source: `We now automatically refuse many cookie banners so you can get tracked less and go back to distraction-free browsing.`
    - Suggest: `от многих уведомлений о куках`
- `ai-window-no-memories-learning-off` — `browser/browser/aiFeatures.ftl` — Обучение через активности отключены → Обучение на основе активности отключено
    - Current: `Обучение через активности отключены`
    - Source: `description: Learning from activity is off, so { -smart-window-brand-name } isn’t creating memories. label: No memories to show`
    - Suggest: `Обучение на основе активности отключено`
- `smart-window-block-description-chats` — `browser/browser/aiFeatures.ftl` — smartwindow-nl-retry-message, restore-from-backup-profiles-disabled-message, smart-window-block-description-chats — see §3.H for the ё issues in these
    - Source: `This will delete your { -smart-window-brand-name } chats.`
- `ai-smart-form-fill-tab-select-toggle` — `browser/browser/aiWindow.ftl` — Plural 'вкладок' is used for a toggle that controls a single tab.
    - Current: `Переключить выбор вкладок для`
    - Source: `aria-label: Toggle tab selection for “{ $tabTitle }”`
    - Suggest: `Переключить выбор вкладки для`
    - The source refers to the selection of one tab, named by $tabTitle, so the word should be singular: 'вкладки'.
- `aiwindow-ai-chat-grid-grid-view` — `browser/browser/aiWindow.ftl` — aiwindow-ai-chat-grid-grid-view (.aria-label) — Переключение режим → Переключение режима
    - Current: `Переключение режим`
    - Source: `aria-label: Switch mode: Grid View tooltiptext: Grid View`
    - Suggest: `Переключение режима`
- `aiwindow-firstrun-memories-subtitle` — `browser/browser/aiWindow.ftl` — Spurious comma: before a single или in elevation-more-elevated, pleaseSelect, policy-Bookmarks, safeb-blocked-phishing-page-error-desc-override, helpus-referrals, aiwindow-firstrun-memories-subtitle; before и in mr2022-onboarding-mobile-download-subtitle, newtab-wallpaper-feature-highlight-subtitle, details-notification-hard-blocked-other; after a leading prepositional phrase in abuse-report-sett…
    - Current: `или`
    - Source: `{ -smart-window-brand-name } can learn from your chats, browsing, or both to create memories. They make answers more helpful over time.`
- `smartwindow-nl-retry-message` — `browser/browser/aiWindowContent.ftl` — smartwindow-nl-retry-message, restore-from-backup-profiles-disabled-message, smart-window-block-description-chats — see §3.H for the ё issues in these
    - Source: `If you still want to close tabs, choose <strong>Retry</strong> and make your selection in the card that opens.`
- `smartwindow-group-tabs-just-created-heading` — `browser/browser/autoTabGrouping.ftl` — Heading for a list of groups uses singular masculine "Только что создан" where the source heads a list of several groups.
    - Current: `Только что создан`
    - Source: `Just created`
    - Suggest: `Только что созданы`
    - Developer comment says it heads the list of groups the user just created; the singular masculine participle does not agree with "группы".
- `restore-from-backup-profiles-disabled-message` — `browser/browser/backupSettings.ftl` — smartwindow-nl-retry-message, restore-from-backup-profiles-disabled-message, smart-window-block-description-chats — see §3.H for the ё issues in these
    - Source: `This will replace all your current { -brand-short-name } data with your backup.`
- `decoder-doctor-no-hw-acceleration-message` — `browser/browser/browser.ftl` — The product name "Media Feature Pack" appears to begin with a Cyrillic "М" instead of the Latin "M".
    - Current: `Мedia Feature Pack`
    - Source: `To improve video quality, you may need to install Microsoft’s Media Feature Pack.`
    - Suggest: `Media Feature Pack`
    - Microsoft's product name is Latin-script. A Cyrillic homoglyph misspells the brand and breaks searching for it.
- `reset-pbm-panel-description3` — `browser/browser/browser.ftl` — 'выйдет из-под пользователя на сайтах' is an unidiomatic, garbled rendering of 'signs you out of sites'.
    - Current: `выйдет из-под пользователя на сайтах`
    - Source: `This clears your history and cookies, and signs you out of sites. Your Private Windows will close, and a fresh one will open.`
    - Suggest: `выполнит выход с сайтов`
    - 'Выйти из-под пользователя' is slang/ungrammatical in this construction; standard UI phrasing is 'выполнит выход с сайтов'.
- `trustpanel-insecure-description` — `browser/browser/browser.ftl` — the pronoun does not agree with данные. Current: Его можно просмотреть → Suggest: Их можно просмотреть
    - Current: `Его можно просмотреть`
    - Source: `The data you’re sending to this site isn’t encrypted. It could be viewed, stolen, or altered.`
    - Suggest: `Их можно просмотреть`
- `trustpanel-tracking-cookies-not-blocking-tab-header` — `browser/browser/browser.ftl` — trustpanel-tracking-cookies-not-blocking-tab-header ([one]) — { $count } межсайтовых отслеживающих куки → { $count } межсайтовый отслеживающий куки
    - Current: `{ $count } межсайтовых отслеживающих куки`
    - Source: `{$count ->} [one] { -brand-product-name } allowed { $count } cross-site tracking cookie [other] { -brand-product-name } allowed { $count } cross-site tracking cookies`
    - Suggest: `{ $count } межсайтовый отслеживающий куки`
- `requested-crash-reports-message-new` — `browser/browser/contentCrash.ftl` — requested-crash-reports-message-new ([many]) — contentCrash.ftl — { $reportCount } неотправленных отчёта → отчётов (the [few] variant is correct)
    - Current: `{ $reportCount } неотправленных отчёта`
    - Source: `{$reportCount ->} [one] You have an unsent crash report related to crashes being investigated, sending it will help us improve { -brand-product-name }. Closing this notification will ignore this report. [other] You have…`
    - Suggest: `отчётов`
- `contextual-manager-passwords-copy-password-os-auth-dialog-message-win` — `browser/browser/contextual-manager.ftl` — Missing comma before a subordinate clause or participial phrase: permissions-site-notification-desc, -location-desc, -xr-desc, -camera-desc, -microphone-desc (permissions.ftl, 5 strings; the speaker and cookie siblings do it correctly); startup-cache-dialog-title2 (aboutSupport.ftl); about-logins-copy-password-os-auth-dialog-message-win and contextual-manager-passwords-copy-password-os-auth-dialo…
    - Source: `To copy your password, enter your Windows login credentials. This helps protect the security of your accounts.`
    - Suggest: `-location-desc`
- `contextual-manager-passwords-remove-all-message` — `browser/browser/contextual-manager.ftl` — contextual-manager-passwords-remove-all-message ([few], [many]) — При этом будет удалены пароли → будут удалены
    - Current: `При этом будет удалены пароли`
    - Source: `{$total ->} [1] This will remove your password saved to { -brand-short-name } and any breach alerts. You cannot undo this action. [other] This will remove the passwords saved to { -brand-short-name } and any breach aler…`
    - Suggest: `будут удалены`
- `contextual-manager-passwords-remove-all-message-sync` — `browser/browser/contextual-manager.ftl` — о утечках → об утечках
    - Current: `о утечках`
    - Source: `{$total ->} [1] This will remove the password saved to { -brand-short-name } on all your synced devices and remove any breach alerts. You cannot undo this action. [other] This will remove all passwords saved to { -brand…`
    - Suggest: `об утечках`
- `sidebar-callout-survey-keep-website-open` — `browser/browser/featureCallout.ftl` — открытыми → открытым
    - Current: `открытыми`
    - Source: `Keep a website, like email or calendar, open in the sidebar as you browse`
    - Suggest: `открытым`
- `ip-protection-bandwidth-help-text` — `browser/browser/ipProtection.ftl` — Сбрасывается на { $maxUsage } ГБ → до { $maxUsage } ГБ
    - Current: `Сбрасывается на { $maxUsage } ГБ`
    - Source: `Resets to { $maxUsage } GB on the first of every month.`
    - Suggest: `до { $maxUsage } ГБ`
- `ip-protection-vpn-upgrade-link-1` — `browser/browser/ipProtection.ftl` — ipprotection-locations-subview-promo (.message) and ip-protection-vpn-upgrade-link-1 (.description) — ipProtection.ftl — the ungrammatical на до 5 устройствах → Suggest: не более чем на 5 устройствах
    - Current: `на до 5 устройствах`
    - Source: `description: Choose from 300+ locations and protect all your apps on up to 5 devices. label: Take protection further with { -mozilla-vpn-brand-name }`
    - Suggest: `не более чем на 5 устройствах`
- `ipprotection-bandwidth-reset-title` — `browser/browser/ipProtection.ftl` — the subject is the GB of data. Current: { $maxUsage } ГБ VPN, обновлён → Suggest: обновлены
    - Current: `{ $maxUsage } ГБ VPN, обновлён`
    - Source: `{ $maxUsage } GB of VPN, refreshed and ready to go`
    - Suggest: `обновлены`
- `ipprotection-feature-introduction-description-inclusions` — `browser/browser/ipProtection.ftl` — Missing diaeresis in "своё"/"определённых".
    - Current: `свое местоположение`
    - Source: `Help hide your location for <a data-l10n-name="learn-more-vpn">extra privacy</a> as you browse. Set the VPN on or off for certain sites.`
    - Suggest: `своё местоположение`
    - Russian spelling requires ё in "своё"; the locale otherwise uses ё consistently.
- `ipprotection-feature-introduction-description-private-browsing-3` — `browser/browser/ipProtection.ftl` — The two halves of a coordinated construction don't match: the sentence begins with a participle ("правила, включающие VPN") and continues with an infinitive ("и выключать").
    - Current: `Установите правила, включающие VPN, когда вы хотите`
    - Source: `Help hide your location as you browse. Set rules to turn on VPN when you want <a data-l10n-name="learn-more-vpn">extra privacy</a> or location-based browsing, and off when you don’t.`
    - Suggest: `Установите правила, чтобы включать VPN, когда вы хотите`
    - "правила, включающие VPN … и выключать" is ungrammatical. Both verbs need to be in the same form, e.g. "чтобы включать … и выключать".
- `ipprotection-locations-subview-promo` — `browser/browser/ipProtection.ftl` — ipprotection-locations-subview-promo (.message) and ip-protection-vpn-upgrade-link-1 (.description) — ipProtection.ftl — the ungrammatical на до 5 устройствах → Suggest: не более чем на 5 устройствах
    - Current: `на до 5 устройствах`
    - Source: `heading: Take protection further with { -mozilla-vpn-brand-name } message: Choose from 300+ locations and protect all your apps on up to 5 devices.`
    - Suggest: `не более чем на 5 устройствах`
- `ipprotection-message-default-browser-confirmation` — `browser/browser/ipProtection.ftl` — The [few] variant puts the noun in the genitive plural, so it reads "2 дополнительных VPN-местоположений", which is wrong.
    - Current: `[few] У вас { $additionalLocationsCount } дополнительных VPN-местоположений`
    - Source: `heading: {$additionalLocationsCount ->} [one] You’ve got { $additionalLocationsCount } more VPN location [other] You’ve got { $additionalLocationsCount } more VPN locations message: Thanks for making { -brand-short-name…`
    - Suggest: `[few] У вас { $additionalLocationsCount } дополнительных VPN-местоположения`
    - After 2–4 Russian uses the genitive singular: "2 местоположения", not "2 местоположений". As written, the [few] text is the same as the [many] text and is wrong for counts like 2, 3 and 4.
- `ipprotection-summer-promo-offramp-default-browser-incentive-description` — `browser/browser/ipProtection.ftl` — метоположений → местоположений
    - Current: `метоположений`
    - Source: `Make { -brand-product-name } your go-to browser and get more than 20 extra places to browse from after August 31.`
    - Suggest: `местоположений`
- `menu-application-set-as-default` — `browser/browser/menubar.ftl` — menu-application-set-as-default (.label), menu-application-referrals (.label), menu-referrals (.label) — menubar.ftl — 2nd-person imperatives in menu labels where every other label uses the infinitive
    - Source: `label: Set { -brand-shorter-name } as Default Browser`
    - Suggest: `.label`
- `cfr-doorhanger-milestone-heading2` — `browser/browser/newtab/asrouter.ftl` — cfr-doorhanger-milestone-heading2 (all three variants) — asrouter.ftl — the exclamation mark now falls mid-sentence, after the date, because the clause order was inverted.
    - Source: `{$blockedCount ->} [other] { -brand-short-name } blocked over <b>{ $blockedCount }</b> trackers since { $date }!`
- `cookie-banner-blocker-onboarding-header` — `browser/browser/newtab/asrouter.ftl` — asrouter.ftl — уведомление о куки → о куках; меньше куки → меньше кук
    - Current: `уведомление о куки`
    - Source: `{ -brand-short-name } just refused a cookie banner for you`
    - Suggest: `о куках`
- `newtab-activation-window-message-values-focus-message` — `browser/browser/newtab/newtab.ftl` — the second half is a dangling fragment with no predicate
    - Source: `{ -brand-product-name } lets you browse the way you like, with a more personal way to start your day online. Make { -brand-product-name } your own.`
- `newtab-error-fallback-info` — `browser/browser/newtab/newtab.ftl` — Missing comma before a subordinate clause or participial phrase: permissions-site-notification-desc, -location-desc, -xr-desc, -camera-desc, -microphone-desc (permissions.ftl, 5 strings; the speaker and cookie siblings do it correctly); startup-cache-dialog-title2 (aboutSupport.ftl); about-logins-copy-password-os-auth-dialog-message-win and contextual-manager-passwords-copy-password-os-auth-dialo…
    - Source: `Oops, something went wrong loading this content.`
    - Suggest: `-location-desc`
- `newtab-horoscopes-widget-open-menu-button` — `browser/browser/newtab/newtab.ftl` — The word for horoscopes is misspelled as «горскопов» in both the aria-label and the title.
    - Current: `Открыть меню горскопов`
    - Source: `aria-label: Open horoscopes menu title: Open horoscopes menu`
    - Suggest: `Открыть меню гороскопов`
    - The genitive plural of «гороскоп» is «гороскопов». The missing «о» is a spelling error, and screen readers will read it out.
- `newtab-privacy-message-first-protection` — `browser/browser/newtab/newtab.ftl` — продолжать requires an infinitive: будет продолжать блокировки → блокировать
    - Current: `будет продолжать блокировки`
    - Source: `Keep browsing, { -brand-short-name } will keep blocking.`
    - Suggest: `блокировать`
- `newtab-privacy-message-info-6` — `browser/browser/newtab/newtab.ftl` — это does not agree with данные, and en-US's factual "might" became a conditional
    - Current: `это`
    - Source: `Keep your data with { -brand-short-name }. We never sell it, but other browsers might.`
    - Suggest: `данные`
- `newtab-report-ads-reason-seen-it-too-many-times` — `browser/browser/newtab/newtab.ftl` — tense: Я вижу это слишком много раз → Я видел это слишком много раз
    - Current: `Я вижу это слишком много раз`
    - Source: `label: I’ve seen it too many times`
    - Suggest: `Я видел это слишком много раз`
- `newtab-section-mangage-topics-followed-topics-empty-state` — `browser/browser/newtab/newtab.ftl` — genitive-under-negation, and see §3.J for the follow terminology
    - Source: `You have not followed any topics yet.`
- `newtab-stocks-watchlist-full` — `browser/browser/newtab/newtab.ftl` — Plural forms use ungrammatical "Удалите одни, чтобы добавить другие" instead of the singular "одну/другую".
    - Current: `Удалите одни, чтобы добавить другие.`
    - Source: `{$limit ->} [one] You can add up to { $limit } stock. Remove one to add another. [other] You can add up to { $limit } stocks. Remove one to add another.`
    - Suggest: `Удалите одну, чтобы добавить другую.`
    - The en-US says "Remove one to add another" — singular in every plural branch; "одни"/"другие" is not valid Russian here regardless of the $limit value.
- `newtab-wallpaper-firefox-hills-dark` — `browser/browser/newtab/newtab.ftl` — Missing ё in «темным»; inconsistent with other strings in the same set that use ё («тёмно-фиолетовой»).
    - Current: `по темным холмам`
    - Source: `A fox running over dark hills`
    - Suggest: `по тёмным холмам`
    - The adjacent string newtab-wallpaper-firefox-desert-dark uses «тёмно-фиолетовой», so «темным» is an inconsistent spelling of «тёмным».
- `create-backup-screen-1-flair` — `browser/browser/newtab/onboarding.ftl` — a badge on a single tile: Рекомендуемые → Рекомендуется
    - Current: `Рекомендуемые`
    - Source: `Recommended`
    - Suggest: `Рекомендуется`
- `onboarding-refresh-tou-pin` — `browser/browser/newtab/onboarding.ftl` — Inconsistent verb form between the two plural/platform variants: infinitive "Держать" vs imperative "Добавьте".
    - Current: `[macos] Держать { -brand-short-name } в Dock`
    - Source: `{$sel_1 ->} [macos] Keep { -brand-short-name } in Dock [other] Add { -brand-short-name } to your taskbar`
    - Suggest: `[macos] Оставьте { -brand-short-name } в Dock`
    - Both en-US variants are imperative checkbox labels of the same kind ("Keep…"/"Add…"); the macOS variant uses a bare infinitive while the other uses the imperative, breaking consistency within the same message and with the sibling strings ("Открывайте", "Сохраняйте", "Держите").
- `origin-controls-option-all-domains` — `browser/browser/originControls.ftl` — origin-controls-option-all-domains (.label), origin-controls-state-no-access, origin-controls-state-always-on — originControls.ftl — en-US "site(s)" rendered as страницах, while origin-controls-state-quarantined and the toolbar tooltip in the same file correctly use сайт
    - Source: `label: On All Sites`
    - Suggest: `.label`
- `origin-controls-state-always-on` — `browser/browser/originControls.ftl` — origin-controls-option-all-domains (.label), origin-controls-state-no-access, origin-controls-state-always-on — originControls.ftl — en-US "site(s)" rendered as страницах, while origin-controls-state-quarantined and the toolbar tooltip in the same file correctly use сайт
    - Source: `Can always read and change data on this site`
    - Suggest: `.label`
- `origin-controls-state-no-access` — `browser/browser/originControls.ftl` — origin-controls-option-all-domains (.label), origin-controls-state-no-access, origin-controls-state-always-on — originControls.ftl — en-US "site(s)" rendered as страницах, while origin-controls-state-quarantined and the toolbar tooltip in the same file correctly use сайт
    - Source: `Can’t read and change data on this site`
    - Suggest: `.label`
- `policy-Bookmarks` — `browser/browser/policies/policies-descriptions.ftl` — Spurious comma: before a single или in elevation-more-elevated, pleaseSelect, policy-Bookmarks, safeb-blocked-phishing-page-error-desc-override, helpus-referrals, aiwindow-firstrun-memories-subtitle; before и in mr2022-onboarding-mobile-download-subtitle, newtab-wallpaper-feature-highlight-subtitle, details-notification-hard-blocked-other; after a leading prepositional phrase in abuse-report-sett…
    - Current: `или`
    - Source: `Create bookmarks in the Bookmarks toolbar, Bookmarks menu, or a specified folder inside them.`
- `permissions-site-notification-desc` — `browser/browser/preferences/permissions.ftl` — Missing comma before a subordinate clause or participial phrase: permissions-site-notification-desc, -location-desc, -xr-desc, -camera-desc, -microphone-desc (permissions.ftl, 5 strings; the speaker and cookie siblings do it correctly); startup-cache-dialog-title2 (aboutSupport.ftl); about-logins-copy-password-os-auth-dialog-message-win and contextual-manager-passwords-copy-password-os-auth-dialo…
    - Source: `The following websites have requested to send you notifications. You can specify which websites are allowed to send you notifications. You can also block new requests asking to allow notifications.`
    - Suggest: `-location-desc`
- `autofill-payment-methods-save-security-codes-checkbox` — `browser/browser/preferences/preferences.ftl` — Checkbox label rendered as an imperative instead of the infinitive used for settings labels.
    - Current: `label: Сохраните коды безопасности`
    - Source: `accesskey: c label: Save security codes`
    - Suggest: `label: Сохранять коды безопасности`
    - en-US "Save security codes" is a preference checkbox label; Russian settings use the infinitive "Сохранять", not the imperative "Сохраните".
- `cookie-banner-blocker-checkbox-label` — `browser/browser/preferences/preferences.ftl` — cookie-banner-blocker-checkbox-label (.label) and cookie-banner-blocker-header — preferences.ftl — prepositional instead of genitive after от, wrong number, and куки left undeclined
    - Source: `label: Automatically refuse cookie banners`
    - Suggest: `.label`
- `cookie-banner-blocker-header` — `browser/browser/preferences/preferences.ftl` — cookie-banner-blocker-checkbox-label (.label) and cookie-banner-blocker-header — preferences.ftl — prepositional instead of genitive after от, wrong number, and куки left undeclined
    - Source: `Cookie Banner Blocker`
    - Suggest: `.label`
- `open-external-link-next-to-active-tab` — `browser/browser/preferences/preferences.ftl` — open-external-link-next-to-active-tab (.label), settings-tabs-drag-to-create-tab-groups (.label) — preferences.ftl — imperatives where every other checkbox label uses the infinitive
    - Source: `label: Open links from apps next to your active tab`
    - Suggest: `.label`
- `privacy-panel-breach-alerts` — `browser/browser/preferences/preferences.ftl` — a persistent checkbox needs the imperfective: Показать → Показывать
    - Current: `Показать`
    - Source: `accesskey: s label: Show breach messages`
    - Suggest: `Показывать`
- `security-privacy-issue-warning-ech2` — `browser/browser/preferences/preferences.ftl` — скрыть, как сайты вы собираетесь посетить → какие сайты вы собираетесь посетить (also missing the final period that en-US and the parallel -doh2 have)
    - Current: `скрыть, как сайты вы собираетесь посетить`
    - Source: `description: Encrypted Client Hello helps hide what sites you’re about to visit from your network provider. label: Encrypted Client Hello is disabled`
    - Suggest: `какие сайты вы собираетесь посетить`
- `settings-tabs-drag-to-create-tab-groups` — `browser/browser/preferences/preferences.ftl` — open-external-link-next-to-active-tab (.label), settings-tabs-drag-to-create-tab-groups (.label) — preferences.ftl — imperatives where every other checkbox label uses the infinitive
    - Source: `label: Drag tabs together to create tab groups`
    - Suggest: `.label`
- `avatar-selector-custom-tab` — `browser/browser/profiles.ftl` — a dangling feminine adjective for "Custom" next to Значок: Персональная → Свой
    - Current: `Персональная`
    - Source: `Custom`
    - Suggest: `Свой`
- `briefcase-avatar-tooltip` — `browser/browser/profiles.ftl` — с портфелей → с портфелем
    - Current: `с портфелей`
    - Source: `tooltiptext: Apply briefcase avatar`
    - Suggest: `с портфелем`
- `info-known-breaches-resolved` — `browser/browser/protections.ftl` — Missing comma before a subordinate clause or participial phrase: permissions-site-notification-desc, -location-desc, -xr-desc, -camera-desc, -microphone-desc (permissions.ftl, 5 strings; the speaker and cookie siblings do it correctly); startup-cache-dialog-title2 (aboutSupport.ftl); about-logins-copy-password-os-auth-dialog-message-win and contextual-manager-passwords-copy-password-os-auth-dialo…
    - Source: `{$count ->} [one] Known data breach marked as resolved [other] Known data breaches marked as resolved`
    - Suggest: `-location-desc`
- _…and 94 more; see `state/` for the full list._

### D. Terminology, register & consistency

- `about-logins-confirm-delete-all-sync-dialog-message` — `browser/browser/aboutLogins.ftl` — The [one]/[few]/[many] variants say 'на каждом устройстве, которое…', while [1] and the single-password string say 'на всех устройствах, которые…'.
    - Current: `на каждом устройстве, которое синхронизирует ваши пароли`
    - Source: `{$count ->} [1] This deletes it from { -brand-short-name } on every device that syncs your passwords. You can’t undo this. [other] This deletes them from { -brand-short-name } on every device that syncs your passwords.…`
    - Suggest: `на всех устройствах, которые синхронизируют ваши пароли`
    - The same en-US phrase 'on every device that syncs your passwords' is worded two ways in the same dialog family; it should be consistent.
- `restart-required-multiple-instances-answer` — `browser/browser/aboutRestartRequired.ftl` — "instances" transliterated as "инстанс", inconsistent with "экземпляры" used in the sibling string.
    - Current: `Если один профиль или инстанс обновляются`
    - Source: `If one profile or instance updates while another is still open, the open one can be left on an older version. Restarting keeps everything on the same version.`
    - Suggest: `Если один профиль или экземпляр обновляется`
    - restart-required-multiple-instances-question renders "instances" as "экземплярами"; the jargon "инстанс" in the same surface is inconsistent terminology.
- `restart-required-single-instance-question` — `browser/browser/aboutRestartRequired.ftl` — "instances" transliterated as "инстансов", inconsistent with "экземпляры" used elsewhere in the same file.
    - Current: `Я не использую несколько профилей или инстансов.`
    - Source: `I don’t use multiple profiles or instances. Why is this happening?`
    - Suggest: `Я не использую несколько профилей или экземпляров.`
    - The same surface renders "instances" as "экземплярами" in restart-required-multiple-instances-question; the jargon "инстансов" is inconsistent.
- `smartwindow-group-tabs-panel-heading` — `browser/browser/autoTabGrouping.ftl` — Panel heading "Organize Tabs" rendered as an imperative sentence instead of an action/heading form.
    - Current: `Организуйте вкладки`
    - Source: `Organize Tabs`
    - Suggest: `Организовать вкладки`
    - The en-US is a heading/command, consistent with other infinitive action strings in the same panel; the imperative "Организуйте вкладки" addresses the user as instruction.
- `smartwindow-organize-tabs-button` — `browser/browser/autoTabGrouping.ftl` — Button label "Organize Tabs" rendered as an imperative addressed to the user instead of the noun-style action used for toolbar commands.
    - Current: `label: Организуйте вкладки`
    - Source: `label: Organize Tabs tooltiptext: Organize Tabs`
    - Suggest: `label: Организовать вкладки`
    - en-US "Organize Tabs" is a command label; Russian UI commands use the infinitive (compare "Создать все группы", "Разгруппировать вкладки" in the same file), not the imperative "Организуйте".
- `firefox-relay-offer-legal-notice` — `browser/browser/browser.ftl` — firefox-relay-offer-legal-notice Примечанием о конфиденциальности vs Уведомлением… in -notice-1 right below
    - Source: `By clicking “Use email mask”, you agree to the <label data-l10n-name="tos-url">Terms of Service</label> and <label data-l10n-name="privacy-url">Privacy Notice</label>.`
    - Suggest: `Примечанием о конфиденциальности`
- `quickactions-cmd-clearrecenthistory2` — `browser/browser/browser.ftl` — 3. кеш (46) vs кэш — the locale's choice is кеш; the one straggler is sitedata-heading (.description). (quickactions-cmd-clearrecenthistory2 listing both is intentional.)
    - Current: `кеш`
    - Source: `cookies, clear cookies, cache, clear cache, browsing data, clear browsing data, history, clear recent history`
    - Suggest: `кэш`
- `trustpanel-clear-cookies-description` — `browser/browser/browser.ftl` — trustpanel-clear-cookies-description and item-cookies-site-data-description use the slang разлогин where clearDataForSite.ftl uses выход из аккаунта
    - Source: `Removing cookies and site data might log you out of websites and clear shopping carts.`
- `contextual-manager-passwords-import-success-message-2` — `browser/browser/contextual-manager.ftl` — contextual-manager-passwords-import-success-message-2 Новое: vs Добавлено: in -import-success-message
    - Source: `New: { $added }, Updated: { $modified }, Duplicates: { $no_change }, Errors: { $error }`
    - Suggest: `Новое:`
- `customkeys-conflict-confirm-title` — `browser/browser/customkeys.ftl` — 9. ярлык for keyboard shortcuts — customkeys.ftl (customkeys-shortcut-unassigned, customkeys-shortcut-input, customkeys-conflict-confirm-title, customkeys-reset-all-confirm-body) and shortcuts-remove-button, where the rest uses сочетание клавиш. Worse, customkeys-conflict-confirm-body, -unusable-title, -unusable-body use ключ (a cryptographic key) for a keyboard key.
    - Current: `ярлык`
    - Source: `Remove another shortcut?`
- `customkeys-reset-all-confirm-body` — `browser/browser/customkeys.ftl` — 9. ярлык for keyboard shortcuts — customkeys.ftl (customkeys-shortcut-unassigned, customkeys-shortcut-input, customkeys-conflict-confirm-title, customkeys-reset-all-confirm-body) and shortcuts-remove-button, where the rest uses сочетание клавиш. Worse, customkeys-conflict-confirm-body, -unusable-title, -unusable-body use ключ (a cryptographic key) for a keyboard key.
    - Current: `ярлык`
    - Source: `Any custom keyboard shortcuts you’ve created will be removed.`
- `customkeys-shortcut-input` — `browser/browser/customkeys.ftl` — 9. ярлык for keyboard shortcuts — customkeys.ftl (customkeys-shortcut-unassigned, customkeys-shortcut-input, customkeys-conflict-confirm-title, customkeys-reset-all-confirm-body) and shortcuts-remove-button, where the rest uses сочетание клавиш. Worse, customkeys-conflict-confirm-body, -unusable-title, -unusable-body use ключ (a cryptographic key) for a keyboard key.
    - Current: `ярлык`
    - Source: `Shortcut for: { $keyLabel }`
- `customkeys-shortcut-unassigned` — `browser/browser/customkeys.ftl` — 9. ярлык for keyboard shortcuts — customkeys.ftl (customkeys-shortcut-unassigned, customkeys-shortcut-input, customkeys-conflict-confirm-title, customkeys-reset-all-confirm-body) and shortcuts-remove-button, where the rest uses сочетание клавиш. Worse, customkeys-conflict-confirm-body, -unusable-title, -unusable-body use ключ (a cryptographic key) for a keyboard key.
    - Current: `ярлык`
    - Source: `placeholder: Add shortcut`
- `downloads-state-blocked-parental-controls` — `browser/browser/downloads.ftl` — The feature name is written with English-style capitals instead of the Windows Russian name «Родительский контроль».
    - Current: `Родительским Контролем`
    - Source: `Blocked by Parental Controls`
    - Suggest: `Родительским контролем`
    - The developer comment asks for the name as Windows displays it. Windows in Russian uses «Родительский контроль», capitalising only the first word.
- `genai-more-actions-all-off-notice` — `browser/browser/genai.ftl` — The settings path's section name is declined ("вкладок и просмотра") instead of matching the actual section label.
    - Current: `Посетите настройки <span data-l10n-name="chevron"></span> вкладок и просмотра`
    - Source: `You won’t see this menu when you select text. Visit Settings <span data-l10n-name="chevron"></span> Tabs and browsing to show it again.`
    - Suggest: `Перейдите в «Настройки» <span data-l10n-name="chevron"></span> «Вкладки и просмотр»`
    - The chevron marks a navigation path (Settings > Tabs and browsing). Declining the section name into the genitive means the text no longer matches the UI label the user has to find.
- `ipprotecion-locations-subview-recommended-label` — `browser/browser/ipProtection.ftl` — ipprotection-location-country-button Местонахождение vs Местоположение; ipprotecion-locations-subview-recommended-label Рекомендуемые (plural) vs Рекомендуемое
    - Source: `Recommended`
    - Suggest: `Местонахождение`
- `ipprotection-location-country-button` — `browser/browser/ipProtection.ftl` — ipprotection-location-country-button Местонахождение vs Местоположение; ipprotecion-locations-subview-recommended-label Рекомендуемые (plural) vs Рекомендуемое
    - Source: `Location: { $country }`
    - Suggest: `Местонахождение`
- `lapsed-user-toast-whats-new-button` — `browser/browser/newtab/asrouter.ftl` — Button label rendered as an imperative sentence rather than a short label matching «See what’s new».
    - Current: `Ознакомьтесь с новинками`
    - Source: `See what’s new`
    - Suggest: `Что нового`
    - This is a button label; the en-US is a compact call to action, and Russian UI buttons use a short noun phrase rather than a polite imperative sentence, which also duplicates the subtitle wording «Ознакомьтесь с новыми…».
- `set-default-menu-message-row-layout-subtitle` — `browser/browser/newtab/asrouter.ftl` — set-default-menu-message-row-layout-subtitle uses конфиденциальность where the scope uses приватность
    - Source: `Get speed, safety and privacy every time you browse.`
    - Suggest: `конфиденциальность`
- `newtab-clock-widget-input-nickname2` — `browser/browser/newtab/newtab.ftl` — The label and aria-label say «Ник» (an online username) while the placeholder says «псевдоним» (an alias), and the developer comment rules out both meanings.
    - Current: `Ник (необязательно)`
    - Source: `aria-label: Nickname (optional) description: {$count ->} [one] { $count } character left [other] { $count } characters left label: Nickname (optional) placeholder: Add a nickname`
    - Suggest: `Название (необязательно)`
    - The comment says this is a custom label for a saved location (Home, Office) and must not be translated as a username or alias. «Ник» means an online username, and the placeholder uses a different term, «псевдоним», so one field has two names.
- `newtab-privacy-message-milestone-year` — `browser/browser/newtab/newtab.ftl` — newtab-privacy-message-milestone-year (all variants) — same
    - Source: `{$count ->} [one] { $count } tracker blocked this year. That’s a powerful year of protecting your privacy. [other] { $count } trackers blocked this year. That’s a powerful year of protecting your privacy.`
- `newtab-report-ads-reason-scam` — `browser/browser/newtab/newtab.ftl` — The slang loanword «Скам» is too colloquial for the UI's neutral, formal tone.
    - Current: `Скам или мошенничество`
    - Source: `label: Scam or fraudulent`
    - Suggest: `Мошенничество или обман`
    - «Скам» is internet slang. The other report reasons, and the locale in general, use neutral, formal vocabulary.
- `newtab-section-mangage-topics-followed-topics-empty-state` — `browser/browser/newtab/newtab.ftl` — newtab-section-toast-follow/-unfollow and newtab-section-mangage-topics-followed-topics-empty-state use читаете/отслеживаете while every button and aria-label uses подписаться/отписаться, per the dev comment
    - Source: `You have not followed any topics yet.`
    - Suggest: `-unfollow`
- `newtab-section-toast-follow` — `browser/browser/newtab/newtab.ftl` — newtab-section-toast-follow/-unfollow and newtab-section-mangage-topics-followed-topics-empty-state use читаете/отслеживаете while every button and aria-label uses подписаться/отписаться, per the dev comment
    - Source: `message: You’re now following { $topic }.`
    - Suggest: `-unfollow`
- `create-backup-screen-2-easy-list-1` — `browser/browser/newtab/onboarding.ftl` — fx-backup-confirmation-screen-easy-setup-item-text-1 журнал vs create-backup-screen-2-easy-list-1 история
    - Source: `Bookmarks, history, settings, and more`
    - Suggest: `журнал`
- `desktop-to-mobile-subtitle` — `browser/browser/newtab/onboarding.ftl` — sync-to-mobile-button-label vs desktop-to-mobile-subtitle — the subtitle instructs the user to select a label that doesn't match the actual button
    - Source: `Scan the QR code to download { -brand-product-name } for mobile. Once installed, select “Sync to mobile” to access your passwords, bookmarks, and more on the go.`
- `fx-backup-confirmation-screen-easy-setup-item-text-1` — `browser/browser/newtab/onboarding.ftl` — fx-backup-confirmation-screen-easy-setup-item-text-1 журнал vs create-backup-screen-2-easy-list-1 история
    - Source: `Bookmarks, history, settings, and other data included`
    - Suggest: `журнал`
- `sync-to-mobile-button-label` — `browser/browser/newtab/onboarding.ftl` — sync-to-mobile-button-label vs desktop-to-mobile-subtitle — the subtitle instructs the user to select a label that doesn't match the actual button
    - Source: `Sync to mobile`
- `policy-Authentication2` — `browser/browser/policies/policies-descriptions.ftl` — "Authentication" is rendered as «авторизацию» (authorization), while the same sentence correctly uses «аутентификации».
    - Current: `интегрированную авторизацию`
    - Source: `Configure integrated authentication for websites that support it, and which HTTP authentication schemes are disabled.`
    - Suggest: `интегрированную аутентификацию`
    - en-US says "integrated authentication". Authorization is a different concept from authentication, and the second half of the same string already uses «HTTP-аутентификации», so the string is inconsistent with itself.
- `policy-CNSA2KeyAgreementEnabled` — `browser/browser/policies/policies-descriptions.ftl` — policy-CNSA2KeyAgreementEnabled соглашение о ключе (a legal agreement) vs согласование ключей in policy-PostQuantumKeyAgreementEnabled
    - Source: `Enable the CNSA 2.0 ML-KEM-1024 key agreement for TLS.`
    - Suggest: `соглашение о ключе`
- `policy-PostQuantumKeyAgreementEnabled` — `browser/browser/policies/policies-descriptions.ftl` — policy-CNSA2KeyAgreementEnabled соглашение о ключе (a legal agreement) vs согласование ключей in policy-PostQuantumKeyAgreementEnabled
    - Source: `Enable post-quantum key agreement for TLS.`
    - Suggest: `соглашение о ключе`
- `appearance-browser-icon-entry-group` — `browser/browser/preferences/browserIcon.ftl` — The Windows desktop is rendered as «рабочий экран» instead of the standard «рабочий стол».
    - Current: `рабочего экрана`
    - Source: `description: Choose a custom icon for your taskbar, desktop and start menu. label: Browser icon`
    - Suggest: `рабочего стола`
    - The developer comment says this is the Windows desktop. In Windows terminology that is «рабочий стол»; «рабочий экран» is the mobile home-screen term.
- `search-filtering-for-add-engine` — `browser/browser/preferences/preferences.ftl` — "поисковик" (colloquial) in search-filtering-for-add-engine vs поисковая система everywhere else
    - Source: `Add Engine`
    - Suggest: `поисковая система`
- `item-cookies-site-data-description` — `browser/browser/sanitize.ftl` — trustpanel-clear-cookies-description and item-cookies-site-data-description use the slang разлогин where clearDataForSite.ftl uses выход из аккаунта
    - Source: `May sign you out of sites or empty shopping carts`
- `screenshot-toolbar-button` — `browser/browser/screenshots.ftl` — 8. скриншот vs снимок экрана — mixed inside devtools/shared/screenshot.properties (6 vs 3 entries) and between screenshots.ftl's screenshot-toolbarbutton and screenshot-toolbar-button.
    - Current: `скриншот`
    - Source: `label: Screenshot tooltiptext: Take a screenshot ({ $shortcut })`
    - Suggest: `снимок экрана`
- `share-panel-connect-device-2` — `browser/browser/sharePanel.ftl` — Menu item rendered as a noun phrase instead of an action verb.
    - Current: `label: Добавление устройства`
    - Source: `label: Add a Device`
    - Suggest: `label: Добавить устройство`
    - The en-US "Add a Device" is a clickable action that opens the device-connection flow; Russian UI convention for such commands is the imperative/infinitive "Добавить устройство", consistent with the sibling label "Поделиться…"/"Сгенерировать QR-код".
- `fxa-menu-sign-in-promo-heading` — `browser/browser/sync.ftl` — "Sync": Синхронизацию capitalized vs lowercase, inside syncSetup.properties (2 strings) and between fxa-menu-sign-in-promo-heading and sync-setup-verify-heading
    - Current: `Синхронизацию`
    - Source: `Sign in to sync`
- `sync-setup-verify-heading` — `browser/browser/sync.ftl` — "Sync": Синхронизацию capitalized vs lowercase, inside syncSetup.properties (2 strings) and between fxa-menu-sign-in-promo-heading and sync-setup-verify-heading
    - Current: `Синхронизацию`
    - Source: `Are you sure you want to sign in to sync?`
- `changes.contextmenu.copyDeclaration` — `devtools/client/changes.properties` — styleinspector.contextmenu.copyDeclaration and changes.contextmenu.copyDeclaration use декларацию where rule.jumpDeclaration.title uses объявление
    - Source: `Copy Declaration`
- `noDomMutationBreakpoints.notice` — `devtools/client/debugger.properties` — `noDomMutationBreakpoints.notice` quotes “Остановить на…” but the string it names, `watchpoints.submenu`, reads “Приостанавливаться на…”
    - Current: `Щёлкните правой кнопкой мыши по элементу в Инспекторе и выберите «Остановить на…», чтобы добавить точку останова`
    - Source: `Right click an element in the Inspector and select “Break on…” to add a breakpoint`
    - Suggest: `Приостанавливаться на…`
    - In the source this string quotes “Break on…”, which is exactly the value of `watchpoints.submenu` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `skipPausingTooltip.label` — `devtools/client/debugger.properties` — skipPausingTooltip.label / undoSkipPausingTooltip.label collapse the global Deactivate/Activate toggle onto the same strings as the per-breakpoint Disable/Enable commands, making them indistinguishable
    - Source: `Deactivate breakpoints`
- `undoSkipPausingTooltip.label` — `devtools/client/debugger.properties` — skipPausingTooltip.label / undoSkipPausingTooltip.label collapse the global Deactivate/Activate toggle onto the same strings as the per-breakpoint Disable/Enable commands, making them indistinguishable
    - Source: `Activate breakpoints`
- `colorpicker-tooltip-alpha-slider-title` — `devtools/client/inspector.ftl` — 10. Прозрачность for opacity — colorpicker-tooltip-alpha-slider-title and editorinkopacity (see §3.B).
    - Current: `Прозрачность`
    - Source: `Opacity`
- `eventsTooltip.Bubbling` — `devtools/client/inspector.properties` — storage-tree-labels-session-storage-class and eventsTooltip.Capturing vs eventsTooltip.Bubbling (participle vs noun)
    - Source: `Bubbling`
- `eventsTooltip.Capturing` — `devtools/client/inspector.properties` — storage-tree-labels-session-storage-class and eventsTooltip.Capturing vs eventsTooltip.Bubbling (participle vs noun)
    - Source: `Capturing`
- `inspector.colorSchemeSimulationLight.tooltip` — `devtools/client/inspector.properties` — inspector.colorSchemeSimulationLight.tooltip / ...Dark.tooltip render "color scheme" as тема (a distinct Firefox concept) and "simulation" as имитация, unlike rule.colorSchemeSimulation.tooltip
    - Source: `Toggle light color scheme simulation for the page`
    - Suggest: `...Dark.tooltip`
- `flexbox.backButtonLabel` — `devtools/client/layout.properties` — flexbox.flexContainer / flexbox.backButtonLabel use Flex-блок where flexbox.noFlexboxeOnThisPage uses Flex-контейнер
    - Source: `Back to Flex Container`
- `flexbox.flexContainer` — `devtools/client/layout.properties` — flexbox.flexContainer / flexbox.backButtonLabel use Flex-блок where flexbox.noFlexboxeOnThisPage uses Flex-контейнер
    - Source: `Flex Container`
- `flexbox.noFlexboxeOnThisPage` — `devtools/client/layout.properties` — flexbox.flexContainer / flexbox.backButtonLabel use Flex-блок where flexbox.noFlexboxeOnThisPage uses Flex-контейнер
    - Source: `Select a Flex container or item to continue.`
- `layout.toggleGridHighlighter` — `devtools/client/layout.properties` — layout.toggleGridHighlighter is the only place CSS Grid becomes сетка/grade in devtools
    - Source: `Toggle Grid Highlighter`
    - Suggest: `сетка`
- `eyedropper.label` — `devtools/client/menus.properties` — eyedropper.label (menus.properties) uses the term reserved for the colour picker
    - Source: `Eyedropper`
- `netmonitor.headers.status` — `devtools/client/netmonitor.properties` — webconsole.logsFilterButton.label singular Лог vs plural siblings; netmonitor.headers.status Состояние vs Статус in adjacent labels; netmonitor.toolbar.resetColumns Восстановить колонки vs Сбросить сортировку/столбца; netmonitor.ws.context.copyFrameAsHex breaks the Копировать как X pattern
    - Source: `Status`
    - Suggest: `Лог`
- `netmonitor.toolbar.resetColumns` — `devtools/client/netmonitor.properties` — webconsole.logsFilterButton.label singular Лог vs plural siblings; netmonitor.headers.status Состояние vs Статус in adjacent labels; netmonitor.toolbar.resetColumns Восстановить колонки vs Сбросить сортировку/столбца; netmonitor.ws.context.copyFrameAsHex breaks the Копировать как X pattern
    - Source: `Reset Columns`
    - Suggest: `Лог`
- `netmonitor.ws.context.copyFrameAsHex` — `devtools/client/netmonitor.properties` — webconsole.logsFilterButton.label singular Лог vs plural siblings; netmonitor.headers.status Состояние vs Статус in adjacent labels; netmonitor.toolbar.resetColumns Восстановить колонки vs Сбросить сортировку/столбца; netmonitor.ws.context.copyFrameAsHex breaks the Копировать как X pattern
    - Source: `Copy as Hex`
    - Suggest: `Лог`
- `throttling.profile.description` — `devtools/client/network-throttling.properties` — закачка (colloquial) does not pair with выгрузка
    - Current: `закачка`
    - Source: `download %1$S%2$S, upload %3$S%4$S, latency %5$Sms`
    - Suggest: `выгрузка`
- `responsive.changeDevicePixelRatio` — `devtools/client/responsive.properties` — responsive.leftAlignViewport / responsive.changeDevicePixelRatio leave viewport Latin while responsive.rotate / responsive.screenshot use окно просмотра
    - Source: `Change device pixel ratio of the viewport`
- `responsive.leftAlignViewport` — `devtools/client/responsive.properties` — responsive.leftAlignViewport / responsive.changeDevicePixelRatio leave viewport Latin while responsive.rotate / responsive.screenshot use окно просмотра
    - Source: `Left-align Viewport`
- `responsive.rotate` — `devtools/client/responsive.properties` — responsive.leftAlignViewport / responsive.changeDevicePixelRatio leave viewport Latin while responsive.rotate / responsive.screenshot use окно просмотра
    - Source: `Rotate viewport`
- `responsive.screenshot` — `devtools/client/responsive.properties` — responsive.leftAlignViewport / responsive.changeDevicePixelRatio leave viewport Latin while responsive.rotate / responsive.screenshot use окно просмотра
    - Source: `Take a screenshot of the viewport`
- `storage-tree-labels-session-storage` — `devtools/client/storage.ftl` — storage-tree-labels-session-storage-class and eventsTooltip.Capturing vs eventsTooltip.Bubbling (participle vs noun)
    - Source: `Session Storage`
- _…and 22 more; see `state/` for the full list._

### E. Typography, punctuation & spacing

- `community-exp` — `browser/browser/aboutDialog.ftl` — Locale-only double spaces: community-exp (aboutDialog.ftl), inactive-css-no-size-containment-fix and -fix-1 (tooltips.ftl), rights-intro-point-1 (aboutRights.ftl), settings-pp-not-wanted (toolkit/preferences/preferences.ftl), perftools-onboarding-message (double space after the colon), genai-settings-chat-lechat-links (genai.ftl), languages-code-format (.label, languages.ftl), CSPROTrustedTypesPo…
    - Source: `<label data-l10n-name="community-exp-mozillaLink">{ -vendor-short-name }</label> is a <label data-l10n-name="community-exp-creditsLink">global community</label> working together to keep the Web open, public and accessib…`
- `helpus-referrals2` — `browser/browser/aboutDialog.ftl` — Superfluous comma before the coordinating conjunction «или» in a two-part enumeration.
    - Current: `</label>, <label data-l10n-name="helpus-getInvolvedLink">присоединяйтесь!</label>`
    - Source: `Want to help? <label data-l10n-name="helpus-donateLink">Make a donation</label>, <label data-l10n-name="helpus-shareFirefoxLink">share { -brand-product-name }</label>, or <label data-l10n-name="helpus-getInvolvedLink">g…`
    - Suggest: `</label> <label data-l10n-name="helpus-getInvolvedLink">присоединяйтесь!</label>`
    - In Russian a comma is not placed before a single «или» joining homogeneous members; the en-US comma before "or" reflects English punctuation rules only. The comma should move: «Сделайте пожертвование, поделитесь … или присоединяйтесь!»
- `ai-smart-form-fill-error-description` — `browser/browser/aiWindow.ftl` — UI label is not in guillemets, unlike the same label in the sibling string.
    - Current: `выберите Заполнять из источников.`
    - Source: `Something went wrong. To try again, select a form field and choose Fill from sources.`
    - Suggest: `выберите «Заполнять из источников».`
    - The locale puts quoted UI labels in guillemets, and ai-smart-form-fill-no-changes-description quotes this same label as «Заполнять из источников».
- `ai-smart-form-fill-review-description` — `browser/browser/aiWindow.ftl` — Stray space before the period in the singular variant.
    - Current: `{ $count } поля .`
    - Source: `{$count ->} [one] We found suggestions for { $count } field. Edit or delete anything that’s not correct. [other] We found suggestions for { $count } fields. Edit or delete anything that’s not correct.`
    - Suggest: `{ $count } поля.`
    - There is a space between the word and the full stop in the [one] variant, which a user will see; the other variants don't have it.
- `default-browser-agent-task-description` — `browser/browser/backgroundtasks/defaultagent.ftl` — “default-browser-agent.enabled” and “DisableDefaultBrowserAgent” → « »
    - Current: `“DisableDefaultBrowserAgent”`
    - Source: `The Default Browser Agent task checks when the default changes from { -brand-short-name } to another browser. If the change happens under suspicious circumstances, it will prompt users to change back to { -brand-short-n…`
    - Suggest: `« »`
- `settings-data-backup-in-progress-button` — `browser/browser/backupSettings.ftl` — `settings-data-backup-in-progress-button` uses three dots where this locale uses …
    - Current: `Выполняется резервное копирование...`
    - Source: `Backup in progress…`
    - Suggest: `…`
    - The tree uses … 419 times against 5 ASCII runs.
- `content-analysis-panel-text-styled2` — `browser/browser/browser.ftl` — Missing comma before the subordinate clause introduced by "чтобы".
    - Current: `<b>{ $agentName }</b> чтобы контролировать`
    - Source: `Your organization uses <b>{ $agentName }</b> to control how sensitive data may be shared. <a data-l10n-name="info">Learn more</a>`
    - Suggest: `<b>{ $agentName }</b>, чтобы контролировать`
    - Russian punctuation requires a comma before "чтобы" introducing a purpose clause.
- `contextual-manager-password-login-line-with-alert` — `browser/browser/contextual-manager.ftl` — (предупреждение) lowercase while the origin/username variants capitalize it
    - Source: `aria-label: Copy password (Warning) title: Copy password (Warning)`
- `sidebar-callout-survey-features-question` — `browser/browser/featureCallout.ftl` — same
    - Source: `The following are potential sidebar features. Which would improve your productivity in { -brand-short-name } the most?`
- `firefoxview-opentabs-bookmarked-pinned-tab` — `browser/browser/firefoxView.ftl` — firefoxview-opentabs-bookmarked-pinned-tab vs -bookmarked-tab — firefoxView.ftl — (закладки) vs (Закладки)
    - Source: `title: Switch to (Bookmarked) { $tabTitle }`
    - Suggest: `-bookmarked-tab`
- `genai-settings-chat-lechat-links` — `browser/browser/genai.ftl` — Locale-only double spaces: community-exp (aboutDialog.ftl), inactive-css-no-size-containment-fix and -fix-1 (tooltips.ftl), rights-intro-point-1 (aboutRights.ftl), settings-pp-not-wanted (toolkit/preferences/preferences.ftl), perftools-onboarding-message (double space after the colon), genai-settings-chat-lechat-links (genai.ftl), languages-code-format (.label, languages.ftl), CSPROTrustedTypesPo…
    - Source: `By choosing Le Chat Mistral, you agree to the Mistral AI <a data-l10n-name="link1">Terms of Service</a> and <a data-l10n-name="link2">Privacy Policy</a>.`
- `ip-protection-not-opted-in-button` — `browser/browser/ipProtection.ftl` — nova-early-access-infobar-primary-button-class: ip-protection-not-opted-in-button and device-migration-fxa-spotlight--primary-button render "Get started" as the noun Начало работы where the siblings use Начать
    - Source: `Get started`
- `menu-help-share-ideas` — `browser/browser/menubar.ftl` — Trailing period added or dropped vs en-US: dropped in policy-GenerativeAI, policy-LegacyProfiles, multi-profile-spotlight-body, set-default-menu-message-split-layout-subtitle ([macos]), security-privacy-issue-warning-ech2, blocked-mismatched-version, menu-help-share-ideas (.label, missing the source's ellipsis), permission-dialog-set-change-app-link; added in browsing-use-full-keyboard-navigation…
    - Source: `accesskey: S label: Share Ideas and Feedback…`
- `nova-early-access-infobar-primary-button` — `browser/browser/newtab/asrouter.ftl` — nova-early-access-infobar-primary-button-class: ip-protection-not-opted-in-button and device-migration-fxa-spotlight--primary-button render "Get started" as the noun Начало работы where the siblings use Начать
    - Source: `(value): Got it accesskey: G`
- `restore-session-startup-suggestion-button` — `browser/browser/newtab/asrouter.ftl` — There is no comma before the subordinate clause starting with «как».
    - Current: `Показать мне как`
    - Source: `Show me how`
    - Suggest: `Показать мне, как`
    - Russian punctuation requires a comma before «как» when it introduces a dependent clause ("show me how [to do it]").
- `set-default-menu-message-split-layout-subtitle` — `browser/browser/newtab/asrouter.ftl` — Trailing period added or dropped vs en-US: dropped in policy-GenerativeAI, policy-LegacyProfiles, multi-profile-spotlight-body, set-default-menu-message-split-layout-subtitle ([macos]), security-privacy-issue-warning-ech2, blocked-mismatched-version, menu-help-share-ideas (.label, missing the source's ellipsis), permission-dialog-set-change-app-link; added in browsing-use-full-keyboard-navigation…
    - Source: `{$sel_1 ->} [macos] Make it your default and keep it in your Dock. [other] Get faster browsing and automatic privacy protection.`
- `newtab-section-unfollow-button-label` — `browser/browser/newtab/newtab.ftl` — An en dash is used as a punctuation dash where the locale convention is an em dash.
    - Current: `В подписках – отписаться`
    - Source: `aria-label: Following: Unfollow { $topic }`
    - Suggest: `В подписках — отписаться`
    - The ru convention is the em dash (168 em vs 5 en).
- `newtab-wallpaper-error-max-file-size` — `browser/browser/newtab/newtab.ftl` — Missing space between number and unit: timer.end (mobile/android/chrome/browser.properties), console-timer-end (geckoViewConsole.ftl), throttling.profile.label (network-throttling.properties — spaced in …description, unspaced here), newtab-wallpaper-error-max-file-size ({ $filesize }МБ), printprogresspercent (browser/pdfviewer/viewer.properties — space added before %), pdfjs-print-progress-percen…
    - Source: `The image exceeded the file size limit of { $file_size }MB. Please try uploading a smaller file.`
- `newtab-widget-message-copy` — `browser/browser/newtab/newtab.ftl` — same
    - Source: `From quick reminders to daily to-dos, focus sessions to stretch breaks — stay on task and on time.`
- `create-backup-screen-1-subtitle` — `browser/browser/newtab/onboarding.ftl` — 1-2 минуты → 1–2 минуты (a numeric range takes an en dash; en-US has 1–2)
    - Current: `1-2 минуты`
    - Source: `Automatically protect your passwords, bookmarks, and more in 1–2 minutes.`
    - Suggest: `1–2 минуты`
- `multi-profile-spotlight-body` — `browser/browser/newtab/onboarding.ftl` — Trailing period added or dropped vs en-US: dropped in policy-GenerativeAI, policy-LegacyProfiles, multi-profile-spotlight-body, set-default-menu-message-split-layout-subtitle ([macos]), security-privacy-issue-warning-ech2, blocked-mismatched-version, menu-help-share-ideas (.label, missing the source's ellipsis), permission-dialog-set-change-app-link; added in browsing-use-full-keyboard-navigation…
    - Source: `Easily switch between browsing for work and fun. Profiles keep your browsing info, including search history and passwords, totally separate so you can stay organized.`
- `security-technical-encrypted-description` — `browser/browser/pageInfo.ftl` — There is a stray comma between the verb phrase and the adverbial «во время передачи».
    - Current: `прочитает эту страницу, во время передачи`
    - Source: `Encryption makes it difficult for unauthorized people to view information traveling between computers. It is therefore unlikely that anyone read this page as it traveled across the network.`
    - Suggest: `прочитает эту страницу во время передачи`
    - Russian punctuation does not put a comma before an adverbial phrase like this one. The comma splits the phrase from the verb it modifies.
- `panic-button-open-new-window` — `browser/browser/panicButton.ftl` — новое чистое Окно → lowercase
    - Current: `новое чистое Окно`
    - Source: `Open a new clean Window`
    - Suggest: `lowercase`
- `policy-DisableFeedbackCommands` — `browser/browser/policies/policies-descriptions.ftl` — `policy-DisableFeedbackCommands` uses three dots where this locale uses …
    - Current: `Отключает команды отправки отзывов в меню Справка («Отправить отзыв...» и «Сообщить о поддельном сайте...»).`
    - Source: `Disable commands to send feedback from the Help menu (Submit Feedback and Report Deceptive Site).`
    - Suggest: `…`
    - The tree uses … 419 times against 5 ASCII runs.
- `policy-GenerativeAI` — `browser/browser/policies/policies-descriptions.ftl` — Trailing period added or dropped vs en-US: dropped in policy-GenerativeAI, policy-LegacyProfiles, multi-profile-spotlight-body, set-default-menu-message-split-layout-subtitle ([macos]), security-privacy-issue-warning-ech2, blocked-mismatched-version, menu-help-share-ideas (.label, missing the source's ellipsis), permission-dialog-set-change-app-link; added in browsing-use-full-keyboard-navigation…
    - Source: `Configure generative AI features.`
- `policy-LegacyProfiles` — `browser/browser/policies/policies-descriptions.ftl` — Trailing period added or dropped vs en-US: dropped in policy-GenerativeAI, policy-LegacyProfiles, multi-profile-spotlight-body, set-default-menu-message-split-layout-subtitle ([macos]), security-privacy-issue-warning-ech2, blocked-mismatched-version, menu-help-share-ideas (.label, missing the source's ellipsis), permission-dialog-set-change-app-link; added in browsing-use-full-keyboard-navigation…
    - Source: `Disable the feature enforcing a separate profile for each installation.`
- `languages-code-format` — `browser/browser/preferences/languages.ftl` — Locale-only double spaces: community-exp (aboutDialog.ftl), inactive-css-no-size-containment-fix and -fix-1 (tooltips.ftl), rights-intro-point-1 (aboutRights.ftl), settings-pp-not-wanted (toolkit/preferences/preferences.ftl), perftools-onboarding-message (double space after the colon), genai-settings-chat-lechat-links (genai.ftl), languages-code-format (.label, languages.ftl), CSPROTrustedTypesPo…
    - Source: `label: { $locale } [{ $code }]`
- `browsing-use-full-keyboard-navigation` — `browser/browser/preferences/preferences.ftl` — Trailing period added or dropped vs en-US: dropped in policy-GenerativeAI, policy-LegacyProfiles, multi-profile-spotlight-body, set-default-menu-message-split-layout-subtitle ([macos]), security-privacy-issue-warning-ech2, blocked-mismatched-version, menu-help-share-ideas (.label, missing the source's ellipsis), permission-dialog-set-change-app-link; added in browsing-use-full-keyboard-navigation…
    - Source: `accesskey: t label: Use the tab key to move focus between form controls and links`
- `certs-thirdparty-toggle` — `browser/browser/preferences/preferences.ftl` — Trailing period added or dropped vs en-US: dropped in policy-GenerativeAI, policy-LegacyProfiles, multi-profile-spotlight-body, set-default-menu-message-split-layout-subtitle ([macos]), security-privacy-issue-warning-ech2, blocked-mismatched-version, menu-help-share-ideas (.label, missing the source's ellipsis), permission-dialog-set-change-app-link; added in browsing-use-full-keyboard-navigation…
    - Source: `accesskey: t label: Allow { -brand-short-name } to automatically trust third-party root certificates you install`
- `content-blocking-etp-standard-tcp-title` — `browser/browser/preferences/preferences.ftl` — Trailing period added or dropped vs en-US: dropped in policy-GenerativeAI, policy-LegacyProfiles, multi-profile-spotlight-body, set-default-menu-message-split-layout-subtitle ([macos]), security-privacy-issue-warning-ech2, blocked-mismatched-version, menu-help-share-ideas (.label, missing the source's ellipsis), permission-dialog-set-change-app-link; added in browsing-use-full-keyboard-navigation…
    - Source: `Includes Total Cookie Protection, our most powerful privacy feature ever`
- `extension-controlled-enable` — `browser/browser/preferences/preferences.ftl` — Stray space before punctuation: protections-vpn-header-content-subscribed (Apple App Store .), extension-controlled-enable and settings-translations-subpage-never-translate-sites-description (preferences.ftl), fp-certerror-not-yet-valid-why-dangerous-body (certError.ftl), PEAttSelNoBar and PEAttSelUnexpected (css.properties), networkMenu.ws.summary.framesCount2 and charts.totalSecondsNonBlocking…
    - Source: `To enable the extension go to <img data-l10n-name="addons-icon"/> Add-ons in the <img data-l10n-name="menu-icon"/> menu.`
    - Suggest: `Apple App Store .`
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — ”Устранить проблему с сайтом" — a closing curly quote used as an opener plus an ASCII straight quote as the closer. The only straight-" deviation in translated values in the whole tree.
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `.message`
- `security-privacy-issue-warning-ech2` — `browser/browser/preferences/preferences.ftl` — Trailing period added or dropped vs en-US: dropped in policy-GenerativeAI, policy-LegacyProfiles, multi-profile-spotlight-body, set-default-menu-message-split-layout-subtitle ([macos]), security-privacy-issue-warning-ech2, blocked-mismatched-version, menu-help-share-ideas (.label, missing the source's ellipsis), permission-dialog-set-change-app-link; added in browsing-use-full-keyboard-navigation…
    - Source: `description: Encrypted Client Hello helps hide what sites you’re about to visit from your network provider. label: Encrypted Client Hello is disabled`
- `settings-translations-subpage-never-translate-sites-description` — `browser/browser/preferences/preferences.ftl` — Stray space before punctuation: protections-vpn-header-content-subscribed (Apple App Store .), extension-controlled-enable and settings-translations-subpage-never-translate-sites-description (preferences.ftl), fp-certerror-not-yet-valid-why-dangerous-body (certError.ftl), PEAttSelNoBar and PEAttSelUnexpected (css.properties), networkMenu.ws.summary.framesCount2 and charts.totalSecondsNonBlocking…
    - Source: `To add a site, open the <img data-l10n-name="translations-icon"/> translation panel, select <img data-l10n-name="settings-icon"/> translation settings, then choose “Never translate this site”`
    - Suggest: `Apple App Store .`
- `sync-syncing-across-devices-empty-state2` — `browser/browser/preferences/preferences.ftl` — `sync-syncing-across-devices-empty-state2` uses three dots where this locale uses …
    - Current: `Вы ничего не синхронизируете... пока. Запустите синхронизацию, чтобы получить все ваши данные на всех ваших устройствах.`
    - Source: `description: You aren’t syncing anything… yet. Start syncing to get all of your data on all your devices. label: Manage synced data`
    - Suggest: `…`
    - The tree uses … 419 times against 5 ASCII runs.
- `protections-vpn-header-content-subscribed` — `browser/browser/protections.ftl` — Stray space before punctuation: protections-vpn-header-content-subscribed (Apple App Store .), extension-controlled-enable and settings-translations-subpage-never-translate-sites-description (preferences.ftl), fp-certerror-not-yet-valid-why-dangerous-body (certError.ftl), PEAttSelNoBar and PEAttSelUnexpected (css.properties), networkMenu.ws.summary.framesCount2 and charts.totalSecondsNonBlocking…
    - Source: `{$count ->} [other] Using the { -mozilla-vpn-brand-name } encrypts all your traffic and hides your location — on up to { $count } devices. Get the most from your subscription — add it from the <a data-l10n-name="playsto…`
    - Suggest: `Apple App Store .`
- `auto-safe-mode-description` — `browser/browser/safeMode.ftl` — в Безопасном Режиме → в безопасном режиме
    - Current: `в Безопасном Режиме`
    - Source: `{ -brand-short-name } closed unexpectedly while starting. This might be caused by add-ons or other problems. You can try to resolve the problem by troubleshooting in Safe Mode.`
    - Suggest: `в безопасном режиме`
- `sidebar-history-date-today` — `browser/browser/sidebar.ftl` — sidebar-history-date-today, sidebar-history-date-yesterday (.heading) — sidebar.ftl — ASCII hyphen as the sentence dash
    - Source: `heading: Today - { $date }`
- `sidebar-history-date-yesterday` — `browser/browser/sidebar.ftl` — sidebar-history-date-today, sidebar-history-date-yesterday (.heading) — sidebar.ftl — ASCII hyphen as the sentence dash
    - Source: `heading: Yesterday - { $date }`
- `tabbrowser-tab-label-tab-split-view-right` — `browser/browser/tabbrowser.ftl` — capitalized where the -left pair is lowercase
    - Source: `{ $label }, Split view right`
- `urlbar-translations-button-intro` — `browser/browser/translations.ftl` — urlbar-translations-button2, urlbar-translations-button-intro (.tooltiptext) — translations.ftl — same
    - Source: `tooltiptext: Try private translations in { -brand-shorter-name } - Beta`
- `urlbar-translations-button2` — `browser/browser/translations.ftl` — urlbar-translations-button2, urlbar-translations-button-intro (.tooltiptext) — translations.ftl — same
    - Source: `tooltiptext: Translate this page - Beta`
- `editorNotificationFooter.noOriginalScopes` — `devtools/client/debugger.properties` — Stray space before punctuation: protections-vpn-header-content-subscribed (Apple App Store .), extension-controlled-enable and settings-translations-subpage-never-translate-sites-description (preferences.ftl), fp-certerror-not-yet-valid-why-dangerous-body (certError.ftl), PEAttSelNoBar and PEAttSelUnexpected (css.properties), networkMenu.ws.summary.framesCount2 and charts.totalSecondsNonBlocking…
    - Source: ``Original variables name mapping is turned off, so all inline and tooltip previews are disabled. Click the `%S` checkbox in the scopes panel to turn them on.``
    - Suggest: `Apple App Store .`
- `network-menu-summary-tooltip-load` — `devtools/client/netmonitor.ftl` — network-menu-summary-tooltip-domcontentloaded (.title) and network-menu-summary-tooltip-load (.title) — devtools/client/netmonitor.ftl — “DOMContentLoaded”, “load” → « »
    - Current: `“load”`
    - Source: `title: Time when “load” event occurred`
    - Suggest: `« »`
- `charts.totalSecondsNonBlocking` — `devtools/client/netmonitor.properties` — Stray space before punctuation: protections-vpn-header-content-subscribed (Apple App Store .), extension-controlled-enable and settings-translations-subpage-never-translate-sites-description (preferences.ftl), fp-certerror-not-yet-valid-why-dangerous-body (certError.ftl), PEAttSelNoBar and PEAttSelUnexpected (css.properties), networkMenu.ws.summary.framesCount2 and charts.totalSecondsNonBlocking…
    - Source: `Non blocking time: #1 second;Non blocking time: #1 seconds`
    - Suggest: `Apple App Store .`
- `netmonitor.timings.handledByServiceWorker` — `devtools/client/netmonitor.properties` — Stray space before punctuation: protections-vpn-header-content-subscribed (Apple App Store .), extension-controlled-enable and settings-translations-subpage-never-translate-sites-description (preferences.ftl), fp-certerror-not-yet-valid-why-dangerous-body (certError.ftl), PEAttSelNoBar and PEAttSelUnexpected (css.properties), networkMenu.ws.summary.framesCount2 and charts.totalSecondsNonBlocking…
    - Source: `Handle fetch:`
    - Suggest: `Apple App Store .`
- `networkMenu.ws.summary.framesCount2` — `devtools/client/netmonitor.properties` — Stray space before punctuation: protections-vpn-header-content-subscribed (Apple App Store .), extension-controlled-enable and settings-translations-subpage-never-translate-sites-description (preferences.ftl), fp-certerror-not-yet-valid-why-dangerous-body (certError.ftl), PEAttSelNoBar and PEAttSelUnexpected (css.properties), networkMenu.ws.summary.framesCount2 and charts.totalSecondsNonBlocking…
    - Source: `#1 message;#1 messages`
    - Suggest: `Apple App Store .`
- `throttling.profile.label` — `devtools/client/network-throttling.properties` — Missing space between number and unit: timer.end (mobile/android/chrome/browser.properties), console-timer-end (geckoViewConsole.ftl), throttling.profile.label (network-throttling.properties — spaced in …description, unspaced here), newtab-wallpaper-error-max-file-size ({ $filesize }МБ), printprogresspercent (browser/pdfviewer/viewer.properties — space added before %), pdfjs-print-progress-percen…
    - Source: `%1$S (↓ %2$S%3$S ↑ %4$S%5$S ⏲ %6$Sms)`
- `perftools-onboarding-message` — `devtools/client/perftools.ftl` — Locale-only double spaces: community-exp (aboutDialog.ftl), inactive-css-no-size-containment-fix and -fix-1 (tooltips.ftl), rights-intro-point-1 (aboutRights.ftl), settings-pp-not-wanted (toolkit/preferences/preferences.ftl), perftools-onboarding-message (double space after the colon), genai-settings-chat-lechat-links (genai.ftl), languages-code-format (.label, languages.ftl), CSPROTrustedTypesPo…
    - Source: `<b>New</b>: { -profiler-brand-name } is now integrated into Developer Tools. <a>Learn more</a> about this powerful new tool.`
- `toolbox-mode-parent-process-sub-label` — `devtools/client/toolbox.ftl` — (быстро) vs (Медленнее) on the paired label
    - Current: `(быстро)`
    - Source: `(Fast)`
    - Suggest: `(Медленнее)`
- `inactive-css-no-size-containment-fix` — `devtools/client/tooltips.ftl` — Locale-only double spaces: community-exp (aboutDialog.ftl), inactive-css-no-size-containment-fix and -fix-1 (tooltips.ftl), rights-intro-point-1 (aboutRights.ftl), settings-pp-not-wanted (toolkit/preferences/preferences.ftl), perftools-onboarding-message (double space after the colon), genai-settings-chat-lechat-links (genai.ftl), languages-code-format (.label, languages.ftl), CSPROTrustedTypesPo…
    - Source: `Try setting its <strong>display</strong> property to something else than <strong>none</strong>, <strong>contents</strong>, <strong>table</strong>, or <strong>inline-table</strong> and make sure it’s not within a table o…`
- `webconsole-time-end` — `devtools/shared/webconsole.ftl` — A hyphen is used as a dash instead of the em dash the locale uses.
    - Current: `мс - таймер`
    - Source: `{ $name }: { $duration }ms - timer ended`
    - Suggest: `мс — таймер`
    - The locale's convention for dashes is the em dash. A spaced hyphen used as a separator should be an em dash in Russian typography.
- `console-timer-end` — `mobile/android/mobile/android/geckoViewConsole.ftl` — Missing space between number and unit: timer.end (mobile/android/chrome/browser.properties), console-timer-end (geckoViewConsole.ftl), throttling.profile.label (network-throttling.properties — spaced in …description, unspaced here), newtab-wallpaper-error-max-file-size ({ $filesize }МБ), printprogresspercent (browser/pdfviewer/viewer.properties — space added before %), pdfjs-print-progress-percen…
    - Source: `{ $name }: { $duration }ms`
- `about-glean-profiler-explanation` — `toolkit/toolkit/about/aboutGlean.ftl` — see §3.A (guillemets plus <q>)
    - Source: `To see a full view of all recorded metrics, you can use the { -profiler-brand-name }. First you must <a data-l10n-name="firefox-profiler-link">capture a performance profile</a>. Once you capture the profile, select <q>M…`
- `a11y-handler-used` — `toolkit/toolkit/about/aboutSupport.ftl` — обработчик Доступности → lowercase
    - Current: `обработчик Доступности`
    - Source: `Accessible Handler Used`
    - Suggest: `lowercase`
- `blocked-mismatched-version` — `toolkit/toolkit/about/aboutSupport.ftl` — Trailing period added or dropped vs en-US: dropped in policy-GenerativeAI, policy-LegacyProfiles, multi-profile-spotlight-body, set-default-menu-message-split-layout-subtitle ([macos]), security-privacy-issue-warning-ech2, blocked-mismatched-version, menu-help-share-ideas (.label, missing the source's ellipsis), permission-dialog-set-change-app-link; added in browsing-use-full-keyboard-navigation…
    - Source: `Blocked for your graphics driver version mismatch between registry and DLL.`
- `experimental-features-ime-search-description` — `toolkit/toolkit/firefoxlabs/features.ftl` — An en dash is used as a punctuation dash where the locale convention is an em dash.
    - Current: `Input Method Editor – редактор`
    - Source: `An IME (Input Method Editor) is a tool that allows you to enter complex symbols, such as those used in East Asian or Indic written languages, using a standard keyboard. Enabling this experiment will keep the address bar…`
    - Suggest: `Input Method Editor — редактор`
    - The ru convention is the em dash, and the same sentence already uses an em dash elsewhere.
- `permission-dialog-set-change-app-link` — `toolkit/toolkit/global/handlerDialog.ftl` — Trailing period added or dropped vs en-US: dropped in policy-GenerativeAI, policy-LegacyProfiles, multi-profile-spotlight-body, set-default-menu-message-split-layout-subtitle ([macos]), security-privacy-issue-warning-ech2, blocked-mismatched-version, menu-help-share-ideas (.label, missing the source's ellipsis), permission-dialog-set-change-app-link; added in browsing-use-full-keyboard-navigation…
    - Source: `Choose a different application.`
- `fp-certerror-not-yet-valid-why-dangerous-body` — `toolkit/toolkit/neterror/certError.ftl` — Stray space before punctuation: protections-vpn-header-content-subscribed (Apple App Store .), extension-controlled-enable and settings-translations-subpage-never-translate-sites-description (preferences.ftl), fp-certerror-not-yet-valid-why-dangerous-body (certError.ftl), PEAttSelNoBar and PEAttSelUnexpected (css.properties), networkMenu.ws.summary.framesCount2 and charts.totalSecondsNonBlocking…
    - Source: `Sites use certificates issued by a certificate authority to prove they’re really who they say they are. { -brand-short-name } doesn’t trust this site because it looks like the certificate will not be valid until { $date…`
    - Suggest: `Apple App Store .`
- `neterror-load-error-connection` — `toolkit/toolkit/neterror/netError.ftl` — neterror-load-error-connection, neterror-load-error-firewall, neterror-proxy-resolve-failure-firewall — netError.ftl — – (en dash) used as the sentence dash where the tree uses — (163×)
    - Source: `If you are unable to load any pages, check your computer’s network connection.`
- _…and 4 more; see `state/` for the full list._

---

## 4. Appendix

### Dismissed by hand (0)

_Nothing dismissed._

_One line each in `locales/ru/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (0)

_Nothing closed by the fixer._

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/ru/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (188)

- `permissions-site-app-links-desc` — `browser/browser/preferences/permissions.ftl` — fixed 2026-11-30
- `permissions-site-app-links-window` — `browser/browser/preferences/permissions.ftl` — fixed 2026-11-30
- `-firefox-enterprise-brand-name` — `toolkit/toolkit/branding/brandings.ftl` — fixed 2026-11-30
- `experimental-features-ime-search-description` — `toolkit/toolkit/firefoxlabs/features.ftl` — fixed 2026-11-30
- `backup-file-moz-browser-restore-step-2-1` — `browser/browser/backupSettings.ftl` — fixed 2026-11-23
- `backup-file-other-browser-restore-step-3-1` — `browser/browser/backupSettings.ftl` — fixed 2026-11-23
- `smart-window-closed-tabs-summary` — `browser/browser/aiWindowContent.ftl` — fixed 2026-09-21
- `smart-window-restore-success-summary` — `browser/browser/aiWindowContent.ftl` — fixed 2026-09-21
- `preferences-etp-tracker-count-enabled` — `browser/browser/preferences/preferences.ftl` — fixed 2026-09-21
- `tab-context-close-n-tabs2` — `browser/browser/tabContextMenu.ftl` — fixed 2026-09-21
- `webconsole.menu.openInNetworkPanel.label` — `devtools/shared/webconsole.properties` — fixed 2026-09-21
- `about-logins-import-dialog-items-no-change2` — `browser/browser/aboutLogins.ftl` — fixed 2026-09-01
- `genai-settings-chat-gemini-links` — `browser/browser/genai.ftl` — fixed 2026-09-01
- `tou-existing-user-spotlight-body` — `browser/browser/termsofuse.ftl` — fixed 2026-09-01
- `containers-card-header2` — `browser/browser/preferences/preferences.ftl` — fixed 2026-08-25
- `mr2-onboarding-thank-you-text` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-08-24
- `about-unloads-intro` — `browser/browser/aboutUnloads.ftl` — fixed 2026-08-07
- `ai-window-learn-from-browsing-activity` — `browser/browser/aiFeatures.ftl` — fixed 2026-08-07
- `smart-window-block-description-chats` — `browser/browser/aiFeatures.ftl` — fixed 2026-08-07
- `aiwindow-firstrun-model-allpurpose-body` — `browser/browser/aiWindow.ftl` — fixed 2026-08-07
- `aiwindow-input-model-select-menu-item-description-custom` — `browser/browser/aiWindow.ftl` — fixed 2026-08-07
- `fxa-signout-dialog-body-aiwindow` — `browser/browser/aiWindow.ftl` — fixed 2026-08-07
- `smart-window-cancelled-label` — `browser/browser/aiWindowContent.ftl` — fixed 2026-08-07
- `smartwindow-nl-retry-message` — `browser/browser/aiWindowContent.ftl` — fixed 2026-08-07
- `backup-file-restore-file-validation-error` — `browser/browser/backupSettings.ftl` — fixed 2026-08-07
- `backup-service-error-incorrect-password` — `browser/browser/backupSettings.ftl` — fixed 2026-08-07
- `restore-from-backup-profiles-disabled-message` — `browser/browser/backupSettings.ftl` — fixed 2026-08-07
- `sharing-warning-screen` — `browser/browser/browser.ftl` — fixed 2026-08-07
- `sharing-warning-window` — `browser/browser/browser.ftl` — fixed 2026-08-07
- `confirmation-hint-address-updated` — `browser/browser/confirmationHints.ftl` — fixed 2026-08-07
- `confirmation-hint-password-removed` — `browser/browser/confirmationHints.ftl` — fixed 2026-08-07
- `content-sharing-modal-too-many-pages` — `browser/browser/contentSharing.ftl` — fixed 2026-08-07
- `contextual-manager-passwords-delete-password-success-heading` — `browser/browser/contextual-manager.ftl` — fixed 2026-08-07
- `contextual-manager-passwords-remove-all-message` — `browser/browser/contextual-manager.ftl` — fixed 2026-08-07
- `customkeys-conflict-confirm-body` — `browser/browser/customkeys.ftl` — fixed 2026-08-07
- `callout-firefox-view-colorways-reminder-subtitle` — `browser/browser/featureCallout.ftl` — fixed 2026-08-07
- `sidebar-deprecation-callout-title` — `browser/browser/featureCallout.ftl` — fixed 2026-08-07
- `firefoxview-recentlyclosed-empty-description` — `browser/browser/firefoxView.ftl` — fixed 2026-08-07
- `genai-chatbot-summarize-sidebar-generic-subtitle` — `browser/browser/genai.ftl` — fixed 2026-08-07
- `genai-onboarding-claude-learn` — `browser/browser/genai.ftl` — fixed 2026-08-07
