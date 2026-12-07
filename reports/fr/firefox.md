# Firefox l10n QA — fr

| | |
|---|---|
| **Generated** | 2026-12-07 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `a2dc8d6e821d` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `1bf4d2ca5683` |
| **Previous run** | 2026-12-02 @ `4e2b4346c9a7` |
| **Mode** | incremental |
| **Strings reviewed this run** | 474 of 18,152 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for fr: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (44)

- `about-webauthn-auth-info-uv-count-since-last-pin-entry` — `toolkit/toolkit/about/aboutWebauthn.ftl` — `about-webauthn-auth-info-uv-count-since-last-pin-entry` uses a straight apostrophe
    - Current: `Nombre de vérifications de l'utilisateur depuis la dernière entrée du code PIN`
    - Source: `User verification count since last PIN entry`
    - The tree uses ’ 5493 times against 11 straight.
- `newtab-wallpaper-firefox-seasonal-summer-light` — `browser/browser/newtab/newtab.ftl` — The mascot's name "Kit" is translated as "Trousse".
    - Current: `Trousse flottant`
    - Source: `Kit floating on an inner tube in a pool during the day, wearing sunglasses`
    - Suggest: `Kit flottant`
    - Kit is the name of the Firefox mascot and must stay as is. The new-year strings keep "Kit" untranslated.
- `newtab-wallpaper-firefox-seasonal-summer-light` — `browser/browser/newtab/newtab.ftl` — "pool" is translated as "étang" (pond), with the wrong gender "une étang".
    - Current: `à l’eau dans une étang`
    - Source: `Kit floating on an inner tube in a pool during the day, wearing sunglasses`
    - Suggest: `dans une piscine`
    - The source says a pool, not a pond. Also, "étang" is masculine.
- `newtab-wallpaper-firefox-seasonal-summer-dark` — `browser/browser/newtab/newtab.ftl` — The mascot's name "Kit" is translated as "Trousse".
    - Current: `Trousse flottant`
    - Source: `Kit floating on an inner tube in a pool at night, wearing sunglasses`
    - Suggest: `Kit flottant`
    - Kit is the name of the Firefox mascot and must stay as is.
- `newtab-wallpaper-firefox-seasonal-summer-dark` — `browser/browser/newtab/newtab.ftl` — "inner tube" is translated as "chambre à coucher" (bedroom), and "pool" as "mare" (puddle).
    - Current: `sur une chambre à coucher dans une mare`
    - Source: `Kit floating on an inner tube in a pool at night, wearing sunglasses`
    - Suggest: `sur une bouée dans une piscine`
    - "Chambre" here is the wrong sense of "chambre à air", so the text says a bedroom. The source also says a pool, not a puddle.
- `newtab-wallpaper-firefox-seasonal-new-year-light` — `browser/browser/newtab/newtab.ftl` — "Artifice" is wrongly capitalised.
    - Current: `feu d’Artifice`
    - Source: `Kit blowing a party horn as fireworks go off over a city skyline in a bright sky`
    - Suggest: `feu d’artifice`
    - The common noun "feu d’artifice" takes no capital letter.
- `newtab-wallpaper-firefox-seasonal-new-year-light` — `browser/browser/newtab/newtab.ftl` — "party horn" is translated as "klaxon" (car horn).
    - Current: `sonnant d’un klaxon`
    - Source: `Kit blowing a party horn as fireworks go off over a city skyline in a bright sky`
    - Suggest: `soufflant dans une langue de belle-mère`
    - A party horn is a blowout or noisemaker ("langue de belle-mère" or "sifflet de fête"), not a car horn.
- `newtab-wallpaper-firefox-seasonal-new-year-dark` — `browser/browser/newtab/newtab.ftl` — "Artifice" is wrongly capitalised.
    - Current: `feux d’Artifice`
    - Source: `Kit blowing a party horn as fireworks light up a night sky over a city skyline`
    - Suggest: `feux d’artifice`
    - The common noun takes no capital letter.
- `newtab-wallpaper-firefox-seasonal-new-year-dark` — `browser/browser/newtab/newtab.ftl` — "pendant la fête" is added, which also makes the sentence repeat "pendant", and "party horn" becomes "klaxon".
    - Current: `sonnant d’un klaxon pendant la fête pendant que`
    - Source: `Kit blowing a party horn as fireworks light up a night sky over a city skyline`
    - Suggest: `soufflant dans une langue de belle-mère pendant que`
    - "Party" describes the horn in the source, not a separate event. The result is clumsy ("pendant… pendant que") and uses the wrong object.
- `newtab-wallpaper-firefox-seasonal-winter-light` — `browser/browser/newtab/newtab.ftl` — The mascot's name "Kit" is translated as "Trousse".
    - Current: `Trousse dans un bonnet`
    - Source: `Kit in a knit hat, looking at a fox-shaped snowman in the snow during the day`
    - Suggest: `Kit avec un bonnet`
    - Kit is the name of the Firefox mascot and must stay as is.
- `newtab-wallpaper-firefox-seasonal-winter-dark` — `browser/browser/newtab/newtab.ftl` — The mascot's name "Kit" is translated as "Trousse".
    - Current: `Trousse avec un bonnet`
    - Source: `Kit in a knit hat, looking at a fox-shaped snowman in the snow at night`
    - Suggest: `Kit avec un bonnet`
    - Kit is the name of the Firefox mascot and must stay as is.
- `newtab-seasonal-wallpaper-callout-winter-header` — `browser/browser/newtab/newtab.ftl` — "cozy season" is rendered as "saison agréable", which loses the meaning of the cold, stay-at-home months.
    - Current: `la saison agréable`
    - Source: `New wallpapers for cozy season`
    - Suggest: `la saison douillette`
    - The developer comment says the phrase means the cold months spent warm at home. "Saison agréable" just means "pleasant season" and could suggest summer.
- `containers-delete-alert-history-checkbox` — `browser/browser/preferences/preferences.ftl` — The singular form renders the count as a page number ("page 1") instead of a count of pages ("1 page").
    - Current: `(page { $pageCount })`
    - Source: `{$pageCount ->} [one] Also delete browsing history from this container ({ $pageCount } page) [other] Also delete browsing history from this container ({ $pageCount } pages)`
    - Suggest: `({ $pageCount } page)`
    - The en-US "({ $pageCount } page)" gives the number of pages visited. "page 1" in French reads as page number one, not "one page". The plural form already uses the correct order: "({ $pageCount } pages)".
- `a11y-role-tab` — `dom/dom/accessible.ftl` — Tab button role is translated as "tabulation" (Tab key) instead of "onglet".
    - Current: `tabulation`
    - Source: `tab`
    - Suggest: `onglet`
    - The developer comment says this is the role description for a tab button, which is "onglet" in French. "Tabulation" means the Tab key or tab stop.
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
- `preferences-doh-heuristic-nrpt` — `browser/browser/preferences/preferences.ftl` — "Policy" is missing from the name of the Windows Name Resolution Policy Table.
    - Current: `règles de table de résolution de noms`
    - Source: `Your system has Name Resolution Policy Table rules.`
    - Suggest: `règles de la table de stratégie de résolution de noms`
    - The comment says this is the Windows Name Resolution Policy Table, which Microsoft calls « table de stratégie de résolution de noms » in French. Leaving out "stratégie" names the wrong thing.
- `a11y-role-marquee` — `dom/dom/accessible.ftl` — Spelling error: "rectancle" instead of "rectangle".
    - Current: `rectancle de sélection`
    - Source: `marquee`
    - Suggest: `rectangle de sélection`
    - "Rectancle" is not a French word; the correct spelling is "rectangle".
- `about-networking-ssl-tokens-tokens-size` — `toolkit/toolkit/about/aboutNetworking.ftl` — The byte unit "B" is rendered as "G" in the value instead of "o" (octets).
    - Current: `{ $compressedLength } G`
    - Source: `(value): { $compressedLength } B ({ $saved }% saved) title: Tokens: { $tokenLength } B. Encoded: { $decompressedLength } → { $compressedLength } B.`
    - Suggest: `{ $compressedLength } o`
    - The source unit is bytes (B), and the title attribute of the same message correctly uses "o". "G" suggests gigabytes and gives the wrong unit.
- `about-networking-ssl-tokens-protocol-none` — `toolkit/toolkit/about/aboutNetworking.ftl` — Agreement error: "Aucune" is feminine, but it refers to "protocole", which is masculine.
    - Current: `Aucune`
    - Source: `None`
    - Suggest: `Aucun`
    - This value appears in the Protocol (Protocole, masculine) column. The "Inconnu" entry in the same column correctly uses the masculine.
- `about-networking-ssl-tokens-cert-size` — `toolkit/toolkit/about/aboutNetworking.ftl` — Byte unit "B" rendered as "G" instead of "o" (octets).
    - Current: `{ $size } G`
    - Source: `{ $size } B`
    - Suggest: `{ $size } o`
    - The value is in bytes; French uses "o" (the locale uses "Ko" elsewhere). "G" suggests giga.
- `about-networking-ssl-tokens-summary-compression-sizes` — `toolkit/toolkit/about/aboutNetworking.ftl` — Byte unit "B" rendered as "G" instead of "o".
    - Current: `{ $compressedLength } G`
    - Source: `{ $decompressedLength } → { $compressedLength } B`
    - Suggest: `{ $compressedLength } o`
    - Sizes are in bytes per the comment; French unit is "o".
- `about-networking-ssl-tokens-summary-certs-stored` — `toolkit/toolkit/about/aboutNetworking.ftl` — "stored" mistranslated as "de données" and bytes unit rendered as nonsensical "Obs".
    - Current: `{ $count } de données ({ $bytes } Obs)`
    - Source: `{ $count } stored ({ $bytes } B)`
    - Suggest: `{ $count } stockés ({ $bytes } o)`
    - Source means N certificates stored, taking X bytes; French says "N of data" with an invalid unit.
- `about-networking-ssl-tokens-summary-certs-references` — `toolkit/toolkit/about/aboutNetworking.ftl` — Singular variant puts the number after the noun, reading as "Reference No. 1" instead of "1 reference".
    - Current: `Référence { $references }`
    - Source: `{$references ->} [one] { $references } reference [other] { $references } references`
    - Suggest: `{ $references } référence`
    - Source is a count ("1 reference"), consistent with the plural variant; the French order changes the meaning to an index.
- `about-networking-ssl-tokens-capacity-protocol-details` — `toolkit/toolkit/about/aboutNetworking.ftl` — Byte unit rendered as "G" instead of "o".
    - Current: `{ $bytes } G`
    - Source: `title: Unexpired { $protocol } tokens: { $count }, { $bytes } B ({ $percent }% of capacity)`
    - Suggest: `{ $bytes } o`
    - Value is in bytes; French unit is "o".
- `about-networking-ssl-tokens-capacity-certs-details` — `toolkit/toolkit/about/aboutNetworking.ftl` — Byte unit rendered as "Go" (gigabytes) instead of "o".
    - Current: `{ $bytes } Go`
    - Source: `title: Certs: { $count }, { $bytes } B ({ $percent }% of capacity)`
    - Suggest: `{ $bytes } o`
    - Value is in bytes; "Go" means gigaoctets and overstates the size a billion times.
- `about-networking-ssl-tokens-capacity-other-details` — `toolkit/toolkit/about/aboutNetworking.ftl` — English byte unit "B" left instead of French "o".
    - Current: `{ $bytes } B`
    - Source: `title: Other unexpired tokens: { $count }, { $bytes } B ({ $percent }% of capacity)`
    - Suggest: `{ $bytes } o`
    - The locale uses octet units ("Ko") in the same file; "B" is the English abbreviation.
- `about-networking-ssl-tokens-capacity-expired-details` — `toolkit/toolkit/about/aboutNetworking.ftl` — English byte unit "B" left instead of French "o".
    - Current: `{ $bytes } B`
    - Source: `title: Expired tokens: { $count }, { $bytes } B ({ $percent }% of capacity)`
    - Suggest: `{ $bytes } o`
    - The locale uses octet units ("Ko") in the same file; "B" is the English abbreviation.
- `about-webauthn-auth-info-attestation-formats` — `toolkit/toolkit/about/aboutWebauthn.ftl` — "Attestation" mistranslated as "authentification".
    - Current: `Formats d’authentification`
    - Source: `Attestation formats`
    - Suggest: `Formats d’attestation`
    - WebAuthn attestation is a distinct concept from authentication.
- `about-webauthn-auth-info-uv-count-since-last-pin-entry` — `toolkit/toolkit/about/aboutWebauthn.ftl` — Straight apostrophe instead of typographic apostrophe.
    - Current: `l'utilisateur`
    - Source: `User verification count since last PIN entry`
    - Suggest: `l’utilisateur`
    - Locale convention is the typographic apostrophe ’.
- `certificate-viewer-registered-id` — `toolkit/toolkit/about/certviewer.ftl` — "Registered ID" (an OID) mistranslated as a registered identity document.
    - Current: `pièce d’identité enregistrée`
    - Source: `Registered ID`
    - Suggest: `Identifiant enregistré`
    - Comment says it is a registered object identifier; "pièce d’identité" means an ID card/document.
- `notification-settings-with-brand` — `toolkit/toolkit/global/alert.ftl` — English word order kept: brand name placed before the French noun phrase.
    - Current: `{ -brand-short-name } paramètres de notification`
    - Source: `{ -brand-short-name } notification settings`
    - Suggest: `Paramètres de notification de { -brand-short-name }`
    - French requires the complement after the noun; the current text is ungrammatical.
- `experimental-features-copy-clean-link-description` — `toolkit/toolkit/firefoxlabs/features.ftl` — The French says the feature becomes "the default link" instead of the default copy option.
    - Current: `le lien par défaut`
    - Source: `Automatically scrub clutter and trackers from your links as you copy them, making the Copy Clean Link feature the default copy.`
    - Suggest: `l’option de copie par défaut`
    - The en-US says "making the Copy Clean Link feature the default copy". The French turns this into the feature becoming the default link, which makes no sense.
- `experimental-features-copy-clean-link` — `toolkit/toolkit/firefoxlabs/features.ftl` — The feature name in the label does not match the name used in its description, and the word order is awkward.
    - Current: `« Copier en mode propre le lien »`
    - Source: `label: Set ‘Copy Clean Link’ as the default copy option`
    - Suggest: `« Copier et nettoyer »`
    - The same feature, Copy Clean Link, is called « Copier en mode propre le lien » in the label and « Copier et nettoyer » in the description. The label's word order is unnatural French. The name should match the actual menu label.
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
- `keyboard-key-up` — `toolkit/toolkit/global/keys.ftl` — "Up Arrow" is rendered as "Haut", while the left and right keys keep "Flèche".
    - Current: `Haut`
    - Source: `Up Arrow`
    - Suggest: `Flèche haut`
    - The arrow keys should be named the same way. The left and right keys are "Flèche gauche" and "Flèche droite", but this key drops "Flèche".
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
- `markup-context-menu-use-in-console` — `devtools/client/inspector.ftl` — "Use in Console" is translated as "Open in Console", which names a different action.
    - Current: `Ouvrir dans la console`
    - Source: `accesskey: U label: Use in Console`
    - Suggest: `Utiliser dans la console`
    - The en-US command makes the selected node usable in the console. It does not open the node. "Ouvrir" means "open", so the French describes something the command doesn't do.
- `markup-context-menu-paste-inner-html` — `devtools/client/inspector.ftl` — "Inner HTML" (paste as the node's inner HTML) is rendered as "inside the HTML", which describes a location rather than the innerHTML property.
    - Current: `À l’intérieur du HTML`
    - Source: `accesskey: n label: Inner HTML`
    - Suggest: `HTML interne`
    - The Paste submenu item replaces the selected node's inner HTML. "À l’intérieur du HTML" means "inside the HTML", which is not the same thing.
- `markup-context-menu-paste-outer-html` — `devtools/client/inspector.ftl` — "Outer HTML" is rendered as "outside the HTML", which suggests pasting outside the document rather than replacing the node's outer HTML.
    - Current: `À l’extérieur du HTML`
    - Source: `accesskey: O label: Outer HTML`
    - Suggest: `HTML externe`
    - Outer HTML refers to the element including its own tag. "À l’extérieur du HTML" means "outside the HTML", which says something different.
- `perftools-presets-benchmark-description` — `devtools/client/perftools.ftl` — The benchmark name "Speedometer" was translated literally as "compteur de vitesse".
    - Current: `tels que le compteur de vitesse`
    - Source: `Preset for investigating { -brand-shorter-name } performance on benchmarks such as Speedometer, with low overhead.`
    - Suggest: `tels que Speedometer`
    - Speedometer is the name of a specific browser benchmark. Like all proper names, it should be left untranslated; "le compteur de vitesse" doesn't name the benchmark the en-US refers to.

### ✅ Fixed since the last run (13)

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
- `urlbar-result-aria-group-flight-status` — `browser/browser/browser.ftl` — `urlbar-result-aria-group-flight-status` uses a straight apostrophe
    - Current: `Suggestions d'état de vol`
    - Source: `aria-label: Flight status suggestions`
    - The tree uses ’ 5388 times against 13 straight.
- `urlbar-result-aria-group-flight-status` — `browser/browser/browser.ftl` — Straight apostrophe used instead of the locale's typographic apostrophe.
    - Current: `d'état`
    - Source: `aria-label: Flight status suggestions`
    - Suggest: `d’état`
    - The fr conventions use the typographic apostrophe ’.
- `urlbar-result-menu-dont-show-flight-status` — `browser/browser/browser.ftl` — “flight status” is rendered as “état de diffusion” (broadcast status).
    - Current: `suggestions d’état de diffusion`
    - Source: `(value): Don’t show flight status suggestions accesskey: n`
    - Suggest: `suggestions d’état des vols`
    - The source refers to airline flight status suggestions. “diffusion” means broadcast.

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
| Files | 362 |
| Strings | 18,152 |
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

_232 strings. These files exist in the locale tree but not in the en-US reference — they are maintained elsewhere. The model review is a comparison against en-US, so it skips them entirely; only the checks that need no reference ran. Nothing reported from these files means nothing was looked for, not that they are clean._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `guillemet` 1104, `straight-double` 31, `curly-double` 2, `curly-single` 1 | **guillemet** |
| apostrophe | `typographic` 5493, `straight` 11 | **typographic** |
| ellipsis | `char` 432 | **char** |
| dash | `em` 49, `en` 9 | **em** |
| nbsp | `total` 4355, `before-punctuation` 1899 | _mixed_ |
| register | `formal` 3076 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (57)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 28 |
| 3 | Degraded language (grammar, spelling, terminology) | 21 |
| 4 | Cosmetic (typography, spacing) | 8 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

- `contextual-manager-passwords-delete-all-confirm-button` — `browser/browser/contextual-manager.ftl` — The singular variant says “Tout supprimer” (Delete all), but the source says just “Delete” when there is one password.
    - Current: `[one] Tout supprimer`
    - Source: `{$total ->} [1] Delete [other] Delete all`
    - Suggest: `[one] Supprimer`
    - The en-US deliberately uses “Delete” for one password and “Delete all” for several. The French uses “Delete all” in both cases.
- `newtab-seasonal-wallpaper-callout-winter-header` — `browser/browser/newtab/newtab.ftl` — "cozy season" is rendered as "saison agréable", which loses the meaning of the cold, stay-at-home months.
    - Current: `la saison agréable`
    - Source: `New wallpapers for cozy season`
    - Suggest: `la saison douillette`
    - The developer comment says the phrase means the cold months spent warm at home. "Saison agréable" just means "pleasant season" and could suggest summer.
- `newtab-wallpaper-firefox-seasonal-new-year-dark` — `browser/browser/newtab/newtab.ftl` — "pendant la fête" is added, which also makes the sentence repeat "pendant", and "party horn" becomes "klaxon".
    - Current: `sonnant d’un klaxon pendant la fête pendant que`
    - Source: `Kit blowing a party horn as fireworks light up a night sky over a city skyline`
    - Suggest: `soufflant dans une langue de belle-mère pendant que`
    - "Party" describes the horn in the source, not a separate event. The result is clumsy ("pendant… pendant que") and uses the wrong object.
- `newtab-wallpaper-firefox-seasonal-new-year-light` — `browser/browser/newtab/newtab.ftl` — "party horn" is translated as "klaxon" (car horn).
    - Current: `sonnant d’un klaxon`
    - Source: `Kit blowing a party horn as fireworks go off over a city skyline in a bright sky`
    - Suggest: `soufflant dans une langue de belle-mère`
    - A party horn is a blowout or noisemaker ("langue de belle-mère" or "sifflet de fête"), not a car horn.
- `newtab-wallpaper-firefox-seasonal-summer-dark` — `browser/browser/newtab/newtab.ftl` — The mascot's name "Kit" is translated as "Trousse".
    - Current: `Trousse flottant`
    - Source: `Kit floating on an inner tube in a pool at night, wearing sunglasses`
    - Suggest: `Kit flottant`
    - Kit is the name of the Firefox mascot and must stay as is.
- `newtab-wallpaper-firefox-seasonal-summer-dark` — `browser/browser/newtab/newtab.ftl` — "inner tube" is translated as "chambre à coucher" (bedroom), and "pool" as "mare" (puddle).
    - Current: `sur une chambre à coucher dans une mare`
    - Source: `Kit floating on an inner tube in a pool at night, wearing sunglasses`
    - Suggest: `sur une bouée dans une piscine`
    - "Chambre" here is the wrong sense of "chambre à air", so the text says a bedroom. The source also says a pool, not a puddle.
- `newtab-wallpaper-firefox-seasonal-summer-light` — `browser/browser/newtab/newtab.ftl` — The mascot's name "Kit" is translated as "Trousse".
    - Current: `Trousse flottant`
    - Source: `Kit floating on an inner tube in a pool during the day, wearing sunglasses`
    - Suggest: `Kit flottant`
    - Kit is the name of the Firefox mascot and must stay as is. The new-year strings keep "Kit" untranslated.
- `newtab-wallpaper-firefox-seasonal-summer-light` — `browser/browser/newtab/newtab.ftl` — "pool" is translated as "étang" (pond), with the wrong gender "une étang".
    - Current: `à l’eau dans une étang`
    - Source: `Kit floating on an inner tube in a pool during the day, wearing sunglasses`
    - Suggest: `dans une piscine`
    - The source says a pool, not a pond. Also, "étang" is masculine.
- `newtab-wallpaper-firefox-seasonal-winter-dark` — `browser/browser/newtab/newtab.ftl` — The mascot's name "Kit" is translated as "Trousse".
    - Current: `Trousse avec un bonnet`
    - Source: `Kit in a knit hat, looking at a fox-shaped snowman in the snow at night`
    - Suggest: `Kit avec un bonnet`
    - Kit is the name of the Firefox mascot and must stay as is.
- `newtab-wallpaper-firefox-seasonal-winter-light` — `browser/browser/newtab/newtab.ftl` — The mascot's name "Kit" is translated as "Trousse".
    - Current: `Trousse dans un bonnet`
    - Source: `Kit in a knit hat, looking at a fox-shaped snowman in the snow during the day`
    - Suggest: `Kit avec un bonnet`
    - Kit is the name of the Firefox mascot and must stay as is.
- `policy-Authentication2` — `browser/browser/policies/policies-descriptions.ftl` — The French turns "which HTTP authentication schemes are disabled" into a condition on the websites.
    - Current: `et pour lesquels les schémas d’authentification HTTP sont désactivés`
    - Source: `Configure integrated authentication for websites that support it, and which HTTP authentication schemes are disabled.`
    - Suggest: `et définir les schémas d’authentification HTTP désactivés`
    - In the source, the policy configures two things: integrated authentication, and which HTTP authentication schemes are disabled. The French says it configures authentication for websites "for which the schemes are disabled", which is a different meaning.
- `containers-delete-alert-history-checkbox` — `browser/browser/preferences/preferences.ftl` — The singular form renders the count as a page number ("page 1") instead of a count of pages ("1 page").
    - Current: `(page { $pageCount })`
    - Source: `{$pageCount ->} [one] Also delete browsing history from this container ({ $pageCount } page) [other] Also delete browsing history from this container ({ $pageCount } pages)`
    - Suggest: `({ $pageCount } page)`
    - The en-US "({ $pageCount } page)" gives the number of pages visited. "page 1" in French reads as page number one, not "one page". The plural form already uses the correct order: "({ $pageCount } pages)".
- `preferences-doh-heuristic-nrpt` — `browser/browser/preferences/preferences.ftl` — "Policy" is missing from the name of the Windows Name Resolution Policy Table.
    - Current: `règles de table de résolution de noms`
    - Source: `Your system has Name Resolution Policy Table rules.`
    - Suggest: `règles de la table de stratégie de résolution de noms`
    - The comment says this is the Windows Name Resolution Policy Table, which Microsoft calls « table de stratégie de résolution de noms » in French. Leaving out "stratégie" names the wrong thing.
- `markup-context-menu-paste-inner-html` — `devtools/client/inspector.ftl` — "Inner HTML" (paste as the node's inner HTML) is rendered as "inside the HTML", which describes a location rather than the innerHTML property.
    - Current: `À l’intérieur du HTML`
    - Source: `accesskey: n label: Inner HTML`
    - Suggest: `HTML interne`
    - The Paste submenu item replaces the selected node's inner HTML. "À l’intérieur du HTML" means "inside the HTML", which is not the same thing.
- `markup-context-menu-paste-outer-html` — `devtools/client/inspector.ftl` — "Outer HTML" is rendered as "outside the HTML", which suggests pasting outside the document rather than replacing the node's outer HTML.
    - Current: `À l’extérieur du HTML`
    - Source: `accesskey: O label: Outer HTML`
    - Suggest: `HTML externe`
    - Outer HTML refers to the element including its own tag. "À l’extérieur du HTML" means "outside the HTML", which says something different.
- `markup-context-menu-use-in-console` — `devtools/client/inspector.ftl` — "Use in Console" is translated as "Open in Console", which names a different action.
    - Current: `Ouvrir dans la console`
    - Source: `accesskey: U label: Use in Console`
    - Suggest: `Utiliser dans la console`
    - The en-US command makes the selected node usable in the console. It does not open the node. "Ouvrir" means "open", so the French describes something the command doesn't do.
- `perftools-presets-benchmark-description` — `devtools/client/perftools.ftl` — The benchmark name "Speedometer" was translated literally as "compteur de vitesse".
    - Current: `tels que le compteur de vitesse`
    - Source: `Preset for investigating { -brand-shorter-name } performance on benchmarks such as Speedometer, with low overhead.`
    - Suggest: `tels que Speedometer`
    - Speedometer is the name of a specific browser benchmark. Like all proper names, it should be left untranslated; "le compteur de vitesse" doesn't name the benchmark the en-US refers to.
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
- `a11y-action-check` — `dom/dom/accessible.ftl` — "Check" is rendered as "Sélectionner", the same word used for the separate Select action.
    - Current: `Sélectionner`
    - Source: `Check`
    - Suggest: `Cocher`
    - Check (ticking a checkbox) and Select are different accessibility actions. Both now read "Sélectionner", so screen reader users cannot tell them apart. The usual term for checking a box is "Cocher".
- `a11y-role-tab` — `dom/dom/accessible.ftl` — Tab button role is translated as "tabulation" (Tab key) instead of "onglet".
    - Current: `tabulation`
    - Source: `tab`
    - Suggest: `onglet`
    - The developer comment says this is the role description for a tab button, which is "onglet" in French. "Tabulation" means the Tab key or tab stop.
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
- `about-networking-ssl-tokens-capacity-certs-details` — `toolkit/toolkit/about/aboutNetworking.ftl` — Byte unit rendered as "Go" (gigabytes) instead of "o".
    - Current: `{ $bytes } Go`
    - Source: `title: Certs: { $count }, { $bytes } B ({ $percent }% of capacity)`
    - Suggest: `{ $bytes } o`
    - Value is in bytes; "Go" means gigaoctets and overstates the size a billion times.
- `about-networking-ssl-tokens-capacity-protocol-details` — `toolkit/toolkit/about/aboutNetworking.ftl` — Byte unit rendered as "G" instead of "o".
    - Current: `{ $bytes } G`
    - Source: `title: Unexpired { $protocol } tokens: { $count }, { $bytes } B ({ $percent }% of capacity)`
    - Suggest: `{ $bytes } o`
    - Value is in bytes; French unit is "o".
- `about-networking-ssl-tokens-cert-size` — `toolkit/toolkit/about/aboutNetworking.ftl` — Byte unit "B" rendered as "G" instead of "o" (octets).
    - Current: `{ $size } G`
    - Source: `{ $size } B`
    - Suggest: `{ $size } o`
    - The value is in bytes; French uses "o" (the locale uses "Ko" elsewhere). "G" suggests giga.
- `about-networking-ssl-tokens-summary-certs-references` — `toolkit/toolkit/about/aboutNetworking.ftl` — Singular variant puts the number after the noun, reading as "Reference No. 1" instead of "1 reference".
    - Current: `Référence { $references }`
    - Source: `{$references ->} [one] { $references } reference [other] { $references } references`
    - Suggest: `{ $references } référence`
    - Source is a count ("1 reference"), consistent with the plural variant; the French order changes the meaning to an index.
- `about-networking-ssl-tokens-summary-certs-stored` — `toolkit/toolkit/about/aboutNetworking.ftl` — "stored" mistranslated as "de données" and bytes unit rendered as nonsensical "Obs".
    - Current: `{ $count } de données ({ $bytes } Obs)`
    - Source: `{ $count } stored ({ $bytes } B)`
    - Suggest: `{ $count } stockés ({ $bytes } o)`
    - Source means N certificates stored, taking X bytes; French says "N of data" with an invalid unit.
- `about-networking-ssl-tokens-summary-compression-sizes` — `toolkit/toolkit/about/aboutNetworking.ftl` — Byte unit "B" rendered as "G" instead of "o".
    - Current: `{ $compressedLength } G`
    - Source: `{ $decompressedLength } → { $compressedLength } B`
    - Suggest: `{ $compressedLength } o`
    - Sizes are in bytes per the comment; French unit is "o".
- `about-networking-ssl-tokens-tokens-size` — `toolkit/toolkit/about/aboutNetworking.ftl` — The byte unit "B" is rendered as "G" in the value instead of "o" (octets).
    - Current: `{ $compressedLength } G`
    - Source: `(value): { $compressedLength } B ({ $saved }% saved) title: Tokens: { $tokenLength } B. Encoded: { $decompressedLength } → { $compressedLength } B.`
    - Suggest: `{ $compressedLength } o`
    - The source unit is bytes (B), and the title attribute of the same message correctly uses "o". "G" suggests gigabytes and gives the wrong unit.
- `about-webauthn-auth-info-attestation-formats` — `toolkit/toolkit/about/aboutWebauthn.ftl` — "Attestation" mistranslated as "authentification".
    - Current: `Formats d’authentification`
    - Source: `Attestation formats`
    - Suggest: `Formats d’attestation`
    - WebAuthn attestation is a distinct concept from authentication.
- `certificate-viewer-registered-id` — `toolkit/toolkit/about/certviewer.ftl` — "Registered ID" (an OID) mistranslated as a registered identity document.
    - Current: `pièce d’identité enregistrée`
    - Source: `Registered ID`
    - Suggest: `Identifiant enregistré`
    - Comment says it is a registered object identifier; "pièce d’identité" means an ID card/document.
- `experimental-features-copy-clean-link-description` — `toolkit/toolkit/firefoxlabs/features.ftl` — The French says the feature becomes "the default link" instead of the default copy option.
    - Current: `le lien par défaut`
    - Source: `Automatically scrub clutter and trackers from your links as you copy them, making the Copy Clean Link feature the default copy.`
    - Suggest: `l’option de copie par défaut`
    - The en-US says "making the Copy Clean Link feature the default copy". The French turns this into the feature becoming the default link, which makes no sense.

### C. Grammar, agreement & spelling

- `newtab-wallpaper-firefox-seasonal-new-year-dark` — `browser/browser/newtab/newtab.ftl` — "Artifice" is wrongly capitalised.
    - Current: `feux d’Artifice`
    - Source: `Kit blowing a party horn as fireworks light up a night sky over a city skyline`
    - Suggest: `feux d’artifice`
    - The common noun takes no capital letter.
- `newtab-wallpaper-firefox-seasonal-new-year-light` — `browser/browser/newtab/newtab.ftl` — "Artifice" is wrongly capitalised.
    - Current: `feu d’Artifice`
    - Source: `Kit blowing a party horn as fireworks go off over a city skyline in a bright sky`
    - Suggest: `feu d’artifice`
    - The common noun "feu d’artifice" takes no capital letter.
- `a11y-role-marquee` — `dom/dom/accessible.ftl` — Spelling error: "rectancle" instead of "rectangle".
    - Current: `rectancle de sélection`
    - Source: `marquee`
    - Suggest: `rectangle de sélection`
    - "Rectancle" is not a French word; the correct spelling is "rectangle".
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
- `about-networking-ssl-tokens-protocol-none` — `toolkit/toolkit/about/aboutNetworking.ftl` — Agreement error: "Aucune" is feminine, but it refers to "protocole", which is masculine.
    - Current: `Aucune`
    - Source: `None`
    - Suggest: `Aucun`
    - This value appears in the Protocol (Protocole, masculine) column. The "Inconnu" entry in the same column correctly uses the masculine.
- `about-translations-split-view-close-button` — `toolkit/toolkit/about/aboutTranslations.ftl` — "Fermer { -brand-short-name } traductions" is ungrammatical: it has no article and no preposition.
    - Current: `Fermer { -brand-short-name } traductions`
    - Source: `title: Close { -brand-short-name } translations`
    - Suggest: `Fermer les traductions de { -brand-short-name }`
    - French can't put the brand in front of a noun the way English does. The title needs "les traductions de …".
- `notification-settings-with-brand` — `toolkit/toolkit/global/alert.ftl` — English word order kept: brand name placed before the French noun phrase.
    - Current: `{ -brand-short-name } paramètres de notification`
    - Source: `{ -brand-short-name } notification settings`
    - Suggest: `Paramètres de notification de { -brand-short-name }`
    - French requires the complement after the noun; the current text is ungrammatical.

### D. Terminology, register & consistency

- `translations-panel-companion-button` — `browser/browser/translations.ftl` — “split view” is rendered « mode partagé » (shared mode) instead of the locale’s term « vue scindée ».
    - Current: `Traductions instantanées en mode partagé`
    - Source: `aria-label: Instant translations in split view tooltiptext: Instant translations in split view`
    - Suggest: `Traductions instantanées en vue scindée`
    - The developer comment says this button opens the tool beside the page in Split View. Elsewhere in this batch (main-context-menu-open-link-split-view-2) the locale calls Split View « vue scindée ». « mode partagé » means “shared mode”, which names a different idea and doesn't match the feature name.
- `a11y-action-click-ancestor` — `dom/dom/accessible.ftl` — The imperative "Cliquez" breaks the infinitive form used by all the other action names.
    - Current: `Cliquez sur le parent`
    - Source: `Click ancestor`
    - Suggest: `Cliquer sur le parent`
    - Every other action name uses the infinitive (Cliquer, Ouvrir, Fermer…). This one switches to a command addressed to the user.
- `about-networking-ssl-tokens-capacity-expired-details` — `toolkit/toolkit/about/aboutNetworking.ftl` — English byte unit "B" left instead of French "o".
    - Current: `{ $bytes } B`
    - Source: `title: Expired tokens: { $count }, { $bytes } B ({ $percent }% of capacity)`
    - Suggest: `{ $bytes } o`
    - The locale uses octet units ("Ko") in the same file; "B" is the English abbreviation.
- `about-networking-ssl-tokens-capacity-other-details` — `toolkit/toolkit/about/aboutNetworking.ftl` — English byte unit "B" left instead of French "o".
    - Current: `{ $bytes } B`
    - Source: `title: Other unexpired tokens: { $count }, { $bytes } B ({ $percent }% of capacity)`
    - Suggest: `{ $bytes } o`
    - The locale uses octet units ("Ko") in the same file; "B" is the English abbreviation.
- `experimental-features-copy-clean-link` — `toolkit/toolkit/firefoxlabs/features.ftl` — The feature name in the label does not match the name used in its description, and the word order is awkward.
    - Current: `« Copier en mode propre le lien »`
    - Source: `label: Set ‘Copy Clean Link’ as the default copy option`
    - Suggest: `« Copier et nettoyer »`
    - The same feature, Copy Clean Link, is called « Copier en mode propre le lien » in the label and « Copier et nettoyer » in the description. The label's word order is unnatural French. The name should match the actual menu label.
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

- `felt-error-warning-download-attempt-failed-contact-admin` — `browser/browser/enterprise/felt.ftl` — `felt-error-warning-download-attempt-failed-contact-admin` uses a straight apostrophe
    - Current: `La dernière mise à jour n'a pas pu être téléchargée. Si le problème persiste, contactez votre administrateur pour obtenir de l’aide.`
    - The tree uses ’ 5493 times against 11 straight.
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
- `CSPReportOnlyMetaIgnored` — `dom/chrome/security/csp.properties` — There is a stray space before the comma after <meta>.
    - Current: `élément <meta> , ce`
    - Source: `The report-only Content Security Policy “%1$S” was delivered via a <meta> element, which is disallowed. The policy has been ignored.`
    - Suggest: `élément <meta>, ce`
    - French typography puts no space before a comma.
- `about-webauthn-auth-info-uv-count-since-last-pin-entry` — `toolkit/toolkit/about/aboutWebauthn.ftl` — `about-webauthn-auth-info-uv-count-since-last-pin-entry` uses a straight apostrophe
    - Current: `Nombre de vérifications de l'utilisateur depuis la dernière entrée du code PIN`
    - Source: `User verification count since last PIN entry`
    - The tree uses ’ 5493 times against 11 straight.
- `about-webauthn-auth-info-uv-count-since-last-pin-entry` — `toolkit/toolkit/about/aboutWebauthn.ftl` — Straight apostrophe instead of typographic apostrophe.
    - Current: `l'utilisateur`
    - Source: `User verification count since last PIN entry`
    - Suggest: `l’utilisateur`
    - Locale convention is the typographic apostrophe ’.
- `felt-error-warning-download-attempt-failed-contact-admin` — `toolkit/toolkit/enterprise/felt.ftl` — `felt-error-warning-download-attempt-failed-contact-admin` uses a straight apostrophe
    - Current: `La dernière mise à jour n'a pas pu être téléchargée. Si le problème persiste, contactez votre administrateur pour obtenir de l’aide.`
    - The tree uses ’ 5493 times against 11 straight.

---

## 4. Appendix

### Dismissed by hand (4)

- `about-glean-metrics-table-settings-timelines-vertical-line-x-offset` — `toolkit/toolkit/about/aboutGlean.ftl` — pontoon-rejected (2026-11-02): rejected in Pontoon without comment; reason unclear
- `about-networking-ssl-tokens-summary-compression` — `toolkit/toolkit/about/aboutNetworking.ftl` — the message is valid Fluent; the reviewer read the flattened rendering `{$saved ->} [one] …` as if it were the file and reported a stray brace that is not there
- `main-context-menu-bookmark-link-3` — `browser/browser/browserContext.ftl` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; likely reason (inferred): The suggestion is identical to the original accesskey “M”, so it fixes nothing, and the finding is about the label’s wording (“this page”), which this accesskey-only string doesn’t contain.
- `text-action-copy-clean-link-to-highlight-2` — `toolkit/toolkit/global/textActions.ftl` — pontoon-rejected (2026-11-09): rejected in Pontoon without comment; likely reason (inferred): The suggestion was the same as the original ("C"), so it changed nothing; the finding is about the wording of the label, not this accesskey value.

_One line each in `locales/fr/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (15)

- `GTK2Conflict2` — `dom/chrome/dom/dom.properties` — auto-suggest (2026-11-09, string 8360ea4e): unreliable finding: The quotes delimit code-like attribute values (key="%S"), where straight quotes are plausible and guillemets would be odd.
- `WinConflict2` — `dom/chrome/dom/dom.properties` — auto-suggest (2026-11-09, string b70cb64b): unreliable finding: The quotes delimit code-like attribute values (key="%S"), where straight quotes are plausible and guillemets would be odd.
- `about-logging-preset-vpn-description` — `toolkit/toolkit/about/aboutLogging.ftl` — auto-suggest (2026-11-09, string fbc154d8): unreliable finding: "Log modules" in a preset description can be read as a noun phrase, so « Modules de journalisation » is plausible.
- `about-processes-cpu-almost-idle` — `toolkit/toolkit/about/aboutProcesses.ftl` — auto-suggest (2026-11-09, string d97dc52d): unreliable finding: The finding gives no quote or rationale, and the sibling wording it mentions cannot be checked here; « Temps CPU total » is correct as it stands.
- `about-sync-log-count` — `toolkit/services/aboutSyncLog.ftl` — auto-suggest (2026-11-30, string e8731e23): unreliable finding: "entrée(s)" is a plausible word for items listed on about:sync-log; the change is a style choice.
- `fonts-default-serif` — `browser/browser/preferences/fonts.ftl` — auto-suggest (2026-11-09, string bc03c67e): unreliable finding: « Serif » is correct as is; the finding gives no evidence which spelling should prevail.
- `fonts-sans-serif` — `browser/browser/preferences/fonts.ftl` — auto-suggest (2026-11-09, string c8d1069a): unreliable finding: Both « sérif » and « serif » are accepted French spellings; without seeing the sibling lines it cannot be determined which side is the outlier to align.
- `fonts-serif` — `browser/browser/preferences/fonts.ftl` — auto-suggest (2026-11-09, string 0ebde28e): unreliable finding: Both « Sérif » and « Serif » are accepted French spellings; which form the file should settle on cannot be confirmed from here.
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

### Fixed to date (131)

- `ai-smart-form-fill-error-description` — `browser/browser/aiWindow.ftl` — fixed 2026-12-07
- `ai-smart-form-fill-error-description` — `browser/browser/aiWindow.ftl` — fixed 2026-12-07
- `ai-smart-form-fill-error-try-again-description` — `browser/browser/aiWindow.ftl` — fixed 2026-12-07
- `ai-smart-form-fill-error-try-again-description` — `browser/browser/aiWindow.ftl` — fixed 2026-12-07
- `ai-smart-form-fill-field-fallback-label` — `browser/browser/aiWindow.ftl` — fixed 2026-12-07
- `ai-smart-form-fill-finding-suggestions` — `browser/browser/aiWindow.ftl` — fixed 2026-12-07
- `ai-smart-form-fill-review-description` — `browser/browser/aiWindow.ftl` — fixed 2026-12-07
- `ai-smart-form-fill-review-description` — `browser/browser/aiWindow.ftl` — fixed 2026-12-07
- `ai-smart-form-fill-review-heading` — `browser/browser/aiWindow.ftl` — fixed 2026-12-07
- `ai-smart-form-fill-stop-finding-suggestions` — `browser/browser/aiWindow.ftl` — fixed 2026-12-07
- `urlbar-result-aria-group-flight-status` — `browser/browser/browser.ftl` — fixed 2026-12-07
- `urlbar-result-aria-group-flight-status` — `browser/browser/browser.ftl` — fixed 2026-12-07
- `urlbar-result-menu-dont-show-flight-status` — `browser/browser/browser.ftl` — fixed 2026-12-07
- `smartwindow-onboarding-memories-description` — `browser/browser/aiWindow.ftl` — fixed 2026-12-02
- `urlbar-result-sports-status-final` — `browser/browser/browser.ftl` — fixed 2026-12-02
- `urlbar-result-sports-status-live` — `browser/browser/browser.ftl` — fixed 2026-12-02
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-02
- `webconsole-input-selector-top` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `dom-edit-context-character-bounds-warning` — `dom/dom/dom.ftl` — fixed 2026-12-02
- `dom-parser-speculation-failed` — `dom/dom/dom.ftl` — fixed 2026-12-02
- `download-ui-confirm-offline-title` — `toolkit/toolkit/downloads/downloadUI.ftl` — fixed 2026-12-02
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
