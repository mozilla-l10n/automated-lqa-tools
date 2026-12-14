# Firefox l10n QA — pl

| | |
|---|---|
| **Generated** | 2026-12-14 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `292f03ca723b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `a5f12639758c` |
| **Previous run** | 2026-12-07 @ `a2dc8d6e821d` |
| **Mode** | incremental |
| **Strings reviewed this run** | 285 of 18,054 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for pl: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (8)

- `perm-geolocation-needs-system-setting` — `browser/browser/permissions.ftl` — The verb "udzielić" needs the genitive, but the translation has the accusative "uprawnienie".
    - Current: `Udziel przeglądarce { -brand-short-name } uprawnienie do korzystania`
    - Source: `This will open system location settings. Please grant location permission to { -brand-short-name }.`
    - Suggest: `Udziel przeglądarce { -brand-short-name } uprawnienia do korzystania`
    - "Udzielić czegoś" takes the genitive, so the correct form is "uprawnienia".
- `browser-neterror-short-desc-unknown-protocol-found` — `browser/browser/aboutNetError.ftl` — "One of the following protocols (list)" is translated as a single quoted protocol, which is wrong when $protocols holds several items.
    - Current: `ponieważ protokół „{ $protocols }” nie jest przypisany`
    - Source: `{ -brand-short-name } doesn’t know how to open this address, because one of the following protocols ({ $protocols }) isn’t associated with any program or is not allowed in this context.`
    - Suggest: `ponieważ jeden z następujących protokołów ({ $protocols }) nie jest przypisany`
    - The en-US says the problem is with one protocol from a list, and $protocols can hold more than one. A singular "protokół" with a quoted list does not match that.
- `a11y-android-role-comboboxlist` — `dom/dom/accessible.ftl` — Plural genitive "pól" makes it "list of combo boxes" instead of the list belonging to a combo box.
    - Current: `lista pól combo`
    - Source: `combo box list`
    - Suggest: `lista pola combo`
    - The en-US "combo box list" is the drop-down list of a single combo box (cf. "opcja pola combo" for combo box option); "lista pól combo" means a list of several combo boxes.
- `neterror-short-desc-is-printing` — `toolkit/toolkit/neterror/netError.ftl` — Wrong comma before the single conjunction "lub".
    - Current: `podczas wydruku, lub kiedy`
    - Source: `The document cannot change while Printing or in Print Preview.`
    - Suggest: `podczas wydruku lub kiedy`
    - Polish punctuation rules don't put a comma before a single "lub" joining two parts of the same sentence. The comma is only used when "lub" is repeated or opens an inserted clause.
- `memory-snapshot-save-window-title` — `devtools/client/memory.ftl` — The noun after "Zapisywanie" is in the wrong case: it should be genitive.
    - Current: `Zapisywanie zrzut stosu`
    - Source: `Save Snapshot`
    - Suggest: `Zapisywanie zrzutu stosu`
    - A verbal noun such as "Zapisywanie" takes its object in the genitive, so it must be "zrzutu", not "zrzut".
- `neterror-short-desc-unknown-protocol-found` — `toolkit/toolkit/neterror/netError.ftl` — The Polish treats $protocols as one protocol, but the source says it is a list and that one of them is the problem.
    - Current: `Protokół „{ $protocols }” nie jest zarejestrowany lub nie jest dozwolony w tym kontekście.`
    - Source: `One of the following ({ $protocols }) is not a registered protocol or is not allowed in this context.`
    - Suggest: `Jeden z następujących protokołów ({ $protocols }) nie jest zarejestrowany lub nie jest dozwolony w tym kontekście.`
    - The en-US says "One of the following ({ $protocols })", so the variable can hold several protocols. Quoting it as the name of a single protocol is wrong when there are more than one.
- `memory-snapshot-state-error-full` — `devtools/client/memory.ftl` — Wrong case after "podczas", and "processing" is translated as "saving".
    - Current: `podczas zachowywanie zrzutu`
    - Source: `There was an error processing this snapshot.`
    - Suggest: `podczas przetwarzania zrzutu`
    - "podczas" takes the genitive ("zachowywania"), so the nominative "zachowywanie" is ungrammatical. The en-US also says "processing this snapshot", not "saving", so the verb is wrong too.
- `memory-heap-no-allocation-stacks` — `devtools/client/memory.ftl` — "Call stacks" is rendered as "wywołań stosu" (calls of the stack) instead of "stosów wywołań".
    - Current: `Nie odnaleziono wywołań stosu. Zarejestruj wywołania przed`
    - Source: `No call stacks found. Record call stacks before taking a snapshot.`
    - Suggest: `Nie odnaleziono stosów wywołań. Zarejestruj stosy wywołań przed`
    - The en-US term is "call stacks" (stosy wywołań). "Wywołania stosu" reverses the compound and means "stack calls", and "Zarejestruj wywołania" drops the stacks.

### ✅ Fixed since the last run (11)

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
- `smartwindow-assistant-error-capacity-header` — `browser/browser/aiWindowContent.ftl` — "is at capacity" rendered as "jest teraz zbyt zajęte" (is too busy), an inaccurate rendering of reaching capacity.
    - Current: `jest teraz zbyt zajęte`
    - Source: `{ -smart-window-brand-name } is at capacity right now. Please try again later.`
    - Suggest: `jest w tej chwili przeciążone`
    - en-US states the service has reached its capacity; "zbyt zajęte" (too busy) is not the same statement and reads oddly.
- `tab-groups-onboarding-auto-saved-title` — `browser/browser/newtab/onboarding.ftl` — "zachowują się automatycznie" means "behave automatically", not "are auto-saved".
    - Current: `Grupy kart zachowują się automatycznie.`
    - Source: `Tab groups are auto-saved. Find them here.`
    - Suggest: `Grupy kart są automatycznie zachowywane.`
    - The en-US says tab groups are saved automatically. The reflexive "zachowywać się" means "to behave", so the Polish says the groups behave automatically. The passive "są zachowywane" is needed for "are saved".
- `preferences-ai-controls-speech-recognition-control` — `browser/browser/preferences/preferences.ftl` — "Transcribe speech locally" translated as "Zamienia głos na tekst na urządzeniu", replacing "speech" with "głos" and "locally" with "na urządzeniu".
    - Current: `description: Zamienia głos na tekst na urządzeniu.`
    - Source: `description: Transcribe speech locally. label: Speech recognition`
    - Suggest: `description: Zamienia mowę na tekst lokalnie.`
    - The surface consistently uses „mowa” for speech (label: „Rozpoznawanie mowy”) and „lokalnie” for locally; the description introduces different terms than the source.
- `columnBreakpoint.label` — `devtools/client/debugger.properties` — The word "Column" from "Column breakpoint" is dropped, so the accessible name no longer identifies the marker as a column breakpoint.
    - Current: `Punkt wstrzymania w wierszu %1$S, w kolumnie %2$S`
    - Source: `Column breakpoint at line %1$S, column %2$S`
    - Suggest: `Kolumnowy punkt wstrzymania w wierszu %1$S, w kolumnie %2$S`
    - en-US is "Column breakpoint at line %1$S, column %2$S"; the type qualifier "Column" is missing in the Polish.
- `markup-context-menu-use-in-console` — `devtools/client/inspector.ftl` — "Use in Console" is translated as "Open in Console", which describes a different action.
    - Current: `Otwórz w konsoli`
    - Source: `accesskey: U label: Use in Console`
    - Suggest: `Użyj w konsoli`
    - This command doesn't open the node in the console. It makes the selected node available in the console as a temporary variable. "Otwórz" means "open", which misdescribes the action; "Użyj" matches the en-US "Use".
- `network-request-list-use-as-fetch-in-console` — `devtools/client/netmonitor.ftl` — "Use" is translated as "Otwórz" (Open) instead of "Użyj".
    - Current: `Otwórz jako „Fetch” w konsoli`
    - Source: `accesskey: F label: Use as Fetch in Console`
    - Suggest: `Użyj jako „Fetch” w konsoli`
    - The en-US label is "Use as Fetch in Console". The action puts the request into the console as a fetch() call; it does not open anything "as Fetch". "Otwórz" means "Open", which describes a different action.
- `a11y-role-tab` — `dom/dom/accessible.ftl` — The role for a tab button is translated as "tabulacja" (the tab character) instead of "karta" (a browser or UI tab).
    - Current: `tabulacja`
    - Source: `tab`
    - Suggest: `karta`
    - The developer comment says this describes a tab button. In Polish that is "karta", and this locale uses "karta" for tabs elsewhere. "Tabulacja" means the tab key or character, so screen reader users would hear the wrong role.
- `main-context-menu-link-send-to-device` — `browser/browser/browserContext.ftl` — dangling preposition: "Wyślij stronę do" / "Wyślij odnośnik do". → "Wyślij stronę na urządzenie" / "Wyślij odnośnik na urządzenie" (cf. main-context-menu-send-to-device-2).
    - Source: `accesskey: n label: Send Link to Device`
- `fxa-qrcode-pair-step1` — `browser/browser/preferences/fxaPairDevice.ftl` — narrows "mobile device" to "telefon", contradicting the dialog title (fxa-qrcode-pair-title = "…na telefonie lub tablecie"). → "…na urządzeniu mobilnym."
    - Source: `1. Open { -brand-product-name } on your mobile device.`
    - Suggest: `"…na urządzeniu mobilnym."`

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
| Files | 355 |
| Strings | 18,054 |
| Missing strings | 182 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 2 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 4 |
| Text quoting a UI label that no longer matches | 0 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 0 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 2 |

### Completeness

**182 strings** are not translated yet, concentrated in:

- `toolkit/toolkit/about/aboutNetworking.ftl` — 40
- `browser/browser/preferences/preferences.ftl` — 35
- `browser/browser/newtab/onboarding.ftl` — 14
- `browser/browser/newtab/newtab.ftl` — 13
- `toolkit/toolkit/about/certviewer.ftl` — 11
- `browser/browser/ipProtection.ftl` — 7
- `toolkit/toolkit/about/aboutProcesses.ftl` — 6
- `devtools/client/memory.ftl` — 6
- `browser/browser/customkeys.ftl` — 5
- `browser/browser/sidebar.ftl` — 4
- `browser/browser/policies/policies-descriptions.ftl` — 4
- `browser/browser/appmenu.ftl` — 3

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `polish-double` 1536, `straight-double` 36, `german-double` 7, `curly-double` 2 | **polish-double** |
| apostrophe | `straight` 1 | **straight** |
| ellipsis | `char` 452 | **char** |
| dash | `em` 138, `en` 14 | **em** |
| nbsp | `total` 5345, `narrow` 3, `before-punctuation` 38, `space-before-punctuation` 14 | **total** |
| register | `informal` 85 | **informal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (58)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 8 |
| 2 | Wrong content (says something other than the English) | 32 |
| 3 | Degraded language (grammar, spelling, terminology) | 17 |
| 4 | Cosmetic (typography, spacing) | 1 |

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

- `browser-neterror-short-desc-unknown-protocol-found` — `browser/browser/aboutNetError.ftl` — "One of the following protocols (list)" is translated as a single quoted protocol, which is wrong when $protocols holds several items.
    - Current: `ponieważ protokół „{ $protocols }” nie jest przypisany`
    - Source: `{ -brand-short-name } doesn’t know how to open this address, because one of the following protocols ({ $protocols }) isn’t associated with any program or is not allowed in this context.`
    - Suggest: `ponieważ jeden z następujących protokołów ({ $protocols }) nie jest przypisany`
    - The en-US says the problem is with one protocol from a list, and $protocols can hold more than one. A singular "protokół" with a quoted list does not match that.
- `policy-not-fully-applied` — `browser/browser/aboutPolicies.ftl` — "Not fully applied" translated as "Stosowana częściowo" (partially applied), losing the negative framing that some operations failed.
    - Current: `Stosowana częściowo`
    - Source: `Not fully applied`
    - Suggest: `Nie w pełni zastosowana`
    - The comment states this is shown when at least one operation of the policy failed to apply; "Stosowana częściowo" reads as a neutral status rather than the source's "Not fully applied".
- `crashed-auto-submit-checkbox-2` — `browser/browser/aboutTabCrashed.ftl` — The Polish drops the "Update preferences" part and turns the checkbox label into a command rather than a statement about changing settings.
    - Current: `Od teraz automatycznie wysyłaj zgłoszenia awarii { -brand-short-name }`
    - Source: `Update preferences to automatically submit reports when { -brand-short-name } crashes`
    - Suggest: `Zmień ustawienia, aby automatycznie wysyłać zgłoszenia awarii { -brand-short-name }`
    - en-US says "Update preferences to automatically submit reports when { -brand-short-name } crashes"; the Polish omits that preferences will be changed.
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
- `smartwindow-sidebar-auto-open-callout-title` — `browser/browser/newtab/onboarding.ftl` — "Want to keep the assistant closed?" loses "keep", becoming "Do you want the assistant to be closed?"
    - Current: `Czy chcesz, aby asystent był zamknięty?`
    - Source: `Want to keep the assistant closed?`
    - Suggest: `Czy chcesz, aby asystent pozostał zamknięty?`
    - en-US asks about keeping the assistant closed (continuing state); the pl drops that nuance.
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
- `preferences-doh-radio-group` — `browser/browser/preferences/preferences.ftl` — "Enable DNS over HTTPS using:" is rendered as "Włącz serwer DNS poprzez HTTPS:", dropping "using" and adding "serwer" (server).
    - Current: `Włącz serwer DNS poprzez HTTPS:`
    - Source: `aria-label: Enable DNS over HTTPS using:`
    - Suggest: `Włącz DNS poprzez HTTPS, używając:`
    - The en-US label introduces a choice of provider ("using:"); the Polish drops that and speaks of enabling a DNS server instead of the DNS-over-HTTPS feature.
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
- `memory-heap-no-allocation-stacks` — `devtools/client/memory.ftl` — "Call stacks" is rendered as "wywołań stosu" (calls of the stack) instead of "stosów wywołań".
    - Current: `Nie odnaleziono wywołań stosu. Zarejestruj wywołania przed`
    - Source: `No call stacks found. Record call stacks before taking a snapshot.`
    - Suggest: `Nie odnaleziono stosów wywołań. Zarejestruj stosy wywołań przed`
    - The en-US term is "call stacks" (stosy wywołań). "Wywołania stosu" reverses the compound and means "stack calls", and "Zarejestruj wywołania" drops the stacks.
- `memory-snapshot-state-error-full` — `devtools/client/memory.ftl` — Wrong case after "podczas", and "processing" is translated as "saving".
    - Current: `podczas zachowywanie zrzutu`
    - Source: `There was an error processing this snapshot.`
    - Suggest: `podczas przetwarzania zrzutu`
    - "podczas" takes the genitive ("zachowywania"), so the nominative "zachowywanie" is ungrammatical. The en-US also says "processing this snapshot", not "saving", so the verb is wrong too.
- `SpeechRecognitionBlockedByAIControlsWarning` — `dom/chrome/dom/dom.properties` — "AI Controls" settings section name rendered as „Sterowanie SI”, dropping the user's ownership and using a non-standard rendering of the section name.
    - Current: `w panelu „Sterowanie SI” w ustawieniach`
    - Source: `On-device speech recognition is turned off in the user’s AI Controls settings, so SpeechRecognition reports itself as unavailable and refuses to start.`
    - Suggest: `w ustawieniach „Sterowanie sztuczną inteligencją” użytkownika`
    - The source says "in the user’s AI Controls settings"; the Polish drops "user’s" and abbreviates the section name as „SI”, which is not the name used elsewhere in Firefox pl for the AI Controls section.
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
- `neterror-short-desc-unknown-protocol-found` — `toolkit/toolkit/neterror/netError.ftl` — The Polish treats $protocols as one protocol, but the source says it is a list and that one of them is the problem.
    - Current: `Protokół „{ $protocols }” nie jest zarejestrowany lub nie jest dozwolony w tym kontekście.`
    - Source: `One of the following ({ $protocols }) is not a registered protocol or is not allowed in this context.`
    - Suggest: `Jeden z następujących protokołów ({ $protocols }) nie jest zarejestrowany lub nie jest dozwolony w tym kontekście.`
    - The en-US says "One of the following ({ $protocols })", so the variable can hold several protocols. Quoting it as the name of a single protocol is wrong when there are more than one.
- `pdfjs-editor-add-signature-save-warning-message` — `toolkit/toolkit/pdfviewer/viewer.ftl` — "You've reached the limit" rendered as "limit exceeded".
    - Current: `Przekroczono ograniczenie wynoszące pięć`
    - Source: `You’ve reached the limit of 5 saved signatures. Remove one to save more.`
    - Suggest: `Osiągnięto ograniczenie wynoszące pięć`
    - The en-US says the limit of 5 has been reached, not exceeded.
- `pictureinpicture-unpip-btn` — `toolkit/toolkit/pictureinpicture/pictureinpicture.ftl` — "Wyłącz „Obraz w obrazie”" for Send back to tab / Back to tab; the button returns the video to its tab, it does not turn the feature off. The two distinct source values are also collapsed. → .aria-label = Odeślij z powrotem do karty, .tooltip = Z powrotem do karty.
    - Source: `aria-label: Send back to tab tooltip: Back to tab`
    - Suggest: `.aria-label = Odeślij z powrotem do karty`

### C. Grammar, agreement & spelling

- `ai-window-learn-from-browsing-activity` — `browser/browser/aiFeatures.ftl` — "Learn from browsing in Classic and { -smart-window-brand-name }" is rendered with a dangling plural adjective "klasycznych" that has no noun.
    - Current: `Ucz się z przeglądania w klasycznych i { -smart-window-brand-name }`
    - Source: `label: Learn from browsing in Classic and { -smart-window-brand-name }`
    - Suggest: `Ucz się z przeglądania w oknach klasycznych i { -smart-window-brand-name }`
    - "Classic" here names the Classic window mode; the Polish leaves a plural adjective with no noun, which is ungrammatical and unintelligible.
- `perm-geolocation-needs-system-setting` — `browser/browser/permissions.ftl` — The verb "udzielić" needs the genitive, but the translation has the accusative "uprawnienie".
    - Current: `Udziel przeglądarce { -brand-short-name } uprawnienie do korzystania`
    - Source: `This will open system location settings. Please grant location permission to { -brand-short-name }.`
    - Suggest: `Udziel przeglądarce { -brand-short-name } uprawnienia do korzystania`
    - "Udzielić czegoś" takes the genitive, so the correct form is "uprawnienia".
- `memory-snapshot-save-window-title` — `devtools/client/memory.ftl` — The noun after "Zapisywanie" is in the wrong case: it should be genitive.
    - Current: `Zapisywanie zrzut stosu`
    - Source: `Save Snapshot`
    - Suggest: `Zapisywanie zrzutu stosu`
    - A verbal noun such as "Zapisywanie" takes its object in the genitive, so it must be "zrzutu", not "zrzut".
- `a11y-android-role-comboboxlist` — `dom/dom/accessible.ftl` — Plural genitive "pól" makes it "list of combo boxes" instead of the list belonging to a combo box.
    - Current: `lista pól combo`
    - Source: `combo box list`
    - Suggest: `lista pola combo`
    - The en-US "combo box list" is the drop-down list of a single combo box (cf. "opcja pola combo" for combo box option); "lista pól combo" means a list of several combo boxes.
- `temporary-override` — `security/manager/security/certificates/certManager.ftl` — the two values of one column mix an adverbial phrase and an adjective: "Na stałe" / "Tymczasowy". → "Stały" / "Tymczasowy" (both agreeing with wyjątek).
    - Source: `Temporary`

### D. Terminology, register & consistency

_Nothing in this category._

### E. Typography, punctuation & spacing

- `neterror-short-desc-is-printing` — `toolkit/toolkit/neterror/netError.ftl` — Wrong comma before the single conjunction "lub".
    - Current: `podczas wydruku, lub kiedy`
    - Source: `The document cannot change while Printing or in Print Preview.`
    - Suggest: `podczas wydruku lub kiedy`
    - Polish punctuation rules don't put a comma before a single "lub" joining two parts of the same sentence. The comma is only used when "lub" is repeated or opens an inserted clause.

---

## 4. Appendix

### Dismissed by hand (2)

- `aiwindow-feedback-disclaimer` — `browser/browser/aiWindow.ftl` — acceptable: "pomoże ulepszyć" carries the submission and its purpose well enough in Polish
- `aiwindow-firstrun-memories-privacy-title` — `browser/browser/aiWindow.ftl` — acceptable: "Domyślnie prywatne" is the agreed Polish rendering of "Private by design"

_One line each in `locales/pl/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (2)

- `GTK2Conflict2` — `dom/chrome/dom/dom.properties` — auto-suggest (2026-11-30, string 36933f09): unreliable finding: The quotes wrap values in code-like key="%S" attribute syntax in a developer console message, where straight quotes are a plausible, acceptable choice rather than a clear typographic error.
- `WinConflict2` — `dom/chrome/dom/dom.properties` — auto-suggest (2026-11-30, string 65d0d189): unreliable finding: The quotes wrap values in code-like key="%S" attribute syntax in a developer console message, where straight quotes are a plausible, acceptable choice rather than a clear typographic error.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/pl/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (4)

- `safeb-blocked-unwanted-page-short-desc` — `browser/browser/safebrowsing/blockedSite.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `plugins-openh264-description` — `toolkit/toolkit/about/aboutAddons.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `state-dd-enabled` — `toolkit/toolkit/about/aboutPlugins.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `cfr-doorhanger-extension-total-users` — `browser/browser/newtab/asrouter.ftl` — raised by `legacy`, withdrawn 2026-08-20

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (211)

- `action-log-checked-memories` — `browser/browser/aiWindowContent.ftl` — fixed 2026-12-14
- `action-log-checking-memories` — `browser/browser/aiWindowContent.ftl` — fixed 2026-12-14
- `smartwindow-assistant-error-capacity-header` — `browser/browser/aiWindowContent.ftl` — fixed 2026-12-14
- `main-context-menu-link-send-to-device` — `browser/browser/browserContext.ftl` — fixed 2026-12-14
- `tab-groups-onboarding-auto-saved-title` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-14
- `fxa-qrcode-pair-step1` — `browser/browser/preferences/fxaPairDevice.ftl` — fixed 2026-12-14
- `preferences-ai-controls-speech-recognition-control` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-14
- `columnBreakpoint.label` — `devtools/client/debugger.properties` — fixed 2026-12-14
- `markup-context-menu-use-in-console` — `devtools/client/inspector.ftl` — fixed 2026-12-14
- `network-request-list-use-as-fetch-in-console` — `devtools/client/netmonitor.ftl` — fixed 2026-12-14
- `a11y-role-tab` — `dom/dom/accessible.ftl` — fixed 2026-12-14
- `about-private-browsing-relay-promo-title` — `browser/browser/aboutPrivateBrowsing.ftl` — fixed 2026-12-02
- `ai-window-is-default-window` — `browser/browser/aiFeatures.ftl` — fixed 2026-12-02
- `ai-smart-form-fill-no-changes-description` — `browser/browser/aiWindow.ftl` — fixed 2026-12-02
- `aiwindow-feedback-choose-any` — `browser/browser/aiWindow.ftl` — fixed 2026-12-02
- `aiwindow-firstrun-default-title` — `browser/browser/aiWindow.ftl` — fixed 2026-12-02
- `aiwindow-firstrun-memories-no-create` — `browser/browser/aiWindow.ftl` — fixed 2026-12-02
- `genai-more-actions-all-off-notice` — `browser/browser/genai.ftl` — fixed 2026-12-02
- `genai-settings-chat-lechat-links` — `browser/browser/genai.ftl` — fixed 2026-12-02
- `newtab-error-fallback-refresh-link` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-02
- `newtab-sports-widget-round-16` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-02
- `newtab-sports-widget-round-32` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-02
- `smartwindow-onboarding-title` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-02
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-02
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-02
- `font-inspector-font-weight-label` — `devtools/client/font-inspector.ftl` — fixed 2026-12-02
- `toolbox-local-mode-notice` — `devtools/client/toolbox.ftl` — fixed 2026-12-02
- `dom-performance-observer-unsupported-entry-types` — `dom/dom/dom.ftl` — fixed 2026-12-02
- `config-new-pref-value-integer` — `mobile/android/mobile/android/aboutConfig.ftl` — fixed 2026-12-02
- `MOZILLA_PKIX_ERROR_INVALID_INTEGER_ENCODING` — `security/manager/chrome/pipnss/nsserrors.properties` — fixed 2026-12-02
- `pkcs12-info-no-smartcard-backup` — `security/manager/security/certificates/certManager.ftl` — fixed 2026-12-02
- `certificate-viewer-modulus` — `toolkit/toolkit/about/certviewer.ftl` — fixed 2026-12-02
- `user-context-color-purple` — `toolkit/toolkit/global/contextual-identity.ftl` — fixed 2026-12-02
- `cert-error-invalid-integer-encoding` — `toolkit/toolkit/neterror/certError.ftl` — fixed 2026-12-02
- `mozilla-pkix-error-invalid-integer-encoding` — `toolkit/toolkit/neterror/nsserrors.ftl` — fixed 2026-12-02
- `elevation-more-elevated` — `toolkit/toolkit/updates/elevation.ftl` — fixed 2026-12-02
- `nsis-file-error` — `browser/installer/override.ftl` — fixed 2026-11-30
- `nsis-file-error-no-ignore` — `browser/installer/override.ftl` — fixed 2026-11-30
- `backup-file-moz-browser-restore-step-2-1` — `browser/browser/backupSettings.ftl` — fixed 2026-11-23
- `backup-file-other-browser-restore-step-3-1` — `browser/browser/backupSettings.ftl` — fixed 2026-11-23
