# Firefox l10n QA — fr

| | |
|---|---|
| **Generated** | 2026-11-30 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `86333dde1d6e` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3cffe8b4bd13` |
| **Previous run** | 2026-11-23 @ `4f181c236f19` |
| **Mode** | incremental |
| **Strings reviewed this run** | 389 of 17,720 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for fr: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (30)

- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — `preferences-etp-level-warning-message` quotes “Résoudre les problèmes du site” but the string it names, `trustpanel-fix-site-issue-button`, reads “Résoudre un problème sur le site”
    - Current: `heading: Attention ! Certains sites peuvent ne pas fonctionner comme prévu. message: Certains sites intègrent des traqueurs dans leurs fonctionnalités ou leur contenu. Quand { -brand-short-name } les bloque, le site sem…`
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `Résoudre un problème sur le site`
    - In the source this string quotes “Fix site issue”, which is exactly the value of `trustpanel-fix-site-issue-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `ai-smart-form-fill-error-try-again-description` — `browser/browser/aiWindow.ftl` — `ai-smart-form-fill-error-try-again-description` uses a straight apostrophe
    - Current: `Quelque chose s'est mal passé. Essayez à nouveau d’ajouter des suggestions.`
    - Source: `Something went wrong. Try adding suggestions again.`
    - The tree uses ’ 5388 times against 13 straight.
- `ai-smart-form-fill-error-description` — `browser/browser/aiWindow.ftl` — `ai-smart-form-fill-error-description` uses a straight apostrophe
    - Current: `Quelque chose s'est mal passé. Pour réessayer, sélectionnez un champ de formulaire puis Remplir à partir des sources.`
    - Source: `Something went wrong. To try again, select a form field and choose Fill from sources.`
    - The tree uses ’ 5388 times against 13 straight.
- `urlbar-result-aria-group-flight-status` — `browser/browser/browser.ftl` — `urlbar-result-aria-group-flight-status` uses a straight apostrophe
    - Current: `Suggestions d'état de vol`
    - Source: `aria-label: Flight status suggestions`
    - The tree uses ’ 5388 times against 13 straight.
- `ai-smart-form-fill-review-heading` — `browser/browser/aiWindow.ftl` — Heading “Review suggestions” (imperative) rendered as “suggestions of review”.
    - Current: `Suggestions de revue`
    - Source: `Review suggestions`
    - Suggest: `Vérifiez les suggestions`
    - The en-US asks the user to review the suggestions. The French noun phrase means “review suggestions” in the sense of suggestions about a review.
- `ai-smart-form-fill-review-description` — `browser/browser/aiWindow.ftl` — The count is placed after “le champ”, so it reads as “field number N” rather than “N field”.
    - Current: `pour le champ { $count }`
    - Source: `{$count ->} [one] We found suggestions for { $count } field. Edit or delete anything that’s not correct. [other] We found suggestions for { $count } fields. Edit or delete anything that’s not correct.`
    - Suggest: `pour { $count } champ`
    - The source gives the number of fields. “le champ 1” names a specific field number instead.
- `ai-smart-form-fill-review-description` — `browser/browser/aiWindow.ftl` — Plural variant reads as “fields number N” instead of “N fields”.
    - Current: `pour les champs { $count }`
    - Source: `{$count ->} [one] We found suggestions for { $count } field. Edit or delete anything that’s not correct. [other] We found suggestions for { $count } fields. Edit or delete anything that’s not correct.`
    - Suggest: `pour { $count } champs`
    - The source gives the number of fields found. The French makes the number an identifier.
- `ai-smart-form-fill-field-fallback-label` — `browser/browser/aiWindow.ftl` — Fallback label “Field” is rendered as the fragment “du champ” (“of the field”).
    - Current: `du champ`
    - Source: `label: Field`
    - Suggest: `Champ`
    - Per the comment, this is a standalone label used when a field has no name. “du champ” is not a label.
- `ai-smart-form-fill-finding-suggestions` — `browser/browser/aiWindow.ftl` — Progress status “Finding suggestions” is rendered as an infinitive action, “Find suggestions”.
    - Current: `Trouver des suggestions`
    - Source: `Finding suggestions`
    - Suggest: `Recherche de suggestions…`
    - This is an in-progress status shown next to a stop button. The French infinitive reads as a command or button label.
- `ai-smart-form-fill-stop-finding-suggestions` — `browser/browser/aiWindow.ftl` — “Stop finding suggestions” is rendered as “No longer find suggestions”.
    - Current: `Ne plus trouver de suggestions`
    - Source: `aria-label: Stop finding suggestions`
    - Suggest: `Arrêter la recherche de suggestions`
    - The button stops the current search. The French suggests turning the feature off for good, or never finding suggestions.
- `ai-smart-form-fill-error-try-again-description` — `browser/browser/aiWindow.ftl` — Straight apostrophe used instead of the typographic one.
    - Current: `s'est`
    - Source: `Something went wrong. Try adding suggestions again.`
    - Suggest: `s’est`
    - The locale convention is the typographic apostrophe ’.
- `ai-smart-form-fill-error-description` — `browser/browser/aiWindow.ftl` — Straight apostrophe used instead of the typographic one.
    - Current: `s'est`
    - Source: `Something went wrong. To try again, select a form field and choose Fill from sources.`
    - Suggest: `s’est`
    - The locale convention is the typographic apostrophe ’.
- `urlbar-result-menu-dont-show-flight-status` — `browser/browser/browser.ftl` — “flight status” is rendered as “état de diffusion” (broadcast status).
    - Current: `suggestions d’état de diffusion`
    - Source: `(value): Don’t show flight status suggestions accesskey: n`
    - Suggest: `suggestions d’état des vols`
    - The source refers to airline flight status suggestions. “diffusion” means broadcast.
- `urlbar-result-sports-status-live` — `browser/browser/browser.ftl` — "Live" (game in progress) is translated as "Visible".
    - Current: `Visible`
    - Source: `Live`
    - Suggest: `En direct`
    - Here en-US "Live" means a game being played right now. "Visible" means something else entirely. The usual French is "En direct" or "En cours".
- `urlbar-result-sports-status-final` — `browser/browser/browser.ftl` — Sports status "Final" (game finished) is rendered as "Finale", which means a championship final match.
    - Current: `Finale`
    - Source: `Final`
    - Suggest: `Terminé`
    - In sports scores, "Final" means the game has ended. In French, "Finale" is the name of the deciding match in a competition, so the status would tell users the wrong thing.
- `urlbar-result-aria-group-flight-status` — `browser/browser/browser.ftl` — Straight apostrophe used instead of the locale's typographic apostrophe.
    - Current: `d'état`
    - Source: `aria-label: Flight status suggestions`
    - Suggest: `d’état`
    - The fr conventions use the typographic apostrophe ’.
- `translations-panel-companion-button` — `browser/browser/translations.ftl` — “split view” is rendered « mode partagé » (shared mode) instead of the locale’s term « vue scindée ».
    - Current: `Traductions instantanées en mode partagé`
    - Source: `aria-label: Instant translations in split view tooltiptext: Instant translations in split view`
    - Suggest: `Traductions instantanées en vue scindée`
    - The developer comment says this button opens the tool beside the page in Split View. Elsewhere in this batch (main-context-menu-open-link-split-view-2) the locale calls Split View « vue scindée ». « mode partagé » means “shared mode”, which names a different idea and doesn't match the feature name.
- `main-context-menu-bookmark-link-3` — `browser/browser/browserContext.ftl` — The link context menu item for bookmarking the link says it bookmarks “this page”.
    - Current: `Marquer cette page…`
    - Source: `accesskey: B label: Bookmark…`
    - Suggest: `Marquer ce lien…`
    - The string id shows this is the link context menu item that bookmarks the right-clicked link, not the current page. « cette page » names the wrong object.
- `dom-edit-context-character-bounds-warning` — `dom/dom/dom.ftl` — The do-not-translate event name characterboundsupdate was altered to accountboundsupdate.
    - Current: `accountboundsupdate`
    - Source: `EditContext.updateCharacterBounds() was not called synchronously in characterboundsupdate event listener. IME interface may move around unexpectedly for some users. More information: { $url }`
    - Suggest: `characterboundsupdate`
    - The developer comment says not to translate "characterboundsupdate". The French names an event that doesn't exist, so developers get a misleading message.
- `policy-Authentication2` — `browser/browser/policies/policies-descriptions.ftl` — The French turns "which HTTP authentication schemes are disabled" into a condition on the websites.
    - Current: `et pour lesquels les schémas d’authentification HTTP sont désactivés`
    - Source: `Configure integrated authentication for websites that support it, and which HTTP authentication schemes are disabled.`
    - Suggest: `et définir les schémas d’authentification HTTP désactivés`
    - In the source, the policy configures two things: integrated authentication, and which HTTP authentication schemes are disabled. The French says it configures authentication for websites "for which the schemes are disabled", which is a different meaning.
- `dom-parser-speculation-failed` — `dom/dom/dom.ftl` — The participle construction needs "en" before "utilisant".
    - Current: `a été écrit utilisant document.write()`
    - Source: `An unbalanced tree was written using document.write() causing data from the network to be reparsed. More information: { $url }`
    - Suggest: `a été écrit en utilisant document.write()`
    - "écrit utilisant" is ungrammatical. The participle expressing the means used needs the gerund form, "en utilisant".
- `dom-form-validation-invalid-time` — `dom/dom/form-validation.ftl` — "valid time" is translated as "date valide" instead of "heure valide".
    - Current: `Veuillez saisir une date valide.`
    - Source: `Please enter a valid time.`
    - Suggest: `Veuillez saisir une heure valide.`
    - The en-US asks for a valid time, but the French asks for a valid date. It copies the invalid-date message word for word.
- `dom-form-validation-text-too-long` — `dom/dom/form-validation.ftl` — The [one] variant uses the plural "caractères" where French needs the singular.
    - Current: `[one] Veuillez raccourcir ce texte à { $maxLengthText } caractères ou moins`
    - Source: `{$maxLength ->} [one] Please shorten this text to { $maxLengthText } character or less (current length: { $textLength }). [other] Please shorten this text to { $maxLengthText } characters or less (current length: { $tex…`
    - Suggest: `[one] Veuillez raccourcir ce texte à { $maxLengthText } caractère ou moins`
    - The en-US [one] variant says "character" in the singular. In French the [one] category covers 0 and 1, which take the singular.
- `dom-form-validation-text-too-short` — `dom/dom/form-validation.ftl` — The [one] variant uses the plural "caractères" where French needs the singular.
    - Current: `[one] Veuillez utiliser au moins { $minLengthText } caractères`
    - Source: `{$minLength ->} [one] Please use at least { $minLengthText } character (current length: { $textLength }). [other] Please use at least { $minLengthText } characters (current length: { $textLength }).`
    - Suggest: `[one] Veuillez utiliser au moins { $minLengthText } caractère`
    - The en-US [one] variant says "character" in the singular. In French the [one] category covers 0 and 1, which take the singular.
- `about-translations-split-view-close-button` — `toolkit/toolkit/about/aboutTranslations.ftl` — "Fermer { -brand-short-name } traductions" is ungrammatical: it has no article and no preposition.
    - Current: `Fermer { -brand-short-name } traductions`
    - Source: `title: Close { -brand-short-name } translations`
    - Suggest: `Fermer les traductions de { -brand-short-name }`
    - French can't put the brand in front of a noun the way English does. The title needs "les traductions de …".
- `CSPReportOnlyMetaIgnored` — `dom/chrome/security/csp.properties` — There is a stray space before the comma after <meta>.
    - Current: `élément <meta> , ce`
    - Source: `The report-only Content Security Policy “%1$S” was delivered via a <meta> element, which is disallowed. The policy has been ignored.`
    - Suggest: `élément <meta>, ce`
    - French typography puts no space before a comma.
- `webconsole-commands-copy-error` — `devtools/shared/webconsole-commands.ftl` — The function name `copy` was translated as « copier », but the developer comment says it must not be translated.
    - Current: `Échec de la commande « copier »`
    - Source: `` `copy` command failed, object can’t be stringified: { $error } ``
    - Suggest: `Échec de la commande « copy »`
    - The developer comment says “copy” is a function name and should not be translated. Users type copy() in the console, so the French name points them to a command that doesn't exist.
- `webconsole-filtered-messages-by-text-tooltip` — `devtools/shared/webconsole.ftl` — "by text filter" is rendered as "par des filtres", which drops "text" and makes the single filter plural.
    - Current: `masqué par des filtres`
    - Source: `{$count ->} [one] { $count } item hidden by text filter [other] { $count } items hidden by text filter`
    - Suggest: `masqué par le filtre textuel`
    - The en-US and the developer comment both say the messages are hidden by the text filter specifically. The French talks about filters in general, so it no longer tells the user which filter is hiding the messages.
- `webconsole-input-selector-top` — `devtools/shared/webconsole.ftl` — "Top", the name of the page's main execution context, is translated as a position ("En haut").
    - Current: `En haut`
    - Source: `Top`
    - Suggest: `Principal`
    - The developer comment says this is the name of the page's main thread of execution in the evaluation context selector. "En haut" means "at the top" (a position), which is the wrong meaning.
- `smartwindow-onboarding-title` — `browser/browser/aiWindow.ftl` — The plural pronoun "les" refers to nothing; the source "it" is singular and the phrasing is awkward.
    - Current: `Adaptons-les à vous`
    - Source: `Let’s make it yours`
    - Suggest: `Personnalisons-la à votre image`
    - "Let’s make it yours" uses a singular "it" (the Smart Window or the experience). "Adaptons-les à vous" uses a plural object that refers to nothing and is unidiomatic French.

### ✅ Fixed since the last run (4)

- `ai-window-memories-section-v2` — `browser/browser/aiFeatures.ftl` — "Memories" is rendered as "mémoires" in the description but as "Souvenirs" in the label of the same string and in the onboarding strings.
    - Current: `pour créer des mémoires. Elles sont utilisées`
    - Source: `description: { -brand-short-name } can learn from your activity to create memories. They’re used to help tailor your experience and are stored locally on your device. label: Memories`
    - Suggest: `pour créer des souvenirs. Ils sont utilisés`
    - The feature is called "Souvenirs" everywhere else. "Des mémoires" can read as memoirs or computer memory, so it is the wrong term here.
- `smartwindow-onboarding-default-window` — `browser/browser/aiWindow.ftl` — "from other apps" is rendered as "depuis { -brand-short-name }", so the French talks about links opened from Firefox itself.
    - Current: `à l’ouverture de liens depuis { -brand-short-name }`
    - Source: `description: Use it when { -brand-short-name } starts, restarts, or opens links from other apps. label: Start in { -smart-window-brand-name }`
    - Suggest: `à l’ouverture de liens depuis d’autres applications, au démarrage ou au redémarrage de { -brand-short-name }`
    - The en-US means links opened from other apps when Firefox starts or restarts. The French drops "other apps" and says the links come from Firefox, which is a different fact.
- `about-webauthn-logging-warning` — `toolkit/toolkit/about/aboutWebauthn.ftl` — The pronoun "la" is feminine but refers to the masculine noun "journal".
    - Current: `avant de la partager`
    - Source: `The log may contain personal information, such as user names, account identifiers and website addresses. Review it before sharing.`
    - Suggest: `avant de le partager`
    - "Le journal" is masculine. The earlier "Vérifiez-le" is correct, so "la partager" is an agreement error.
- `credit-card-label-with-security-code-3` — `toolkit/toolkit/payments/payments.ftl` — In the aria-label, "saved" is translated as "économisés" (saved money), and in the plural.
    - Current: `{ $securityCode } économisés`
    - Source: `(value): { $label } \| { $securityCode } saved aria-label: { $ariaLabel }, { $securityCode } saved`
    - Suggest: `{ $securityCode } enregistré`
    - Here "saved" means stored, as the visible label shows with "enregistré". "Économisés" means saved as in money, and it doesn't agree with the single code either. Screen-reader users would hear a different and wrong label.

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
| Files | 357 |
| Strings | 17,720 |
| Missing strings | 0 |
| Obsolete strings | 0 |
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
| Typography deviations from this locale's own norm | 7 |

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

_229 strings. These files exist in the locale tree but not in the en-US reference — they are maintained elsewhere. The model review is a comparison against en-US, so it skips them entirely; only the checks that need no reference ran. Nothing reported from these files means nothing was looked for, not that they are clean._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `guillemet` 1101, `straight-double` 31, `curly-double` 2, `curly-single` 1 | **guillemet** |
| apostrophe | `typographic` 5388, `straight` 13 | **typographic** |
| ellipsis | `char` 425 | **char** |
| dash | `em` 45, `en` 9 | **em** |
| nbsp | `total` 4293, `before-punctuation` 1864 | _mixed_ |
| register | `formal` 3040 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (38)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 22 |
| 3 | Degraded language (grammar, spelling, terminology) | 7 |
| 4 | Cosmetic (typography, spacing) | 9 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

- `ai-smart-form-fill-field-fallback-label` — `browser/browser/aiWindow.ftl` — Fallback label “Field” is rendered as the fragment “du champ” (“of the field”).
    - Current: `du champ`
    - Source: `label: Field`
    - Suggest: `Champ`
    - Per the comment, this is a standalone label used when a field has no name. “du champ” is not a label.
- `ai-smart-form-fill-finding-suggestions` — `browser/browser/aiWindow.ftl` — Progress status “Finding suggestions” is rendered as an infinitive action, “Find suggestions”.
    - Current: `Trouver des suggestions`
    - Source: `Finding suggestions`
    - Suggest: `Recherche de suggestions…`
    - This is an in-progress status shown next to a stop button. The French infinitive reads as a command or button label.
- `ai-smart-form-fill-review-description` — `browser/browser/aiWindow.ftl` — The count is placed after “le champ”, so it reads as “field number N” rather than “N field”.
    - Current: `pour le champ { $count }`
    - Source: `{$count ->} [one] We found suggestions for { $count } field. Edit or delete anything that’s not correct. [other] We found suggestions for { $count } fields. Edit or delete anything that’s not correct.`
    - Suggest: `pour { $count } champ`
    - The source gives the number of fields. “le champ 1” names a specific field number instead.
- `ai-smart-form-fill-review-description` — `browser/browser/aiWindow.ftl` — Plural variant reads as “fields number N” instead of “N fields”.
    - Current: `pour les champs { $count }`
    - Source: `{$count ->} [one] We found suggestions for { $count } field. Edit or delete anything that’s not correct. [other] We found suggestions for { $count } fields. Edit or delete anything that’s not correct.`
    - Suggest: `pour { $count } champs`
    - The source gives the number of fields found. The French makes the number an identifier.
- `ai-smart-form-fill-review-heading` — `browser/browser/aiWindow.ftl` — Heading “Review suggestions” (imperative) rendered as “suggestions of review”.
    - Current: `Suggestions de revue`
    - Source: `Review suggestions`
    - Suggest: `Vérifiez les suggestions`
    - The en-US asks the user to review the suggestions. The French noun phrase means “review suggestions” in the sense of suggestions about a review.
- `ai-smart-form-fill-stop-finding-suggestions` — `browser/browser/aiWindow.ftl` — “Stop finding suggestions” is rendered as “No longer find suggestions”.
    - Current: `Ne plus trouver de suggestions`
    - Source: `aria-label: Stop finding suggestions`
    - Suggest: `Arrêter la recherche de suggestions`
    - The button stops the current search. The French suggests turning the feature off for good, or never finding suggestions.
- `urlbar-result-menu-dont-show-flight-status` — `browser/browser/browser.ftl` — “flight status” is rendered as “état de diffusion” (broadcast status).
    - Current: `suggestions d’état de diffusion`
    - Source: `(value): Don’t show flight status suggestions accesskey: n`
    - Suggest: `suggestions d’état des vols`
    - The source refers to airline flight status suggestions. “diffusion” means broadcast.
- `urlbar-result-sports-status-final` — `browser/browser/browser.ftl` — Sports status "Final" (game finished) is rendered as "Finale", which means a championship final match.
    - Current: `Finale`
    - Source: `Final`
    - Suggest: `Terminé`
    - In sports scores, "Final" means the game has ended. In French, "Finale" is the name of the deciding match in a competition, so the status would tell users the wrong thing.
- `urlbar-result-sports-status-live` — `browser/browser/browser.ftl` — "Live" (game in progress) is translated as "Visible".
    - Current: `Visible`
    - Source: `Live`
    - Suggest: `En direct`
    - Here en-US "Live" means a game being played right now. "Visible" means something else entirely. The usual French is "En direct" or "En cours".
- `main-context-menu-bookmark-link-3` — `browser/browser/browserContext.ftl` — The link context menu item for bookmarking the link says it bookmarks “this page”.
    - Current: `Marquer cette page…`
    - Source: `accesskey: B label: Bookmark…`
    - Suggest: `Marquer ce lien…`
    - The string id shows this is the link context menu item that bookmarks the right-clicked link, not the current page. « cette page » names the wrong object.
- `contextual-manager-passwords-delete-all-confirm-button` — `browser/browser/contextual-manager.ftl` — The singular variant says “Tout supprimer” (Delete all), but the source says just “Delete” when there is one password.
    - Current: `[one] Tout supprimer`
    - Source: `{$total ->} [1] Delete [other] Delete all`
    - Suggest: `[one] Supprimer`
    - The en-US deliberately uses “Delete” for one password and “Delete all” for several. The French uses “Delete all” in both cases.
- `policy-Authentication2` — `browser/browser/policies/policies-descriptions.ftl` — The French turns "which HTTP authentication schemes are disabled" into a condition on the websites.
    - Current: `et pour lesquels les schémas d’authentification HTTP sont désactivés`
    - Source: `Configure integrated authentication for websites that support it, and which HTTP authentication schemes are disabled.`
    - Suggest: `et définir les schémas d’authentification HTTP désactivés`
    - In the source, the policy configures two things: integrated authentication, and which HTTP authentication schemes are disabled. The French says it configures authentication for websites "for which the schemes are disabled", which is a different meaning.
- `webconsole-commands-copy-error` — `devtools/shared/webconsole-commands.ftl` — The function name `copy` was translated as « copier », but the developer comment says it must not be translated.
    - Current: `Échec de la commande « copier »`
    - Source: `` `copy` command failed, object can’t be stringified: { $error } ``
    - Suggest: `Échec de la commande « copy »`
    - The developer comment says “copy” is a function name and should not be translated. Users type copy() in the console, so the French name points them to a command that doesn't exist.
- `webconsole-filtered-messages-by-text-tooltip` — `devtools/shared/webconsole.ftl` — "by text filter" is rendered as "par des filtres", which drops "text" and makes the single filter plural.
    - Current: `masqué par des filtres`
    - Source: `{$count ->} [one] { $count } item hidden by text filter [other] { $count } items hidden by text filter`
    - Suggest: `masqué par le filtre textuel`
    - The en-US and the developer comment both say the messages are hidden by the text filter specifically. The French talks about filters in general, so it no longer tells the user which filter is hiding the messages.
- `webconsole-input-selector-top` — `devtools/shared/webconsole.ftl` — "Top", the name of the page's main execution context, is translated as a position ("En haut").
    - Current: `En haut`
    - Source: `Top`
    - Suggest: `Principal`
    - The developer comment says this is the name of the page's main thread of execution in the evaluation context selector. "En haut" means "at the top" (a position), which is the wrong meaning.
- `dom-edit-context-character-bounds-warning` — `dom/dom/dom.ftl` — The do-not-translate event name characterboundsupdate was altered to accountboundsupdate.
    - Current: `accountboundsupdate`
    - Source: `EditContext.updateCharacterBounds() was not called synchronously in characterboundsupdate event listener. IME interface may move around unexpectedly for some users. More information: { $url }`
    - Suggest: `characterboundsupdate`
    - The developer comment says not to translate "characterboundsupdate". The French names an event that doesn't exist, so developers get a misleading message.
- `dom-form-validation-invalid-time` — `dom/dom/form-validation.ftl` — "valid time" is translated as "date valide" instead of "heure valide".
    - Current: `Veuillez saisir une date valide.`
    - Source: `Please enter a valid time.`
    - Suggest: `Veuillez saisir une heure valide.`
    - The en-US asks for a valid time, but the French asks for a valid date. It copies the invalid-date message word for word.
- `pippki-get-pkcs12-password-message` — `security/manager/security/pippki/pippki.ftl` — The prompt is garbled and doesn't say this is the password used to encrypt the certificate backup.
    - Current: `Veuillez saisir le mot de passe portable de sécurité protégeant ce certificat de sécurité et la clé privée :`
    - Source: `Please enter the password that was used to encrypt this certificate backup:`
    - Suggest: `Veuillez saisir le mot de passe utilisé pour chiffrer cette sauvegarde de certificat :`
    - The source asks for the password that was used to encrypt this certificate backup. "mot de passe portable de sécurité" is meaningless, and the private key and "certificat de sécurité" are not in the source.
- `about-sync-log-count` — `toolkit/services/aboutSyncLog.ftl` — "log"/"logs" translated as "entrée(s)" (entries) instead of "journal/journaux", inconsistent with the rest of the file.
    - Current: `[one] { $count } entrée [other] { $count } entrées`
    - Source: `{$count ->} [one] { $count } log [other] { $count } logs`
    - Suggest: `[one] { $count } journal [other] { $count } journaux`
    - The en-US counts logs (files), and the surrounding strings render "logs" as "journaux"; "entrées" means log entries, a different unit.
- `pdfjs-open-attachments-inline` — `toolkit/toolkit/about/aboutSupport.ftl` — "Inline" mistranslated as "dans les messages", adding a message context absent from the source.
    - Current: `Ouvrir les PDF joints dans les messages`
    - Source: `Open PDF Attachments Inline`
    - Suggest: `Ouvrir les pièces jointes PDF de façon intégrée`
    - The source "Open PDF Attachments Inline" refers to opening attachments inline in the viewer, not within messages.
- `download-ui-confirm-offline-title` — `toolkit/toolkit/downloads/downloadUI.ftl` — The singular variant says "le passer hors connexion", which takes the download offline instead of the browser.
    - Current: `Arrêter 1 téléchargement et le passer hors connexion ?`
    - Source: `{$downloadsCount ->} [1] Stop 1 download and go offline? [other] Stop { $downloadsCount } downloads and go offline?`
    - Suggest: `Arrêter 1 téléchargement et passer hors connexion ?`
    - In en-US, "go offline" means the browser goes offline, not the download. The pronoun "le" makes the download the thing going offline, which is wrong and reads badly. The plural variant gets it right with "et passer hors connexion".

### C. Grammar, agreement & spelling

- `smartwindow-onboarding-memories-description` — `browser/browser/aiWindow.ftl` — The indirect object pronoun "leur" is wrongly written "leurs".
    - Current: `Ces souvenirs leurs permettent`
    - Source: `{ -smart-window-brand-name } can learn from chats, browsing, or both to create memories. It uses them to personalize your experience over time.`
    - Suggest: `Ces souvenirs leur permettent`
    - Before a verb, the pronoun "leur" never takes an s.
- `smartwindow-onboarding-title` — `browser/browser/aiWindow.ftl` — The plural pronoun "les" refers to nothing; the source "it" is singular and the phrasing is awkward.
    - Current: `Adaptons-les à vous`
    - Source: `Let’s make it yours`
    - Suggest: `Personnalisons-la à votre image`
    - "Let’s make it yours" uses a singular "it" (the Smart Window or the experience). "Adaptons-les à vous" uses a plural object that refers to nothing and is unidiomatic French.
- `dom-parser-speculation-failed` — `dom/dom/dom.ftl` — The participle construction needs "en" before "utilisant".
    - Current: `a été écrit utilisant document.write()`
    - Source: `An unbalanced tree was written using document.write() causing data from the network to be reparsed. More information: { $url }`
    - Suggest: `a été écrit en utilisant document.write()`
    - "écrit utilisant" is ungrammatical. The participle expressing the means used needs the gerund form, "en utilisant".
- `dom-form-validation-text-too-long` — `dom/dom/form-validation.ftl` — The [one] variant uses the plural "caractères" where French needs the singular.
    - Current: `[one] Veuillez raccourcir ce texte à { $maxLengthText } caractères ou moins`
    - Source: `{$maxLength ->} [one] Please shorten this text to { $maxLengthText } character or less (current length: { $textLength }). [other] Please shorten this text to { $maxLengthText } characters or less (current length: { $tex…`
    - Suggest: `[one] Veuillez raccourcir ce texte à { $maxLengthText } caractère ou moins`
    - The en-US [one] variant says "character" in the singular. In French the [one] category covers 0 and 1, which take the singular.
- `dom-form-validation-text-too-short` — `dom/dom/form-validation.ftl` — The [one] variant uses the plural "caractères" where French needs the singular.
    - Current: `[one] Veuillez utiliser au moins { $minLengthText } caractères`
    - Source: `{$minLength ->} [one] Please use at least { $minLengthText } character (current length: { $textLength }). [other] Please use at least { $minLengthText } characters (current length: { $textLength }).`
    - Suggest: `[one] Veuillez utiliser au moins { $minLengthText } caractère`
    - The en-US [one] variant says "character" in the singular. In French the [one] category covers 0 and 1, which take the singular.
- `about-translations-split-view-close-button` — `toolkit/toolkit/about/aboutTranslations.ftl` — "Fermer { -brand-short-name } traductions" is ungrammatical: it has no article and no preposition.
    - Current: `Fermer { -brand-short-name } traductions`
    - Source: `title: Close { -brand-short-name } translations`
    - Suggest: `Fermer les traductions de { -brand-short-name }`
    - French can't put the brand in front of a noun the way English does. The title needs "les traductions de …".

### D. Terminology, register & consistency

- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — `preferences-etp-level-warning-message` quotes “Résoudre les problèmes du site” but the string it names, `trustpanel-fix-site-issue-button`, reads “Résoudre un problème sur le site”
    - Current: `heading: Attention ! Certains sites peuvent ne pas fonctionner comme prévu. message: Certains sites intègrent des traqueurs dans leurs fonctionnalités ou leur contenu. Quand { -brand-short-name } les bloque, le site sem…`
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `Résoudre un problème sur le site`
    - In the source this string quotes “Fix site issue”, which is exactly the value of `trustpanel-fix-site-issue-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `translations-panel-companion-button` — `browser/browser/translations.ftl` — “split view” is rendered « mode partagé » (shared mode) instead of the locale’s term « vue scindée ».
    - Current: `Traductions instantanées en mode partagé`
    - Source: `aria-label: Instant translations in split view tooltiptext: Instant translations in split view`
    - Suggest: `Traductions instantanées en vue scindée`
    - The developer comment says this button opens the tool beside the page in Split View. Elsewhere in this batch (main-context-menu-open-link-split-view-2) the locale calls Split View « vue scindée ». « mode partagé » means “shared mode”, which names a different idea and doesn't match the feature name.

### E. Typography, punctuation & spacing

- `ai-smart-form-fill-error-description` — `browser/browser/aiWindow.ftl` — `ai-smart-form-fill-error-description` uses a straight apostrophe
    - Current: `Quelque chose s'est mal passé. Pour réessayer, sélectionnez un champ de formulaire puis Remplir à partir des sources.`
    - Source: `Something went wrong. To try again, select a form field and choose Fill from sources.`
    - The tree uses ’ 5388 times against 13 straight.
- `ai-smart-form-fill-error-description` — `browser/browser/aiWindow.ftl` — Straight apostrophe used instead of the typographic one.
    - Current: `s'est`
    - Source: `Something went wrong. To try again, select a form field and choose Fill from sources.`
    - Suggest: `s’est`
    - The locale convention is the typographic apostrophe ’.
- `ai-smart-form-fill-error-try-again-description` — `browser/browser/aiWindow.ftl` — `ai-smart-form-fill-error-try-again-description` uses a straight apostrophe
    - Current: `Quelque chose s'est mal passé. Essayez à nouveau d’ajouter des suggestions.`
    - Source: `Something went wrong. Try adding suggestions again.`
    - The tree uses ’ 5388 times against 13 straight.
- `ai-smart-form-fill-error-try-again-description` — `browser/browser/aiWindow.ftl` — Straight apostrophe used instead of the typographic one.
    - Current: `s'est`
    - Source: `Something went wrong. Try adding suggestions again.`
    - Suggest: `s’est`
    - The locale convention is the typographic apostrophe ’.
- `urlbar-result-aria-group-flight-status` — `browser/browser/browser.ftl` — `urlbar-result-aria-group-flight-status` uses a straight apostrophe
    - Current: `Suggestions d'état de vol`
    - Source: `aria-label: Flight status suggestions`
    - The tree uses ’ 5388 times against 13 straight.
- `urlbar-result-aria-group-flight-status` — `browser/browser/browser.ftl` — Straight apostrophe used instead of the locale's typographic apostrophe.
    - Current: `d'état`
    - Source: `aria-label: Flight status suggestions`
    - Suggest: `d’état`
    - The fr conventions use the typographic apostrophe ’.
- `felt-error-warning-download-attempt-failed-contact-admin` — `browser/browser/enterprise/felt.ftl` — `felt-error-warning-download-attempt-failed-contact-admin` uses a straight apostrophe
    - Current: `La dernière mise à jour n'a pas pu être téléchargée. Si le problème persiste, contactez votre administrateur pour obtenir de l’aide.`
    - The tree uses ’ 5388 times against 13 straight.
- `CSPReportOnlyMetaIgnored` — `dom/chrome/security/csp.properties` — There is a stray space before the comma after <meta>.
    - Current: `élément <meta> , ce`
    - Source: `The report-only Content Security Policy “%1$S” was delivered via a <meta> element, which is disallowed. The policy has been ignored.`
    - Suggest: `élément <meta>, ce`
    - French typography puts no space before a comma.
- `felt-error-warning-download-attempt-failed-contact-admin` — `toolkit/toolkit/enterprise/felt.ftl` — `felt-error-warning-download-attempt-failed-contact-admin` uses a straight apostrophe
    - Current: `La dernière mise à jour n'a pas pu être téléchargée. Si le problème persiste, contactez votre administrateur pour obtenir de l’aide.`
    - The tree uses ’ 5388 times against 13 straight.

---

## 4. Appendix

### Dismissed by hand (3)

- `about-glean-metrics-table-settings-timelines-vertical-line-x-offset` — `toolkit/toolkit/about/aboutGlean.ftl` — pontoon-rejected (2026-11-02): rejected in Pontoon without comment; reason unclear
- `about-networking-ssl-tokens-summary-compression` — `toolkit/toolkit/about/aboutNetworking.ftl` — the message is valid Fluent; the reviewer read the flattened rendering `{$saved ->} [one] …` as if it were the file and reported a stray brace that is not there
- `text-action-copy-clean-link-to-highlight-2` — `toolkit/toolkit/global/textActions.ftl` — pontoon-rejected (2026-11-09): rejected in Pontoon without comment; likely reason (inferred): The suggestion was the same as the original ("C"), so it changed nothing; the finding is about the wording of the label, not this accesskey value.

_One line each in `locales/fr/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (12)

- `GTK2Conflict2` — `dom/chrome/dom/dom.properties` — auto-suggest (2026-11-09, string 8360ea4e): unreliable finding: The quotes delimit code-like attribute values (key="%S"), where straight quotes are plausible and guillemets would be odd.
- `WinConflict2` — `dom/chrome/dom/dom.properties` — auto-suggest (2026-11-09, string b70cb64b): unreliable finding: The quotes delimit code-like attribute values (key="%S"), where straight quotes are plausible and guillemets would be odd.
- `about-logging-preset-vpn-description` — `toolkit/toolkit/about/aboutLogging.ftl` — auto-suggest (2026-11-09, string fbc154d8): unreliable finding: "Log modules" in a preset description can be read as a noun phrase, so « Modules de journalisation » is plausible.
- `about-processes-cpu-almost-idle` — `toolkit/toolkit/about/aboutProcesses.ftl` — auto-suggest (2026-11-09, string d97dc52d): unreliable finding: The finding gives no quote or rationale, and the sibling wording it mentions cannot be checked here; « Temps CPU total » is correct as it stands.
- `fonts-default-serif` — `browser/browser/preferences/fonts.ftl` — auto-suggest (2026-11-09, string bc03c67e): unreliable finding: « Serif » is correct as is; the finding gives no evidence which spelling should prevail.
- `fonts-sans-serif` — `browser/browser/preferences/fonts.ftl` — auto-suggest (2026-11-09, string c8d1069a): unreliable finding: Both « sérif » and « serif » are accepted French spellings; without seeing the sibling lines it cannot be determined which side is the outlier to align.
- `fonts-serif` — `browser/browser/preferences/fonts.ftl` — auto-suggest (2026-11-09, string 0ebde28e): unreliable finding: Both « Sérif » and « Serif » are accepted French spellings; which form the file should settle on cannot be confirmed from here.
- `policy-OverridePostUpdatePage` — `browser/browser/policies/policies-descriptions.ftl` — auto-suggest (2026-11-09, string f756ccb7): unreliable finding: « Nouveautés » is the usual French name for the post-update page; it is unclear the policy text must match the link label.
- `refresh-unused-profile-infobar-message` — `browser/browser/newtab/asrouter.ftl` — auto-suggest (2026-11-09, string a0163a27): unreliable finding: « coup de jeune » already conveys the fresh/like-new idea; the rest is acceptable marketing adaptation.
- `serviceworker-worker-status-running` — `devtools/client/application.ftl` — auto-suggest (2026-11-09, string 5bffb1ab): unreliable finding: « En cours d’exécution » is the correct rendering of Running; any alignment should be done on the other file's terse « Exécution », not here.
- `site-rules-status-heading` — `browser/browser/ipProtection.ftl` — auto-suggest (2026-11-09, string ebbcc306): unreliable finding: « Règle personnalisée » is a plausible, idiomatic heading for a user-set rule; the change is stylistic.
- `tls-key-logging-notice-nav` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-09, string 730bf67e): unreliable finding: « pourrait accéder à » conveys essentially the same possibility as « may see »; the change is stylistic.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/fr/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (1)

- `bookmarks-toolbar` — `browser/browser/browser.ftl` — raised by `accesskey`, withdrawn 2026-09-03

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (110)

- `ai-window-memories-section-v2` — `browser/browser/aiFeatures.ftl` — fixed 2026-11-30
- `smartwindow-onboarding-default-window` — `browser/browser/aiWindow.ftl` — fixed 2026-11-30
- `about-webauthn-logging-warning` — `toolkit/toolkit/about/aboutWebauthn.ftl` — fixed 2026-11-30
- `credit-card-label-with-security-code-3` — `toolkit/toolkit/payments/payments.ftl` — fixed 2026-11-30
- `toolbar-switcher-customizable-label-v2` — `browser/browser/aiWindow.ftl` — fixed 2026-11-16
- `genai-menu-summarize-with-ai` — `browser/browser/genai.ftl` — fixed 2026-11-16
- `newtab-widget-wrexhamafc-view-table` — `browser/browser/newtab/newtab.ftl` — fixed 2026-11-16
- `hnt-card-extensions-header` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-11-16
- `tab-groups-onboarding-session-restore-title-3` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-11-16
- `preferences-ai-controls-sidebar-chatbot-group-3` — `browser/browser/preferences/preferences.ftl` — fixed 2026-11-16
- `sync-engine-settings2` — `browser/browser/preferences/preferences.ftl` — fixed 2026-11-16
- `ConnectionAllowlistRedirectBlocked` — `dom/chrome/security/security.properties` — fixed 2026-11-16
- `ConnectionAllowlistReportOnlyRedirectBlocked` — `dom/chrome/security/security.properties` — fixed 2026-11-16
- `dom-manifest-image-unsupported-purposes` — `dom/dom/manifest.ftl` — fixed 2026-11-16
- `dom-manifest-scope-not-same-origin` — `dom/dom/manifest.ftl` — fixed 2026-11-16
- `dom-manifest-scope-url-invalid` — `dom/dom/manifest.ftl` — fixed 2026-11-16
- `download-ui-confirm-offline-message` — `toolkit/toolkit/downloads/downloadUI.ftl` — fixed 2026-11-16
- `download-ui-confirm-offline-title` — `toolkit/toolkit/downloads/downloadUI.ftl` — fixed 2026-11-16
- `newtab-widget-wrexhamafc-view-matches` — `browser/browser/newtab/newtab.ftl` — fixed 2026-11-09
- `about-debugging-worker-status-running` — `devtools/client/aboutdebugging.ftl` — fixed 2026-11-09
- `extension-classic-oled-name` — `browser/browser/appExtensionFields.ftl` — fixed 2026-11-08
- `contextual-manager-passwords-delete-all-title` — `browser/browser/contextual-manager.ftl` — fixed 2026-11-08
- `sync-engine-payment-methods3` — `browser/browser/preferences/preferences.ftl` — fixed 2026-11-08
- `sync-engine-tabs2` — `browser/browser/preferences/preferences.ftl` — fixed 2026-11-08
- `close-tabs-to-the-start-alt` — `browser/browser/tabContextMenu.ftl` — fixed 2026-11-08
- `move-to-start-alt` — `browser/browser/tabContextMenu.ftl` — fixed 2026-11-08
- `tab-context-close-duplicate-tabs-alt` — `browser/browser/tabContextMenu.ftl` — fixed 2026-11-08
- `SpeechRecognitionLangDefaultedToUserLanguageWarning` — `dom/chrome/dom/dom.properties` — fixed 2026-11-08
- `about-processes-reload-site` — `toolkit/toolkit/about/aboutProcesses.ftl` — fixed 2026-11-08
- `about-processes-site-tab-count` — `toolkit/toolkit/about/aboutProcesses.ftl` — fixed 2026-11-08
- `newtab-custom-widget-crossword-toggle` — `browser/browser/newtab/newtab.ftl` — fixed 2026-11-02
- `urlbar-translations-button-intro` — `browser/browser/translations.ftl` — fixed 2026-11-02
- `PermissionsPolicyInvalidAllowValue` — `dom/chrome/security/security.properties` — fixed 2026-11-02
- `PermissionsPolicyInvalidEmptyAllowValue` — `dom/chrome/security/security.properties` — fixed 2026-11-02
- `about-pdf-feature-organize-description` — `toolkit/toolkit/about/aboutPDF.ftl` — fixed 2026-11-02
- `about-pdf-features-intro` — `toolkit/toolkit/about/aboutPDF.ftl` — fixed 2026-11-02
- `view-source-invalid-input-text` — `toolkit/toolkit/global/viewSource.ftl` — fixed 2026-11-02
- `ipprotection-site-inclusions-callout-description-1` — `browser/browser/ipProtection.ftl` — fixed 2026-10-26
- `genai-prompts-summarize-page` — `browser/browser/genai.ftl` — fixed 2026-10-19
- `SpeechRecognitionBlockedByAIControlsWarning` — `dom/chrome/dom/dom.properties` — fixed 2026-10-19
