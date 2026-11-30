# Firefox l10n QA — pl

| | |
|---|---|
| **Generated** | 2026-11-30 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `86333dde1d6e` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3cffe8b4bd13` |
| **Previous run** | 2026-11-23 @ `4f181c236f19` |
| **Mode** | incremental |
| **Strings reviewed this run** | 467 of 17,491 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for pl: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (4)

- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — `preferences-etp-level-warning-message` quotes “Naprawianie problemów ze stronami” but the string it names, `trustpanel-fix-site-issue-button`, reads “Napraw problem ze stroną”
    - Current: `heading: Uwaga! Niektóre witryny mogą nie działać, jak powinny. message: Niektóre witryny wbudowują elementy śledzące w swoje funkcje lub treść. Kiedy { -brand-short-name } je blokuje, witryna wydaje się uszkodzona. Spr…`
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `Napraw problem ze stroną`
    - In the source this string quotes “Fix site issue”, which is exactly the value of `trustpanel-fix-site-issue-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `ai-smart-form-fill-no-changes-description` — `browser/browser/aiWindow.ftl` — The button name is misspelled "postawie" instead of "podstawie".
    - Current: `„Wypełnij na postawie źródeł”`
    - Source: `Some fields may have changed or were already filled in. To try again, clear a field, select it, and then choose Fill from sources.`
    - Suggest: `„Wypełnij na podstawie źródeł”`
    - This text should name the "Fill from sources" button, which is "Wypełnij na podstawie źródeł" everywhere else. "na postawie" is a typo and doesn't match the label the user actually sees.
- `dom-performance-observer-unsupported-entry-types` — `dom/dom/dom.ftl` — The do-not-translate identifier "entryTypes" was changed to "entryType".
    - Current: `„entryType”`
    - Source: `Ignoring unsupported entryTypes: { $entryTypes }.`
    - Suggest: `„entryTypes”`
    - The developer comment says "entryTypes" must not be translated. It is an API property name, so it has to appear exactly as written. The sibling string dom-performance-observer-no-valid-entry-types gets it right as „entryTypes”.
- `font-inspector-font-weight-label` — `devtools/client/font-inspector.ftl` — The label "Weight" is rendered as "Waga i grubość" ("weight and thickness"), which adds a second term.
    - Current: `Waga i grubość`
    - Source: `Weight`
    - Suggest: `Grubość`
    - The en-US label is the single term "Weight" (font weight). The Polish adds "and thickness", so the label names two properties instead of one.

### ✅ Fixed since the last run (2)

- `nsis-file-error` — `browser/installer/override.ftl` — Button names are quoted with straight double quotes instead of the locale's Polish quotes „…”.
    - Current: `Naciśnij "Przerwij", by zakończyć instalację, "Ponów próbę", by spróbować ponownie, albo "Zignoruj", by pominąć ten plik.`
    - Source: `Error opening file for writing:  { $FilePath }  Click Abort to stop the installation, Retry to try again, or Ignore to skip this file.`
    - Suggest: `Naciśnij „Przerwij”, by zakończyć instalację, „Ponów próbę”, by spróbować ponownie, albo „Zignoruj”, by pominąć ten plik.`
    - The pl conventions set „…” (U+201E/U+201D) as the quote style. The straight quotes here go against that.
- `nsis-file-error-no-ignore` — `browser/installer/override.ftl` — Button names are quoted with straight double quotes instead of the locale's Polish quotes „…”.
    - Current: `Naciśnij "Ponów próbę", by spróbować ponownie, lub "Anuluj", by zakończyć instalację.`
    - Source: `Error opening file for writing:  { $FilePath }  Click Retry to try again, or Cancel to stop the installation.`
    - Suggest: `Naciśnij „Ponów próbę”, by spróbować ponownie, lub „Anuluj”, by zakończyć instalację.`
    - The pl conventions set „…” (U+201E/U+201D) as the quote style. The straight quotes here go against that.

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
| Variable & placeholder mismatches | 2 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 4 |
| Text quoting a UI label that no longer matches | 2 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 0 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 2 |

### Completeness

The locale is complete against the en-US source.

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `polish-double` 1490, `straight-double` 36, `german-double` 7, `curly-double` 2 | **polish-double** |
| apostrophe | `straight` 1 | **straight** |
| ellipsis | `char` 420 | **char** |
| dash | `em` 131, `en` 14 | **em** |
| nbsp | `total` 5197, `narrow` 3, `before-punctuation` 38, `space-before-punctuation` 14 | **total** |
| register | `informal` 84 | **informal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (85)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 8 |
| 2 | Wrong content (says something other than the English) | 50 |
| 3 | Degraded language (grammar, spelling, terminology) | 24 |
| 4 | Cosmetic (typography, spacing) | 3 |

### A. Functional, markup, variables & plurals

- `smart-window-closed-tabs-summary` — `browser/browser/aiWindowContent.ftl` — `smart-window-closed-tabs-summary` is missing the ['few', 'many'] plural forms
    - Current: `{$count ->} [1] Gotowe! Zamknięto kartę. [other] Gotowe! Zamknięto karty.`
    - Source: `{$count ->} [one] Done! Tab closed. [other] Done! Tabs closed.`
    - This locale uses ['few', 'many', 'one'] in most of its plurals, and en-US pluralizes this string. The catch-all variant will be shown instead, giving the wrong grammatical form.
- `smart-window-restore-success-summary` — `browser/browser/aiWindowContent.ftl` — `smart-window-restore-success-summary` is missing the ['few', 'many'] plural forms
    - Current: `{$count ->} [1] Zamknięto kartę, a następnie ją przywrócono. [other] Zamknięto karty, a następnie je przywrócono.`
    - Source: `{$count ->} [one] Tab closed, then restored. [other] Tabs closed, then restored.`
    - This locale uses ['few', 'many', 'one'] in most of its plurals, and en-US pluralizes this string. The catch-all variant will be shown instead, giving the wrong grammatical form.
- `popup-warning-exceeded-message` — `browser/browser/browser.ftl` — A8. The [one] variant drops "more than": "…uniemożliwił tej witrynie otwarcie wyskakującego okna." → Suggest: "…otwarcie więcej niż { $popupCount } wyskakującego okna." (the [few]/[many] variants keep it).
    - Current: `[one]`
    - Source: `{$popupCount ->} [other] { -brand-short-name } prevented this site from opening more than { $popupCount } pop-up windows.`
    - Suggest: `[few]`
- `popup-warning-exceeded-with-redirect-message` — `browser/browser/browser.ftl` — A8. The [one] variant drops "more than": "…uniemożliwił tej witrynie otwarcie wyskakującego okna." → Suggest: "…otwarcie więcej niż { $popupCount } wyskakującego okna." (the [few]/[many] variants keep it).
    - Current: `[one]`
    - Source: `{$popupCount ->} [other] { -brand-short-name } prevented this site from opening more than { $popupCount } pop-up windows and redirecting.`
    - Suggest: `[few]`
- `mr2022-onboarding-live-language-continue-in` — `browser/browser/newtab/onboarding.ftl` — `mr2022-onboarding-live-language-continue-in` drops ['appLanguage'], which en-US passes
    - Current: `Nie przełączaj języka`
    - Source: `Continue in { $appLanguage }`
    - Suggest: `Continue in { $appLanguage }`
    - The string renders, but the value en-US shows the user -- a count, a name, a size -- never appears.
- `monitor-partial-breaches-title` — `browser/browser/protections.ftl` — A4. Selector changed from $numBreaches to $numBreachesResolved. That is defensible for Polish agreement, but the [one] variant then also drops the z { $numBreaches } part that both other variants and the source have. Current [one]: "{ $numBreachesResolved } wyciek jest oznaczony jako rozwiązany" → Suggest: "{ $numBreachesResolved } z { $numBreaches } wycieków jest oznaczony jako rozwiązany".
    - Current: `[one]`
    - Source: `{$numBreaches ->} [other] { $numBreachesResolved } out of { $numBreaches } breaches marked as resolved`
    - Suggest: `"{ $numBreachesResolved } z { $numBreaches } wycieków jest oznaczony jako rozwiązany".`
- `stub-cancel-prompt-button-continue` — `browser/installer/nsisstrings.ftl` — `stub-cancel-prompt-button-continue` drops ['BrandShortName'], which en-US passes
    - Current: `Zainstaluj`
    - Source: `Install { $BrandShortName }`
    - The string renders, but the value en-US shows the user -- a count, a name, a size -- never appears.
- `dom-manifest-image-unsupported-purposes` — `dom/dom/manifest.ftl` — `dom-manifest-image-unsupported-purposes` is missing the ['few', 'many'] plural forms
    - Current: `{$count ->} [1] Element „{ $memberName }” w { $index }. indeksie zawiera nieobsługiwane zastosowanie: { $purposes }. [other] Element „{ $memberName }” w { $index }. indeksie zawiera nieobsługiwane zastosowania: { $purpo…`
    - Source: `{$count ->} [one] { $memberName } item at index { $index } includes an unsupported purpose: { $purposes }. [other] { $memberName } item at index { $index } includes unsupported purposes: { $purposes }.`
    - This locale uses ['few', 'many', 'one'] in most of its plurals, and en-US pluralizes this string. The catch-all variant will be shown instead, giving the wrong grammatical form.
- `download-ui-confirm-offline-cancel-downloads` — `toolkit/toolkit/downloads/downloadUI.ftl` — A6, plural. All five use only [1] + [other] with "{ $downloadsCount } plików", so 2/3/4 render as "2 plików" instead of "2 pliki". Add a [few] variant to each.
    - Current: `[1]`
    - Source: `{$downloadsCount ->} [1] If you go offline now, 1 download will be canceled. Are you sure you want to go offline? [other] If you go offline now, { $downloadsCount } downloads will be canceled. Are you sure you want to g…`
    - Suggest: `[other]`
- `download-ui-confirm-quit-cancel-downloads` — `toolkit/toolkit/downloads/downloadUI.ftl` — A6, plural. All five use only [1] + [other] with "{ $downloadsCount } plików", so 2/3/4 render as "2 plików" instead of "2 pliki". Add a [few] variant to each.
    - Current: `[1]`
    - Source: `{$downloadsCount ->} [1] If you exit now, 1 download will be canceled. Are you sure you want to exit? [other] If you exit now, { $downloadsCount } downloads will be canceled. Are you sure you want to exit?`
    - Suggest: `[other]`
- `download-ui-confirm-quit-cancel-downloads-mac` — `toolkit/toolkit/downloads/downloadUI.ftl` — A6, plural. All five use only [1] + [other] with "{ $downloadsCount } plików", so 2/3/4 render as "2 plików" instead of "2 pliki". Add a [few] variant to each.
    - Current: `[1]`
    - Source: `{$downloadsCount ->} [1] If you quit now, 1 download will be canceled. Are you sure you want to quit? [other] If you quit now, { $downloadsCount } downloads will be canceled. Are you sure you want to quit?`
    - Suggest: `[other]`
- `pdfjs-editor-comments-sidebar-title` — `toolkit/toolkit/pdfviewer/viewer.ftl` — `pdfjs-editor-comments-sidebar-title` is missing the ['few', 'many'] plural forms
    - Current: `{$count ->} [1] Komentarz [other] Komentarze`
    - Source: `{$count ->} [one] Comment [other] Comments`
    - Suggest: `{$count ->} [one] Comment [other] Comments`
    - This locale uses ['few', 'many', 'one'] in most of its plurals, and en-US pluralizes this string. The catch-all variant will be shown instead, giving the wrong grammatical form.

### B. Mistranslation, reversed meaning, wrong names & brand

- `policy-not-fully-applied` — `browser/browser/aboutPolicies.ftl` — "Not fully applied" translated as "Stosowana częściowo" (partially applied), losing the negative framing that some operations failed.
    - Current: `Stosowana częściowo`
    - Source: `Not fully applied`
    - Suggest: `Nie w pełni zastosowana`
    - The comment states this is shown when at least one operation of the policy failed to apply; "Stosowana częściowo" reads as a neutral status rather than the source's "Not fully applied".
- `about-private-browsing-relay-promo-title` — `browser/browser/aboutPrivateBrowsing.ftl` — "when you sign up" mistranslated as "gdy się logujesz" (when you log in).
    - Current: `gdy się logujesz`
    - Source: `Hide your real address with an email mask when you sign up, shop, or share it online.`
    - Suggest: `gdy się rejestrujesz`
    - en-US "sign up" means creating an account (rejestracja), not signing in (logowanie).
- `crashed-auto-submit-checkbox-2` — `browser/browser/aboutTabCrashed.ftl` — The Polish drops the "Update preferences" part and turns the checkbox label into a command rather than a statement about changing settings.
    - Current: `Od teraz automatycznie wysyłaj zgłoszenia awarii { -brand-short-name }`
    - Source: `Update preferences to automatically submit reports when { -brand-short-name } crashes`
    - Suggest: `Zmień ustawienia, aby automatycznie wysyłać zgłoszenia awarii { -brand-short-name }`
    - en-US says "Update preferences to automatically submit reports when { -brand-short-name } crashes"; the Polish omits that preferences will be changed.
- `ai-window-is-default-window` — `browser/browser/aiFeatures.ftl` — The "restarts" case is dropped from the description.
    - Current: `Otwieraj { -smart-window-brand-name } po uruchomieniu { -brand-short-name } i po kliknięciu odnośników w innych aplikacjach.`
    - Source: `description: Open { -smart-window-brand-name } when { -brand-short-name } starts, restarts, or opens links from other apps. label: Use { -smart-window-brand-name } by default`
    - Suggest: `Otwieraj { -smart-window-brand-name } po uruchomieniu lub ponownym uruchomieniu { -brand-short-name } oraz po otwarciu odnośników z innych aplikacji.`
    - The en-US lists three triggers: when Firefox starts, restarts, or opens links from other apps; the Polish omits "restarts".
- `aiwindow-feedback-choose-any` — `browser/browser/aiWindow.ftl` — "Choose any that apply" is rendered as "Wybierz rodzaj" ("Choose a type"), losing the multiple-selection meaning.
    - Current: `Wybierz rodzaj`
    - Source: `Choose any that apply`
    - Suggest: `Wybierz wszystkie pasujące odpowiedzi`
    - The en-US invites selecting any/all applicable options; the Polish tells the user to pick a single "type".
- `aiwindow-firstrun-default-title` — `browser/browser/aiWindow.ftl` — "Make { -smart-window-brand-name } your go-to" (an invitation to set it as the default choice) is rendered as "Use it all the time".
    - Current: `Korzystaj z { -smart-window-brand-name } przez cały czas`
    - Source: `Make { -smart-window-brand-name } your go-to`
    - Suggest: `Uczyń { -smart-window-brand-name } swoim domyślnym wyborem`
    - The en-US asks the user to make Smart Window their default/go-to option, matching the checkbox below it; "przez cały czas" changes the meaning to continuous usage.
- `aiwindow-firstrun-memories-no-create` — `browser/browser/aiWindow.ftl` — The opening acknowledgement "Got it." is dropped from the Polish.
    - Current: `{ -smart-window-brand-name } nie będzie tworzyć zapamiętanych treści.`
    - Source: `Got it. { -smart-window-brand-name } won’t create memories. Update in settings anytime.`
    - Suggest: `Rozumiemy. { -smart-window-brand-name } nie będzie tworzyć zapamiętanych treści.`
    - en-US begins with "Got it." acknowledging the user's choice; this sentence is missing in the target.
- `action-log-checked-memories` — `browser/browser/aiWindowContent.ftl` — "Checked memories" translated as "searched remembered content".
    - Current: `Przeszukano zapamiętane treści`
    - Source: `Checked memories`
    - Suggest: `Sprawdzono zapamiętane treści`
    - en-US says "Checked" (sprawdzono), not "Searched".
- `action-log-checking-memories` — `browser/browser/aiWindowContent.ftl` — "Checking memories" translated as "searching remembered content", changing the verb from check to search.
    - Current: `Przeszukiwanie zapamiętanych treści`
    - Source: `Checking memories`
    - Suggest: `Sprawdzanie zapamiętanych treści`
    - en-US uses "Checking" (sprawdzanie), not "Searching"; the pl string also blurs the distinction with the neighbouring "Searching…" strings.
- `smart-window-grouped-and-ungrouped-label` — `browser/browser/aiWindowContent.ftl` — "Tabs ungrouped" rendered as "Rozgrupowane karty" while the corresponding row label uses the verb form; label describes an action result.
    - Current: `Rozgrupowane karty`
    - Source: `Tabs ungrouped`
    - Suggest: `Karty rozgrupowane`
    - Per the developer comment this is an action result label ("Tabs ungrouped"), parallel to "Closed and restored tabs"; the adjective-first form loses the result sense.
- `smartwindow-assistant-error-budget-body` — `browser/browser/aiWindowContent.ftl` — "once your daily limit resets" rendered as "po przywróceniu dziennego ograniczenia" (after the daily limit is restored/reinstated), reversing the meaning.
    - Current: `po przywróceniu dziennego ograniczenia`
    - Source: `You can still browse in this window. Chat will be available again once your daily limit resets.`
    - Suggest: `po wyzerowaniu dziennego limitu`
    - en-US means the limit counter resets (is cleared), making chat available again; "przywrócenie ograniczenia" says the restriction is reinstated, which contradicts the sentence.
- `smartwindow-assistant-error-budget-header` — `browser/browser/aiWindowContent.ftl` — "Reached today's chat limit" translated as "exceeded today's limit of the conversation", changing meaning from a daily chat quota to a single conversation.
    - Current: `Przekroczono dzisiejsze ograniczenie rozmowy.`
    - Source: `You’ve reached today’s chat limit.`
    - Suggest: `Osiągnięto dzisiejszy limit rozmów.`
    - en-US says the user reached today's chat limit (a daily quota on chats); the Polish singular genitive "ograniczenie rozmowy" says the limit of the (one) conversation, and "przekroczono" says it was exceeded rather than reached.
- `smartwindow-assistant-error-capacity-header` — `browser/browser/aiWindowContent.ftl` — "is at capacity" rendered as "jest teraz zbyt zajęte" (is too busy), an inaccurate rendering of reaching capacity.
    - Current: `jest teraz zbyt zajęte`
    - Source: `{ -smart-window-brand-name } is at capacity right now. Please try again later.`
    - Suggest: `jest w tej chwili przeciążone`
    - en-US states the service has reached its capacity; "zbyt zajęte" (too busy) is not the same statement and reads oddly.
- `smartwindow-assistant-error-max-length-header` — `browser/browser/aiWindowContent.ftl` — "reached its length limit" translated as "przekroczyła" (exceeded) instead of reached.
    - Current: `Ta przekroczyła ograniczenie długości.`
    - Source: `It’s time to start a new chat. This one’s reached its length limit.`
    - Suggest: `Ta osiągnęła limit długości.`
    - en-US says the chat has reached its length limit, not that it exceeded it.
- `smartwindow-messages-document-title` — `browser/browser/aiWindowContent.ftl` — "chat messages" reduced to just "Wiadomości", dropping "chat".
    - Current: `Wiadomości { -smart-window-brand-name }`
    - Source: `{ -smart-window-brand-name } chat messages`
    - Suggest: `Wiadomości rozmowy { -smart-window-brand-name }`
    - The en-US document title specifies chat messages; the Polish omits the "chat" qualifier present in the source.
- `smartwindow-nl-retry-group-tabs-message` — `browser/browser/aiWindowContent.ftl` — "in the card that opens" mistranslated as "na karcie" (browser tab) in a string that also talks about tabs.
    - Current: `kliknij <strong>Ponów</strong> i dokonaj wyboru na karcie, która się otworzy`
    - Source: `If you still want to group tabs, choose <strong>Retry</strong> and select which ones in the card that opens.`
    - Suggest: `wybierz <strong>Ponów</strong> i dokonaj wyboru w wyświetlonym oknie`
    - Same as the sibling string: "card" is a UI card, not a browser tab, so "na karcie" conflicts with "karty" used for tabs earlier in the sentence.
- `smartwindow-nl-retry-message` — `browser/browser/aiWindowContent.ftl` — "in the card that opens" refers to a UI card, but the Polish uses "karta" in the sense of a browser tab, and "choose" became "kliknij".
    - Current: `kliknij <strong>Ponów</strong> i dokonaj wyboru na karcie, która się otworzy`
    - Source: `If you still want to close tabs, choose <strong>Retry</strong> and make your selection in the card that opens.`
    - Suggest: `wybierz <strong>Ponów</strong> i dokonaj wyboru w wyświetlonym oknie`
    - The message is about closing tabs (karty); rendering "card" as "karta" makes the sentence ambiguous/wrong — the user is told to make a selection "on the tab that opens" rather than in the card UI that appears.
- `tabs-toolbar-list-all-tabs-2` — `browser/browser/browser.ftl` — The label and tooltip drop the "manage" part of "Search and manage tabs".
    - Current: `Szukaj w kartach`
    - Source: `label: Search and manage tabs tooltiptext: Search and manage tabs`
    - Suggest: `Wyszukaj karty i zarządzaj nimi`
    - The en-US says the button is for searching and managing tabs. The Polish only says "Search in tabs", so the management function is missing from both the label and the tooltip.
- `main-context-menu-link-send-to-device` — `browser/browser/browserContext.ftl` — dangling preposition: "Wyślij stronę do" / "Wyślij odnośnik do". → "Wyślij stronę na urządzenie" / "Wyślij odnośnik na urządzenie" (cf. main-context-menu-send-to-device-2).
    - Source: `accesskey: n label: Send Link to Device`
- `genai-settings-chat-lechat-links` — `browser/browser/genai.ftl` — "Mistral AI" is a company name and should not be translated. Current: "…zasady ochrony prywatności</a> sztucznej inteligencji Mistral." → Suggest: "…zasady ochrony prywatności</a> Mistral AI." (the sibling strings correctly keep OpenAI, Microsoft, Anthropic).
    - Source: `By choosing Le Chat Mistral, you agree to the Mistral AI <a data-l10n-name="link1">Terms of Service</a> and <a data-l10n-name="link2">Privacy Policy</a>.`
- `site-rules-status-heading` — `browser/browser/ipProtection.ftl` — "Your rule" is rendered as "Reguła użytkownika" (the user's rule, third-person), losing the second-person address used elsewhere in the locale.
    - Current: `Reguła użytkownika`
    - Source: `Your rule`
    - Suggest: `Twoja reguła`
    - en-US "Your rule" addresses the user directly; the informal register is the locale convention.
- `newtab-custom-widget-search-toggle` — `browser/browser/newtab/newtab.ftl` — Widget toggle label "Search" rendered as plural "Wyszukiwania".
    - Current: `label: Wyszukiwania`
    - Source: `label: Search`
    - Suggest: `label: Wyszukiwanie`
    - The source is the singular widget name "Search", matching the widget title; the plural is inconsistent with the other widget toggles (e.g. "Krzyżówka").
- `newtab-privacy-empty-state-tally` — `browser/browser/newtab/newtab.ftl` — "See a running tally here" translated without the running/updating total sense.
    - Current: `Tutaj zobaczysz liczbę zablokowanych elementów.`
    - Source: `See a running tally here.`
    - Suggest: `Tutaj zobaczysz rosnącą liczbę zablokowanych elementów.`
    - The developer comment explicitly explains "a running tally" is a total that keeps updating as the user browses; the Polish renders it as a static count.
- `newtab-search-widget-title` — `browser/browser/newtab/newtab.ftl` — "Search" (widget heading, a noun naming the search feature) rendered as plural "Wyszukiwania".
    - Current: `Wyszukiwania`
    - Source: `Search`
    - Suggest: `Wyszukiwanie`
    - The source is the singular heading "Search"; the plural "Wyszukiwania" (searches) is grammatically odd as a widget title and inconsistent with other Search strings such as "Ustawienia wyszukiwania".
- `onboarding-carousel-nav` — `browser/browser/newtab/onboarding.ftl` — "Feature highlights" (highlights of a feature) translated as "Najlepsze funkcje" (best features).
    - Current: `Najlepsze funkcje`
    - Source: `aria-label: Feature highlights`
    - Suggest: `Najważniejsze informacje o funkcji`
    - The developer comment states the string means "Highlights of a feature" (feature is a noun, singular); the Polish renders it as a list of the best features.
- `onboarding-refresh-tou-pin` — `browser/browser/newtab/onboarding.ftl` — "Keep { -brand-short-name } in Dock" rendered as "Zatrzymaj" (stop/halt), not "keep/leave in place".
    - Current: `Zatrzymaj { -brand-short-name } w Docku`
    - Source: `{$sel_1 ->} [macos] Keep { -brand-short-name } in Dock [other] Add { -brand-short-name } to your taskbar`
    - Suggest: `Pozostaw { -brand-short-name } w Docku`
    - In this checkbox "Keep … in Dock" means to leave the app pinned in the Dock; Polish "Zatrzymaj" primarily means "stop/halt", which changes the action described.
- `smartwindow-onboarding-title` — `browser/browser/newtab/onboarding.ftl` — Brand name used without required grammatical-case parameter, and meaning shifted.
    - Current: `Korzystaj z { -smart-window-brand-name } przez cały czas`
    - Source: `Make { -smart-window-brand-name } your go-to`
    - Suggest: `Korzystaj z { -smart-window-brand-name(case: "gen") } przez cały czas`
    - Polish „Korzystaj z…” requires the genitive form of the brand term; the locale convention is to pass grammatical-case parameters to brand terms.
- `smartwindow-sidebar-auto-open-callout-title` — `browser/browser/newtab/onboarding.ftl` — "Want to keep the assistant closed?" loses "keep", becoming "Do you want the assistant to be closed?"
    - Current: `Czy chcesz, aby asystent był zamknięty?`
    - Source: `Want to keep the assistant closed?`
    - Suggest: `Czy chcesz, aby asystent pozostał zamknięty?`
    - en-US asks about keeping the assistant closed (continuing state); the pl drops that nuance.
- `tab-groups-onboarding-auto-saved-title` — `browser/browser/newtab/onboarding.ftl` — "zachowują się automatycznie" means "behave automatically", not "are auto-saved".
    - Current: `Grupy kart zachowują się automatycznie.`
    - Source: `Tab groups are auto-saved. Find them here.`
    - Suggest: `Grupy kart są automatycznie zachowywane.`
    - The en-US says tab groups are saved automatically. The reflexive "zachowywać się" means "to behave", so the Polish says the groups behave automatically. The passive "są zachowywane" is needed for "are saved".
- `fxa-qrcode-pair-step1` — `browser/browser/preferences/fxaPairDevice.ftl` — narrows "mobile device" to "telefon", contradicting the dialog title (fxa-qrcode-pair-title = "…na telefonie lub tablecie"). → "…na urządzeniu mobilnym."
    - Source: `1. Open { -brand-product-name } on your mobile device.`
    - Suggest: `"…na urządzeniu mobilnym."`
- `permissions-capabilities-listitem-off` — `browser/browser/preferences/permissions.ftl` — This list-item value shows a status ("Off"), but it was translated as the command "Wyłącz" ("Turn off").
    - Current: `Wyłącz`
    - Source: `value: Off`
    - Suggest: `Wyłączone`
    - In the exceptions list, the listitem value names the current state of a site entry, just like "Allow for Session". The en-US says "Off", meaning the state, not the "Turn Off" button action. So it should be the adjective "Wyłączone", not the verb "Wyłącz".
- `permissions-capabilities-listitem-off-temporarily` — `browser/browser/preferences/permissions.ftl` — This list-item value shows a status ("Off temporarily"), but it was translated as the command "Wyłącz tymczasowo" ("Turn off temporarily").
    - Current: `Wyłącz tymczasowo`
    - Source: `value: Off temporarily`
    - Suggest: `Wyłączone tymczasowo`
    - This is the same problem as the "Off" list item. The value describes the entry's state, so it needs the adjective form, not the imperative.
- `preferences-ai-controls-speech-recognition-control` — `browser/browser/preferences/preferences.ftl` — "Transcribe speech locally" translated as "Zamienia głos na tekst na urządzeniu", replacing "speech" with "głos" and "locally" with "na urządzeniu".
    - Current: `description: Zamienia głos na tekst na urządzeniu.`
    - Source: `description: Transcribe speech locally. label: Speech recognition`
    - Suggest: `description: Zamienia mowę na tekst lokalnie.`
    - The surface consistently uses „mowa” for speech (label: „Rozpoznawanie mowy”) and „lokalnie” for locally; the description introduces different terms than the source.
- `preferences-doh-radio-group` — `browser/browser/preferences/preferences.ftl` — "Enable DNS over HTTPS using:" is rendered as "Włącz serwer DNS poprzez HTTPS:", dropping "using" and adding "serwer" (server).
    - Current: `Włącz serwer DNS poprzez HTTPS:`
    - Source: `aria-label: Enable DNS over HTTPS using:`
    - Suggest: `Włącz DNS poprzez HTTPS, używając:`
    - The en-US label introduces a choice of provider ("using:"); the Polish drops that and speaks of enabling a DNS server instead of the DNS-over-HTTPS feature.
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — "Fix site issue" is rendered as a settings name "Naprawianie problemów ze stronami" with the added word "ustawień", though the source refers to a per-site action button.
    - Current: `Spróbuj użyć ustawień „Naprawianie problemów ze stronami”`
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `Spróbuj użyć opcji „Napraw problem z witryną”`
    - The en-US refers to the "Fix site issue" action for the current site, not to a preferences pane; adding "ustawień" and pluralizing to "stronami" changes the referenced UI element.
- `sync-choose-what-to-sync-dialog4` — `browser/browser/preferences/preferences.ftl` — Dialog title "Manage what syncs…" translated as "Wybierz, co ma być synchronizowane…" (Choose what is synced).
    - Current: `Wybierz, co ma być synchronizowane na wszystkich połączonych urządzeniach`
    - Source: `buttonaccesskeyaccept: S buttonaccesskeyextra2: D buttonlabelaccept: Save buttonlabelextra2: Disconnect… style: min-width: 36em; title: Manage what syncs on all your connected devices`
    - Suggest: `Zarządzaj tym, co jest synchronizowane na wszystkich połączonych urządzeniach`
    - en-US says "Manage what syncs"; the Polish says "Choose", a leftover from the previous string version.
- `protections-panel-smartblock-blocking-toggle` — `browser/browser/protectionsPanel.ftl` — "Allow { $trackername }" rendered as "Zezwól z serwisu…", which is ungrammatical and changes the meaning of the toggle.
    - Current: `Zezwól z serwisu { $trackername }`
    - Source: `label: Allow { $trackername }`
    - Suggest: `Zezwalaj na { $trackername }`
    - The source is a toggle label allowing the named tracker; "Zezwól z serwisu X" is not a valid Polish construction (zezwolić requires "na") and does not say the tracker is allowed.
- `fxa-menu-sync-description` — `browser/browser/sync.ftl` — "Access your web anywhere" is mistranslated as "Use your network wherever you are".
    - Current: `Korzystaj ze swojej sieci, gdziekolwiek jesteś`
    - Source: `Access your web anywhere`
    - Suggest: `Miej dostęp do swojego Internetu, gdziekolwiek jesteś`
    - "your web" here means the user's browsing data/web experience, not a "sieć" (network); "sieć" suggests a local network.
- `columnBreakpoint.label` — `devtools/client/debugger.properties` — The word "Column" from "Column breakpoint" is dropped, so the accessible name no longer identifies the marker as a column breakpoint.
    - Current: `Punkt wstrzymania w wierszu %1$S, w kolumnie %2$S`
    - Source: `Column breakpoint at line %1$S, column %2$S`
    - Suggest: `Kolumnowy punkt wstrzymania w wierszu %1$S, w kolumnie %2$S`
    - en-US is "Column breakpoint at line %1$S, column %2$S"; the type qualifier "Column" is missing in the Polish.
- `font-inspector-font-weight-label` — `devtools/client/font-inspector.ftl` — The label "Weight" is rendered as "Waga i grubość" ("weight and thickness"), which adds a second term.
    - Current: `Waga i grubość`
    - Source: `Weight`
    - Suggest: `Grubość`
    - The en-US label is the single term "Weight" (font weight). The Polish adds "and thickness", so the label names two properties instead of one.
- `SpeechRecognitionBlockedByAIControlsWarning` — `dom/chrome/dom/dom.properties` — "AI Controls" settings section name rendered as „Sterowanie SI”, dropping the user's ownership and using a non-standard rendering of the section name.
    - Current: `w panelu „Sterowanie SI” w ustawieniach`
    - Source: `On-device speech recognition is turned off in the user’s AI Controls settings, so SpeechRecognition reports itself as unavailable and refuses to start.`
    - Suggest: `w ustawieniach „Sterowanie sztuczną inteligencją” użytkownika`
    - The source says "in the user’s AI Controls settings"; the Polish drops "user’s" and abbreviates the section name as „SI”, which is not the name used elsewhere in Firefox pl for the AI Controls section.
- `dom-performance-observer-unsupported-entry-types` — `dom/dom/dom.ftl` — The do-not-translate identifier "entryTypes" was changed to "entryType".
    - Current: `„entryType”`
    - Source: `Ignoring unsupported entryTypes: { $entryTypes }.`
    - Suggest: `„entryTypes”`
    - The developer comment says "entryTypes" must not be translated. It is an API property name, so it has to appear exactly as written. The sibling string dom-performance-observer-no-valid-entry-types gets it right as „entryTypes”.
- `config-new-pref-value-integer` — `mobile/android/mobile/android/aboutConfig.ftl` — "Liczba" for the specific Integer pref type; also collides with config-new-pref-number ("Wprowadź liczbę"). → "Liczba całkowita".
    - Source: `Integer`
    - Suggest: `"Liczba całkowita".`
- `MOZILLA_PKIX_ERROR_INVALID_INTEGER_ENCODING` — `security/manager/chrome/pipnss/nsserrors.properties` — "encodings that are longer than necessary" mistranslated as "niepotrzebne już kodowania" (encodings no longer needed).
    - Current: `i niepotrzebne już kodowania`
    - Source: `The server presented a certificate that contains an invalid encoding of an integer. Common causes include negative serial numbers, negative RSA moduli, and encodings that are longer than necessary.`
    - Suggest: `i kodowania dłuższe niż to konieczne`
    - The source describes encodings longer than necessary, not obsolete encodings.
- `about-pdf-feature-annotate-description` — `toolkit/toolkit/about/aboutPDF.ftl` — "Add text" rendered as "Dodawaj napisy" (add captions) instead of adding text.
    - Current: `Dodawaj napisy, wyróżniaj tekst i rysuj po plikach PDF.`
    - Source: `Add text, highlights, and drawings.`
    - Suggest: `Dodawaj tekst, wyróżnienia i rysunki.`
    - The en-US "Add text, highlights, and drawings" refers to adding text to the PDF; "napisy" means captions/subtitles, and "rysuj po plikach PDF" adds content not in the source.
- `pdfjs-enabled-annotation-editor` — `toolkit/toolkit/about/aboutSupport.ftl` — "Annotation Editor" translated as "Edytor przypisów" (footnote/annotation-note editor) instead of "Edytor adnotacji".
    - Current: `Edytor przypisów jest włączony`
    - Source: `Annotation Editor Enabled`
    - Suggest: `Edytor adnotacji jest włączony`
    - The developer comment explains the annotation editor is the set of PDF editing tools (draw, add image, add text, signature); the established Polish term for PDF annotations is "adnotacje", not "przypisy" (footnotes).
- `certificate-viewer-inc-locality` — `toolkit/toolkit/about/certviewer.ftl` — "Region" / "Region założenia" for X.509 L= (city/town), which also blurs the line with certificate-viewer-state-province = "Województwo". → "Miejscowość" / "Miejscowość założenia".
    - Source: `Inc. Locality`
- `certificate-viewer-locality` — `toolkit/toolkit/about/certviewer.ftl` — "Region" / "Region założenia" for X.509 L= (city/town), which also blurs the line with certificate-viewer-state-province = "Województwo". → "Miejscowość" / "Miejscowość założenia".
    - Source: `Locality`
- `experimental-features-media-jxl` — `toolkit/toolkit/firefoxlabs/features.ftl` — Title translated despite developer comment requiring it be kept in English.
    - Current: `Multimedia: JPEG XL`
    - Source: `label: Media: JPEG XL`
    - Suggest: `Media: JPEG XL`
    - The developer comment says the experiment title should be kept in English; "Media" was changed to "Multimedia".
- `user-context-color-purple` — `toolkit/toolkit/global/contextual-identity.ftl` — "Fioletowy", identical to user-context-color-violet; two container swatches become indistinguishable, notably for screen-reader users. → purple = "Purpurowy", keep violet = "Fioletowy".
    - Source: `label: Purple`
    - Suggest: `purple`
- `language-name-meh` — `toolkit/toolkit/intl/languageNames.ftl` — the same Mesoamerican family term is handled three ways ("Południowo-zachodni Tlaxiaco Mixtec" / "Mixtepec Mixtec" / "Zapotecki Miahuatlán"): Mixtec is left in English in two entries while Zapotec is polonised in the third, and English modifier-noun order is kept. → one pattern, e.g. "Mikstecki z południowo-zachodniego Tlaxiaco" / "Mikstecki z Mixtepec" / "Zapotecki z Miahuatlán".
    - Source: `Southwestern Tlaxiaco Mixtec`
- `language-name-mix` — `toolkit/toolkit/intl/languageNames.ftl` — the same Mesoamerican family term is handled three ways ("Południowo-zachodni Tlaxiaco Mixtec" / "Mixtepec Mixtec" / "Zapotecki Miahuatlán"): Mixtec is left in English in two entries while Zapotec is polonised in the third, and English modifier-noun order is kept. → one pattern, e.g. "Mikstecki z południowo-zachodniego Tlaxiaco" / "Mikstecki z Mixtepec" / "Zapotecki z Miahuatlán".
    - Source: `Mixtepec Mixtec`
- `language-name-zam` — `toolkit/toolkit/intl/languageNames.ftl` — the same Mesoamerican family term is handled three ways ("Południowo-zachodni Tlaxiaco Mixtec" / "Mixtepec Mixtec" / "Zapotecki Miahuatlán"): Mixtec is left in English in two entries while Zapotec is polonised in the third, and English modifier-noun order is kept. → one pattern, e.g. "Mikstecki z południowo-zachodniego Tlaxiaco" / "Mikstecki z Mixtepec" / "Zapotecki z Miahuatlán".
    - Source: `Miahuatlán Zapotec`
- `region-name-bq-2018` — `toolkit/toolkit/intl/regionNames.ftl` — judgment call. "Holandia" / "Holandia Karaibska"; the official Polish names per KSNG are "Niderlandy" / "Niderlandy Karaibskie". "Holandia" remains the dominant colloquial form, so this is a policy decision rather than an outright error.
    - Source: `Caribbean Netherlands`
- `region-name-nl` — `toolkit/toolkit/intl/regionNames.ftl` — judgment call. "Holandia" / "Holandia Karaibska"; the official Polish names per KSNG are "Niderlandy" / "Niderlandy Karaibskie". "Holandia" remains the dominant colloquial form, so this is a policy decision rather than an outright error.
    - Source: `Netherlands`
- `cert-error-invalid-integer-encoding` — `toolkit/toolkit/neterror/certError.ftl` — "encodings that are longer than necessary" mistranslated as "niepotrzebne już kodowania" (encodings that are no longer needed).
    - Current: `i niepotrzebne już kodowania`
    - Source: `{ -brand-short-name } blocked your visit to this site because the certificate provided for { $hostname } contains an invalid encoding of an integer. Common causes include negative serial numbers, negative RSA moduli, an…`
    - Suggest: `i kodowania dłuższe niż to konieczne`
    - The en-US says the encodings are longer than necessary, not that they are obsolete/no longer needed.
- `mozilla-pkix-error-invalid-integer-encoding` — `toolkit/toolkit/neterror/nsserrors.ftl` — "encodings that are longer than necessary" mistranslated as "niepotrzebne już kodowania" (encodings no longer needed).
    - Current: `i niepotrzebne już kodowania`
    - Source: `The server presented a certificate that contains an invalid encoding of an integer. Common causes include negative serial numbers, negative RSA moduli, and encodings that are longer than necessary.`
    - Suggest: `i kodowania dłuższe niż to konieczne`
    - The source describes encodings longer than necessary, not obsolete encodings.
- `pdfjs-editor-add-signature-save-warning-message` — `toolkit/toolkit/pdfviewer/viewer.ftl` — "You've reached the limit" rendered as "limit exceeded".
    - Current: `Przekroczono ograniczenie wynoszące pięć`
    - Source: `You’ve reached the limit of 5 saved signatures. Remove one to save more.`
    - Suggest: `Osiągnięto ograniczenie wynoszące pięć`
    - The en-US says the limit of 5 has been reached, not exceeded.
- `pictureinpicture-unpip-btn` — `toolkit/toolkit/pictureinpicture/pictureinpicture.ftl` — "Wyłącz „Obraz w obrazie”" for Send back to tab / Back to tab; the button returns the video to its tab, it does not turn the feature off. The two distinct source values are also collapsed. → .aria-label = Odeślij z powrotem do karty, .tooltip = Z powrotem do karty.
    - Source: `aria-label: Send back to tab tooltip: Back to tab`
    - Suggest: `.aria-label = Odeślij z powrotem do karty`
- `elevation-more-elevated` — `toolkit/toolkit/updates/elevation.ftl` — The three options are mistranslated into a garbled instruction instead of offering restart now, continue working and restart later, or decline.
    - Current: `Uruchom { -brand-short-name } ponownie teraz, kontynuuj pracę, uruchamiając ponownie później lub odrzuć tę aktualizację.`
    - Source: `This update requires administrator privileges. The update will be installed the next time { -brand-short-name } starts. You can restart { -brand-short-name } now, continue working and restart later, or decline this upda…`
    - Suggest: `Można uruchomić { -brand-short-name } ponownie teraz, kontynuować pracę i uruchomić ponownie później lub odrzucić tę aktualizację.`
    - en-US says „You can restart … now, continue working and restart later, or decline this update” — a statement of three choices, not an imperative sequence; „kontynuuj pracę, uruchamiając ponownie później” changes the meaning.

### C. Grammar, agreement & spelling

- `ai-window-learn-from-browsing-activity` — `browser/browser/aiFeatures.ftl` — "Learn from browsing in Classic and { -smart-window-brand-name }" is rendered with a dangling plural adjective "klasycznych" that has no noun.
    - Current: `Ucz się z przeglądania w klasycznych i { -smart-window-brand-name }`
    - Source: `label: Learn from browsing in Classic and { -smart-window-brand-name }`
    - Suggest: `Ucz się z przeglądania w oknach klasycznych i { -smart-window-brand-name }`
    - "Classic" here names the Classic window mode; the Polish leaves a plural adjective with no noun, which is ungrammatical and unintelligible.
- `ai-smart-form-fill-no-changes-description` — `browser/browser/aiWindow.ftl` — The button name is misspelled "postawie" instead of "podstawie".
    - Current: `„Wypełnij na postawie źródeł”`
    - Source: `Some fields may have changed or were already filled in. To try again, clear a field, select it, and then choose Fill from sources.`
    - Suggest: `„Wypełnij na podstawie źródeł”`
    - This text should name the "Fill from sources" button, which is "Wypełnij na podstawie źródeł" everywhere else. "na postawie" is a typo and doesn't match the label the user actually sees.
- `genai-more-actions-all-off-notice` — `browser/browser/genai.ftl` — Misspelling "zaznaczenu" instead of "zaznaczeniu".
    - Current: `po zaznaczenu tekstu`
    - Source: `You won’t see this menu when you select text. Visit Settings <span data-l10n-name="chevron"></span> Tabs and browsing to show it again.`
    - Suggest: `po zaznaczeniu tekstu`
    - The locative of "zaznaczenie" is "zaznaczeniu"; the letter "i" is missing.
- `temporary-override` — `security/manager/security/certificates/certManager.ftl` — the two values of one column mix an adverbial phrase and an adjective: "Na stałe" / "Tymczasowy". → "Stały" / "Tymczasowy" (both agreeing with wyjątek).
    - Source: `Temporary`

### D. Terminology, register & consistency

- `newtab-sports-widget-round-16` — `browser/browser/newtab/newtab.ftl` — "Pierwsza runda" / "Druga runda" for "Round of 32" / "Round of 16"; Polish football usage names these by fraction, and the current wording is ambiguous against the preceding group stage. → "1/16 finału" / "1/8 finału".
    - Source: `Round of 16`
- `newtab-sports-widget-round-32` — `browser/browser/newtab/newtab.ftl` — "Pierwsza runda" / "Druga runda" for "Round of 32" / "Round of 16"; Polish football usage names these by fraction, and the current wording is ambiguous against the preceding group stage. → "1/16 finału" / "1/8 finału".
    - Source: `Round of 32`
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — `preferences-etp-level-warning-message` quotes “Naprawianie problemów ze stronami” but the string it names, `trustpanel-fix-site-issue-button`, reads “Napraw problem ze stroną”
    - Current: `heading: Uwaga! Niektóre witryny mogą nie działać, jak powinny. message: Niektóre witryny wbudowują elementy śledzące w swoje funkcje lub treść. Kiedy { -brand-short-name } je blokuje, witryna wydaje się uszkodzona. Spr…`
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `Napraw problem ze stroną`
    - In the source this string quotes “Fix site issue”, which is exactly the value of `trustpanel-fix-site-issue-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `toolbox-local-mode-notice` — `devtools/client/toolbox.ftl` — `toolbox-local-mode-notice` quotes “trybu lokalnego” but the string it names, `options-local-mode-label`, reads “Tryb lokalny”
    - Current: `Ten dokument można także wczytać z „{ $url }” za pomocą „trybu lokalnego” narzędzi dla programistów, który można włączyć w panelu ustawień.`
    - Source: `This document could also be loaded from “{ $url }” using DevTools “Local Mode”, which can be enabled in the settings panel.`
    - Suggest: `Tryb lokalny`
    - In the source this string quotes “Local Mode”, which is exactly the value of `options-local-mode-label` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `pkcs12-info-no-smartcard-backup` — `security/manager/security/certificates/certManager.ftl` — "inteligentna karta"; the established Polish term is "karta inteligentna".
    - Source: `It is not possible to back up certificates from a hardware security device such as a smart card.`
- `certificate-viewer-modulus` — `toolkit/toolkit/about/certviewer.ftl` — Mathematical term "Modulus" rendered as "Moduł" (module) instead of "Moduł" in the RSA sense; ambiguous with software module.
    - Current: `Moduł`
    - Source: `Modulus`
    - Suggest: `Modulus`
    - In the certificate viewer this is the RSA modulus; Polish cryptographic terminology uses "modulus", while "Moduł" reads as a software module.

### E. Typography, punctuation & spacing

- `newtab-error-fallback-refresh-link` — `browser/browser/newtab/newtab.ftl` — Missing sentence-final period present in the source.
    - Current: `Odśwież stronę, aby spróbować ponownie`
    - Source: `Refresh page to try again.`
    - Suggest: `Odśwież stronę, aby spróbować ponownie.`
    - The en-US string ends with a full stop ("Refresh page to try again."); the Polish drops it.
- `GTK2Conflict2` — `dom/chrome/dom/dom.properties` — `GTK2Conflict2` uses straight double quotes
    - Current: `Zdarzenie klawisza jest niedostępne dla GTK2: key="%S" modifiers="%S" id="%S"`
    - Source: `Key event not available on GTK2: key=“%S” modifiers=“%S” id=“%S”`
    - The locale's quote convention is `polish-double` (1490 occurrences).
- `WinConflict2` — `dom/chrome/dom/dom.properties` — `WinConflict2` uses straight double quotes
    - Current: `Zdarzenie klawisza jest niedostępne przy niektórych układach klawiatury: key="%S" modifiers="%S" id="%S"`
    - Source: `Key event not available on some keyboard layouts: key=“%S” modifiers=“%S” id=“%S”`
    - The locale's quote convention is `polish-double` (1490 occurrences).

---

## 4. Appendix

### Dismissed by hand (2)

- `aiwindow-feedback-disclaimer` — `browser/browser/aiWindow.ftl` — acceptable: "pomoże ulepszyć" carries the submission and its purpose well enough in Polish
- `aiwindow-firstrun-memories-privacy-title` — `browser/browser/aiWindow.ftl` — acceptable: "Domyślnie prywatne" is the agreed Polish rendering of "Private by design"

_One line each in `locales/pl/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (0)

_Nothing closed by the fixer._

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/pl/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (4)

- `safeb-blocked-unwanted-page-short-desc` — `browser/browser/safebrowsing/blockedSite.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `plugins-openh264-description` — `toolkit/toolkit/about/aboutAddons.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `state-dd-enabled` — `toolkit/toolkit/about/aboutPlugins.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `cfr-doorhanger-extension-total-users` — `browser/browser/newtab/asrouter.ftl` — raised by `legacy`, withdrawn 2026-08-20

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (175)

- `nsis-file-error` — `browser/installer/override.ftl` — fixed 2026-11-30
- `nsis-file-error-no-ignore` — `browser/installer/override.ftl` — fixed 2026-11-30
- `backup-file-moz-browser-restore-step-2-1` — `browser/browser/backupSettings.ftl` — fixed 2026-11-23
- `backup-file-other-browser-restore-step-3-1` — `browser/browser/backupSettings.ftl` — fixed 2026-11-23
- `policy-OverridePostUpdatePage` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-11-23
- `download-ui-cancel-downloads-ok` — `toolkit/toolkit/downloads/downloadUI.ftl` — fixed 2026-11-16
- `download-ui-confirm-leave-private-browsing-windows-cancel-downloads` — `toolkit/toolkit/downloads/downloadUI.ftl` — fixed 2026-11-16
- `tab-group-editor-action-copy-links` — `browser/browser/tabbrowser.ftl` — fixed 2026-09-03
- `protections-panel-cookie-banner-blocker-view-turn-on-for-site` — `browser/browser/protectionsPanel.ftl` — fixed 2026-09-02
- `media-count` — `browser/browser/pageInfo.ftl` — fixed 2026-08-27
- `inactive-css-not-display-block-on-floated` — `devtools/client/tooltips.ftl` — fixed 2026-08-27
- `whypaused-assert` — `devtools/shared/debugger-paused-reasons.ftl` — fixed 2026-08-27
- `network-connection-status-looked-up` — `netwerk/netwerk/necko.ftl` — fixed 2026-08-27
- `backup-file-intro` — `browser/browser/backupSettings.ftl` — fixed 2026-08-24
- `newtab-wallpaper-dark-green` — `browser/browser/newtab/newtab.ftl` — fixed 2026-08-24
- `create-backup-screen-1-title` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-08-24
- `policy-ShowHomeButton` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-08-24
- `collection-usage-ping` — `browser/browser/preferences/preferences.ftl` — fixed 2026-08-24
- `tab-group-label-tooltip-collapsed` — `browser/browser/tabbrowser.ftl` — fixed 2026-08-24
- `tab-group-label-tooltip-expanded` — `browser/browser/tabbrowser.ftl` — fixed 2026-08-24
- `tab-group-menu-closed-tab-group` — `browser/browser/tabbrowser.ftl` — fixed 2026-08-24
- `storage-add-button` — `devtools/client/storage.ftl` — fixed 2026-08-24
- `inactive-css-property-because-of-display` — `devtools/client/tooltips.ftl` — fixed 2026-08-24
- `xslt-load-recursion` — `dom/dom/xslt.ftl` — fixed 2026-08-24
- `certmgr-begins-label` — `security/manager/security/certificates/certManager.ftl` — fixed 2026-08-24
- `permanent-override` — `security/manager/security/certificates/certManager.ftl` — fixed 2026-08-24
- `pkcs12-unknown-err-backup` — `security/manager/security/certificates/certManager.ftl` — fixed 2026-08-24
- `pkcs12-unknown-err-restore` — `security/manager/security/certificates/certManager.ftl` — fixed 2026-08-24
- `unable-to-toggle-fips` — `security/manager/security/certificates/deviceManager.ftl` — fixed 2026-08-24
- `protected-auth-alert` — `security/manager/security/pippki/pippki.ftl` — fixed 2026-08-24
- `protected-auth-prompt` — `security/manager/security/pippki/pippki.ftl` — fixed 2026-08-24
- `set-password-backup-pw` — `security/manager/security/pippki/pippki.ftl` — fixed 2026-08-24
- `set-password-repeat-backup-pw` — `security/manager/security/pippki/pippki.ftl` — fixed 2026-08-24
- `set-password-window` — `security/manager/security/pippki/pippki.ftl` — fixed 2026-08-24
- `no-config-label` — `toolkit/crashreporter/aboutcrashes.ftl` — fixed 2026-08-24
- `about-networking-networkid-status-known` — `toolkit/toolkit/about/aboutNetworking.ftl` — fixed 2026-08-24
- `media-audio-robustness` — `toolkit/toolkit/about/aboutSupport.ftl` — fixed 2026-08-24
- `media-video-robustness` — `toolkit/toolkit/about/aboutSupport.ftl` — fixed 2026-08-24
- `about-telemetry-keyed-scalar-section` — `toolkit/toolkit/about/aboutTelemetry.ftl` — fixed 2026-08-24
- `third-party-message-no-duration` — `toolkit/toolkit/about/aboutThirdParty.ftl` — fixed 2026-08-24
