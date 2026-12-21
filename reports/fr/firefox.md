# Firefox l10n QA — fr

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `5a97c93e7c1b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3a1edb37dd02` |
| **Previous run** | 2026-12-14 @ `292f03ca723b` |
| **Mode** | incremental |
| **Strings reviewed this run** | 732 of 19,174 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for fr: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md) · [Mozilla accounts](mozilla_accounts.md)

---

## Changes in this run

### 🆕 New findings (80)

- `smartwindow-tasks-form-pages` — `browser/browser/aiWindow.ftl` — `smartwindow-tasks-form-pages` uses a straight apostrophe
    - Current: `{$maxPages ->} [one] Ajoutez jusqu'à { $maxPages } page. [other] Ajoutez jusqu’à { $maxPages } pages.`
    - Source: `description: {$maxPages ->} [one] Add up to { $maxPages } page. [other] Add up to { $maxPages } pages. label: Pages to watch placeholder: https://www.example.com`
    - The tree uses ’ 6082 times against 17 straight.
- `csp-report-invalid-uri` — `dom/dom/csp.ftl` — “de l’URI invalide” says the report came from the URI instead of being sent to it.
    - Current: `Tentative d’envoi du rapport de l’URI invalide`
    - Source: `Content-Security-Policy: Tried to send report to invalid URI: “{ $uri }”`
    - Suggest: `Tentative d’envoi du rapport à l’URI invalide`
    - The en-US says “Tried to send report to invalid URI”, and the developer comment confirms $uri is the URI the report was sent to. The French preposition “de” makes it the report’s origin.
- `csp-report-only-without-reporting` — `dom/dom/csp.ftl` — The French says CSP will not block the policy, but the source says CSP will not block violations of the policy.
    - Current: `CSP ne bloquera pas cette politique et ne pourra pas rapporter ses violations.`
    - Source: `Content-Security-Policy: This site ({ $origin }) has a Report-Only policy without a report-uri directive nor a report-to directive. CSP will not block and cannot report violations of this policy.`
    - Suggest: `CSP ne bloquera pas les violations de cette politique et ne pourra pas les signaler.`
    - “CSP will not block and cannot report violations of this policy”: both verbs take “violations” as their object. The French makes “cette politique” the thing that is not blocked.
- `csp-ignoring-directive-from-meta` — `dom/dom/csp.ftl` — The participles in the parenthesis do not agree with the feminine subject “la source”.
    - Current: `(Non pris en charge lorsque transmis par un élément « meta »)`
    - Source: `Content-Security-Policy: Ignoring source ‘{ $directive }’ (Not supported when delivered via meta element).`
    - Suggest: `(non prise en charge lorsque transmise par un élément « meta »)`
    - The parenthesis describes “La source « { $directive } »”, which is feminine, so “pris” and “transmis” need to be feminine.
- `csp-ignoring-sandbox-in-report-only` — `dom/dom/csp.ftl` — The full report-only policy is labelled as the name of the sandbox directive.
    - Current: `La directive « { $policy } » du bac à sable est ignorée lorsqu’elle est transmise selon une politique « report-only ».`
    - Source: `Content-Security-Policy: Ignoring sandbox directive when delivered in a report-only policy ‘{ $policy }’`
    - Suggest: `La directive sandbox est ignorée lorsqu’elle est transmise dans une politique « report-only » « { $policy } ».`
    - In the source, the sandbox directive is ignored because it came in the report-only policy '{ $policy }'. The comment says $policy is the full policy. The French presents the policy as if it were the directive being ignored.
- `csp-unrecognized-source` — `dom/dom/csp.ftl` — "non-reconnue" is spelled with a hyphen, which French does not use when "non" comes before an adjective or participle.
    - Current: `non-reconnue`
    - Source: `Content-Security-Policy: Failed to parse unrecognized source { $source }`
    - Suggest: `non reconnue`
    - When "non" modifies an adjective or past participle, French writes it as a separate word with no hyphen (non reconnu, non standard). The same file already writes "non standard" that way.
- `dom-deprecated-motion-event` — `dom/dom/deprecations.ftl` — "deprecated" is translated as "no longer permitted".
    - Current: `n’est plus permise`
    - Source: `Use of the motion sensor is deprecated.`
    - Suggest: `est obsolète`
    - en-US says the use is deprecated, not forbidden. The French says it is no longer allowed. Other strings in this file use "est obsolète".
- `dom-deprecated-orientation-event` — `dom/dom/deprecations.ftl` — "deprecated" is translated as "no longer permitted".
    - Current: `n’est plus permise`
    - Source: `Use of the orientation sensor is deprecated.`
    - Suggest: `est obsolète`
    - en-US says the use is deprecated, not forbidden. The French says it is no longer allowed.
- `dom-deprecated-proximity-event` — `dom/dom/deprecations.ftl` — "deprecated" is translated as "no longer permitted".
    - Current: `n’est plus permise`
    - Source: `Use of the proximity sensor is deprecated.`
    - Suggest: `est obsolète`
    - en-US says the use is deprecated, not forbidden. The French says it is no longer allowed.
- `dom-deprecated-ambient-light-event` — `dom/dom/deprecations.ftl` — "deprecated" is translated as "no longer permitted".
    - Current: `n’est plus permise`
    - Source: `Use of the ambient light sensor is deprecated.`
    - Suggest: `est obsolète`
    - en-US says the use is deprecated, not forbidden. The French says it is no longer allowed.
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — "the document’s containing elements" is rendered as elements contained in the document, which reverses the relationship.
    - Current: `l’un des éléments contenus dans le document`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `l’un des éléments contenant le document`
    - The source means the ancestor elements that contain the document, such as iframes. The French says the elements inside the document.
- `dom-fullscreen-denied-not-input-driven` — `dom/dom/dom.ftl` — The do-not-translate identifier Element.requestFullscreen() is changed to requestFullScreen().
    - Current: `Element.requestFullScreen()`
    - Source: `Request for fullscreen was denied because Element.requestFullscreen() was not called from inside a short running user-generated event handler.`
    - Suggest: `Element.requestFullscreen()`
    - The developer comment says not to translate Element.requestFullscreen(). The capital S gives a method name that does not exist.
- `dom-fullscreen-denied-not-input-driven` — `dom/dom/dom.ftl` — "short running" is dropped from the event handler condition.
    - Current: `à l’intérieur d’un gestionnaire d’évènement généré par l’utilisateur`
    - Source: `Request for fullscreen was denied because Element.requestFullscreen() was not called from inside a short running user-generated event handler.`
    - Suggest: `à l’intérieur d’un gestionnaire d’évènement de courte durée généré par l’utilisateur`
    - en-US says the call must come from a short running user-generated event handler. The French drops the condition that the handler be short.
- `dom-fullscreen-denied-moved-document` — `dom/dom/dom.ftl` — The translation says the element moved the document, not that the element moved to another document.
    - Current: `a déplacé le document`
    - Source: `Request for fullscreen was denied because requesting element has moved document.`
    - Suggest: `a changé de document`
    - In en-US, "requesting element has moved document" means the element was moved into a different document. The French says the element moved the document, which is a different fact.
- `html-parser-encoding-error` — `dom/dom/htmlparser.ftl` — The adverb "peut-être" is missing its hyphen.
    - Current: `était peut être incorrecte`
    - Source: `The byte stream was erroneous according to the character encoding that was declared. The character encoding declaration may be incorrect.`
    - Suggest: `était peut-être incorrecte`
    - Here the meaning is "maybe", which is spelled "peut-être" with a hyphen. "peut être" without the hyphen is ungrammatical after "était".
- `html-parser-error-expected-public-id` — `dom/dom/htmlparser.ftl` — The article before “doctype” is missing, so “mais doctype a été fermé” is ungrammatical.
    - Current: `mais doctype a été fermé`
    - Source: `Expected a public identifier but the doctype ended.`
    - Suggest: `mais le doctype a été fermé`
    - In French, a full clause with a conjugated verb needs a determiner before its subject noun. The en-US reads “but the doctype ended”, and the French drops “le”.
- `html-parser-error-unclosed-elements` — `dom/dom/htmlparser.ftl` — The French says no element was open, but the source says there were open elements.
    - Current: `mais aucun élément n’était ouvert`
    - Source: `End tag “{ $name }” seen, but there were open elements.`
    - Suggest: `mais des éléments étaient ouverts`
    - en-US: 'but there were open elements'. The French reverses this to 'but no element was open'.
- `html-parser-error-unclosed-elements-implied` — `dom/dom/htmlparser.ftl` — The French says no element was open, but the source says there were open elements.
    - Current: `mais aucun élément n’était ouvert`
    - Source: `End tag “{ $name }” implied, but there were open elements.`
    - Suggest: `mais des éléments étaient ouverts`
    - en-US: 'but there were open elements'. The French reverses the meaning.
- `html-parser-error-unclosed-elements-cell` — `dom/dom/htmlparser.ftl` — The French says no element was open, but the source says there were open elements.
    - Current: `mais aucun élément n’était ouvert`
    - Source: `A table cell was implicitly closed, but there were open elements.`
    - Suggest: `mais des éléments étaient ouverts`
    - en-US: 'but there were open elements'. The French reverses the meaning.
- `html-parser-error-heading-when-heading-open` — `dom/dom/htmlparser.ftl` — 'another heading' is rendered as 'another type'.
    - Current: `l’enfant d’un autre type`
    - Source: `Heading cannot be a child of another heading.`
    - Suggest: `l’enfant d’un autre titre`
    - en-US: 'Heading cannot be a child of another heading'. The French says 'of another type', which is a different and unclear meaning.
- `html-parser-error-no-space-between-public-and-system-ids` — `dom/dom/htmlparser.ftl` — The English word 'system' is left untranslated, unlike the other strings that use 'identifiant système'.
    - Current: `identifiants public et system`
    - Source: `No space between the doctype public and system identifiers.`
    - Suggest: `identifiants public et système`
    - Here 'system identifier' is a descriptive term, not a keyword (the keywords are quoted in uppercase elsewhere). Other strings in this batch render it as 'identifiant système'.
- `layout-principal-writing-mode-propagation-warning` — `dom/dom/layout.ftl` — The CSS property name “writing-mode” is rendered as « write-mode », which is a different, non-existent property.
    - Current: `« write-mode »`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `« writing-mode »`
    - The developer comment says not to translate “writing-mode” because it is a technical term. The target changed it to “write-mode”, which names a property that does not exist.
- `layout-principal-writing-mode-propagation-warning` — `dom/dom/layout.ftl` — The spec section title “The Principal Writing Mode” is translated even though the developer comment says not to.
    - Current: `« Le mode d’écriture principal »`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `« The Principal Writing Mode »`
    - The developer comment lists “The Principal Writing Mode” as a technical term that must not be translated. It names a section in the English specification at { $url }, so the French title will not match anything the reader finds there.
- `css-selector-dangling-combinator` — `dom/dom/layout.ftl` — “Dangling combinator” is translated as “blocking combinator”.
    - Current: `Combinateur bloquant`
    - Source: `Dangling combinator.`
    - Suggest: `Combinateur orphelin`
    - “Dangling” means a combinator with nothing after it (left hanging). “Bloquant” means “blocking”, which gives the error a different meaning.
- `css-pseudo-selector-end-or-user-action` — `dom/dom/layout.ftl` — The participle “attendu” does not agree with the feminine nouns “Fin” and “pseudo-classe”.
    - Current: `pseudo-classe d’action utilisateur attendu après`
    - Source: `Expected end of selector or a user action pseudo-class after pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `pseudo-classe d’action utilisateur attendue après`
    - Both alternatives (“Fin de sélecteur” and “pseudo-classe”) are feminine, so the participle should be feminine: “attendue”.
- `accessibility-infobar-keyboard-issue-focusable` — `devtools/shared/highlighters.ftl` — The French sentence has an extra « être » before « pouvoir », which makes it ungrammatical.
    - Current: `doivent être pouvoir obtenir le focus`
    - Source: `Interactive elements must be focusable.`
    - Suggest: `doivent pouvoir obtenir le focus`
    - « doivent être pouvoir » is ungrammatical. The en-US says "must be focusable", and the other strings render that with « pouvoir obtenir le focus » with no « être » before it.
- `css-media-query-expected-feature-name` — `dom/dom/layout.ftl` — The past participle « attendue » should be masculine to agree with « Nom ».
    - Current: `Nom de fonctionnalité média attendue`
    - Source: `Expected media feature name but found ‘{ $snippet }’.`
    - Suggest: `Nom de fonctionnalité média attendu`
    - The en-US says "Expected media feature name", so the thing that is expected is the name. « attendu » must agree with the masculine noun « Nom », not with « fonctionnalité ».
- `profile-selection-list-item` — `toolkit/toolkit/global/profileSelection.ftl` — The tooltip uses a plain hyphen where the source has an em dash, against the locale's em-dash convention.
    - Current: `» - Chemin`
    - Source: `tooltiptext: Profile: ‘{ $name }’ — Path: ‘{ $path }’`
    - Suggest: `» — Chemin`
    - The en-US separates the two parts with an em dash (—), and the fr locale has settled on the em dash. A hyphen with spaces on either side is not correct French typography for this separator.
- `smartwindow-tasks-notification-snooze` — `browser/browser/aiWindow.ftl` — "Snooze" is rendered as "Répétition" (repetition), which is a noun and has the wrong meaning for a button that postpones a notification.
    - Current: `Répétition`
    - Source: `Snooze`
    - Suggest: `Reporter`
    - Snooze means postponing the notification, not repeating it.
- `smartwindow-tasks-form-time-label` — `browser/browser/aiWindow.ftl` — The label "Time to check" is translated as "It's time to check" instead of "check time".
    - Current: `C’est le moment de vérifier`
    - Source: `Time to check`
    - Suggest: `Heure de vérification`
    - This form field label is for the time of day when the check runs. It is not a prompt telling the user to check.
- `smartwindow-tasks-notification-created-single-body` — `browser/browser/aiWindow.ftl` — "Now watching" is rendered with a bare infinitive ("Surveiller … en ce moment"), so the sentence no longer says that monitoring has started.
    - Current: `Surveiller { $site } en ce moment.`
    - Source: `Now watching { $site }. You’ll get a notification like this one when there’s a match.`
    - Suggest: `Surveillance de { $site } en cours.`
    - The source states that monitoring has begun, but the infinitive reads as a label or an instruction.
- `smartwindow-tasks-notification-created-body` — `browser/browser/aiWindow.ftl` — "Now watching" is rendered as the imperative "Surveillez" ("Watch!"), which tells the user to do the watching.
    - Current: `Surveillez actuellement { $site } et { $extraCount } autre page.`
    - Source: `{$extraCount ->} [one] Now watching { $site } and { $extraCount } other page. You’ll get a notification like this one when there’s a match. [other] Now watching { $site } and { $extraCount } other pages. You’ll get a no…`
    - Suggest: `Surveillance de { $site } et { $extraCount } autre page en cours.`
    - The source says the task is now monitoring the pages. The imperative wrongly addresses the user.
- `smartwindow-tasks-notification-created-body` — `browser/browser/aiWindow.ftl` — The plural variant also uses the imperative "Surveillez", which tells the user to watch the pages.
    - Current: `Surveillez { $site } et { $extraCount } autres pages en ce moment.`
    - Source: `{$extraCount ->} [one] Now watching { $site } and { $extraCount } other page. You’ll get a notification like this one when there’s a match. [other] Now watching { $site } and { $extraCount } other pages. You’ll get a no…`
    - Suggest: `Surveillance de { $site } et { $extraCount } autres pages en cours.`
    - The source says the task is now monitoring the pages. It is not an instruction to the user.
- `smartwindow-tasks-notification-expired-no-match-body` — `browser/browser/aiWindow.ftl` — The pronoun "le" refers to "tâche", which is feminine, so it should be "la".
    - Current: `Vous pouvez le reprendre à tout moment.`
    - Source: `{$days ->} [one] This task was automatically paused after { $days } day without a match. You can resume it anytime. [other] This task was automatically paused after { $days } days without a match. You can resume it anyt…`
    - Suggest: `Vous pouvez la reprendre à tout moment.`
    - The pronoun must agree in gender with its antecedent, "cette tâche" (feminine).
- `smartwindow-tasks-notification-expired-max-age-body` — `browser/browser/aiWindow.ftl` — The pronoun "le" refers to "tâche", which is feminine, so it should be "la".
    - Current: `Vous pouvez le reprendre à tout moment.`
    - Source: `{$days ->} [one] This task was automatically paused after { $days } day. You can resume it anytime. [other] This task was automatically paused after { $days } days. You can resume it anytime.`
    - Suggest: `Vous pouvez la reprendre à tout moment.`
    - The pronoun must agree in gender with its antecedent, "cette tâche" (feminine).
- `smartwindow-tasks-notification-expired-max-age-body` — `browser/browser/aiWindow.ftl` — The singular [one] variant uses the plural "jours".
    - Current: `au bout de { $days } jours. Vous`
    - Source: `{$days ->} [one] This task was automatically paused after { $days } day. You can resume it anytime. [other] This task was automatically paused after { $days } days. You can resume it anytime.`
    - Suggest: `au bout de { $days } jour. Vous`
    - The [one] variant needs the singular noun, as in the source and in the sibling string.
- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — The product model in the example is "67NC" instead of "670NC".
    - Current: `JBL Tune 67NC`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `JBL Tune 670NC`
    - The en-US example names the JBL Tune 670NC. The model number has lost a digit.
- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — The placeholder puts "Exemples :" and both examples on one line, but the comment asks for each on its own line.
    - Current: `Exemples : casque JBL Tune 67NC neuf à moins de 50 € (non reconditionné). La recette`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `Exemples : casque JBL Tune 670NC neuf à moins de 50 € (non reconditionné). La recette`
    - The developer comment says the line breaks are kept on display and must be preserved.
- `smartwindow-tasks-form-pages` — `browser/browser/aiWindow.ftl` — The [one] variant uses a straight apostrophe instead of the typographic one.
    - Current: `jusqu'à`
    - Source: `description: {$maxPages ->} [one] Add up to { $maxPages } page. [other] Add up to { $maxPages } pages. label: Pages to watch placeholder: https://www.example.com`
    - Suggest: `jusqu’à`
    - This locale uses ’ as its apostrophe, and the [other] variant already does.
- `smartwindow-tasks-form-pages` — `browser/browser/aiWindow.ftl` — "Watch" is rendered as "regarder" (look at) here, while the rest of the feature uses "surveiller" (monitor).
    - Current: `Pages à regarder`
    - Source: `description: {$maxPages ->} [one] Add up to { $maxPages } page. [other] Add up to { $maxPages } pages. label: Pages to watch placeholder: https://www.example.com`
    - Suggest: `Pages à surveiller`
    - "Watch" in the sense of monitoring is "surveiller" everywhere else, for example "Surveiller cette page". "Regarder" means looking at something.
- `smartwindow-tasks-panel-result-match` — `browser/browser/aiWindow.ftl` — The singular status "Match" is rendered in the plural, "Correspondances".
    - Current: `Correspondances`
    - Source: `Match`
    - Suggest: `Correspondance`
    - The comment describes a single result, "condition was met", and the sibling strings use the singular.
- `smartwindow-tasks-page-unavailable-title` — `browser/browser/aiWindow.ftl` — The sentence doesn't work grammatically: the brand name is stuck in front of « aucune tâche disponible » with nothing linking them.
    - Current: `{ -smart-window-brand-name } aucune tâche disponible dans votre région`
    - Source: `{ -smart-window-brand-name } tasks aren’t available in your region`
    - Suggest: `Les tâches de { -smart-window-brand-name } ne sont pas disponibles dans votre région`
    - The en-US says the brand's tasks aren't available. The French puts the brand name next to an unrelated noun phrase, so the title doesn't read as a sentence.
- `smartwindow-tasks-page-blocked-title` — `browser/browser/aiWindow.ftl` — The sentence has no article or preposition linking the brand name to « tâches ».
    - Current: `{ -smart-window-brand-name } tâches sont bloquées`
    - Source: `{ -smart-window-brand-name } tasks are blocked in AI controls`
    - Suggest: `Les tâches de { -smart-window-brand-name } sont bloquées`
    - French needs « Les tâches de X ». As written, the subject of the sentence is incomplete.
- `smartwindow-tasks-form-error-max-urls` — `browser/browser/aiWindow.ftl` — The singular variant says « { $maxUrls } de pages », which is wrong in both number and construction.
    - Current: `{ $maxUrls } de pages`
    - Source: `{$maxUrls ->} [one] You can watch up to { $maxUrls } page. Delete it to add another. [other] You can watch up to { $maxUrls } pages. Delete one to add another.`
    - Suggest: `{ $maxUrls } page`
    - The [one] variant should read « 1 page », but « 1 de pages » is ungrammatical.
- `smartwindow-tasks-form-error-max-urls` — `browser/browser/aiWindow.ftl` — The pronouns that refer to « page » are masculine, but « page » is feminine.
    - Current: `Supprimez-le pour en ajouter un autre.`
    - Source: `{$maxUrls ->} [one] You can watch up to { $maxUrls } page. Delete it to add another. [other] You can watch up to { $maxUrls } pages. Delete one to add another.`
    - Suggest: `Supprimez-la pour en ajouter une autre.`
    - « page » is feminine, so the pronouns must agree: « la », « une autre ». The [other] variant has the same problem: « Supprimez-en un pour en ajouter un autre » should be « Supprimez-en une pour en ajouter une autre ».
- `smartwindow-tasks-form-error-max-urls` — `browser/browser/aiWindow.ftl` — « Watch » is translated as « regarder » here, but the feature uses « surveiller » for monitoring elsewhere.
    - Current: `Vous pouvez regarder jusqu’à`
    - Source: `{$maxUrls ->} [one] You can watch up to { $maxUrls } page. Delete it to add another. [other] You can watch up to { $maxUrls } pages. Delete one to add another.`
    - Suggest: `Vous pouvez surveiller jusqu’à`
    - « Watch » here means monitoring pages, and the other strings in this feature use « surveiller ». « Regarder » means to look at, which is not the same thing.
- `smartwindow-tasks-error-active-limit` — `browser/browser/aiWindow.ftl` — The pronouns that refer to « tâche » are masculine, but « tâche » is feminine.
    - Current: `supprimez-en un pour en ajouter ou en reprendre un autre`
    - Source: `You’ve reached the limit of active tasks. Pause or delete one to add or resume another.`
    - Suggest: `supprimez-en une pour en ajouter ou en reprendre une autre`
    - « tâche » is feminine, so the pronouns must be « une » and « une autre ».
- `smartwindow-tasks-details-pages` — `browser/browser/aiWindow.ftl` — « Watch » is translated as « regarder » instead of « surveiller ».
    - Current: `Pages à regarder`
    - Source: `Pages to watch`
    - Suggest: `Pages à surveiller`
    - This feature is about monitoring pages, and the other strings use « surveiller » (for example « Ajoutez au moins une page à surveiller »).
- `smartwindow-tasks-details-schedule-daily` — `browser/browser/aiWindow.ftl` — « Check » is translated as « Chèque », which means a bank cheque.
    - Current: `Chèque quotidien à`
    - Source: `Check daily at { $time }`
    - Suggest: `Vérification quotidienne à`
    - « Check » here means verifying the page. « Chèque » is the payment instrument, so the French says something completely different.
- `smartwindow-tasks-details-schedule-weekly-sunday` — `browser/browser/aiWindow.ftl` — « Check » is translated as « Chèque », which means a bank cheque.
    - Current: `Chèque hebdomadaire`
    - Source: `Check weekly on Sunday at { $time }`
    - Suggest: `Vérification hebdomadaire`
    - « Check » means verifying the page, not a bank cheque.
- `smartwindow-tasks-details-schedule-weekly-monday` — `browser/browser/aiWindow.ftl` — « Check » is translated as « Chèque », which means a bank cheque.
    - Current: `Chèque hebdomadaire`
    - Source: `Check weekly on Monday at { $time }`
    - Suggest: `Vérification hebdomadaire`
    - « Check » means verifying the page, not a bank cheque.
- `smartwindow-tasks-details-schedule-weekly-tuesday` — `browser/browser/aiWindow.ftl` — « Check » is translated as « Chèque », which means a bank cheque.
    - Current: `Chèque hebdomadaire`
    - Source: `Check weekly on Tuesday at { $time }`
    - Suggest: `Vérification hebdomadaire`
    - « Check » means verifying the page, not a bank cheque.
- `smartwindow-tasks-details-schedule-weekly-wednesday` — `browser/browser/aiWindow.ftl` — « Check » is translated as « Chèque », which means a bank cheque.
    - Current: `Chèque hebdomadaire`
    - Source: `Check weekly on Wednesday at { $time }`
    - Suggest: `Vérification hebdomadaire`
    - « Check » means verifying the page, not a bank cheque.
- `smartwindow-tasks-details-schedule-weekly-thursday` — `browser/browser/aiWindow.ftl` — « Check » is translated as « Chèque », which means a bank cheque.
    - Current: `Chèque hebdomadaire`
    - Source: `Check weekly on Thursday at { $time }`
    - Suggest: `Vérification hebdomadaire`
    - « Check » means verifying the page, not a bank cheque.
- `smartwindow-tasks-details-schedule-weekly-friday` — `browser/browser/aiWindow.ftl` — "Check" is rendered as "Chèque", which means a bank cheque, not a verification.
    - Current: `Chèque hebdomadaire`
    - Source: `Check weekly on Friday at { $time }`
    - Suggest: `Vérification hebdomadaire`
    - In the source, "Check weekly" means a weekly verification of the page. "Chèque" is a payment instrument.
- `smartwindow-tasks-details-schedule-weekly-saturday` — `browser/browser/aiWindow.ftl` — "Check" is rendered as "Chèque", which means a bank cheque, not a verification.
    - Current: `Chèque hebdomadaire`
    - Source: `Check weekly on Saturday at { $time }`
    - Suggest: `Vérification hebdomadaire`
    - In the source, "Check weekly" means a weekly verification of the page. "Chèque" is a payment instrument.
- `smartwindow-tasks-chat-limit-reached` — `browser/browser/aiWindow.ftl` — The singular variant calls the watch tasks "tâches espionnes" (spy tasks) and uses the plural for a count of one.
    - Current: `{ $count } tâches espionnes actives`
    - Source: `{$count ->} [one] You’ve got { $count } active watch task, which is the current limit. To create a new task, go to <a data-l10n-name="tasks">about:smartwindowtasks</a> and delete one you no longer need. [other] You’ve g…`
    - Suggest: `{ $count } tâche de surveillance active`
    - The source says "active watch task". "Espionnes" makes the product describe its own feature as spying, which the source never says. The [one] variant also needs the singular.
- `smartwindow-tasks-chat-limit-reached` — `browser/browser/aiWindow.ftl` — "Watch tasks" is rendered as "tâches surveillées", which means tasks that are being watched.
    - Current: `{ $count } tâches surveillées actives`
    - Source: `{$count ->} [one] You’ve got { $count } active watch task, which is the current limit. To create a new task, go to <a data-l10n-name="tasks">about:smartwindowtasks</a> and delete one you no longer need. [other] You’ve g…`
    - Suggest: `{ $count } tâches de surveillance actives`
    - In the source, a watch task is a task that watches a page. "Tâches surveillées" turns that around and makes the tasks the thing being watched.
- `smartwindow-tasks-chat-page-not-watchable` — `browser/browser/aiWindow.ftl` — "Watching works on regular web pages" is rendered as "I watch artworks on normal web pages".
    - Current: `Je ne peux pas regarder cette page. Je regarde des œuvres sur des pages web normales`
    - Source: `I can’t watch this page — watching works on regular web pages, not { -brand-short-name }’s own screens.<br/> Open the page you want checked and type { $command } there.`
    - Suggest: `Je ne peux pas surveiller cette page : la surveillance fonctionne sur les pages web normales`
    - "Works" in the source is a verb ("functions"), but it was translated as "œuvres" (artworks). "Watch" here means monitor (surveiller), not view (regarder).
- `smartwindow-tasks-chat-canceled` — `browser/browser/aiWindow.ftl` — The question is ungrammatical: "aider" can't take "autre chose que" as its object this way.
    - Current: `Y a-t-il autre chose que je puisse vous aider ?`
    - Source: `Canceled. Is there anything else I can assist you with?`
    - Suggest: `Puis-je vous aider pour autre chose ?`
    - "Aider quelqu’un à/pour quelque chose" needs a preposition, so the relative clause is broken.
- _…and 20 more._

### ✅ Fixed since the last run (10)

- `animation-inspector-css-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used where the source has an em dash.
    - Current: `{ $name } - Animation CSS`
    - Source: `{ $name } — CSS Animation`
    - Suggest: `{ $name } — Animation CSS`
    - The source uses an em dash, and the locale's convention is the em dash.
- `animation-inspector-css-transition-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used where the source has an em dash.
    - Current: `{ $name } - Transition CSS`
    - Source: `{ $name } — CSS Transition`
    - Suggest: `{ $name } — Transition CSS`
    - The source uses an em dash, and the locale's convention is the em dash.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used where the source has an em dash.
    - Current: `{ $name } - Animation générée par un script`
    - Source: `{ $name } — Script Animation`
    - Suggest: `{ $name } — Animation générée par un script`
    - The source uses an em dash, and the locale's convention is the em dash.
- `memory-snapshot-state-saving-tree-map` — `devtools/client/memory.ftl` — The article "de la" is missing between "Enregistrement" and "carte proportionnelle".
    - Current: `Enregistrement carte proportionnelle…`
    - Source: `Saving tree map…`
    - Suggest: `Enregistrement de la carte proportionnelle…`
    - Without "de la", the French is ungrammatical. The -full variant of the same string uses the correct form.
- `webconsole-commands-copy-error` — `devtools/shared/webconsole-commands.ftl` — The function name `copy` was translated as « copier », but the developer comment says it must not be translated.
    - Current: `Échec de la commande « copier »`
    - Source: `` `copy` command failed, object can’t be stringified: { $error } ``
    - Suggest: `Échec de la commande « copy »`
    - The developer comment says “copy” is a function name and should not be translated. Users type copy() in the console, so the French name points them to a command that doesn't exist.
- `a11y-action-check` — `dom/dom/accessible.ftl` — "Check" is rendered as "Sélectionner", the same word used for the separate Select action.
    - Current: `Sélectionner`
    - Source: `Check`
    - Suggest: `Cocher`
    - Check (ticking a checkbox) and Select are different accessibility actions. Both now read "Sélectionner", so screen reader users cannot tell them apart. The usual term for checking a box is "Cocher".
- `a11y-action-click-ancestor` — `dom/dom/accessible.ftl` — The imperative "Cliquez" breaks the infinitive form used by all the other action names.
    - Current: `Cliquez sur le parent`
    - Source: `Click ancestor`
    - Suggest: `Cliquer sur le parent`
    - Every other action name uses the infinitive (Cliquer, Ouvrir, Fermer…). This one switches to a command addressed to the user.
- `a11y-android-role-propertypage` — `dom/dom/accessible.ftl` — “property page” is rendered as “propriété de page” (“page property”), which names a different thing.
    - Current: `propriété de page`
    - Source: `property page`
    - Suggest: `page de propriétés`
    - The en-US role is a page of properties (a property sheet page). The French inverts the compound and names a property of a page.
- `a11y-role-marquee` — `dom/dom/accessible.ftl` — Spelling error: "rectancle" instead of "rectangle".
    - Current: `rectancle de sélection`
    - Source: `marquee`
    - Suggest: `rectangle de sélection`
    - "Rectancle" is not a French word; the correct spelling is "rectangle".
- `neterror-short-desc-unsafe-content-type` — `toolkit/toolkit/neterror/netError.ftl` — The French says the page contains a file type, but the source says the page is contained in a file type.
    - Current: `car elle contient un type de fichier`
    - Source: `The page you are trying to view cannot be shown because it is contained in a file type that may not be safe to open. Please contact the website owners to inform them of this problem.`
    - Suggest: `car elle est contenue dans un type de fichier`
    - The en-US "it is contained in a file type that may not be safe" means the page itself is delivered as that file type. "Elle contient" reverses the relationship.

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
| Strings | 19,174 |
| Missing strings | 0 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 10 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 0 |
| Text quoting a UI label that no longer matches | 0 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 0 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 5 |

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

_234 strings. These files exist in the locale tree but not in the en-US reference — they are maintained elsewhere. The model review is a comparison against en-US, so it skips them entirely; only the checks that need no reference ran. Nothing reported from these files means nothing was looked for, not that they are clean._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `guillemet` 1373, `straight-double` 31, `curly-double` 4, `curly-single` 1 | **guillemet** |
| apostrophe | `typographic` 6082, `straight` 17 | **typographic** |
| ellipsis | `char` 467 | **char** |
| dash | `em` 53, `en` 9 | **em** |
| nbsp | `total` 5112, `before-punctuation` 2061 | _mixed_ |
| register | `formal` 3165 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

### Proposed conventions — not applied (1)

Recurring reasons in this locale's tool-written dismissals. Nothing here reaches the reviewer until a person adds it to `firefox/locales/fr/conventions.md`; an inferred reason is a model's guess at why a Pontoon reviewer said no.

- Accesskey strings (IDs such as `…-link-3.accesskey`, `markup-context-menu-paste-inner-html` accesskey attributes) hold only the single shortcut character. Do not raise findings about the wording of the associated label on an accesskey string, and do not propose a "fix" that repeats the existing key. If the label's wording is wrong, report it on the label string itself. On an accesskey string, only report a problem with the key character itself. Examples: the accesskey "M" for main-context-menu-bookmark-link-3 was flagged for the label's "this page" wording; the accesskeys "i" and "e" for markup-context-menu-paste-inner-html / paste-outer-html and "C" for text-action-copy-clean-link-to-highlight-2 were flagged for label wording, and each suggestion was identical to the original.
    _Behind it: 4 dismissals, 4 of them rejected in Pontoon._

    - `main-context-menu-bookmark-link-3` — _rejected, reason inferred_: The suggestion is identical to the original accesskey “M”, so it fixes nothing, and the finding is about the label’s wording (“this page”), which this accesskey-only string doesn’t contain.
    - `markup-context-menu-paste-inner-html` — _rejected, reason inferred_: The suggestion is the same as the original accesskey "i", so it changed nothing; the finding is about the label wording, which isn't in this string.
    - `markup-context-menu-paste-outer-html` — _rejected, reason inferred_: The suggestion is the same as the original accesskey "e", so it changed nothing; the finding is about the label wording, which isn't in this string.
    - `text-action-copy-clean-link-to-highlight-2` — _rejected, reason inferred_: The suggestion was the same as the original ("C"), so it changed nothing; the finding is about the wording of the label, not this accesskey value.

---

## 3. Open findings (92)

> **Reads as a deliberate edit (1).** The translation makes the product assert something the en-US never said. Whether that was intended cannot be told from the text, which is the problem: a user cannot tell either. Read these first.

- `smartwindow-tasks-chat-limit-reached` — `browser/browser/aiWindow.ftl` — The singular variant calls the watch tasks "tâches espionnes" (spy tasks) and uses the plural for a count of one.
    - Current: `{ $count } tâches espionnes actives`
    - Source: `{$count ->} [one] You’ve got { $count } active watch task, which is the current limit. To create a new task, go to <a data-l10n-name="tasks">about:smartwindowtasks</a> and delete one you no longer need. [other] You’ve g…`
    - Suggest: `{ $count } tâche de surveillance active`
    - The source says "active watch task". "Espionnes" makes the product describe its own feature as spying, which the source never says. The [one] variant also needs the singular.

_Also listed under their own category below._

| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 43 |
| 3 | Degraded language (grammar, spelling, terminology) | 44 |
| 4 | Cosmetic (typography, spacing) | 5 |

### A. Functional, markup, variables & plurals

- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — The placeholder puts "Exemples :" and both examples on one line, but the comment asks for each on its own line.
    - Current: `Exemples : casque JBL Tune 67NC neuf à moins de 50 € (non reconditionné). La recette`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `Exemples : casque JBL Tune 670NC neuf à moins de 50 € (non reconditionné). La recette`
    - The developer comment says the line breaks are kept on display and must be preserved.

### B. Mistranslation, reversed meaning, wrong names & brand

- `smartwindow-tasks-chat-history-no-match` — `browser/browser/aiWindow.ftl` — "Checked" is rendered as "Coché", which means a ticked checkbox, not verified.
    - Current: `Coché`
    - Source: `Checked, didn’t meet your task. Check again later.`
    - Suggest: `Vérifié`
    - The developer comment says this row means the check ran but didn't meet the task. "Coché" refers to ticking a box.
- `smartwindow-tasks-chat-limit-reached` — `browser/browser/aiWindow.ftl` — The singular variant calls the watch tasks "tâches espionnes" (spy tasks) and uses the plural for a count of one.
    - Current: `{ $count } tâches espionnes actives`
    - Source: `{$count ->} [one] You’ve got { $count } active watch task, which is the current limit. To create a new task, go to <a data-l10n-name="tasks">about:smartwindowtasks</a> and delete one you no longer need. [other] You’ve g…`
    - Suggest: `{ $count } tâche de surveillance active`
    - The source says "active watch task". "Espionnes" makes the product describe its own feature as spying, which the source never says. The [one] variant also needs the singular.
- `smartwindow-tasks-chat-limit-reached` — `browser/browser/aiWindow.ftl` — "Watch tasks" is rendered as "tâches surveillées", which means tasks that are being watched.
    - Current: `{ $count } tâches surveillées actives`
    - Source: `{$count ->} [one] You’ve got { $count } active watch task, which is the current limit. To create a new task, go to <a data-l10n-name="tasks">about:smartwindowtasks</a> and delete one you no longer need. [other] You’ve g…`
    - Suggest: `{ $count } tâches de surveillance actives`
    - In the source, a watch task is a task that watches a page. "Tâches surveillées" turns that around and makes the tasks the thing being watched.
- `smartwindow-tasks-chat-page-not-watchable` — `browser/browser/aiWindow.ftl` — "Watching works on regular web pages" is rendered as "I watch artworks on normal web pages".
    - Current: `Je ne peux pas regarder cette page. Je regarde des œuvres sur des pages web normales`
    - Source: `I can’t watch this page — watching works on regular web pages, not { -brand-short-name }’s own screens.<br/> Open the page you want checked and type { $command } there.`
    - Suggest: `Je ne peux pas surveiller cette page : la surveillance fonctionne sur les pages web normales`
    - "Works" in the source is a verb ("functions"), but it was translated as "œuvres" (artworks). "Watch" here means monitor (surveiller), not view (regarder).
- `smartwindow-tasks-delete-dialog-message` — `browser/browser/aiWindow.ftl` — Watching pages is rendered as viewing media ("regardera", "visionnage", "suspendez votre lecture").
    - Current: `ne regardera plus ces pages. Pour arrêter temporairement le visionnage, suspendez votre lecture.`
    - Source: `{ -smart-window-brand-name } won’t watch these pages anymore. To stop watching temporarily, pause instead.`
    - Suggest: `ne surveillera plus ces pages. Pour arrêter temporairement la surveillance, mettez plutôt la tâche en pause.`
    - The source is about monitoring pages and pausing the task. "Visionnage" and "lecture" refer to viewing or playing back media.
- `smartwindow-tasks-details-schedule-daily` — `browser/browser/aiWindow.ftl` — « Check » is translated as « Chèque », which means a bank cheque.
    - Current: `Chèque quotidien à`
    - Source: `Check daily at { $time }`
    - Suggest: `Vérification quotidienne à`
    - « Check » here means verifying the page. « Chèque » is the payment instrument, so the French says something completely different.
- `smartwindow-tasks-details-schedule-weekly-friday` — `browser/browser/aiWindow.ftl` — "Check" is rendered as "Chèque", which means a bank cheque, not a verification.
    - Current: `Chèque hebdomadaire`
    - Source: `Check weekly on Friday at { $time }`
    - Suggest: `Vérification hebdomadaire`
    - In the source, "Check weekly" means a weekly verification of the page. "Chèque" is a payment instrument.
- `smartwindow-tasks-details-schedule-weekly-monday` — `browser/browser/aiWindow.ftl` — « Check » is translated as « Chèque », which means a bank cheque.
    - Current: `Chèque hebdomadaire`
    - Source: `Check weekly on Monday at { $time }`
    - Suggest: `Vérification hebdomadaire`
    - « Check » means verifying the page, not a bank cheque.
- `smartwindow-tasks-details-schedule-weekly-saturday` — `browser/browser/aiWindow.ftl` — "Check" is rendered as "Chèque", which means a bank cheque, not a verification.
    - Current: `Chèque hebdomadaire`
    - Source: `Check weekly on Saturday at { $time }`
    - Suggest: `Vérification hebdomadaire`
    - In the source, "Check weekly" means a weekly verification of the page. "Chèque" is a payment instrument.
- `smartwindow-tasks-details-schedule-weekly-sunday` — `browser/browser/aiWindow.ftl` — « Check » is translated as « Chèque », which means a bank cheque.
    - Current: `Chèque hebdomadaire`
    - Source: `Check weekly on Sunday at { $time }`
    - Suggest: `Vérification hebdomadaire`
    - « Check » means verifying the page, not a bank cheque.
- `smartwindow-tasks-details-schedule-weekly-thursday` — `browser/browser/aiWindow.ftl` — « Check » is translated as « Chèque », which means a bank cheque.
    - Current: `Chèque hebdomadaire`
    - Source: `Check weekly on Thursday at { $time }`
    - Suggest: `Vérification hebdomadaire`
    - « Check » means verifying the page, not a bank cheque.
- `smartwindow-tasks-details-schedule-weekly-tuesday` — `browser/browser/aiWindow.ftl` — « Check » is translated as « Chèque », which means a bank cheque.
    - Current: `Chèque hebdomadaire`
    - Source: `Check weekly on Tuesday at { $time }`
    - Suggest: `Vérification hebdomadaire`
    - « Check » means verifying the page, not a bank cheque.
- `smartwindow-tasks-details-schedule-weekly-wednesday` — `browser/browser/aiWindow.ftl` — « Check » is translated as « Chèque », which means a bank cheque.
    - Current: `Chèque hebdomadaire`
    - Source: `Check weekly on Wednesday at { $time }`
    - Suggest: `Vérification hebdomadaire`
    - « Check » means verifying the page, not a bank cheque.
- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — The product model in the example is "67NC" instead of "670NC".
    - Current: `JBL Tune 67NC`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `JBL Tune 670NC`
    - The en-US example names the JBL Tune 670NC. The model number has lost a digit.
- `smartwindow-tasks-form-time-label` — `browser/browser/aiWindow.ftl` — The label "Time to check" is translated as "It's time to check" instead of "check time".
    - Current: `C’est le moment de vérifier`
    - Source: `Time to check`
    - Suggest: `Heure de vérification`
    - This form field label is for the time of day when the check runs. It is not a prompt telling the user to check.
- `smartwindow-tasks-notification-created-body` — `browser/browser/aiWindow.ftl` — "Now watching" is rendered as the imperative "Surveillez" ("Watch!"), which tells the user to do the watching.
    - Current: `Surveillez actuellement { $site } et { $extraCount } autre page.`
    - Source: `{$extraCount ->} [one] Now watching { $site } and { $extraCount } other page. You’ll get a notification like this one when there’s a match. [other] Now watching { $site } and { $extraCount } other pages. You’ll get a no…`
    - Suggest: `Surveillance de { $site } et { $extraCount } autre page en cours.`
    - The source says the task is now monitoring the pages. The imperative wrongly addresses the user.
- `smartwindow-tasks-notification-created-body` — `browser/browser/aiWindow.ftl` — The plural variant also uses the imperative "Surveillez", which tells the user to watch the pages.
    - Current: `Surveillez { $site } et { $extraCount } autres pages en ce moment.`
    - Source: `{$extraCount ->} [one] Now watching { $site } and { $extraCount } other page. You’ll get a notification like this one when there’s a match. [other] Now watching { $site } and { $extraCount } other pages. You’ll get a no…`
    - Suggest: `Surveillance de { $site } et { $extraCount } autres pages en cours.`
    - The source says the task is now monitoring the pages. It is not an instruction to the user.
- `smartwindow-tasks-notification-created-single-body` — `browser/browser/aiWindow.ftl` — "Now watching" is rendered with a bare infinitive ("Surveiller … en ce moment"), so the sentence no longer says that monitoring has started.
    - Current: `Surveiller { $site } en ce moment.`
    - Source: `Now watching { $site }. You’ll get a notification like this one when there’s a match.`
    - Suggest: `Surveillance de { $site } en cours.`
    - The source states that monitoring has begun, but the infinitive reads as a label or an instruction.
- `smartwindow-tasks-notification-snooze` — `browser/browser/aiWindow.ftl` — "Snooze" is rendered as "Répétition" (repetition), which is a noun and has the wrong meaning for a button that postpones a notification.
    - Current: `Répétition`
    - Source: `Snooze`
    - Suggest: `Reporter`
    - Snooze means postponing the notification, not repeating it.
- `contextual-manager-passwords-delete-all-confirm-button` — `browser/browser/contextual-manager.ftl` — The singular variant says “Tout supprimer” (Delete all), but the source says just “Delete” when there is one password.
    - Current: `[one] Tout supprimer`
    - Source: `{$total ->} [1] Delete [other] Delete all`
    - Suggest: `[one] Supprimer`
    - The en-US deliberately uses “Delete” for one password and “Delete all” for several. The French uses “Delete all” in both cases.
- `markup-context-menu-use-in-console` — `devtools/client/inspector.ftl` — "Use in Console" is translated as "Open in Console", which names a different action.
    - Current: `Ouvrir dans la console`
    - Source: `accesskey: U label: Use in Console`
    - Suggest: `Utiliser dans la console`
    - The en-US command makes the selected node usable in the console. It does not open the node. "Ouvrir" means "open", so the French describes something the command doesn't do.
- `memory-heap-field-count` — `devtools/client/memory.ftl` — The column label "Count" is translated as "Somme" (sum) instead of "Nombre" (count).
    - Current: `(value): Somme`
    - Source: `(value): Count title: The number of reachable objects in this group, excluding subgroups`
    - Suggest: `(value): Nombre`
    - The title says this column is the number of reachable objects in the group, which is a count. "Somme" means a total of added values, which is a different idea.
- `memory-label-display-type` — `devtools/client/memory.ftl` — "Label objects" is translated as "Regrouper les éléments" (group items) instead of naming the objects.
    - Current: `Regrouper les éléments selon`
    - Source: `title: Label objects by the broad categories they fit in`
    - Suggest: `Nommer les objets selon`
    - The source says "Label objects by…", and this is an option of the "Label by" selector (rendered "Nommer selon"), so the tooltip should say "Nommer", not "Regrouper" (which belongs to the "Group by" options).
- `a11y-android-role-mathmlenclosed` — `dom/dom/accessible.ftl` — MathML 'enclosed' role (menclose) is rendered as 'entre parenthèses', which names a different notation.
    - Current: `entre parenthèses`
    - Source: `enclosed`
    - Suggest: `encadré`
    - The en-US 'enclosed' refers to MathML <menclose>, which draws a box, circle, strike-through and so on around content, never parentheses. 'entre parenthèses' wrongly describes the content as parenthesized.
- `a11y-android-role-spinbutton` — `dom/dom/accessible.ftl` — “spin button” is rendered as “bouton à deux positions”, which describes a two-position toggle and not a spin button.
    - Current: `bouton à deux positions`
    - Source: `spin button`
    - Suggest: `bouton fléché`
    - A spin button is a control with up/down arrows that steps a value. “Bouton à deux positions” means a two-state switch, so screen-reader users would hear the wrong role.
- `a11y-role-marquee` — `dom/dom/accessible.ftl` — The accessibility role "marquee" (scrolling text) is translated as a selection rectangle.
    - Current: `rectangle de sélection`
    - Source: `marquee`
    - Suggest: `texte défilant`
    - Here "marquee" is the ARIA/HTML role for scrolling or ticker text. "Rectangle de sélection" is a different meaning of "marquee" (marquee selection), so screen readers would announce the wrong role.
- `csp-ignoring-sandbox-in-report-only` — `dom/dom/csp.ftl` — The full report-only policy is labelled as the name of the sandbox directive.
    - Current: `La directive « { $policy } » du bac à sable est ignorée lorsqu’elle est transmise selon une politique « report-only ».`
    - Source: `Content-Security-Policy: Ignoring sandbox directive when delivered in a report-only policy ‘{ $policy }’`
    - Suggest: `La directive sandbox est ignorée lorsqu’elle est transmise dans une politique « report-only » « { $policy } ».`
    - In the source, the sandbox directive is ignored because it came in the report-only policy '{ $policy }'. The comment says $policy is the full policy. The French presents the policy as if it were the directive being ignored.
- `csp-report-invalid-uri` — `dom/dom/csp.ftl` — “de l’URI invalide” says the report came from the URI instead of being sent to it.
    - Current: `Tentative d’envoi du rapport de l’URI invalide`
    - Source: `Content-Security-Policy: Tried to send report to invalid URI: “{ $uri }”`
    - Suggest: `Tentative d’envoi du rapport à l’URI invalide`
    - The en-US says “Tried to send report to invalid URI”, and the developer comment confirms $uri is the URI the report was sent to. The French preposition “de” makes it the report’s origin.
- `csp-report-only-without-reporting` — `dom/dom/csp.ftl` — The French says CSP will not block the policy, but the source says CSP will not block violations of the policy.
    - Current: `CSP ne bloquera pas cette politique et ne pourra pas rapporter ses violations.`
    - Source: `Content-Security-Policy: This site ({ $origin }) has a Report-Only policy without a report-uri directive nor a report-to directive. CSP will not block and cannot report violations of this policy.`
    - Suggest: `CSP ne bloquera pas les violations de cette politique et ne pourra pas les signaler.`
    - “CSP will not block and cannot report violations of this policy”: both verbs take “violations” as their object. The French makes “cette politique” the thing that is not blocked.
- `dom-deprecated-ambient-light-event` — `dom/dom/deprecations.ftl` — "deprecated" is translated as "no longer permitted".
    - Current: `n’est plus permise`
    - Source: `Use of the ambient light sensor is deprecated.`
    - Suggest: `est obsolète`
    - en-US says the use is deprecated, not forbidden. The French says it is no longer allowed.
- `dom-deprecated-motion-event` — `dom/dom/deprecations.ftl` — "deprecated" is translated as "no longer permitted".
    - Current: `n’est plus permise`
    - Source: `Use of the motion sensor is deprecated.`
    - Suggest: `est obsolète`
    - en-US says the use is deprecated, not forbidden. The French says it is no longer allowed. Other strings in this file use "est obsolète".
- `dom-deprecated-orientation-event` — `dom/dom/deprecations.ftl` — "deprecated" is translated as "no longer permitted".
    - Current: `n’est plus permise`
    - Source: `Use of the orientation sensor is deprecated.`
    - Suggest: `est obsolète`
    - en-US says the use is deprecated, not forbidden. The French says it is no longer allowed.
- `dom-deprecated-proximity-event` — `dom/dom/deprecations.ftl` — "deprecated" is translated as "no longer permitted".
    - Current: `n’est plus permise`
    - Source: `Use of the proximity sensor is deprecated.`
    - Suggest: `est obsolète`
    - en-US says the use is deprecated, not forbidden. The French says it is no longer allowed.
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — "the document’s containing elements" is rendered as elements contained in the document, which reverses the relationship.
    - Current: `l’un des éléments contenus dans le document`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `l’un des éléments contenant le document`
    - The source means the ancestor elements that contain the document, such as iframes. The French says the elements inside the document.
- `dom-fullscreen-denied-moved-document` — `dom/dom/dom.ftl` — The translation says the element moved the document, not that the element moved to another document.
    - Current: `a déplacé le document`
    - Source: `Request for fullscreen was denied because requesting element has moved document.`
    - Suggest: `a changé de document`
    - In en-US, "requesting element has moved document" means the element was moved into a different document. The French says the element moved the document, which is a different fact.
- `dom-fullscreen-denied-not-input-driven` — `dom/dom/dom.ftl` — The do-not-translate identifier Element.requestFullscreen() is changed to requestFullScreen().
    - Current: `Element.requestFullScreen()`
    - Source: `Request for fullscreen was denied because Element.requestFullscreen() was not called from inside a short running user-generated event handler.`
    - Suggest: `Element.requestFullscreen()`
    - The developer comment says not to translate Element.requestFullscreen(). The capital S gives a method name that does not exist.
- `dom-fullscreen-denied-not-input-driven` — `dom/dom/dom.ftl` — "short running" is dropped from the event handler condition.
    - Current: `à l’intérieur d’un gestionnaire d’évènement généré par l’utilisateur`
    - Source: `Request for fullscreen was denied because Element.requestFullscreen() was not called from inside a short running user-generated event handler.`
    - Suggest: `à l’intérieur d’un gestionnaire d’évènement de courte durée généré par l’utilisateur`
    - en-US says the call must come from a short running user-generated event handler. The French drops the condition that the handler be short.
- `html-parser-error-heading-when-heading-open` — `dom/dom/htmlparser.ftl` — 'another heading' is rendered as 'another type'.
    - Current: `l’enfant d’un autre type`
    - Source: `Heading cannot be a child of another heading.`
    - Suggest: `l’enfant d’un autre titre`
    - en-US: 'Heading cannot be a child of another heading'. The French says 'of another type', which is a different and unclear meaning.
- `html-parser-error-unclosed-elements` — `dom/dom/htmlparser.ftl` — The French says no element was open, but the source says there were open elements.
    - Current: `mais aucun élément n’était ouvert`
    - Source: `End tag “{ $name }” seen, but there were open elements.`
    - Suggest: `mais des éléments étaient ouverts`
    - en-US: 'but there were open elements'. The French reverses this to 'but no element was open'.
- `html-parser-error-unclosed-elements-cell` — `dom/dom/htmlparser.ftl` — The French says no element was open, but the source says there were open elements.
    - Current: `mais aucun élément n’était ouvert`
    - Source: `A table cell was implicitly closed, but there were open elements.`
    - Suggest: `mais des éléments étaient ouverts`
    - en-US: 'but there were open elements'. The French reverses the meaning.
- `html-parser-error-unclosed-elements-implied` — `dom/dom/htmlparser.ftl` — The French says no element was open, but the source says there were open elements.
    - Current: `mais aucun élément n’était ouvert`
    - Source: `End tag “{ $name }” implied, but there were open elements.`
    - Suggest: `mais des éléments étaient ouverts`
    - en-US: 'but there were open elements'. The French reverses the meaning.
- `css-selector-dangling-combinator` — `dom/dom/layout.ftl` — “Dangling combinator” is translated as “blocking combinator”.
    - Current: `Combinateur bloquant`
    - Source: `Dangling combinator.`
    - Suggest: `Combinateur orphelin`
    - “Dangling” means a combinator with nothing after it (left hanging). “Bloquant” means “blocking”, which gives the error a different meaning.
- `layout-principal-writing-mode-propagation-warning` — `dom/dom/layout.ftl` — The CSS property name “writing-mode” is rendered as « write-mode », which is a different, non-existent property.
    - Current: `« write-mode »`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `« writing-mode »`
    - The developer comment says not to translate “writing-mode” because it is a technical term. The target changed it to “write-mode”, which names a property that does not exist.
- `layout-principal-writing-mode-propagation-warning` — `dom/dom/layout.ftl` — The spec section title “The Principal Writing Mode” is translated even though the developer comment says not to.
    - Current: `« Le mode d’écriture principal »`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `« The Principal Writing Mode »`
    - The developer comment lists “The Principal Writing Mode” as a technical term that must not be translated. It names a section in the English specification at { $url }, so the French title will not match anything the reader finds there.
- `pippki-get-pkcs12-password-message` — `security/manager/security/pippki/pippki.ftl` — The prompt is garbled and doesn't say this is the password used to encrypt the certificate backup.
    - Current: `Veuillez saisir le mot de passe portable de sécurité protégeant ce certificat de sécurité et la clé privée :`
    - Source: `Please enter the password that was used to encrypt this certificate backup:`
    - Suggest: `Veuillez saisir le mot de passe utilisé pour chiffrer cette sauvegarde de certificat :`
    - The source asks for the password that was used to encrypt this certificate backup. "mot de passe portable de sécurité" is meaningless, and the private key and "certificat de sécurité" are not in the source.

### C. Grammar, agreement & spelling

- `smartwindow-tasks-chat-canceled` — `browser/browser/aiWindow.ftl` — The question is ungrammatical: "aider" can't take "autre chose que" as its object this way.
    - Current: `Y a-t-il autre chose que je puisse vous aider ?`
    - Source: `Canceled. Is there anything else I can assist you with?`
    - Suggest: `Puis-je vous aider pour autre chose ?`
    - "Aider quelqu’un à/pour quelque chose" needs a preposition, so the relative clause is broken.
- `smartwindow-tasks-error-active-limit` — `browser/browser/aiWindow.ftl` — The pronouns that refer to « tâche » are masculine, but « tâche » is feminine.
    - Current: `supprimez-en un pour en ajouter ou en reprendre un autre`
    - Source: `You’ve reached the limit of active tasks. Pause or delete one to add or resume another.`
    - Suggest: `supprimez-en une pour en ajouter ou en reprendre une autre`
    - « tâche » is feminine, so the pronouns must be « une » and « une autre ».
- `smartwindow-tasks-form-error-max-urls` — `browser/browser/aiWindow.ftl` — The singular variant says « { $maxUrls } de pages », which is wrong in both number and construction.
    - Current: `{ $maxUrls } de pages`
    - Source: `{$maxUrls ->} [one] You can watch up to { $maxUrls } page. Delete it to add another. [other] You can watch up to { $maxUrls } pages. Delete one to add another.`
    - Suggest: `{ $maxUrls } page`
    - The [one] variant should read « 1 page », but « 1 de pages » is ungrammatical.
- `smartwindow-tasks-form-error-max-urls` — `browser/browser/aiWindow.ftl` — The pronouns that refer to « page » are masculine, but « page » is feminine.
    - Current: `Supprimez-le pour en ajouter un autre.`
    - Source: `{$maxUrls ->} [one] You can watch up to { $maxUrls } page. Delete it to add another. [other] You can watch up to { $maxUrls } pages. Delete one to add another.`
    - Suggest: `Supprimez-la pour en ajouter une autre.`
    - « page » is feminine, so the pronouns must agree: « la », « une autre ». The [other] variant has the same problem: « Supprimez-en un pour en ajouter un autre » should be « Supprimez-en une pour en ajouter une autre ».
- `smartwindow-tasks-history-error-budget` — `browser/browser/aiWindow.ftl` — "Sera réessayer" is ungrammatical; the verb needs to be conjugated.
    - Current: `Cette tâche sera réessayer`
    - Source: `{ -smart-window-brand-name } has reached its weekly check limit. This task will try again at its next scheduled time.`
    - Suggest: `Cette tâche réessaiera`
    - "Sera" followed by an infinitive isn't valid French. The source means "will try again".
- `smartwindow-tasks-history-error-capacity` — `browser/browser/aiWindow.ftl` — "Sera réessayer" is ungrammatical; the verb needs to be conjugated.
    - Current: `Cette tâche sera réessayer`
    - Source: `{ -smart-window-brand-name } is at capacity. This task will try again at its next scheduled time.`
    - Suggest: `Cette tâche réessaiera`
    - "Sera" followed by an infinitive isn't valid French. The source means "will try again".
- `smartwindow-tasks-history-error-connection-blocked` — `browser/browser/aiWindow.ftl` — "Sera réessayer" is ungrammatical; the verb needs to be conjugated.
    - Current: `Cette tâche sera réessayer`
    - Source: `{ -smart-window-brand-name } temporarily blocked requests from your connection. This task will try again at its next scheduled time.`
    - Suggest: `Cette tâche réessaiera`
    - "Sera" followed by an infinitive isn't valid French. The source means "will try again".
- `smartwindow-tasks-history-error-interrupted` — `browser/browser/aiWindow.ftl` — "Sera réessayer" is ungrammatical; the verb needs to be conjugated.
    - Current: `Cette tâche sera réessayer`
    - Source: `{ -brand-short-name } closed while this check was running, so nothing was compared. This task will try again at its next scheduled time.`
    - Suggest: `Cette tâche réessaiera`
    - "Sera" followed by an infinitive isn't valid French. The source means "will try again".
- `smartwindow-tasks-history-error-interrupted` — `browser/browser/aiWindow.ftl` — The first clause has no finite verb ("{ -brand-short-name } fermée pendant…").
    - Current: `{ -brand-short-name } fermée pendant`
    - Source: `{ -brand-short-name } closed while this check was running, so nothing was compared. This task will try again at its next scheduled time.`
    - Suggest: `{ -brand-short-name } s’est fermé pendant`
    - The source says "closed while…", so French needs a conjugated verb here. As written it's a sentence fragment, and the feminine agreement is also wrong for the brand.
- `smartwindow-tasks-history-error-model` — `browser/browser/aiWindow.ftl` — "Sera réessayer" is ungrammatical; the verb needs to be conjugated.
    - Current: `Cette tâche sera réessayer`
    - Source: `{ -smart-window-brand-name } couldn’t reach the service that reads pages. Nothing was compared. This task will try again at its next scheduled time.`
    - Suggest: `Cette tâche réessaiera`
    - "Sera" followed by an infinitive isn't valid French. The source means "will try again".
- `smartwindow-tasks-history-error-network` — `browser/browser/aiWindow.ftl` — "Sera réessayer" is ungrammatical; the verb needs to be conjugated.
    - Current: `Cette tâche sera réessayer`
    - Source: `{ -smart-window-brand-name } couldn’t connect to this page, so nothing was compared. This task will try again at its next scheduled time.`
    - Suggest: `Cette tâche réessaiera`
    - "Sera" followed by an infinitive isn't valid French. The source means "will try again".
- `smartwindow-tasks-history-error-prompt-load` — `browser/browser/aiWindow.ftl` — "Sera réessayer" is ungrammatical; the verb needs to be conjugated.
    - Current: `Cette tâche sera réessayer`
    - Source: `{ -smart-window-brand-name } couldn’t load the instructions for this check, so nothing was compared. This task will try again at its next scheduled time.`
    - Suggest: `Cette tâche réessaiera`
    - "Sera" followed by an infinitive isn't valid French. The source means "will try again".
- `smartwindow-tasks-history-error-rate-limit` — `browser/browser/aiWindow.ftl` — "Sera réessayer" is ungrammatical; the verb needs to be conjugated.
    - Current: `Cette tâche sera réessayer`
    - Source: `{ -smart-window-brand-name } has reached its request limit for now. This task will try again at its next scheduled time.`
    - Suggest: `Cette tâche réessaiera`
    - "Sera" followed by an infinitive isn't valid French. The source means "will try again".
- `smartwindow-tasks-history-error-request` — `browser/browser/aiWindow.ftl` — "Sera réessayer" is ungrammatical; the verb needs to be conjugated.
    - Current: `Cette tâche sera réessayer`
    - Source: `{ -smart-window-brand-name } couldn’t process this request. This task will try again at its next scheduled time.`
    - Suggest: `Cette tâche réessaiera`
    - "Sera" followed by an infinitive isn't valid French. The source means "will try again".
- `smartwindow-tasks-history-error-request-blocked` — `browser/browser/aiWindow.ftl` — "Sera réessayer" is ungrammatical; the verb needs to be conjugated.
    - Current: `Cette tâche sera réessayer`
    - Source: `{ -smart-window-brand-name } blocked this request for security reasons. This task will try again at its next scheduled time.`
    - Suggest: `Cette tâche réessaiera`
    - "Sera" followed by an infinitive isn't valid French. The source means "will try again".
- `smartwindow-tasks-history-error-service-budget` — `browser/browser/aiWindow.ftl` — "Sera réessayer" is ungrammatical; the verb needs to be conjugated.
    - Current: `Cette tâche sera réessayer`
    - Source: `{ -smart-window-brand-name } has reached its usage limit. This task will try again at its next scheduled time.`
    - Suggest: `Cette tâche réessaiera`
    - "Sera" followed by an infinitive isn't valid French. The source means "will try again".
- `smartwindow-tasks-history-error-timeout` — `browser/browser/aiWindow.ftl` — "Sera réessayer" is ungrammatical; the verb needs to be conjugated.
    - Current: `Cette tâche sera réessayer`
    - Source: `The page took too long to respond. This task will try again at its next scheduled time.`
    - Suggest: `Cette tâche réessaiera`
    - "Sera" followed by an infinitive isn't valid French. The source means "will try again".
- `smartwindow-tasks-history-error-too-large` — `browser/browser/aiWindow.ftl` — "Sera réessayer" is ungrammatical; the verb needs to be conjugated.
    - Current: `Cette tâche sera réessayer`
    - Source: `There was too much page content to compare in one check. This task will try again at its next scheduled time.`
    - Suggest: `Cette tâche réessaiera`
    - "Sera" followed by an infinitive isn't valid French. The source means "will try again".
- `smartwindow-tasks-history-error-upstream-rate-limit` — `browser/browser/aiWindow.ftl` — "Sera réessayer" is ungrammatical; the verb needs to be conjugated.
    - Current: `Cette tâche sera réessayer`
    - Source: `{ -smart-window-brand-name } is temporarily handling too many requests. This task will try again at its next scheduled time.`
    - Suggest: `Cette tâche réessaiera`
    - "Sera" followed by an infinitive isn't valid French. The source means "will try again".
- `smartwindow-tasks-notification-expired-max-age-body` — `browser/browser/aiWindow.ftl` — The pronoun "le" refers to "tâche", which is feminine, so it should be "la".
    - Current: `Vous pouvez le reprendre à tout moment.`
    - Source: `{$days ->} [one] This task was automatically paused after { $days } day. You can resume it anytime. [other] This task was automatically paused after { $days } days. You can resume it anytime.`
    - Suggest: `Vous pouvez la reprendre à tout moment.`
    - The pronoun must agree in gender with its antecedent, "cette tâche" (feminine).
- `smartwindow-tasks-notification-expired-max-age-body` — `browser/browser/aiWindow.ftl` — The singular [one] variant uses the plural "jours".
    - Current: `au bout de { $days } jours. Vous`
    - Source: `{$days ->} [one] This task was automatically paused after { $days } day. You can resume it anytime. [other] This task was automatically paused after { $days } days. You can resume it anytime.`
    - Suggest: `au bout de { $days } jour. Vous`
    - The [one] variant needs the singular noun, as in the source and in the sibling string.
- `smartwindow-tasks-notification-expired-no-match-body` — `browser/browser/aiWindow.ftl` — The pronoun "le" refers to "tâche", which is feminine, so it should be "la".
    - Current: `Vous pouvez le reprendre à tout moment.`
    - Source: `{$days ->} [one] This task was automatically paused after { $days } day without a match. You can resume it anytime. [other] This task was automatically paused after { $days } days without a match. You can resume it anyt…`
    - Suggest: `Vous pouvez la reprendre à tout moment.`
    - The pronoun must agree in gender with its antecedent, "cette tâche" (feminine).
- `smartwindow-tasks-page-blocked-title` — `browser/browser/aiWindow.ftl` — The sentence has no article or preposition linking the brand name to « tâches ».
    - Current: `{ -smart-window-brand-name } tâches sont bloquées`
    - Source: `{ -smart-window-brand-name } tasks are blocked in AI controls`
    - Suggest: `Les tâches de { -smart-window-brand-name } sont bloquées`
    - French needs « Les tâches de X ». As written, the subject of the sentence is incomplete.
- `smartwindow-tasks-page-unavailable-title` — `browser/browser/aiWindow.ftl` — The sentence doesn't work grammatically: the brand name is stuck in front of « aucune tâche disponible » with nothing linking them.
    - Current: `{ -smart-window-brand-name } aucune tâche disponible dans votre région`
    - Source: `{ -smart-window-brand-name } tasks aren’t available in your region`
    - Suggest: `Les tâches de { -smart-window-brand-name } ne sont pas disponibles dans votre région`
    - The en-US says the brand's tasks aren't available. The French puts the brand name next to an unrelated noun phrase, so the title doesn't read as a sentence.
- `smartwindow-tasks-panel-result-match` — `browser/browser/aiWindow.ftl` — The singular status "Match" is rendered in the plural, "Correspondances".
    - Current: `Correspondances`
    - Source: `Match`
    - Suggest: `Correspondance`
    - The comment describes a single result, "condition was met", and the sibling strings use the singular.
- `onboarding-animations-play-button` — `browser/browser/newtab/onboarding.ftl` — The indefinite article "des" means "play some animations" instead of playing the page's animations.
    - Current: `Lire des animations`
    - Source: `label: Play animations`
    - Suggest: `Lire les animations`
    - The button restarts the animations that are on the page. Its partner string correctly says "Mettre en pause les animations", so the definite article is needed here too.
- `accessibility-infobar-keyboard-issue-focusable` — `devtools/shared/highlighters.ftl` — The French sentence has an extra « être » before « pouvoir », which makes it ungrammatical.
    - Current: `doivent être pouvoir obtenir le focus`
    - Source: `Interactive elements must be focusable.`
    - Suggest: `doivent pouvoir obtenir le focus`
    - « doivent être pouvoir » is ungrammatical. The en-US says "must be focusable", and the other strings render that with « pouvoir obtenir le focus » with no « être » before it.
- `csp-ignoring-directive-from-meta` — `dom/dom/csp.ftl` — The participles in the parenthesis do not agree with the feminine subject “la source”.
    - Current: `(Non pris en charge lorsque transmis par un élément « meta »)`
    - Source: `Content-Security-Policy: Ignoring source ‘{ $directive }’ (Not supported when delivered via meta element).`
    - Suggest: `(non prise en charge lorsque transmise par un élément « meta »)`
    - The parenthesis describes “La source « { $directive } »”, which is feminine, so “pris” and “transmis” need to be feminine.
- `csp-unrecognized-source` — `dom/dom/csp.ftl` — "non-reconnue" is spelled with a hyphen, which French does not use when "non" comes before an adjective or participle.
    - Current: `non-reconnue`
    - Source: `Content-Security-Policy: Failed to parse unrecognized source { $source }`
    - Suggest: `non reconnue`
    - When "non" modifies an adjective or past participle, French writes it as a separate word with no hyphen (non reconnu, non standard). The same file already writes "non standard" that way.
- `html-parser-encoding-error` — `dom/dom/htmlparser.ftl` — The adverb "peut-être" is missing its hyphen.
    - Current: `était peut être incorrecte`
    - Source: `The byte stream was erroneous according to the character encoding that was declared. The character encoding declaration may be incorrect.`
    - Suggest: `était peut-être incorrecte`
    - Here the meaning is "maybe", which is spelled "peut-être" with a hyphen. "peut être" without the hyphen is ungrammatical after "était".
- `html-parser-error-expected-public-id` — `dom/dom/htmlparser.ftl` — The article before “doctype” is missing, so “mais doctype a été fermé” is ungrammatical.
    - Current: `mais doctype a été fermé`
    - Source: `Expected a public identifier but the doctype ended.`
    - Suggest: `mais le doctype a été fermé`
    - In French, a full clause with a conjugated verb needs a determiner before its subject noun. The en-US reads “but the doctype ended”, and the French drops “le”.
- `css-media-query-expected-feature-name` — `dom/dom/layout.ftl` — The past participle « attendue » should be masculine to agree with « Nom ».
    - Current: `Nom de fonctionnalité média attendue`
    - Source: `Expected media feature name but found ‘{ $snippet }’.`
    - Suggest: `Nom de fonctionnalité média attendu`
    - The en-US says "Expected media feature name", so the thing that is expected is the name. « attendu » must agree with the masculine noun « Nom », not with « fonctionnalité ».
- `css-pseudo-selector-end-or-user-action` — `dom/dom/layout.ftl` — The participle “attendu” does not agree with the feminine nouns “Fin” and “pseudo-classe”.
    - Current: `pseudo-classe d’action utilisateur attendu après`
    - Source: `Expected end of selector or a user action pseudo-class after pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `pseudo-classe d’action utilisateur attendue après`
    - Both alternatives (“Fin de sélecteur” and “pseudo-classe”) are feminine, so the participle should be feminine: “attendue”.

### D. Terminology, register & consistency

- `smartwindow-tasks-details-pages` — `browser/browser/aiWindow.ftl` — « Watch » is translated as « regarder » instead of « surveiller ».
    - Current: `Pages à regarder`
    - Source: `Pages to watch`
    - Suggest: `Pages à surveiller`
    - This feature is about monitoring pages, and the other strings use « surveiller » (for example « Ajoutez au moins une page à surveiller »).
- `smartwindow-tasks-form-error-max-urls` — `browser/browser/aiWindow.ftl` — « Watch » is translated as « regarder » here, but the feature uses « surveiller » for monitoring elsewhere.
    - Current: `Vous pouvez regarder jusqu’à`
    - Source: `{$maxUrls ->} [one] You can watch up to { $maxUrls } page. Delete it to add another. [other] You can watch up to { $maxUrls } pages. Delete one to add another.`
    - Suggest: `Vous pouvez surveiller jusqu’à`
    - « Watch » here means monitoring pages, and the other strings in this feature use « surveiller ». « Regarder » means to look at, which is not the same thing.
- `smartwindow-tasks-form-pages` — `browser/browser/aiWindow.ftl` — "Watch" is rendered as "regarder" (look at) here, while the rest of the feature uses "surveiller" (monitor).
    - Current: `Pages à regarder`
    - Source: `description: {$maxPages ->} [one] Add up to { $maxPages } page. [other] Add up to { $maxPages } pages. label: Pages to watch placeholder: https://www.example.com`
    - Suggest: `Pages à surveiller`
    - "Watch" in the sense of monitoring is "surveiller" everywhere else, for example "Surveiller cette page". "Regarder" means looking at something.
- `menu-edit-find-next` — `browser/browser/menubar.ftl` — “Find Next” is rendered with “prochain” instead of the expected “suivant” for the next item in a sequence.
    - Current: `Rechercher le prochain`
    - Source: `label: Find Next`
    - Suggest: `Rechercher le suivant`
    - In French, “prochain” refers mainly to time, while “suivant” is the word for the next match in a sequence. “Suivant” also pairs with the next label, “Rechercher le précédent”.
- `html-parser-error-no-space-between-public-and-system-ids` — `dom/dom/htmlparser.ftl` — The English word 'system' is left untranslated, unlike the other strings that use 'identifiant système'.
    - Current: `identifiants public et system`
    - Source: `No space between the doctype public and system identifiers.`
    - Suggest: `identifiants public et système`
    - Here 'system identifier' is a descriptive term, not a keyword (the keywords are quoted in uppercase elsewhere). Other strings in this batch render it as 'identifiant système'.
- `keyboard-key-down` — `toolkit/toolkit/global/keys.ftl` — "Down Arrow" is rendered as "Bas", while the left and right keys keep "Flèche".
    - Current: `Bas`
    - Source: `Down Arrow`
    - Suggest: `Flèche bas`
    - The arrow keys should be named the same way. The left and right keys are "Flèche gauche" and "Flèche droite", but this key drops "Flèche".
- `keyboard-key-insert` — `toolkit/toolkit/global/keys.ftl` — The Insert key is left as the English "Insert" instead of the French key label "Inser".
    - Current: `Insert`
    - Source: `Ins`
    - Suggest: `Inser`
    - French keyboards label this key "Inser", and the other keys in this file use French labels (Suppr, Échap).
- `keyboard-key-up` — `toolkit/toolkit/global/keys.ftl` — "Up Arrow" is rendered as "Haut", while the left and right keys keep "Flèche".
    - Current: `Haut`
    - Source: `Up Arrow`
    - Suggest: `Flèche haut`
    - The arrow keys should be named the same way. The left and right keys are "Flèche gauche" and "Flèche droite", but this key drops "Flèche".

### E. Typography, punctuation & spacing

- `smartwindow-tasks-form-pages` — `browser/browser/aiWindow.ftl` — `smartwindow-tasks-form-pages` uses a straight apostrophe
    - Current: `{$maxPages ->} [one] Ajoutez jusqu'à { $maxPages } page. [other] Ajoutez jusqu’à { $maxPages } pages.`
    - Source: `description: {$maxPages ->} [one] Add up to { $maxPages } page. [other] Add up to { $maxPages } pages. label: Pages to watch placeholder: https://www.example.com`
    - The tree uses ’ 6082 times against 17 straight.
- `smartwindow-tasks-form-pages` — `browser/browser/aiWindow.ftl` — The [one] variant uses a straight apostrophe instead of the typographic one.
    - Current: `jusqu'à`
    - Source: `description: {$maxPages ->} [one] Add up to { $maxPages } page. [other] Add up to { $maxPages } pages. label: Pages to watch placeholder: https://www.example.com`
    - Suggest: `jusqu’à`
    - This locale uses ’ as its apostrophe, and the [other] variant already does.
- `felt-error-warning-download-attempt-failed-contact-admin` — `browser/browser/enterprise/felt.ftl` — `felt-error-warning-download-attempt-failed-contact-admin` uses a straight apostrophe
    - Current: `La dernière mise à jour n'a pas pu être téléchargée. Si le problème persiste, contactez votre administrateur pour obtenir de l’aide.`
    - The tree uses ’ 6082 times against 17 straight.
- `felt-error-warning-download-attempt-failed-contact-admin` — `toolkit/toolkit/enterprise/felt.ftl` — `felt-error-warning-download-attempt-failed-contact-admin` uses a straight apostrophe
    - Current: `La dernière mise à jour n'a pas pu être téléchargée. Si le problème persiste, contactez votre administrateur pour obtenir de l’aide.`
    - The tree uses ’ 6082 times against 17 straight.
- `profile-selection-list-item` — `toolkit/toolkit/global/profileSelection.ftl` — The tooltip uses a plain hyphen where the source has an em dash, against the locale's em-dash convention.
    - Current: `» - Chemin`
    - Source: `tooltiptext: Profile: ‘{ $name }’ — Path: ‘{ $path }’`
    - Suggest: `» — Chemin`
    - The en-US separates the two parts with an em dash (—), and the fr locale has settled on the em dash. A hyphen with spaces on either side is not correct French typography for this separator.

---

## 4. Appendix

### Dismissed by hand (7)

- `about-glean-metrics-table-settings-timelines-vertical-line-x-offset` — `toolkit/toolkit/about/aboutGlean.ftl` — pontoon-rejected (2026-11-02): rejected in Pontoon without comment; reason unclear
- `about-networking-ssl-tokens-summary-compression` — `toolkit/toolkit/about/aboutNetworking.ftl` — the message is valid Fluent; the reviewer read the flattened rendering `{$saved ->} [one] …` as if it were the file and reported a stray brace that is not there
- `main-context-menu-bookmark-link-3` — `browser/browser/browserContext.ftl` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; likely reason (inferred): The suggestion is identical to the original accesskey “M”, so it fixes nothing, and the finding is about the label’s wording (“this page”), which this accesskey-only string doesn’t contain.
- `markup-context-menu-paste-inner-html` — `devtools/client/inspector.ftl` — pontoon-rejected (2026-12-16): rejected in Pontoon without comment; likely reason (inferred): The suggestion is the same as the original accesskey "i", so it changed nothing; the finding is about the label wording, which isn't in this string.
- `markup-context-menu-paste-outer-html` — `devtools/client/inspector.ftl` — pontoon-rejected (2026-12-16): rejected in Pontoon without comment; likely reason (inferred): The suggestion is the same as the original accesskey "e", so it changed nothing; the finding is about the label wording, which isn't in this string.
- `neterror-short-desc-inadequate-security` — `toolkit/toolkit/neterror/netError.ftl` — pontoon-rejected (2026-12-16): rejected in Pontoon without comment; reason unclear
- `text-action-copy-clean-link-to-highlight-2` — `toolkit/toolkit/global/textActions.ftl` — pontoon-rejected (2026-11-09): rejected in Pontoon without comment; likely reason (inferred): The suggestion was the same as the original ("C"), so it changed nothing; the finding is about the wording of the label, not this accesskey value.

_One line each in `locales/fr/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (16)

- `GTK2Conflict2` — `dom/chrome/dom/dom.properties` — auto-suggest (2026-11-09, string 8360ea4e): unreliable finding: The quotes delimit code-like attribute values (key="%S"), where straight quotes are plausible and guillemets would be odd.
- `WinConflict2` — `dom/chrome/dom/dom.properties` — auto-suggest (2026-11-09, string b70cb64b): unreliable finding: The quotes delimit code-like attribute values (key="%S"), where straight quotes are plausible and guillemets would be odd.
- `about-logging-preset-vpn-description` — `toolkit/toolkit/about/aboutLogging.ftl` — auto-suggest (2026-11-09, string fbc154d8): unreliable finding: "Log modules" in a preset description can be read as a noun phrase, so « Modules de journalisation » is plausible.
- `about-processes-cpu-almost-idle` — `toolkit/toolkit/about/aboutProcesses.ftl` — auto-suggest (2026-11-09, string d97dc52d): unreliable finding: The finding gives no quote or rationale, and the sibling wording it mentions cannot be checked here; « Temps CPU total » is correct as it stands.
- `about-sync-log-count` — `toolkit/services/aboutSyncLog.ftl` — auto-suggest (2026-11-30, string e8731e23): unreliable finding: "entrée(s)" is a plausible word for items listed on about:sync-log; the change is a style choice.
- `fonts-default-serif` — `browser/browser/preferences/fonts.ftl` — auto-suggest (2026-11-09, string bc03c67e): unreliable finding: « Serif » is correct as is; the finding gives no evidence which spelling should prevail.
- `fonts-sans-serif` — `browser/browser/preferences/fonts.ftl` — auto-suggest (2026-11-09, string c8d1069a): unreliable finding: Both « sérif » and « serif » are accepted French spellings; without seeing the sibling lines it cannot be determined which side is the outlier to align.
- `fonts-serif` — `browser/browser/preferences/fonts.ftl` — auto-suggest (2026-11-09, string 0ebde28e): unreliable finding: Both « Sérif » and « Serif » are accepted French spellings; which form the file should settle on cannot be confirmed from here.
- `memory-tree-map-display-type` — `devtools/client/memory.ftl` — auto-suggest (2026-12-14, string eff790c8): unreliable finding: For a tree-map display option, "Regrouper les éléments selon les grandes catégories" is a reasonable free rendering of the source. Changing it would be a matter of style.
- `pdfjs-open-attachments-inline` — `toolkit/toolkit/about/aboutSupport.ftl` — auto-suggest (2026-11-30, string eda54f4f): unreliable finding: This shared toolkit string is also used by Thunderbird, where attachments open from messages, so "dans les messages" may be intentional.
- `policy-OverridePostUpdatePage` — `browser/browser/policies/policies-descriptions.ftl` — auto-suggest (2026-11-09, string f756ccb7): unreliable finding: « Nouveautés » is the usual French name for the post-update page; it is unclear the policy text must match the link label.
- `refresh-unused-profile-infobar-message` — `browser/browser/newtab/asrouter.ftl` — auto-suggest (2026-11-09, string a0163a27): unreliable finding: « coup de jeune » already conveys the fresh/like-new idea; the rest is acceptable marketing adaptation.
- `serviceworker-worker-status-running` — `devtools/client/application.ftl` — auto-suggest (2026-11-09, string 5bffb1ab): unreliable finding: « En cours d’exécution » is the correct rendering of Running; any alignment should be done on the other file's terse « Exécution », not here.
- `site-rules-status-heading` — `browser/browser/ipProtection.ftl` — auto-suggest (2026-11-09, string ebbcc306): unreliable finding: « Règle personnalisée » is a plausible, idiomatic heading for a user-set rule; the change is stylistic.
- `smartwindow-onboarding-title` — `browser/browser/aiWindow.ftl` — auto-suggest (2026-11-30, string f3ae3237): unreliable finding: The locale treats the Smart Window brand as plural (“Les { -smart-window-brand-name }” in the onboarding description), so “les” plausibly refers to it; the rest is stylistic.
- `tls-key-logging-notice-nav` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-09, string 730bf67e): unreliable finding: « pourrait accéder à » conveys essentially the same possibility as « may see »; the change is stylistic.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/fr/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (1)

- `bookmarks-toolbar` — `browser/browser/browser.ftl` — raised by `accesskey`, withdrawn 2026-09-03

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (181)

- `animation-inspector-css-animation-name` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-21
- `animation-inspector-css-transition-name` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-21
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — fixed 2026-12-21
- `memory-snapshot-state-saving-tree-map` — `devtools/client/memory.ftl` — fixed 2026-12-21
- `webconsole-commands-copy-error` — `devtools/shared/webconsole-commands.ftl` — fixed 2026-12-21
- `a11y-action-check` — `dom/dom/accessible.ftl` — fixed 2026-12-21
- `a11y-action-click-ancestor` — `dom/dom/accessible.ftl` — fixed 2026-12-21
- `a11y-android-role-propertypage` — `dom/dom/accessible.ftl` — fixed 2026-12-21
- `a11y-role-marquee` — `dom/dom/accessible.ftl` — fixed 2026-12-21
- `neterror-short-desc-unsafe-content-type` — `toolkit/toolkit/neterror/netError.ftl` — fixed 2026-12-21
- `newtab-seasonal-wallpaper-callout-winter-header` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `newtab-wallpaper-firefox-seasonal-new-year-dark` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `newtab-wallpaper-firefox-seasonal-new-year-dark` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `newtab-wallpaper-firefox-seasonal-new-year-light` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `newtab-wallpaper-firefox-seasonal-new-year-light` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `newtab-wallpaper-firefox-seasonal-summer-dark` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `newtab-wallpaper-firefox-seasonal-summer-dark` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `newtab-wallpaper-firefox-seasonal-summer-light` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `newtab-wallpaper-firefox-seasonal-summer-light` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `newtab-wallpaper-firefox-seasonal-winter-dark` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `newtab-wallpaper-firefox-seasonal-winter-light` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-14
- `policy-Authentication2` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-14
- `containers-delete-alert-history-checkbox` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-14
- `preferences-doh-heuristic-nrpt` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-14
- `translations-panel-companion-button` — `browser/browser/translations.ftl` — fixed 2026-12-14
- `perftools-presets-benchmark-description` — `devtools/client/perftools.ftl` — fixed 2026-12-14
- `webconsole-filtered-messages-by-text-tooltip` — `devtools/shared/webconsole.ftl` — fixed 2026-12-14
- `CSPReportOnlyMetaIgnored` — `dom/chrome/security/csp.properties` — fixed 2026-12-14
- `a11y-role-tab` — `dom/dom/accessible.ftl` — fixed 2026-12-14
- `dom-form-validation-invalid-time` — `dom/dom/form-validation.ftl` — fixed 2026-12-14
- `dom-form-validation-text-too-long` — `dom/dom/form-validation.ftl` — fixed 2026-12-14
- `dom-form-validation-text-too-short` — `dom/dom/form-validation.ftl` — fixed 2026-12-14
- `about-networking-ssl-tokens-capacity-certs-details` — `toolkit/toolkit/about/aboutNetworking.ftl` — fixed 2026-12-14
- `about-networking-ssl-tokens-capacity-expired-details` — `toolkit/toolkit/about/aboutNetworking.ftl` — fixed 2026-12-14
- `about-networking-ssl-tokens-capacity-other-details` — `toolkit/toolkit/about/aboutNetworking.ftl` — fixed 2026-12-14
- `about-networking-ssl-tokens-capacity-protocol-details` — `toolkit/toolkit/about/aboutNetworking.ftl` — fixed 2026-12-14
- `about-networking-ssl-tokens-cert-size` — `toolkit/toolkit/about/aboutNetworking.ftl` — fixed 2026-12-14
- `about-networking-ssl-tokens-protocol-none` — `toolkit/toolkit/about/aboutNetworking.ftl` — fixed 2026-12-14
- `about-networking-ssl-tokens-summary-certs-references` — `toolkit/toolkit/about/aboutNetworking.ftl` — fixed 2026-12-14
- `about-networking-ssl-tokens-summary-certs-stored` — `toolkit/toolkit/about/aboutNetworking.ftl` — fixed 2026-12-14
