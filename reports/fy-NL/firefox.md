# Firefox l10n QA — fy-NL

| | |
|---|---|
| **Generated** | 2026-12-02 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `4e2b4346c9a7` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3cffe8b4bd13` |
| **Previous run** | 2026-11-30 @ `86333dde1d6e` |
| **Mode** | incremental |
| **Strings reviewed this run** | 162 of 17,491 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for fy-NL: [Firefox for Android](android.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (6)

- `ai-smart-form-fill-other-tabs-heading` — `browser/browser/aiWindow.ftl` — The word for 'tabs' is misspelled as 'ljeplêden': the 'b' is missing.
    - Current: `Oare ljeplêden`
    - Source: `Other tabs`
    - Suggest: `Oare ljepblêden`
    - The Frisian word for tab is 'ljepblêd' (plural 'ljepblêden'). It is spelled that way in the sibling strings ai-smart-form-fill-suggested-tabs-heading and ai-smart-form-fill-autocomplete-tabs-count.
- `urlbar-result-sports-status-final` — `browser/browser/browser.ftl` — Game status "Final" (game has ended) is rendered as "Finale", which means the final match of a tournament.
    - Current: `Finale`
    - Source: `Final`
    - Suggest: `Ofrûn`
    - In the sports suggestion UI, "Final" is a game status meaning the game has finished. Frisian "Finale" names a championship final, so users would read it as "this is the final" rather than "this game is over".
- `dom-form-validation-text-too-long` — `dom/dom/form-validation.ftl` — The singular variant leaves out "or less", which the plural variant has.
    - Current: `Koartsje dizze tekst yn oant { $maxLengthText } teken (aktuele`
    - Source: `{$maxLength ->} [one] Please shorten this text to { $maxLengthText } character or less (current length: { $textLength }). [other] Please shorten this text to { $maxLengthText } characters or less (current length: { $tex…`
    - Suggest: `Koartsje dizze tekst yn oant { $maxLengthText } teken of minder (aktuele`
    - en-US says "character or less". The [one] variant omits "of minder", so it asks for exactly that length, which differs from the source and from the [other] variant.
- `dom-form-validation-step-mismatch` — `dom/dom/form-validation.ftl` — "valid" is rendered as "falide", while the sibling validation messages use "jildige".
    - Current: `Selektearje in falide wearde. De twa tichtstbykommende falide weardes`
    - Source: `Please select a valid value. The two nearest valid values are { $lowValue } and { $highValue }.`
    - Suggest: `Selektearje in jildige wearde. De twa tichtstbylizzende jildige weardes`
    - The matching one-value message and all the other form-validation messages translate "valid" as "jildige". "falide" looks like a Dutch calque ("valide") and is out of line with this surface.
- `about-unloads-column-weight` — `browser/browser/aboutUnloads.ftl` — In the tooltip, "first sorted" is translated as "alteast" (at least/always) instead of "earst" (first).
    - Current: `Ljepblêden wurde alteast op dizze wearde sortearre`
    - Source: `(value): Base Weight title: Tabs are first sorted by this value, which derives from some special attributes such as playing a sound, WebRTC, etc.`
    - Suggest: `Ljepblêden wurde earst op dizze wearde sortearre`
    - The en-US says tabs are first sorted by this value. The base weight is the primary sort key, and the secondary weight's tooltip relies on that order. 'alteast' means 'at least/always', so the ordering is lost.
- `nsis-file-error` — `browser/installer/override.ftl` — The instruction for the Retry button no longer names the button, so the user can't tell which button to click.
    - Current: `Probearje it noch in kear opnij, of`
    - Source: `Error opening file for writing:  { $FilePath }  Click Abort to stop the installation, Retry to try again, or Ignore to skip this file.`
    - Suggest: `Opnij probearje om it nochris te probearjen, of`
    - The en-US lists button labels (Abort, Retry, Ignore) and what each does. The translation names Ofbrekke and Negearje, but turns 'Retry' into a plain sentence ('try it once more') with no button label.

### ✅ Fixed since the last run (28)

- `about-logins-import-report-page-title` — `browser/browser/aboutLogins.ftl` — Gearfettend rapport ymportearje → Rapport ymportgearfetting
    - Current: `Gearfettend rapport ymportearje`
    - Source: `Import Summary Report`
    - Suggest: `Rapport ymportgearfetting`
- `about-unloads-column-sortweight` — `browser/browser/aboutUnloads.ftl` — ôflaad → ôflaat
    - Current: `ôflaad`
    - Source: `(value): Secondary Weight title: If available, tabs are sorted by this value after being sorted by the base weight. The value derives from tab’s memory usage and the count of processes.`
    - Suggest: `ôflaat`
- `about-unloads-column-weight` — `browser/browser/aboutUnloads.ftl` — alteart → allearst; ôflaad → ôflaat
    - Current: `alteart`
    - Source: `(value): Base Weight title: Tabs are first sorted by this value, which derives from some special attributes such as playing a sound, WebRTC, etc.`
    - Suggest: `allearst`
- `appmenu-homepage-controlled-message` — `browser/browser/appMenuNotifications.ftl` — The adjective before the plural noun 'finsters' is not inflected.
    - Current: `nij finsters`
    - Source: `An extension, <img data-l10n-name="addon-icon"/> { $addonName }, changed what you see when you open your homepage and new windows.`
    - Suggest: `nije finsters`
    - In Frisian, an attributive adjective before a plural noun takes -e. 'New windows' is therefore 'nije finsters', not 'nij finsters'.
- `keyword-uri-fixup-go-to-button` — `browser/browser/browser.ftl` — Typo: 'mt' instead of the pronoun 'my'.
    - Current: `bring mt nei`
    - Source: `accesskey: Y label: Yes, take me to { $hostName }`
    - Suggest: `bring my nei`
    - The source 'take me to' needs the Frisian object pronoun 'my'. 'mt' is not a word.
- `main-context-menu-open-link-new-private-window-2` — `browser/browser/browserContext.ftl` — 'Priveefinster' is capitalised in the middle of the label.
    - Current: `Iepenje yn nij Priveefinster`
    - Source: `accesskey: P label: Open in New Private Window`
    - Suggest: `Iepenje yn nij priveefinster`
    - Frisian doesn't capitalise common nouns, and the sibling labels use lowercase ('nij finster', 'nij ljepblêd'). The capital P is an error.
- `main-context-menu-pdfjs-save-page2` — `browser/browser/browserContext.ftl` — Singular 'selection' is translated as plural 'Seleksjes'.
    - Current: `Seleksjes bewarje as…`
    - Source: `accesskey: S label: Save selection as…`
    - Suggest: `Seleksje bewarje as…`
    - The en-US says 'Save selection as…', which refers to one selection. The plural 'Seleksjes' means 'selections'. Elsewhere the locale uses the singular 'Seleksje', as in 'Seleksje brûke foar sykjen'.
- `preferences-etp-advanced-settings-group` — `browser/browser/preferences/preferences.ftl` — "wylst it sneupen" is ungrammatical; the clause needs a subject and finite verb.
    - Current: `wylst it sneupen`
    - Source: `description: Sites use trackers to follow you online and show creepy ads. { -brand-short-name } shields you as you browse, blocking most trackers automatically so you’re in control of your digital trail. label: Advanced…`
    - Suggest: `wylst jo sneupe`
    - en-US 'as you browse'; the sibling string preferences-etp-status-header correctly has 'wylst jo sneupe'. 'wylst' is a conjunction requiring a clause, not a nominalised verb.
- `un-refresh-page-explanation` — `browser/installer/custom.ftl` — Typo: 'standetdynstellingen' should be 'standertynstellingen'.
    - Current: `standetdynstellingen`
    - Source: `If you’re having problems with { $BrandShortName }, a refresh can help.  This will restore the default settings and remove add-ons. Start fresh for optimal performance.`
    - Suggest: `standertynstellingen`
    - 'Default settings' is 'standertynstellingen' in Frisian (cf. 'Standert' in option-standard-radio); 'standetd' is a misspelling.
- `un-survey-checkbox-label` — `browser/installer/custom.ftl` — 'deynstallearre' is missing the hyphen used everywhere else in the installer ('de-ynstallearre').
    - Current: `deynstallearre`
    - Source: `Tell Mozilla why you uninstalled { $BrandShortName }`
    - Suggest: `de-ynstallearre`
    - The surrounding installer strings consistently spell the word with a hyphen ('de-ynstallearje', 'de-ynstallearre', 'de-ynstallaasje'), so this form is a spelling inconsistency.
- `mui-untext-uninstalling-subtitle` — `browser/installer/mui.ftl` — The verb 'wurd' doesn't agree with its third-person singular subject; it should be 'wurdt'.
    - Current: `de-ynstallearre wurd.`
    - Source: `Please wait while { $BrandFullNameDA } is being uninstalled.`
    - Suggest: `de-ynstallearre wurdt.`
    - With the singular subject { $BrandFullNameDA }, the passive auxiliary takes the form 'wurdt'. The installing counterpart, mui-text-installing-subtitle, correctly reads 'ynstallearre wurdt'.
- `nsis-create-folder` — `browser/installer/override.ftl` — The common noun 'Map' is wrongly capitalised in the middle of the label.
    - Current: `Meitsje Map:`
    - Source: `Create folder:{   }`
    - Suggest: `Map meitsje:`
    - Frisian does not capitalise common nouns in running text. The suggested word order also matches the sibling 'Fluchkeppeling meitsje:'.
- `nsis-file-error` — `browser/installer/override.ftl` — 'te stoppen' is the Dutch form; the Frisian infinitive of 'stopje' is 'te stopjen'.
    - Current: `om de ynstallaasje te stoppen`
    - Source: `Error opening file for writing:  { $FilePath }  Click Abort to stop the installation, Retry to try again, or Ignore to skip this file.`
    - Suggest: `om de ynstallaasje te stopjen`
    - The Frisian verb is 'stopje', which takes 'te stopjen'. 'stoppen' is Dutch.
- `nsis-remove-folder` — `browser/installer/override.ftl` — 'Remove folder' became the compound noun 'Fuortsmytmap', which names a kind of folder instead of the action of removing one.
    - Current: `Fuortsmytmap:`
    - Source: `Remove folder:{   }`
    - Suggest: `Map fuortsmite:`
    - The en-US is an action label in the installer log ('Remove folder: X'). 'Fuortsmytmap' is a malformed compound that reads like 'remove-folder' as a noun. Sibling strings use verb phrases such as 'Smyt bestân fuort:'.
- `dom-panel-refresh-button-title` — `devtools/client/dom.ftl` — 'Vernieuwen' is the Dutch word, not Frisian.
    - Current: `Vernieuwen`
    - Source: `Refresh`
    - Suggest: `Fernije`
    - The Frisian verb for refresh/renew is 'fernije'. 'Vernieuwen' uses Dutch spelling and morphology.
- `webconsole-evaluation-notification-no-original-variable-mapping` — `devtools/shared/webconsole.ftl` — In a main clause, the finite verb is placed at the end as if it were a subordinate clause.
    - Current: `yn de debugger útskeakele is.`
    - Source: ``Original variables name mapping in the debugger is disabled. Evaluation results might not be accurate. Click the `Show original variables` checkbox in the debugger scopes panel to enable.``
    - Suggest: `yn de debugger is útskeakele.`
    - In a Frisian main clause the finite verb must come in second position ('… is útskeakele'). Verb-final order is only correct in a subordinate clause.
- `webconsole-evaluation-notification-no-original-variable-mapping` — `devtools/shared/webconsole.ftl` — Typo: 'binn' instead of 'binne'.
    - Current: `binn mooglik`
    - Source: ``Original variables name mapping in the debugger is disabled. Evaluation results might not be accurate. Click the `Show original variables` checkbox in the debugger scopes panel to enable.``
    - Suggest: `binne mooglik`
    - The plural form of the verb 'wêze' is 'binne'; 'binn' is a misspelling.
- `webconsole-filter-button-css-inactive-tooltip` — `devtools/shared/webconsole.ftl` — 'te sjen' appears twice, which leaves an ungrammatical ending to the second sentence.
    - Current: `wizige binne fan Javascript út te sjen.`
    - Source: `Stylesheets will be reparsed to check for errors. Refresh the page to also see errors from stylesheets modified from Javascript.`
    - Suggest: `wizige binne fan Javascript út.`
    - The sentence already has 'om ek flaters te sjen', so the 'te sjen' at the end repeats the verb and breaks the sentence.
- `webconsole-input-editor-onboarding` — `devtools/shared/webconsole.ftl` — "Iterate on your code faster" is rendered as "execute your code faster".
    - Current: `Fier jo koade flugger út`
    - Source: `Iterate on your code faster with the new multi-line editor mode. Use <span data-l10n-name="enter-key">{ webconsole-enter-key }</span> to add new lines and <span data-l10n-name="run-shortcut">{ $runShortcut }</span> to r…`
    - Suggest: `Wurkje flugger oan jo koade`
    - The en-US means you can edit and re-run code more quickly with the multi-line editor. "Fier jo koade flugger út" says the code itself runs faster, which is a different meaning.
- `webconsole-reverse-search-results` — `devtools/shared/webconsole.ftl` — English 'of' carried over literally; in Frisian 'of' means 'or', so the counter reads 'X or Y results'.
    - Current: `{ $index } of { $total } resultaten`
    - Source: `{$total ->} [one] { $total } result [other] { $index } of { $total } results`
    - Suggest: `{ $index } fan { $total } resultaten`
    - en-US 'X of Y results' means result X out of Y. Frisian 'of' is the conjunction 'or', and the right preposition is 'fan'.
- `webconsole-stacktrace-async-stack` — `devtools/shared/webconsole.ftl` — 'Async' is misspelled as 'Asyng'.
    - Current: `Asyng:`
    - Source: `(Async: { $cause })`
    - Suggest: `Async:`
    - 'Async' is a technical abbreviation for asynchronous. 'Asyng' is not a Frisian word and not a valid form of the term, so it is very likely a typo.
- `dom-deprecated-mathml-mo-explicit-accent` — `dom/dom/deprecations.ftl` — 'attribuut' is the Dutch spelling; the same string later uses the correct Frisian 'attribút'.
    - Current: `accent-attribuut`
    - Source: `Setting the accent attribute on mo elements is deprecated. Use the “{ $attribute }” attribute on “{ $element }” instead.`
    - Suggest: `accent-attribút`
    - The Frisian spelling is 'attribút', and the second half of the same sentence uses it.
- `about-glean-about-data-list-item-debug-ping-viewer` — `toolkit/toolkit/about/aboutGlean.ftl` — The compound "statistykfisualisaasjes" is split with a hyphen across a line break, so users see "statistyk- fisualisaasjes".
    - Current: `statistyk- fisualisaasjes`
    - Source: `To browse debug tags, see full pings, see a live event stream, or view metric visualizations, please consult the <a data-l10n-name="glean-debug-ping-viewer">{ glean-debug-ping-viewer-brand-name }</a>.`
    - Suggest: `statistykfisualisaasjes`
    - A line break in the message is shown as a space, so the hyphenated compound appears broken in the displayed text.
- `sample-rate` — `toolkit/toolkit/about/aboutSupport.ftl` — "Preferred" is translated as "recommended" (Oanrekommandearre).
    - Current: `Oanrekommandearre samplefrekwinsje`
    - Source: `Preferred Sample Rate`
    - Suggest: `Foarkar-samplefrekwinsje`
    - The en-US label means the device's preferred sample rate, not a recommended one; 'oanrekommandearre' means recommended.
- `error-try-again` — `browser/browser/aboutRobots.ftl` — .label2 left in English while the value is translated
    - Source: `(value): Try Again label2: Please do not press this button again.`
- `smartwindow-nl-retry-group-tabs-message` — `browser/browser/aiWindowContent.ftl` — Dangling hokker ljepblêden at the end
    - Source: `If you still want to group tabs, choose <strong>Retry</strong> and select which ones in the card that opens.`
- `ipprotection-message-default-browser-confirmation` — `browser/browser/ipProtection.ftl` — Typo 'o' makes the sentence ungrammatical; the phrase should be 'ta jo standertbrowser'.
    - Current: `o standertbrowser`
    - Source: `heading: {$additionalLocationsCount ->} [one] You’ve got { $additionalLocationsCount } more VPN location [other] You’ve got { $additionalLocationsCount } more VPN locations message: Thanks for making { -brand-short-name…`
    - Suggest: `ta jo standertbrowser`
    - 'Thanks for making Firefox your default' needs 'ta jo standertbrowser meitsje'. 'o' isn't a word here and is clearly a typo.
- `nsis-file-error` — `browser/installer/override.ftl` — The instruction for the Retry button no longer names the button, so the user can't tell which button to click.
    - Current: `Probearje it noch in kear opnij, of`
    - Source: `Error opening file for writing:  { $FilePath }  Click Abort to stop the installation, Retry to try again, or Ignore to skip this file.`
    - Suggest: `Opnij probearje om it nochris te probearjen, of`
    - The en-US lists button labels (Abort, Retry, Ignore) and what each does. The translation names Ofbrekke and Negearje, but turns 'Retry' into a plain sentence ('try it once more') with no button label.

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
| Text quoting a UI label that no longer matches | 0 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 1 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 1 |

### Completeness

The locale is complete against the en-US source.

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-single` 831, `straight-double` 26, `curly-double` 16 | **curly-single** |
| apostrophe | `typographic` 1580 | **typographic** |
| ellipsis | `char` 417 | **char** |
| dash | `em` 12, `en` 88 | **en** |
| nbsp | `total` 4, `before-punctuation` 2, `space-before-punctuation` 6 | _mixed_ |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (19)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 1 |
| 2 | Wrong content (says something other than the English) | 6 |
| 3 | Degraded language (grammar, spelling, terminology) | 7 |
| 4 | Cosmetic (typography, spacing) | 5 |

### A. Functional, markup, variables & plurals

- `styleeditor-pretty-print-button` — `devtools/client/styleeditor.ftl` — Left in English ("Stylesheet Pretty Print") while both siblings are translated
    - Source: `title: Pretty print style sheet`
- `styleeditor-save-button` — `devtools/client/styleeditor.ftl` — Access key `s` of `styleeditor-save-button` is not present in its label
    - Current: `s`
    - Source: `(value): Save accesskey: S tooltiptext: Save this style sheet to a file`
    - The label is “Bewarje”. An access key not in the label cannot be underlined and is unreachable by keyboard.

### B. Mistranslation, reversed meaning, wrong names & brand

- `about-unloads-column-weight` — `browser/browser/aboutUnloads.ftl` — In the tooltip, "first sorted" is translated as "alteast" (at least/always) instead of "earst" (first).
    - Current: `Ljepblêden wurde alteast op dizze wearde sortearre`
    - Source: `(value): Base Weight title: Tabs are first sorted by this value, which derives from some special attributes such as playing a sound, WebRTC, etc.`
    - Suggest: `Ljepblêden wurde earst op dizze wearde sortearre`
    - The en-US says tabs are first sorted by this value. The base weight is the primary sort key, and the secondary weight's tooltip relies on that order. 'alteast' means 'at least/always', so the ordering is lost.
- `smartwindow-onboarding-memories-description` — `browser/browser/aiWindow.ftl` — The second sentence says the memories make answers more useful, not that they personalize the user's experience.
    - Current: `Se meitsje antwurden yn de rin fan de tiid nuttiger.`
    - Source: `{ -smart-window-brand-name } can learn from chats, browsing, or both to create memories. It uses them to personalize your experience over time.`
    - Suggest: `It brûkt se om jo ûnderfining yn de rin fan de tiid oan te passen.`
    - en-US: 'It uses them to personalize your experience over time.' The Frisian means 'They make answers more useful over time', which drops the personalization and narrows 'your experience' to answers.
- `urlbar-result-sports-status-final` — `browser/browser/browser.ftl` — Game status "Final" (game has ended) is rendered as "Finale", which means the final match of a tournament.
    - Current: `Finale`
    - Source: `Final`
    - Suggest: `Ofrûn`
    - In the sports suggestion UI, "Final" is a game status meaning the game has finished. Frisian "Finale" names a championship final, so users would read it as "this is the final" rather than "this game is over".
- `newtab-privacy-message-streak` — `browser/browser/newtab/newtab.ftl` — "op rige" dropped in the singular variant only
    - Source: `{$count ->} [one] You’ve been protected { $count } day in a row. [other] You’ve been protected { $count } days in a row.`
- `dom-form-validation-text-too-long` — `dom/dom/form-validation.ftl` — The singular variant leaves out "or less", which the plural variant has.
    - Current: `Koartsje dizze tekst yn oant { $maxLengthText } teken (aktuele`
    - Source: `{$maxLength ->} [one] Please shorten this text to { $maxLengthText } character or less (current length: { $textLength }). [other] Please shorten this text to { $maxLengthText } characters or less (current length: { $tex…`
    - Suggest: `Koartsje dizze tekst yn oant { $maxLengthText } teken of minder (aktuele`
    - en-US says "character or less". The [one] variant omits "of minder", so it asks for exactly that length, which differs from the source and from the [other] variant.

### C. Grammar, agreement & spelling

- `ai-smart-form-fill-other-tabs-heading` — `browser/browser/aiWindow.ftl` — The word for 'tabs' is misspelled as 'ljeplêden': the 'b' is missing.
    - Current: `Oare ljeplêden`
    - Source: `Other tabs`
    - Suggest: `Oare ljepblêden`
    - The Frisian word for tab is 'ljepblêd' (plural 'ljepblêden'). It is spelled that way in the sibling strings ai-smart-form-fill-suggested-tabs-heading and ai-smart-form-fill-autocomplete-tabs-count.
- `onboarding-aw-finish-setup-button` — `browser/browser/browser.ftl` — Ynstellen { -brand-short-name } → Ynstellen fan { -brand-short-name }
    - Current: `Ynstellen { -brand-short-name }`
    - Source: `label: Finish setup tooltiptext: Finish setting up { -brand-short-name }`
    - Suggest: `Ynstellen fan { -brand-short-name }`
- `taskbar-tabs-spotlight-subtitle` — `browser/browser/newtab/asrouter.ftl` — The adjective has the wrong ending: 'finster' is a neuter noun, so after 'in' the adjective takes no -e.
    - Current: `in ferienfâldige finster`
    - Source: `One click launches your most used sites in a streamlined window with all of { -brand-short-name }’s protections.`
    - Suggest: `in ferienfâldich finster`
    - In Frisian, 'finster' takes the article 'it', which makes it neuter. When a neuter noun follows the indefinite article 'in', the adjective before it has no -e ending (for example 'in grut finster'). So 'ferienfâldige' should be 'ferienfâldich'.
- `newtab-picture-widget-open-menu-button` — `browser/browser/newtab/newtab.ftl` — Mistranslated/misparsed compound: "Ofbylding fan it dei-menu" means "the day menu's picture" instead of "picture of the day menu"; also missing diacritic on "Ôfbylding".
    - Current: `aria-label: Ofbylding fan it dei-menu iepenje`
    - Source: `aria-label: Open picture of the day menu title: Open picture of the day menu`
    - Suggest: `aria-label: Menu Ôfbylding fan de dei iepenje`
    - Source means the menu of the "picture of the day" widget; the Frisian attaches "menu" to "dei", and the Frisian word is spelled "Ôfbylding".
- `sync-signedin-login-failure` — `browser/browser/preferences/preferences.ftl` — om wer te ferbinen { $email } → om { $email } wer te ferbinen
    - Current: `om wer te ferbinen { $email }`
    - Source: `Please sign in to reconnect { $email }`
    - Suggest: `om { $email } wer te ferbinen`
- `download-ui-confirm-quit-cancel-downloads` — `toolkit/toolkit/downloads/downloadUI.ftl` — Singular verb+noun in the plural branch
    - Source: `{$downloadsCount ->} [1] If you exit now, 1 download will be canceled. Are you sure you want to exit? [other] If you exit now, { $downloadsCount } downloads will be canceled. Are you sure you want to exit?`

### D. Terminology, register & consistency

- `dom-form-validation-step-mismatch` — `dom/dom/form-validation.ftl` — "valid" is rendered as "falide", while the sibling validation messages use "jildige".
    - Current: `Selektearje in falide wearde. De twa tichtstbykommende falide weardes`
    - Source: `Please select a valid value. The two nearest valid values are { $lowValue } and { $highValue }.`
    - Suggest: `Selektearje in jildige wearde. De twa tichtstbylizzende jildige weardes`
    - The matching one-value message and all the other form-validation messages translate "valid" as "jildige". "falide" looks like a Dutch calque ("valide") and is out of line with this surface.

### E. Typography, punctuation & spacing

- `about-logins-import-report-description2` — `browser/browser/aboutLogins.ftl` — pippki-reset-password-confirmation-message · add-exception-invalid-header · monitor-header-content-signed-in · profiler-popup-presets-networking-with-logs-description · perftools-presets-networking-with-logs-description · spotlight-focus-promo-subtitle · firefoxview-tabpickup-description · redirect-warning-with-popup-message · ipprotection-locations-subview-promo.message · ipprotection-message-ba…
    - Source: `Passwords imported to { -brand-short-name }.`
- `main-context-menu-bookmark-page` — `browser/browser/browserContext.ftl` — Added where en-US has none: add-engine-button (both search.ftl and preferences/addEngine.ftl) · quickactions-plugins · main-context-menu-bookmark-page.tooltiptext · main-context-menu-edit-bookmark.tooltiptext.
    - Source: `accesskey: m aria-label: Bookmark Page… tooltiptext: Bookmark page`
- `main-context-menu-bookmark-page-2` — `browser/browser/browserContext.ftl` — Tooltip text has an ellipsis that the source does not have.
    - Current: `tooltiptext: Blêdwizer foar side meitsje…`
    - Source: `aria-label: Bookmark Page… tooltiptext: Bookmark page`
    - Suggest: `tooltiptext: Blêdwizer foar side meitsje`
    - en-US tooltiptext is "Bookmark page" without ellipsis; only the aria-label has one.
- `main-context-menu-edit-bookmark` — `browser/browser/browserContext.ftl` — Added where en-US has none: add-engine-button (both search.ftl and preferences/addEngine.ftl) · quickactions-plugins · main-context-menu-bookmark-page.tooltiptext · main-context-menu-edit-bookmark.tooltiptext.
    - Source: `accesskey: m aria-label: Edit Bookmark… tooltiptext: Edit bookmark`
- `main-context-menu-edit-bookmark-2` — `browser/browser/browserContext.ftl` — Tooltip adds an ellipsis that the source does not have.
    - Current: `tooltiptext: Blêdwizer bewurkje…`
    - Source: `aria-label: Edit Bookmark… tooltiptext: Edit bookmark`
    - Suggest: `tooltiptext: Blêdwizer bewurkje`
    - The en-US tooltiptext is "Edit bookmark" without ellipsis (only the aria-label has one).

---

## 4. Appendix

### Dismissed by hand (34)

- `about-glean-metrics-table-settings-histograms-left-padding` — `toolkit/toolkit/about/aboutGlean.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; reason unclear
- `about-networking-ssl-tokens-restored` — `toolkit/toolkit/about/aboutNetworking.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; likely reason (inferred): The finding was likely wrong: this tree uses "ûnthâld" for "storage" (e.g. "Lokale ûnthâld" for Local Storage), so the original was already acceptable.
- `certificate-viewer-extended-key-usages` — `toolkit/toolkit/about/certviewer.ftl` — pontoon-rejected (2026-11-16): rejected in Pontoon without comment; reason unclear
- `certificate-viewer-key-usages` — `toolkit/toolkit/about/certviewer.ftl` — pontoon-rejected (2026-11-16): rejected in Pontoon without comment; reason unclear
- `changes-inline-stylesheet-label` — `devtools/client/changes.ftl` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; reason unclear
- `data-collection-run-studies` — `browser/browser/preferences/preferences.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; reason unclear
- `decoder-doctor-decode-error-message` — `browser/browser/browser.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `decoder-doctor-decode-warning-message` — `browser/browser/browser.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `dom-slow-addon-script-dialog-checkbox` — `dom/dom/dialogs.ftl` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; likely reason (inferred): The original's 'script' spelling matches the companion dialog message (warn text for the same dialog), which also uses 'script', so the suggestion would have made the dialog inconsistent.
- `dom-slow-addon-script-dialog-message` — `dom/dom/dialogs.ftl` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; likely reason (inferred): The finding's premise is wrong: the related dialog string (the checkbox) uses 'útwreidingsscript', not 'skript', so the original's 'script' is already consistent.
- `expand-sidebar-on-hover` — `browser/browser/sidebar.ftl` — Sidebar — sydbalke vs sidebalke: sidebar-resize-splitter, sidebar-open-tools-from-sidebar, expand-sidebar-on-hover, sidebar-context-menu-unpin-extension (sidebar.ftl); sidebar-customization-callout-callout-button, -dismiss-button, sidebar-callout-survey- (featureCallout.ftl); genai-onboarding-description (genai.ftl); pdfjs-views-manager-sidebar (viewer.ftl)
- `fxa-menu-sync-status-off` — `browser/browser/appmenu.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; likely reason (inferred): The original was probably already fine: the capitalised "Ut" follows the title-case "Off" in the source, and this tree writes capital Ú without its accent elsewhere ("Utwreidingen"), so lowercasing it to "út" wasn't wanted.
- `ipprotection-button-turn-vpn-off-1` — `browser/browser/ipProtection.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; likely reason (inferred): Likely deliberate: strings in this batch consistently leave the accent off a capital first letter (Utskeakelje, Ofbylding, Unbetroubere, Untdek), so adding Ú breaks that pattern.
- `ipprotection-connection-status-blocked-error-description-1` — `browser/browser/ipProtection.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `newtab-picture-header-date` — `browser/browser/newtab/newtab.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; likely reason (inferred): Likely deliberate: strings in this batch consistently leave the accent off a capital first letter (Ofbylding, Utskeakelje, Unbetroubere, Untdek), so adding Ô breaks that pattern.
- `newtab-picture-menu-show-photo2` — `browser/browser/newtab/newtab.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; likely reason (inferred): Likely deliberate: strings in this batch consistently leave the accent off a capital first letter (Ofbylding, Utskeakelje, Unbetroubere, Untdek), so adding Ô breaks that pattern.
- `newtab-picture-show-button2` — `browser/browser/newtab/newtab.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; likely reason (inferred): Likely deliberate: strings in this batch consistently leave the accent off a capital first letter (Ofbylding, Utskeakelje, Unbetroubere, Untdek), so adding Ô breaks that pattern.
- `newtab-privacy-message-promo-monitor-1` — `browser/browser/newtab/newtab.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `newtab-shortcuts-highlight-title` — `browser/browser/newtab/newtab.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; reason unclear
- `onboarding-new-tabs-subtitle` — `browser/browser/newtab/onboarding.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `policy-DisableMacOSUserPolicies` — `browser/browser/policies/policies-descriptions.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `profiles-delete-profile-failed-message` — `toolkit/toolkit/about/aboutProfiles.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `protections-panel-not-found-label` — `browser/browser/protectionsPanel.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; reason unclear
- `protections-vpn-banner-content` — `browser/browser/protections.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; reason unclear
- `restart-required-unsaved-work-answer` — `browser/browser/aboutRestartRequired.ftl` — pontoon-rejected (2026-11-05): rejected in Pontoon without comment; reason unclear
- `sanitize-button-clearing` — `browser/browser/sanitize.ftl` — pontoon-rejected (2026-11-16): rejected in Pontoon without comment; reason unclear
- `sec-error-no-slot-selected` — `toolkit/toolkit/neterror/nsserrors.ftl` — pontoon-rejected (2026-11-16): rejected in Pontoon without comment; reason unclear
- `security-technical-broken-encryption` — `browser/browser/pageInfo.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; likely reason (inferred): Likely deliberate: strings in this batch consistently leave the accent off a capital first letter (Unbetroubere, Utskeakelje, Ofbylding, Untdek), so adding Û breaks that pattern.
- `sidebar-context-menu-unpin-extension` — `browser/browser/sidebar.ftl` — Sidebar — sydbalke vs sidebalke: sidebar-resize-splitter, sidebar-open-tools-from-sidebar, expand-sidebar-on-hover, sidebar-context-menu-unpin-extension (sidebar.ftl); sidebar-customization-callout-callout-button, -dismiss-button, sidebar-callout-survey- (featureCallout.ftl); genai-onboarding-description (genai.ftl); pdfjs-views-manager-sidebar (viewer.ftl)
- `sidebar-open-tools-from-sidebar` — `browser/browser/sidebar.ftl` — Sidebar — sydbalke vs sidebalke: sidebar-resize-splitter, sidebar-open-tools-from-sidebar, expand-sidebar-on-hover, sidebar-context-menu-unpin-extension (sidebar.ftl); sidebar-customization-callout-callout-button, -dismiss-button, sidebar-callout-survey- (featureCallout.ftl); genai-onboarding-description (genai.ftl); pdfjs-views-manager-sidebar (viewer.ftl)
- `sidebar-resize-splitter` — `browser/browser/sidebar.ftl` — Sidebar — sydbalke vs sidebalke: sidebar-resize-splitter, sidebar-open-tools-from-sidebar, expand-sidebar-on-hover, sidebar-context-menu-unpin-extension (sidebar.ftl); sidebar-customization-callout-callout-button, -dismiss-button, sidebar-callout-survey- (featureCallout.ftl); genai-onboarding-description (genai.ftl); pdfjs-views-manager-sidebar (viewer.ftl)
- `spotlight-public-wifi-vpn-body` — `browser/browser/newtab/asrouter.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `storage-tree-labels-local-storage` — `devtools/client/storage.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `warn-disk-space-quit` — `browser/installer/nsisstrings.ftl` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; reason unclear

_One line each in `locales/fy-NL/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (102)

- `PermissionsPolicyUnsupportedFeatureName` — `dom/chrome/security/security.properties` — auto-suggest (2026-11-13, string e4a3977e): unreliable finding: The inconsistency is with another file I can't see, and 'Machtigingenbelied' is a valid compound in itself.
- `about-about-note` — `toolkit/toolkit/about/aboutAbout.ftl` — auto-suggest (2026-11-13, string a2d1b9ac): unreliable finding: 'se wearden nedich hawwe' (they need values) is a loose but acceptable rendering of requiring query strings; the change is stylistic.
- `about-logins-confirm-delete-all-sync-dialog-message` — `browser/browser/aboutLogins.ftl` — auto-suggest (2026-11-30, string 0b304706): unreliable finding: 'smyt it fan { -brand-short-name }' can be read as 'throws it off/from', with 'fan' as a preposition rather than a missing particle. The parallel string can't be checked here, so I can't confirm a defect.
- `about-logins-import-report-error` — `browser/browser/aboutLogins.ftl` — auto-suggest (2026-11-30, string 6f320b6d): unreliable finding: The finding has no readable summary or quote, so no specific defect can be confirmed.
- `about-networking-dns-lookup-button` — `toolkit/toolkit/about/aboutNetworking.ftl` — auto-suggest (2026-11-13, string fda9ad3a): unreliable finding: 'Omsette' (convert) is a plausible rendering of resolving a host name to an address; the alternative is a terminology preference.
- `about-pdf-dropzone-error-generic` — `toolkit/toolkit/about/aboutPDF.ftl` — auto-suggest (2026-11-13, string 29e2aa4c): unreliable finding: 'oplaad' may be used as a noun for 'upload'; an error cannot be confirmed.
- `about-processes-inference-process` — `toolkit/toolkit/about/aboutProcesses.ftl` — auto-suggest (2026-11-13, string 3d31c74c): unreliable finding: 'Konklúzje' is a reasonable translation of 'inference'; keeping the English term would be a style choice.
- `about-reader-font-weight-light` — `toolkit/toolkit/about/aboutReader.ftl` — auto-suggest (2026-11-13, string afe6897f): Frisian 'ljocht' means both bright and not heavy, like Dutch 'licht', so it is correct as a font-weight label.
- `about-reader-load-error` — `toolkit/toolkit/about/aboutReader.ftl` — auto-suggest (2026-11-13, string 6417d230): unreliable finding: The current wording is grammatical in a compact error-message style; the suggestion is a rewording preference.
- `about-telemetry-events-section` — `toolkit/toolkit/about/aboutTelemetry.ftl` — auto-suggest (2026-11-13, string b9fd65a9): unreliable finding: 'Eveneminten' is a plausible rendering of technical events; choosing 'Barrens' is a stylistic preference.
- `about-telemetry-no-search-results-all` — `toolkit/toolkit/about/aboutTelemetry.ftl` — auto-suggest (2026-11-13, string 3d422b07): unreliable finding: 'yn watfoar seksje' can be read as 'in any section'; the finding can't be confirmed as an error.
- `about-webauthn-auth-info-preferred-platform-uv-attempts` — `toolkit/toolkit/about/aboutWebauthn.ftl` — auto-suggest (2026-11-13, string 1410029f): unreliable finding: The source itself is ambiguous about what 'Preferred' modifies, and no specific error is shown.
- `about-webauthn-confirm-deletion-label` — `toolkit/toolkit/about/aboutWebauthn.ftl` — auto-suggest (2026-11-13, string f78abc98): unreliable finding: 'Jo geane fuortsmite:' (gean + infinitive) is natural Frisian for 'you are about to delete'; the suggestion is stylistic.
- `about-webrtc-dropped-frames-label` — `toolkit/toolkit/about/aboutWebrtc.ftl` — auto-suggest (2026-11-13, string 45593bf0): unreliable finding: 'Ferlerne frames' is an acceptable rendering of dropped frames; the claimed collision cannot be verified as a defect here.
- `about-webrtc-ice-restart-count-label` — `toolkit/toolkit/about/aboutWebrtc.ftl` — auto-suggest (2026-11-13, string 4f448a73): unreliable finding: The label is understandable as is; the suggested change is a stylistic rewording.
- `about-webrtc-max-padding-bytes-sec` — `toolkit/toolkit/about/aboutWebrtc.ftl` — auto-suggest (2026-11-13, string e4cdd785): Frisian 'opfolling' derives from 'opfolje' (fill up), i.e. filling/padding like Dutch 'opvulling', not 'succession'.
- `aboutdialog-update-downloading` — `browser/browser/aboutDialog.ftl` — auto-suggest (2026-11-05, string 6e268c55): The translation uses the en dash (–), which is the measured fy-NL house dash (en 95 vs em 26).
- `add-exception-valid-long` — `security/manager/security/certificates/certManager.ftl` — auto-suggest (2026-11-05, string 0a1083c4): The double space between sentences is also present in the en-US source.
- `addon-detail-homepage-label` — `toolkit/toolkit/about/aboutAddons.ftl` — auto-suggest (2026-11-13, string 83a8899b): unreliable finding: Both Startside and Begjinside are used in the tree; nothing shows which one is the established term.
- `autofill-delete-payment-method-os-prompt-windows` — `toolkit/toolkit/formautofill/formAutofill.ftl` — auto-suggest (2026-11-05, string 6c642735): "bewarre betellingsgegevens" is an adequate rendering of "stored payment method information"; no meaning is changed.
- `browser-window-restore-down-button` — `browser/browser/browser.ftl` — auto-suggest (2026-11-30, string a4e16a4d): unreliable finding: The calque is an understandable rendering of 'Restore Down'; replacing it is a rewording/preference, not a confirmed error.
- `cert-error-inadequate-cert-type` — `toolkit/toolkit/neterror/certError.ftl` — auto-suggest (2026-11-13, string e33246ee): unreliable finding: 'net brûkt wurde mei' is regular Frisian subordinate-clause verb order; the finding quotes nothing specific.
- `cert-error-trust-expired-issuer` — `toolkit/toolkit/neterror/certError.ftl` — auto-suggest (2026-11-13, string 37e8a7b1): unreliable finding: 'útjousertifikaat' is a valid compound; the suggestion is a preference.
- `cert-error-trust-untrusted-issuer` — `toolkit/toolkit/neterror/certError.ftl` — auto-suggest (2026-11-13, string b46b36ec): unreliable finding: 'útjousertifikaat' is a valid compound; the suggestion is a preference.
- `certificate-viewer-tab-ca` — `toolkit/toolkit/about/certviewer.ftl` — auto-suggest (2026-11-13, string 2ca6f651): unreliable finding: 'Organisaasjes' is a loose but understandable rendering for the CA tab; changing it is a preference.
- `config-pref-reset-button` — `mobile/android/mobile/android/aboutConfig.ftl` — auto-suggest (2026-11-13, string b40164ed): unreliable finding: 'Werinisjalisearje' is an acceptable rendering of 'Reset'; the suggested change is a preference.
- `console-timer-start` — `mobile/android/mobile/android/geckoViewConsole.ftl` — auto-suggest (2026-11-06, string 26e481e9): For 'starte' the Frisian past participle is 'start', so 'timer start' already means 'timer started'.
- `content-analysis-title` — `toolkit/toolkit/about/aboutSupport.ftl` — auto-suggest (2026-11-06, string c8afba9e): Standard Frisian spelling is 'analyze' (cf. 'analyzearje'), so 'Ynhâldsanalyze' is correct.
- `customize-mode-downloads-button-autohide` — `browser/browser/customizeMode.ftl` — auto-suggest (2026-11-13, string 83092e65): unreliable finding: Elliptical 'wannear leech' is a normal compact UI label form; the rewrite is stylistic.
- `customize-mode-overflow-list-description` — `browser/browser/customizeMode.ftl` — auto-suggest (2026-11-13, string 95ff2d39): unreliable finding: 'hjirnei ta' is valid Frisian for 'to here'; 'hjirhinne' is a stylistic alternative.
- `customkeys-dev-storage` — `browser/browser/customkeys.ftl` — auto-suggest (2026-11-13, string ca9de157): unreliable finding: I can't confirm that 'Unthâld' differs from the existing fy-NL devtools term for Storage; it may be the established term.
- `default-browser-prompt-message-pin` — `browser/browser/defaultBrowserNotification.ftl` — auto-suggest (2026-11-13, string e9afb489): unreliable finding: Frisian compounds often use 'hant-' (e.g. 'hantekening'), so I can't confirm that 'hantberik' is a misspelling.
- `delete-profile-autofill` — `browser/browser/profiles.ftl` — auto-suggest (2026-11-13, string ade01672): unreliable finding: Betelmetoaden is a valid Frisian compound; the claimed other term cannot be verified here.
- `delete-user-cert-impact` — `security/manager/security/certificates/certManager.ftl` — auto-suggest (2026-11-13, string 15833eb6): unreliable finding: Frisian spelling writes initial i-sounds with y (e.g. 'ynformaasje'), so 'ydentifisearjen' is plausibly correct.
- `download-private-browsing-delete2` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-13, string db0c52e1): unreliable finding: 'fan priveefinsters út' is a normal Frisian circumposition (like Dutch 'vanuit'), so the 'út' is not clearly stray.
- `extension-controlled-enable` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-13, string 4306db3f): unreliable finding: The finding only lists string IDs and names no defect, and I see no typography problem in this translation.
- `fp-neterror-offline-intro-2` — `toolkit/toolkit/neterror/netError.ftl` — auto-suggest (2026-11-30, string a57a99fc): unreliable finding: The finding is only a garbled list of unrelated string IDs and states no checkable defect.
- `home-homepage-title` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-13, string 34ef94bb): unreliable finding: The finding gives no evidence of which term the locale mostly uses, and 'Startside' is a valid term.
- `identity-https-only-info-no-upgrade` — `browser/browser/browser.ftl` — auto-suggest (2026-11-30, string 419e98b7): unreliable finding: 'fernije' (renew/upgrade) plausibly conveys 'upgrade' here; the suggested change is stylistic.
- `item-cached-content-with-size` — `browser/browser/sanitize.ftl` — auto-suggest (2026-11-13, string 340d1232): unreliable finding: Tydlik can be read as an adverb modifying buffere (temporarily cached), which is grammatical.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/fy-NL/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (61)

- `addon-confirm-install-some-unsigned-message` — `browser/browser/addonNotifications.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `downloads-files-not-downloaded` — `browser/browser/downloads.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `genai-settings-chat-gemini-links` — `browser/browser/genai.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `genai-shortcuts-selected-warning` — `browser/browser/genai.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `genai-shortcuts-selected-warning-generic` — `browser/browser/genai.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `firefoxview-spotlight-promo-primarybutton` — `browser/browser/newtab/asrouter.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `fxa-menu-message-sync-devices-secondary-text2` — `browser/browser/newtab/asrouter.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `mr2022-onboarding-pin-image-alt` — `browser/browser/newtab/onboarding.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `return-to-amo-addon-title` — `browser/browser/newtab/onboarding.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `places-locked-prompt` — `browser/browser/places.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `security-browsing-protection` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `protections-panel-cross-site-tracking-cookies` — `browser/browser/protectionsPanel.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `safeb-blocked-addon-page-short-desc` — `browser/browser/safebrowsing/blockedSite.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `safeb-blocked-unwanted-page-title` — `browser/browser/safebrowsing/blockedSite.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `screenshots-generic-error-title` — `browser/browser/screenshots.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `tabbrowser-confirm-caretbrowsing-message` — `browser/browser/tabbrowser.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `tabbrowser-empty-private-tab-title` — `browser/browser/tabbrowser.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `about-debugging-setup-intro` — `devtools/client/aboutdebugging.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `css-compatibility-default-message` — `devtools/client/tooltips.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `inactive-css-not-grid-or-flex-container-or-multicol-container` — `devtools/client/tooltips.ftl` — raised by `legacy`, withdrawn 2026-09-03

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (684)

- `about-logins-import-report-page-title` — `browser/browser/aboutLogins.ftl` — fixed 2026-12-02
- `error-try-again` — `browser/browser/aboutRobots.ftl` — fixed 2026-12-02
- `about-unloads-column-sortweight` — `browser/browser/aboutUnloads.ftl` — fixed 2026-12-02
- `about-unloads-column-weight` — `browser/browser/aboutUnloads.ftl` — fixed 2026-12-02
- `smartwindow-nl-retry-group-tabs-message` — `browser/browser/aiWindowContent.ftl` — fixed 2026-12-02
- `appmenu-homepage-controlled-message` — `browser/browser/appMenuNotifications.ftl` — fixed 2026-12-02
- `keyword-uri-fixup-go-to-button` — `browser/browser/browser.ftl` — fixed 2026-12-02
- `main-context-menu-open-link-new-private-window-2` — `browser/browser/browserContext.ftl` — fixed 2026-12-02
- `main-context-menu-pdfjs-save-page2` — `browser/browser/browserContext.ftl` — fixed 2026-12-02
- `ipprotection-message-default-browser-confirmation` — `browser/browser/ipProtection.ftl` — fixed 2026-12-02
- `preferences-etp-advanced-settings-group` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-02
- `un-refresh-page-explanation` — `browser/installer/custom.ftl` — fixed 2026-12-02
- `un-survey-checkbox-label` — `browser/installer/custom.ftl` — fixed 2026-12-02
- `mui-untext-uninstalling-subtitle` — `browser/installer/mui.ftl` — fixed 2026-12-02
- `nsis-create-folder` — `browser/installer/override.ftl` — fixed 2026-12-02
- `nsis-file-error` — `browser/installer/override.ftl` — fixed 2026-12-02
- `nsis-file-error` — `browser/installer/override.ftl` — fixed 2026-12-02
- `nsis-remove-folder` — `browser/installer/override.ftl` — fixed 2026-12-02
- `dom-panel-refresh-button-title` — `devtools/client/dom.ftl` — fixed 2026-12-02
- `webconsole-evaluation-notification-no-original-variable-mapping` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `webconsole-evaluation-notification-no-original-variable-mapping` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `webconsole-filter-button-css-inactive-tooltip` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `webconsole-input-editor-onboarding` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `webconsole-reverse-search-results` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `webconsole-stacktrace-async-stack` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `dom-deprecated-mathml-mo-explicit-accent` — `dom/dom/deprecations.ftl` — fixed 2026-12-02
- `about-glean-about-data-list-item-debug-ping-viewer` — `toolkit/toolkit/about/aboutGlean.ftl` — fixed 2026-12-02
- `sample-rate` — `toolkit/toolkit/about/aboutSupport.ftl` — fixed 2026-12-02
- `redirect-warning-with-popup-message` — `browser/browser/browser.ftl` — fixed 2026-11-23
- `urlbar-searchmode-no-keyword2` — `browser/browser/browser.ftl` — fixed 2026-11-23
- `contextual-manager-passwords-remove-all-message` — `browser/browser/contextual-manager.ftl` — fixed 2026-11-23
- `downloads-unblock-insecure` — `browser/browser/downloads.ftl` — fixed 2026-11-23
- `vertical-tabs-callout-2-subtitle` — `browser/browser/featureCallout.ftl` — fixed 2026-11-23
- `genai-menu-ask-smart-window` — `browser/browser/genai.ftl` — fixed 2026-11-23
- `genai-page-warning` — `browser/browser/genai.ftl` — fixed 2026-11-23
- `genai-prompts-proofread` — `browser/browser/genai.ftl` — fixed 2026-11-23
- `ipprotection-locations-subview-promo` — `browser/browser/ipProtection.ftl` — fixed 2026-11-23
- `ipprotection-message-bandwidth-warning` — `browser/browser/ipProtection.ftl` — fixed 2026-11-23
- `menu-help-share-ideas` — `browser/browser/menubar.ftl` — fixed 2026-11-23
- `migration-list-autofill-label` — `browser/browser/migrationWizard.ftl` — fixed 2026-11-23
