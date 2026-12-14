# Firefox l10n QA — fy-NL

| | |
|---|---|
| **Generated** | 2026-12-14 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `292f03ca723b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `a5f12639758c` |
| **Previous run** | 2026-12-07 @ `a2dc8d6e821d` |
| **Mode** | incremental |
| **Strings reviewed this run** | 374 of 18,236 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for fy-NL: [Firefox for Android](android.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (20)

- `browser-neterror-short-desc-net-reset` — `browser/browser/aboutNetError.ftl` — Translation says the document contains no data instead of saying the connection was reset during loading.
    - Current: `It dokument hat gjin gegevens.`
    - Source: `The connection to the server was reset while the page was loading.`
    - Suggest: `De ferbining mei de server is opnij ynsteld wylst de side laden waard.`
    - The en-US says 'The connection to the server was reset while the page was loading'. The Frisian means 'The document has no data', which is the text of a different error.
- `browser-neterror-short-desc-net-interrupt` — `browser/browser/aboutNetError.ftl` — The clause 'wylst it laden fan de side' has no verb, so the sentence is ungrammatical.
    - Current: `wylst it laden fan de side`
    - Source: `The connection to { $hostAndPort } was interrupted while the page was loading.`
    - Suggest: `wylst de side laden waard`
    - A subordinate clause starting with 'wylst' needs a finite verb. As written, the sentence breaks off.
- `browser-neterror-short-desc-unknown-protocol-found` — `browser/browser/aboutNetError.ftl` — Wrong word order: the verb should come last in this subordinate clause.
    - Current: `of is net tastien yn dizze kontekst`
    - Source: `{ -brand-short-name } doesn’t know how to open this address, because one of the following protocols ({ $protocols }) isn’t associated with any program or is not allowed in this context.`
    - Suggest: `of net tastien is yn dizze kontekst`
    - This part continues the 'omdat' subordinate clause, so the finite verb 'is' should come at the end, matching the earlier 'net assosjearre is'.
- `sidebar-syncedtabs-context-copy-tab-group-links` — `browser/browser/sidebar.ftl` — "in group" is rendered as "nei groep" ("to group"), so the item reads as copying links to the group instead of copying the links that are in the group.
    - Current: `Keppeling nei groep kopiearje`
    - Source: `label: {$linkCount ->} [1] Copy link in group [other] Copy { $linkCount } links in group`
    - Suggest: `Keppeling yn groep kopiearje`
    - The en-US "Copy link in group" / "Copy { $linkCount } links in group" means copying the links that are in the tab group. Frisian "nei" means "to", which makes it "copy link to group". The same wording appears in the plural variants ("keppelingen nei groep kopiearje"), which should also use "yn groep".
- `dom-connection-failure` — `dom/dom/dom.ftl` — Verb 'wurde' (plural/infinitive) does not agree with singular subject 'De ferbining'; past tense needed.
    - Current: `wurde wegere`
    - Source: `The connection was refused when attempting to contact { $url }.`
    - Suggest: `waard wegere`
    - The singular subject 'De ferbining' needs a singular finite verb. The en-US 'was refused' is past tense, so it should be 'waard wegere' (or 'is wegere').
- `SpeculationRulesPrefetchDocumentBytesExceeded` — `dom/chrome/dom/dom.properties` — Plural subject 'ophelaksjes' takes singular verb 'giet'.
    - Current: `(%2$S) giet`
    - Source: `The speculation rules prefetch of “%1$S” was canceled because this page’s prefetches exceed the maximum total size (%2$S).`
    - Suggest: `(%2$S) gean`
    - The subject 'de yn it foar ophelaksjes' is plural (en-US 'prefetches exceed'), so the verb must be plural: 'gean'.
- `SynologyFileStationCompatHackWarning` — `dom/chrome/dom/dom.properties` — The do-not-translate identifier application/x-moz-file was changed to start with a capital letter.
    - Current: `Application/x-moz-file`
    - Source: `Added application/x-moz-file to DataTransfer.types for compatibility with Synology File Station’s browser detection`
    - Suggest: `application/x-moz-file`
    - The developer comment says application/x-moz-file must not be translated. It is a literal MIME type identifier and should stay exactly as written, in lowercase.
- `neterror-short-desc-connection-failure` — `toolkit/toolkit/neterror/netError.ftl` — Plural verb 'wurde' used with singular subject; should be past singular.
    - Current: `wurde wegere`
    - Source: `The connection was refused when attempting to contact { $hostAndPort }.`
    - Suggest: `waard wegere`
    - Subject 'De ferbining' is singular and the source is past tense ('was refused'); 'wurde' is plural/infinitive.
- `neterror-short-desc-is-printing` — `toolkit/toolkit/neterror/netError.ftl` — Infinitive used instead of past participle in passive construction.
    - Current: `kin net wizigje wurde`
    - Source: `The document cannot change while Printing or in Print Preview.`
    - Suggest: `kin net wizige wurde`
    - Passive with 'wurde' requires the past participle 'wizige', not the infinitive 'wizigje'.
- `neterror-short-desc-xfo-blocked` — `toolkit/toolkit/neterror/netError.ftl` — 'in this context' rendered as 'from this context', and the verb is a participle instead of a finite form.
    - Current: `laden fan dizze kontekst opkeard`
    - Source: `This page has an X-Frame-Options policy that prevents it from being loaded in this context.`
    - Suggest: `laden yn dizze kontekst foarkomt`
    - Source says the policy prevents loading 'in this context'; 'fan' means 'from', and 'opkeard' is a past participle where a finite present verb is required.
- `neterror-short-desc-deceptive-blocked` — `toolkit/toolkit/neterror/netError.ftl` — Double space between 'in' and 'misliedende'.
    - Current: `in  misliedende`
    - Source: `This web page at { $hostname } has been reported as a deceptive site and has been blocked based on your security preferences.`
    - Suggest: `in misliedende`
    - Stray extra space visible to users.
- `neterror-short-desc-corrupted-content` — `toolkit/toolkit/neterror/netError.ftl` — 'violation' rendered as 'skansearring' (damage), inconsistent with 'skeining' used for the same phrase elsewhere.
    - Current: `skansearring fan it netwurkprotokol`
    - Source: `The site at { $url } has experienced a network protocol violation that cannot be repaired.`
    - Suggest: `skeining fan it netwurkprotokol`
    - en-US 'network protocol violation' means a breach of the protocol, not damage; neterror-short-desc-network-protocol-error correctly uses 'skeining'.
- `neterror-short-desc-malware-blocked` — `toolkit/toolkit/neterror/netError.ftl` — 'attack site' rendered as 'fertochte side' (suspicious site).
    - Current: `fertochte side`
    - Source: `The site at { $hostname } has been reported as an attack site and has been blocked based on your security preferences.`
    - Suggest: `oanfalswebsite`
    - The source reports the site as an attack site; 'fertochte' means merely suspicious, which weakens the warning.
- `neterror-short-desc-basic-http-auth-disabled` — `toolkit/toolkit/neterror/netError.ftl` — Compound missing linking 's': 'ferbiningynstellingen'.
    - Current: `ferbiningynstellingen`
    - Source: `Someone pretending to be the site could try to steal your info. Your connection settings could also be set up incorrectly.`
    - Suggest: `ferbiningsynstellingen`
    - The neighbouring string uses the correct form 'ferbiningsynstellingen'.
- `about-processes-column-cpu-total-tab2` — `toolkit/toolkit/about/aboutProcesses.ftl` — 'estimated' rendered with the stem 'skat' instead of the participle adjective 'skatte'.
    - Current: `in skat oandiel`
    - Source: `(value): CPU title: % of total CPU capacity across all cores. Tabs that run together show an estimated share.`
    - Suggest: `in skatte oandiel`
    - An attributive 'estimated' requires the participle 'skatte'; 'skat' is the noun/verb stem.
- `about-processes-column-memory-resident-tab2` — `toolkit/toolkit/about/aboutProcesses.ftl` — 'estimated' rendered with the stem 'skat' instead of the participle adjective 'skatte'.
    - Current: `in skat oandiel`
    - Source: `(value): RAM title: Tabs that run together show an estimated share of their memory.`
    - Suggest: `in skatte oandiel`
    - An attributive 'estimated' requires the participle 'skatte'; 'skat' is the noun/verb stem.
- `certificate-viewer-directory-name` — `toolkit/toolkit/about/certviewer.ftl` — 'Directory Name' (an X.500 directory name) is rendered as 'Mapnamme', i.e. a file-system folder name.
    - Current: `Mapnamme`
    - Source: `Directory Name`
    - Suggest: `Directorynamme`
    - The developer comment says this is a name in an X.500 directory, used as an alternative name of the certificate subject. 'Map' means a folder in the file system, so the field label names the wrong concept.
- `notification-disable-when-closed` — `toolkit/toolkit/global/alert.ftl` — 'when Firefox is closed' is rendered as 'as … sletten wurdt' ('when … is being closed'), which describes the moment of closing instead of the period while it is closed.
    - Current: `sletten wurdt`
    - Source: `Don’t notify me when { -brand-short-name } is closed`
    - Suggest: `sletten is`
    - The comment says this option turns off notifications while the browser is closed. The passive 'wurdt' describes the act of closing, not the closed state.
- `memory-heap-field-shallow-size` — `devtools/client/memory.ftl` — Typo: 'sela' should be 'sels' (itself).
    - Current: `De grutte fan it objekt sela`
    - Source: `(value): Shallow Size (Bytes) title: The size of the object itself`
    - Suggest: `De grutte fan it objekt sels`
    - The en-US says 'The size of the object itself'. The Frisian for 'itself' is 'sels', as used in the retained-size tooltip. 'sela' isn't a word.
- `memory-dominator-tree-state-fetching-full` — `devtools/client/memory.ftl` — Noun and verb wrongly joined into 'dominatorberekkenje'.
    - Current: `dominatorberekkenje`
    - Source: `Computing dominator’s retained sizes…`
    - Suggest: `dominator berekkenje`
    - The en-US means 'Computing dominator's retained sizes'. Gluing the noun to the infinitive 'berekkenje' makes a word that doesn't exist and garbles the phrase. It needs to be 'Behâlden gruttes fan dominator berekkenje…'.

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
| Files | 355 |
| Strings | 18,236 |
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
| quotes | `curly-single` 838, `straight-double` 26, `curly-double` 16 | **curly-single** |
| apostrophe | `typographic` 1634 | **typographic** |
| ellipsis | `char` 452 | **char** |
| dash | `em` 14, `en` 90 | **en** |
| nbsp | `total` 4, `before-punctuation` 2, `space-before-punctuation` 6 | _mixed_ |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (58)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 1 |
| 2 | Wrong content (says something other than the English) | 17 |
| 3 | Degraded language (grammar, spelling, terminology) | 30 |
| 4 | Cosmetic (typography, spacing) | 10 |

### A. Functional, markup, variables & plurals

- `styleeditor-pretty-print-button` — `devtools/client/styleeditor.ftl` — Left in English ("Stylesheet Pretty Print") while both siblings are translated
    - Source: `title: Pretty print style sheet`
- `styleeditor-save-button` — `devtools/client/styleeditor.ftl` — Access key `s` of `styleeditor-save-button` is not present in its label
    - Current: `s`
    - Source: `(value): Save accesskey: S tooltiptext: Save this style sheet to a file`
    - The label is “Bewarje”. An access key not in the label cannot be underlined and is unreachable by keyboard.

### B. Mistranslation, reversed meaning, wrong names & brand

- `browser-neterror-short-desc-net-reset` — `browser/browser/aboutNetError.ftl` — Translation says the document contains no data instead of saying the connection was reset during loading.
    - Current: `It dokument hat gjin gegevens.`
    - Source: `The connection to the server was reset while the page was loading.`
    - Suggest: `De ferbining mei de server is opnij ynsteld wylst de side laden waard.`
    - The en-US says 'The connection to the server was reset while the page was loading'. The Frisian means 'The document has no data', which is the text of a different error.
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
- `sidebar-bookmarks-context-menu-delete-bookmark2` — `browser/browser/sidebar.ftl` — Singular 'Delete Bookmark' is translated as plural 'Blêdwizers'.
    - Current: `Blêdwizers fuortsmite`
    - Source: `accesskey: D label: Delete Bookmark`
    - Suggest: `Blêdwizer fuortsmite`
    - The en-US source deletes a single bookmark. The plural form says something different, and the sibling 'Blêdwizer bewurkje…' uses the singular.
- `sidebar-syncedtabs-context-copy-tab-group-links` — `browser/browser/sidebar.ftl` — "in group" is rendered as "nei groep" ("to group"), so the item reads as copying links to the group instead of copying the links that are in the group.
    - Current: `Keppeling nei groep kopiearje`
    - Source: `label: {$linkCount ->} [1] Copy link in group [other] Copy { $linkCount } links in group`
    - Suggest: `Keppeling yn groep kopiearje`
    - The en-US "Copy link in group" / "Copy { $linkCount } links in group" means copying the links that are in the tab group. Frisian "nei" means "to", which makes it "copy link to group". The same wording appears in the plural variants ("keppelingen nei groep kopiearje"), which should also use "yn groep".
- `dom-form-validation-text-too-long` — `dom/dom/form-validation.ftl` — The singular variant leaves out "or less", which the plural variant has.
    - Current: `Koartsje dizze tekst yn oant { $maxLengthText } teken (aktuele`
    - Source: `{$maxLength ->} [one] Please shorten this text to { $maxLengthText } character or less (current length: { $textLength }). [other] Please shorten this text to { $maxLengthText } characters or less (current length: { $tex…`
    - Suggest: `Koartsje dizze tekst yn oant { $maxLengthText } teken of minder (aktuele`
    - en-US says "character or less". The [one] variant omits "of minder", so it asks for exactly that length, which differs from the source and from the [other] variant.
- `about-networking-ssl-tokens-tokens-size` — `toolkit/toolkit/about/aboutNetworking.ftl` — 'Encoded' is translated as 'Fersifere', which means 'encrypted'.
    - Current: `Fersifere:`
    - Source: `(value): { $compressedLength } B ({ $saved }% saved) title: Tokens: { $tokenLength } B. Encoded: { $decompressedLength } → { $compressedLength } B.`
    - Suggest: `Kodearre:`
    - The en-US 'Encoded' refers to token encoding/compression sizes (decompressed → compressed), not encryption; 'fersiferje' means to encrypt.
- `certificate-viewer-directory-name` — `toolkit/toolkit/about/certviewer.ftl` — 'Directory Name' (an X.500 directory name) is rendered as 'Mapnamme', i.e. a file-system folder name.
    - Current: `Mapnamme`
    - Source: `Directory Name`
    - Suggest: `Directorynamme`
    - The developer comment says this is a name in an X.500 directory, used as an alternative name of the certificate subject. 'Map' means a folder in the file system, so the field label names the wrong concept.
- `notification-disable-when-closed` — `toolkit/toolkit/global/alert.ftl` — 'when Firefox is closed' is rendered as 'as … sletten wurdt' ('when … is being closed'), which describes the moment of closing instead of the period while it is closed.
    - Current: `sletten wurdt`
    - Source: `Don’t notify me when { -brand-short-name } is closed`
    - Suggest: `sletten is`
    - The comment says this option turns off notifications while the browser is closed. The passive 'wurdt' describes the act of closing, not the closed state.
- `keyboard-key-return` — `toolkit/toolkit/global/keys.ftl` — The macOS variant says 'Enter', but the key is labelled Return on macOS.
    - Current: `[macos] Enter`
    - Source: `{$sel_1 ->} [macos] Return [other] Enter`
    - Suggest: `[macos] Return`
    - The developer comment says the key is labelled Return on macOS. The macOS variant should name the key as it is labelled.
- `neterror-short-desc-corrupted-content` — `toolkit/toolkit/neterror/netError.ftl` — 'violation' rendered as 'skansearring' (damage), inconsistent with 'skeining' used for the same phrase elsewhere.
    - Current: `skansearring fan it netwurkprotokol`
    - Source: `The site at { $url } has experienced a network protocol violation that cannot be repaired.`
    - Suggest: `skeining fan it netwurkprotokol`
    - en-US 'network protocol violation' means a breach of the protocol, not damage; neterror-short-desc-network-protocol-error correctly uses 'skeining'.
- `neterror-short-desc-malware-blocked` — `toolkit/toolkit/neterror/netError.ftl` — 'attack site' rendered as 'fertochte side' (suspicious site).
    - Current: `fertochte side`
    - Source: `The site at { $hostname } has been reported as an attack site and has been blocked based on your security preferences.`
    - Suggest: `oanfalswebsite`
    - The source reports the site as an attack site; 'fertochte' means merely suspicious, which weakens the warning.
- `neterror-short-desc-xfo-blocked` — `toolkit/toolkit/neterror/netError.ftl` — 'in this context' rendered as 'from this context', and the verb is a participle instead of a finite form.
    - Current: `laden fan dizze kontekst opkeard`
    - Source: `This page has an X-Frame-Options policy that prevents it from being loaded in this context.`
    - Suggest: `laden yn dizze kontekst foarkomt`
    - Source says the policy prevents loading 'in this context'; 'fan' means 'from', and 'opkeard' is a past participle where a finite present verb is required.

### C. Grammar, agreement & spelling

- `browser-neterror-short-desc-net-interrupt` — `browser/browser/aboutNetError.ftl` — The clause 'wylst it laden fan de side' has no verb, so the sentence is ungrammatical.
    - Current: `wylst it laden fan de side`
    - Source: `The connection to { $hostAndPort } was interrupted while the page was loading.`
    - Suggest: `wylst de side laden waard`
    - A subordinate clause starting with 'wylst' needs a finite verb. As written, the sentence breaks off.
- `browser-neterror-short-desc-unknown-protocol-found` — `browser/browser/aboutNetError.ftl` — Wrong word order: the verb should come last in this subordinate clause.
    - Current: `of is net tastien yn dizze kontekst`
    - Source: `{ -brand-short-name } doesn’t know how to open this address, because one of the following protocols ({ $protocols }) isn’t associated with any program or is not allowed in this context.`
    - Suggest: `of net tastien is yn dizze kontekst`
    - This part continues the 'omdat' subordinate clause, so the finite verb 'is' should come at the end, matching the earlier 'net assosjearre is'.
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
- `tabbrowser-manager-current-window-tab-group-collapsed` — `browser/browser/tabbrowser.ftl` — The adjective is inflected before the article-less neuter noun 'finster'.
    - Current: `Aktuele finster`
    - Source: `aria-description: { $tabGroupName } — Collapsed Tab Group label: { $tabGroupName } tooltiptext: { $tabGroupName } — Current window`
    - Suggest: `Aktueel finster`
    - An article-less neuter noun takes the uninflected adjective. The sibling string uses 'Aktueel finster'.
- `animation-inspector-tooltip-duration` — `devtools/client/animation-inspector.ftl` — 'Djoer' (expensive) is used instead of 'Doer' (duration).
    - Current: `Djoer:`
    - Source: `Duration: { $duration }`
    - Suggest: `Doer:`
    - The en-US label is 'Duration'. In Frisian 'djoer' means 'expensive/dear' and 'doer' means duration.
- `debugger-editor-jump-to-generated-location` — `devtools/client/debugger.ftl` — The adjective 'generearre' is wrongly joined to the noun with a hyphen.
    - Current: `generearre-lokaasje`
    - Source: `accesskey: m label: Jump to generated location`
    - Suggest: `generearre lokaasje`
    - 'generated location' is adjective + noun; in Frisian the participle adjective stands separately before the noun, not hyphenated as a compound.
- `debugger-editor-jump-to-original-location` — `devtools/client/debugger.ftl` — The adjective is uninflected and hyphenated to the noun.
    - Current: `orizjineel-lokaasje`
    - Source: `accesskey: m label: Jump to original location`
    - Suggest: `orizjinele lokaasje`
    - 'original location' is adjective + common-gender noun; Frisian requires the inflected attributive form 'orizjinele' written as a separate word.
- `memory-dominator-tree-state-fetching-full` — `devtools/client/memory.ftl` — Noun and verb wrongly joined into 'dominatorberekkenje'.
    - Current: `dominatorberekkenje`
    - Source: `Computing dominator’s retained sizes…`
    - Suggest: `dominator berekkenje`
    - The en-US means 'Computing dominator's retained sizes'. Gluing the noun to the infinitive 'berekkenje' makes a word that doesn't exist and garbles the phrase. It needs to be 'Behâlden gruttes fan dominator berekkenje…'.
- `memory-heap-field-shallow-size` — `devtools/client/memory.ftl` — Typo: 'sela' should be 'sels' (itself).
    - Current: `De grutte fan it objekt sela`
    - Source: `(value): Shallow Size (Bytes) title: The size of the object itself`
    - Suggest: `De grutte fan it objekt sels`
    - The en-US says 'The size of the object itself'. The Frisian for 'itself' is 'sels', as used in the retained-size tooltip. 'sela' isn't a word.
- `network-request-list-start-performance-analysis` — `devtools/client/netmonitor.ftl` — The compound 'Prestaasjanalyse' is missing the final -e of 'prestaasje'.
    - Current: `Prestaasjanalyse starte…`
    - Source: `accesskey: A label: Start Performance Analysis…`
    - Suggest: `Prestaasjeanalyse starte…`
    - The Frisian noun is 'prestaasje', and the locale writes it that way elsewhere ('prestaasjes'). Joined with 'analyse' it should be 'prestaasjeanalyse'. Dropping the -e is a spelling error.
- `SpeculationRulesPrefetchDocumentBytesExceeded` — `dom/chrome/dom/dom.properties` — Plural subject 'ophelaksjes' takes singular verb 'giet'.
    - Current: `(%2$S) giet`
    - Source: `The speculation rules prefetch of “%1$S” was canceled because this page’s prefetches exceed the maximum total size (%2$S).`
    - Suggest: `(%2$S) gean`
    - The subject 'de yn it foar ophelaksjes' is plural (en-US 'prefetches exceed'), so the verb must be plural: 'gean'.
- `a11y-role-highlight` — `dom/dom/accessible.ftl` — The role description for the mark element is rendered as a verb ('markearje') instead of a noun.
    - Current: `markearje`
    - Source: `highlight`
    - Suggest: `markearring`
    - The developer comment says this is a role description for the HTML mark element, which needs a noun like the other role names; 'markearje' is the infinitive 'to mark'.
- `dom-connection-failure` — `dom/dom/dom.ftl` — Verb 'wurde' (plural/infinitive) does not agree with singular subject 'De ferbining'; past tense needed.
    - Current: `wurde wegere`
    - Source: `The connection was refused when attempting to contact { $url }.`
    - Suggest: `waard wegere`
    - The singular subject 'De ferbining' needs a singular finite verb. The en-US 'was refused' is past tense, so it should be 'waard wegere' (or 'is wegere').
- `about-processes-column-cpu-total-tab2` — `toolkit/toolkit/about/aboutProcesses.ftl` — 'estimated' rendered with the stem 'skat' instead of the participle adjective 'skatte'.
    - Current: `in skat oandiel`
    - Source: `(value): CPU title: % of total CPU capacity across all cores. Tabs that run together show an estimated share.`
    - Suggest: `in skatte oandiel`
    - An attributive 'estimated' requires the participle 'skatte'; 'skat' is the noun/verb stem.
- `about-processes-column-memory-resident-tab2` — `toolkit/toolkit/about/aboutProcesses.ftl` — 'estimated' rendered with the stem 'skat' instead of the participle adjective 'skatte'.
    - Current: `in skat oandiel`
    - Source: `(value): RAM title: Tabs that run together show an estimated share of their memory.`
    - Suggest: `in skatte oandiel`
    - An attributive 'estimated' requires the participle 'skatte'; 'skat' is the noun/verb stem.
- `download-ui-confirm-quit-cancel-downloads` — `toolkit/toolkit/downloads/downloadUI.ftl` — Singular verb+noun in the plural branch
    - Source: `{$downloadsCount ->} [1] If you exit now, 1 download will be canceled. Are you sure you want to exit? [other] If you exit now, { $downloadsCount } downloads will be canceled. Are you sure you want to exit?`
- `keyboard-key-end` — `toolkit/toolkit/global/keys.ftl` — The End key label uses the Dutch word 'Eind' instead of the Frisian 'Ein'.
    - Current: `Eind`
    - Source: `End`
    - Suggest: `Ein`
    - The Frisian word for 'end' is 'ein'. 'Eind' is Dutch.
- `keyboard-key-right` — `toolkit/toolkit/global/keys.ftl` — The Right Arrow label wrongly capitalises 'Rjochts' in the middle of the phrase.
    - Current: `Pylkje Rjochts`
    - Source: `Right Arrow`
    - Suggest: `Pylkje rjochts`
    - Frisian doesn't capitalise direction words mid-phrase. The matching labels 'Pylkje omheech' and 'Pylkje omleech' use lowercase.
- `neterror-short-desc-basic-http-auth-disabled` — `toolkit/toolkit/neterror/netError.ftl` — Compound missing linking 's': 'ferbiningynstellingen'.
    - Current: `ferbiningynstellingen`
    - Source: `Someone pretending to be the site could try to steal your info. Your connection settings could also be set up incorrectly.`
    - Suggest: `ferbiningsynstellingen`
    - The neighbouring string uses the correct form 'ferbiningsynstellingen'.
- `neterror-short-desc-connection-failure` — `toolkit/toolkit/neterror/netError.ftl` — Plural verb 'wurde' used with singular subject; should be past singular.
    - Current: `wurde wegere`
    - Source: `The connection was refused when attempting to contact { $hostAndPort }.`
    - Suggest: `waard wegere`
    - Subject 'De ferbining' is singular and the source is past tense ('was refused'); 'wurde' is plural/infinitive.
- `neterror-short-desc-is-printing` — `toolkit/toolkit/neterror/netError.ftl` — Infinitive used instead of past participle in passive construction.
    - Current: `kin net wizigje wurde`
    - Source: `The document cannot change while Printing or in Print Preview.`
    - Suggest: `kin net wizige wurde`
    - Passive with 'wurde' requires the past participle 'wizige', not the infinitive 'wizigje'.

### D. Terminology, register & consistency

- `debugger-editor-disable-breakpoints-on-line` — `devtools/client/debugger.ftl` — English term 'Breakpoints' left untranslated while the surface consistently uses 'Brekpunt'.
    - Current: `Breakpoints op rigel útskeakelje`
    - Source: `accesskey: K label: Disable breakpoints on line`
    - Suggest: `Brekpunten op rigel útskeakelje`
    - Sibling strings render 'breakpoint' as 'Brekpunt' (e.g. 'Brekpunt útskeakelje'); the English word here is inconsistent.
- `debugger-editor-enable-breakpoints-on-line` — `devtools/client/debugger.ftl` — English term 'Breakpoints' left untranslated while the surface consistently uses 'Brekpunt'.
    - Current: `Breakpoints op rigel ynskeakelje`
    - Source: `accesskey: o label: Enable breakpoints on line`
    - Suggest: `Brekpunten op rigel ynskeakelje`
    - Sibling strings render 'breakpoint' as 'Brekpunt' (e.g. 'Brekpunt ynskeakelje'); the English word here is inconsistent.
- `debugger-editor-remove-breakpoints-on-line` — `devtools/client/debugger.ftl` — English term 'Breakpoints' left untranslated while the surface consistently uses 'Brekpunt'.
    - Current: `Breakpoints op rigel fuortsmite`
    - Source: `accesskey: X label: Remove breakpoints on line`
    - Suggest: `Brekpunten op rigel fuortsmite`
    - Sibling strings render 'breakpoint' as 'Brekpunt' (e.g. 'Brekpunt tafoegje', 'Brekpunt fuortsmite'); the English word here is inconsistent in the same context menu.
- `markup-context-menu-break-on-node-removal` — `devtools/client/inspector.ftl` — 'Node' is used here, but the same menu translates it as 'noade' everywhere else.
    - Current: `Nodefuortsmiten`
    - Source: `label: Node Removal`
    - Suggest: `Noadefuortsmiten`
    - In the same context menu, 'Delete Node' is 'Noade fuortsmite' and 'Screenshot Node' is 'Skermôfbylding fan noade meitsje'. 'Node' is the English spelling, not the Frisian term, so it is wrong and out of line with the rest of the menu.
- `SynologyFileStationCompatHackWarning` — `dom/chrome/dom/dom.properties` — The do-not-translate identifier application/x-moz-file was changed to start with a capital letter.
    - Current: `Application/x-moz-file`
    - Source: `Added application/x-moz-file to DataTransfer.types for compatibility with Synology File Station’s browser detection`
    - Suggest: `application/x-moz-file`
    - The developer comment says application/x-moz-file must not be translated. It is a literal MIME type identifier and should stay exactly as written, in lowercase.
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
- `tabbrowser-manager-current-window-tab-group-collapsed` — `browser/browser/tabbrowser.ftl` — An em dash is used where the locale's house dash is the en dash.
    - Current: `{ $tabGroupName } — Ynklapte ljepblêdgroep`
    - Source: `aria-description: { $tabGroupName } — Collapsed Tab Group label: { $tabGroupName } tooltiptext: { $tabGroupName } — Current window`
    - Suggest: `{ $tabGroupName } – Ynklapte ljepblêdgroep`
    - The fy-NL convention is the en dash, and the sibling expanded-group string uses '–'. The tooltiptext has the same em dash.
- `animation-inspector-css-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used where the locale's en dash belongs.
    - Current: `{ $name } - CSS-animaasje`
    - Source: `{ $name } — CSS Animation`
    - Suggest: `{ $name } – CSS-animaasje`
    - The source uses a dash as a separator. The fy-NL house dash is the en dash, not a hyphen.
- `animation-inspector-css-transition-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used where the locale's en dash belongs.
    - Current: `{ $name } - CSS-oergong`
    - Source: `{ $name } — CSS Transition`
    - Suggest: `{ $name } – CSS-oergong`
    - The source uses a dash as a separator. The fy-NL house dash is the en dash, not a hyphen.
- `animation-inspector-script-animation-name` — `devtools/client/animation-inspector.ftl` — A hyphen is used where the locale's en dash belongs.
    - Current: `{ $name } - Scriptanimaasje`
    - Source: `{ $name } — Script Animation`
    - Suggest: `{ $name } – Scriptanimaasje`
    - The source uses a dash as a separator. The fy-NL house dash is the en dash, not a hyphen.
- `neterror-short-desc-deceptive-blocked` — `toolkit/toolkit/neterror/netError.ftl` — Double space between 'in' and 'misliedende'.
    - Current: `in  misliedende`
    - Source: `This web page at { $hostname } has been reported as a deceptive site and has been blocked based on your security preferences.`
    - Suggest: `in misliedende`
    - Stray extra space visible to users.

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
