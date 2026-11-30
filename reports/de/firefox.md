# Firefox l10n QA — de

| | |
|---|---|
| **Generated** | 2026-11-30 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `86333dde1d6e` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3cffe8b4bd13` |
| **Previous run** | 2026-11-23 @ `4f181c236f19` |
| **Mode** | incremental |
| **Strings reviewed this run** | 376 of 17,720 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for de: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (12)

- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — `preferences-etp-level-warning-message` quotes “Website-Problem beheben” but the string it names, `trustpanel-fix-site-issue-button`, reads “Problem mit der Website beheben”
    - Current: `heading: Achtung! Einige Websites funktionieren möglicherweise nicht wie erwartet. message: Einige Websites integrieren Tracker in ihre Funktionen oder Inhalte. Wenn { -brand-short-name } diese blockiert, sieht die Webs…`
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `Problem mit der Website beheben`
    - In the source this string quotes “Fix site issue”, which is exactly the value of `trustpanel-fix-site-issue-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `ai-smart-form-fill-no-changes-description` — `browser/browser/aiWindow.ftl` — Instruction refers to the menu item as "Aus Quellen ausfüllen", but the visible label is "Aus Quellen einfügen".
    - Current: `wählen Sie dann Aus Quellen ausfüllen`
    - Source: `Some fields may have changed or were already filled in. To try again, clear a field, select it, and then choose Fill from sources.`
    - Suggest: `wählen Sie dann „Aus Quellen einfügen“`
    - The en-US says to choose "Fill from sources", which is the label of ai-smart-form-fill-autocomplete-sources-label. In German that label is "Aus Quellen einfügen", so this instruction points to a UI label that doesn't exist. The fix can go either way, but the name has to match the label.
- `ai-smart-form-fill-error-description` — `browser/browser/aiWindow.ftl` — Instruction refers to the menu item as "Aus Quellen ausfüllen", but the visible label is "Aus Quellen einfügen".
    - Current: `dann Aus Quellen ausfüllen`
    - Source: `Something went wrong. To try again, select a form field and choose Fill from sources.`
    - Suggest: `dann „Aus Quellen einfügen“`
    - The en-US refers to the "Fill from sources" UI label. In German that label is "Aus Quellen einfügen" (ai-smart-form-fill-autocomplete-sources-label), so the user is told to choose an item that doesn't exist under that name.
- `main-context-menu-open-link-mini-window` — `browser/browser/browserContext.ftl` — The preposition "In" is wrongly capitalised in the middle of the label.
    - Current: `Link In Mini-Fenster öffnen`
    - Source: `accesskey: M label: Open in Mini Window`
    - Suggest: `Link in Mini-Fenster öffnen`
    - German prepositions are lowercase mid-sentence; the sibling labels use "Link in neuem … öffnen".
- `window-lock-private-os-auth-dialog-message-macosx` — `browser/browser/windowLock.ftl` — The rendering is a complete imperative sentence, but macOS adds "Firefox is trying to…" in front of it.
    - Current: `Entsperren Sie Ihre privaten Fenster`
    - Source: `unlock your Private Windows`
    - Suggest: `Ihre privaten Fenster zu entsperren`
    - The developer comment says not to use a complete sentence because the system adds a prefix (German macOS: "Firefox versucht, …"). The imperative produces an ungrammatical prompt.
- `dom-deprecated-mathml-mo-explicit-accent` — `dom/dom/deprecations.ftl` — The attribute name "accent" was translated as "Akzent" despite the do-not-translate instruction.
    - Current: `Akzent-Attributs`
    - Source: `Setting the accent attribute on mo elements is deprecated. Use the “{ $attribute }” attribute on “{ $element }” instead.`
    - Suggest: `accent-Attributs`
    - The developer comment says: Do not translate "accent" and "mo". It is a literal MathML attribute name.
- `dom-edit-context-character-bounds-warning` — `dom/dom/dom.ftl` — "move around unexpectedly" was rendered as "wechseln" (switch) instead of a change of position.
    - Current: `unerwartet wechseln`
    - Source: `EditContext.updateCharacterBounds() was not called synchronously in characterboundsupdate event listener. IME interface may move around unexpectedly for some users. More information: { $url }`
    - Suggest: `sich unerwartet verschieben`
    - The source means the IME interface may move on screen. "wechseln" means switch or change, which is a different meaning.
- `dom-form-validation-bad-input-number` — `dom/dom/form-validation.ftl` — "number" in a numeric input field is rendered as "Nummer" (identifier) instead of "Zahl" (numeric value).
    - Current: `eine Nummer ein`
    - Source: `Please enter a number.`
    - Suggest: `eine Zahl ein`
    - The message is shown when a number input contains a non-numeric value; German "Nummer" denotes an identifying number (phone, house number), the numeric value is "Zahl".
- `browserconsole-parent-process-title` — `devtools/shared/webconsole.ftl` — The phrase after "für" has the wrong case and no article: "für übergeordneten Prozesses" should be "für den übergeordneten Prozess".
    - Current: `für übergeordneten Prozesses`
    - Source: `Parent process Browser Console`
    - Suggest: `für den übergeordneten Prozess`
    - "für" takes the accusative case. "Prozesses" is the genitive form and the article is missing, so the title is ungrammatical German. The meaning, "Parent process Browser Console", is otherwise kept.
- `webconsole-filtered-messages-by-text-tooltip` — `devtools/shared/webconsole.ftl` — The plural variant drops "text" from "text filter", so it is inconsistent with the singular variant and the source.
    - Current: `Einträge durch Filter ausgeblendet`
    - Source: `{$count ->} [one] { $count } item hidden by text filter [other] { $count } items hidden by text filter`
    - Suggest: `Einträge durch Textfilter ausgeblendet`
    - The en-US says "items hidden by text filter" in both variants, and the German singular says "Textfilter". The plural variant says only "Filter", which hides which filter caused the messages to be hidden.
- `webconsole-settings-button-tooltip` — `devtools/shared/webconsole.ftl` — The compound "Konsole-Einstellungen" is missing the linking -n (Fugen-n) German needs here.
    - Current: `Konsole-Einstellungen`
    - Source: `Console Settings`
    - Suggest: `Konsolen-Einstellungen`
    - German compounds built from "Konsole" take the linking -n, as in "Konsolenausgabe" and "Konsoleneinstellungen". Without it, "Konsole-Einstellungen" is ungrammatical.
- `webconsole-editor-toolbar-close-button-tooltip` — `devtools/shared/webconsole.ftl` — The separable verb "zurückwechseln" is wrongly written as two words.
    - Current: `Zu Einzeilenmodus zurück wechseln`
    - Source: `Switch back to inline mode ({ $shortcut })`
    - Suggest: `Zum Einzeilenmodus zurückwechseln`
    - In German, the verb particle "zurück" is joined to the verb ("zurückwechseln"), and the infinitive phrase needs the article contraction "zum".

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
| Text quoting a UI label that no longer matches | 5 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 1 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

**Files present but identical to en-US:**

- `toolkit/toolkit/about/aboutMozilla.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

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
| quotes | `straight-double` 765, `curly-double` 70, `german-double` 15, `curly-single` 2 | **straight-double** |
| apostrophe | `typographic` 6, `straight` 115 | **straight** |
| ellipsis | `char` 429 | **char** |
| dash | `em` 19, `en` 71 | **en** |
| nbsp | `total` 4, `before-punctuation` 2, `space-before-punctuation` 6 | _mixed_ |
| register | `informal` 12, `formal` 4237 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (18)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 6 |
| 3 | Degraded language (grammar, spelling, terminology) | 11 |
| 4 | Cosmetic (typography, spacing) | 1 |

### A. Functional, markup, variables & plurals

- `main-context-menu-link-send-to-device` — `browser/browser/browserContext.ftl` — Access key `X` of `main-context-menu-link-send-to-device` is not present in its label
    - Current: `X`
    - Source: `accesskey: n label: Send Link to Device`
    - The label is “Link an Gerät senden”. An access key not in the label cannot be underlined and is unreachable by keyboard.

### B. Mistranslation, reversed meaning, wrong names & brand

- `window-lock-private-os-auth-dialog-message-macosx` — `browser/browser/windowLock.ftl` — The rendering is a complete imperative sentence, but macOS adds "Firefox is trying to…" in front of it.
    - Current: `Entsperren Sie Ihre privaten Fenster`
    - Source: `unlock your Private Windows`
    - Suggest: `Ihre privaten Fenster zu entsperren`
    - The developer comment says not to use a complete sentence because the system adds a prefix (German macOS: "Firefox versucht, …"). The imperative produces an ungrammatical prompt.
- `webconsole-filtered-messages-by-text-tooltip` — `devtools/shared/webconsole.ftl` — The plural variant drops "text" from "text filter", so it is inconsistent with the singular variant and the source.
    - Current: `Einträge durch Filter ausgeblendet`
    - Source: `{$count ->} [one] { $count } item hidden by text filter [other] { $count } items hidden by text filter`
    - Suggest: `Einträge durch Textfilter ausgeblendet`
    - The en-US says "items hidden by text filter" in both variants, and the German singular says "Textfilter". The plural variant says only "Filter", which hides which filter caused the messages to be hidden.
- `dom-deprecated-mathml-mo-explicit-accent` — `dom/dom/deprecations.ftl` — The attribute name "accent" was translated as "Akzent" despite the do-not-translate instruction.
    - Current: `Akzent-Attributs`
    - Source: `Setting the accent attribute on mo elements is deprecated. Use the “{ $attribute }” attribute on “{ $element }” instead.`
    - Suggest: `accent-Attributs`
    - The developer comment says: Do not translate "accent" and "mo". It is a literal MathML attribute name.
- `dom-edit-context-character-bounds-warning` — `dom/dom/dom.ftl` — "move around unexpectedly" was rendered as "wechseln" (switch) instead of a change of position.
    - Current: `unerwartet wechseln`
    - Source: `EditContext.updateCharacterBounds() was not called synchronously in characterboundsupdate event listener. IME interface may move around unexpectedly for some users. More information: { $url }`
    - Suggest: `sich unerwartet verschieben`
    - The source means the IME interface may move on screen. "wechseln" means switch or change, which is a different meaning.
- `dom-form-validation-bad-input-number` — `dom/dom/form-validation.ftl` — "number" in a numeric input field is rendered as "Nummer" (identifier) instead of "Zahl" (numeric value).
    - Current: `eine Nummer ein`
    - Source: `Please enter a number.`
    - Suggest: `eine Zahl ein`
    - The message is shown when a number input contains a non-numeric value; German "Nummer" denotes an identifying number (phone, house number), the numeric value is "Zahl".

### C. Grammar, agreement & spelling

- `main-context-menu-open-link-mini-window` — `browser/browser/browserContext.ftl` — The preposition "In" is wrongly capitalised in the middle of the label.
    - Current: `Link In Mini-Fenster öffnen`
    - Source: `accesskey: M label: Open in Mini Window`
    - Suggest: `Link in Mini-Fenster öffnen`
    - German prepositions are lowercase mid-sentence; the sibling labels use "Link in neuem … öffnen".
- `error-create-directory-suffix` — `browser/installer/custom.ftl` — The button name "Wiederholen" is written in lowercase, so it reads as a verb rather than a button label.
    - Current: `wiederholen, um es erneut zu versuchen.`
    - Source: `Click Cancel to stop the installation or Retry to try again.`
    - Suggest: `auf Wiederholen, um es erneut zu versuchen.`
    - The en-US names the "Retry" button, just as it names "Cancel" (rendered as "Abbrechen" in this string). The German button label is "Wiederholen" and must be capitalized like "Abbrechen". Lowercase "wiederholen" does not read as a button name.
- `nsis-components-text` — `browser/installer/override.ftl` — Missing comma closing the relative clause before the second main clause.
    - Current: `die Sie installieren möchten und wählen Sie`
    - Source: `Check the components you want to install and uncheck the components you don’t want to install. { $ClickInstructions }`
    - Suggest: `die Sie installieren möchten, und wählen Sie`
    - In German, a comma must close the relative clause "die Sie installieren möchten" before the sentence carries on with "und wählen Sie …". Without it the sentence is punctuated wrongly.
- `browserconsole-parent-process-title` — `devtools/shared/webconsole.ftl` — The phrase after "für" has the wrong case and no article: "für übergeordneten Prozesses" should be "für den übergeordneten Prozess".
    - Current: `für übergeordneten Prozesses`
    - Source: `Parent process Browser Console`
    - Suggest: `für den übergeordneten Prozess`
    - "für" takes the accusative case. "Prozesses" is the genitive form and the article is missing, so the title is ungrammatical German. The meaning, "Parent process Browser Console", is otherwise kept.
- `webconsole-editor-toolbar-close-button-tooltip` — `devtools/shared/webconsole.ftl` — The separable verb "zurückwechseln" is wrongly written as two words.
    - Current: `Zu Einzeilenmodus zurück wechseln`
    - Source: `Switch back to inline mode ({ $shortcut })`
    - Suggest: `Zum Einzeilenmodus zurückwechseln`
    - In German, the verb particle "zurück" is joined to the verb ("zurückwechseln"), and the infinitive phrase needs the article contraction "zum".
- `webconsole-settings-button-tooltip` — `devtools/shared/webconsole.ftl` — The compound "Konsole-Einstellungen" is missing the linking -n (Fugen-n) German needs here.
    - Current: `Konsole-Einstellungen`
    - Source: `Console Settings`
    - Suggest: `Konsolen-Einstellungen`
    - German compounds built from "Konsole" take the linking -n, as in "Konsolenausgabe" and "Konsoleneinstellungen". Without it, "Konsole-Einstellungen" is ungrammatical.

### D. Terminology, register & consistency

- `helpus-referrals2` — `browser/browser/aboutDialog.ftl` — "share Firefox" is rendered as "Teilen Sie Firefox" here but as "Firefox empfehlen" in all other referral strings of this batch.
    - Current: `Teilen Sie { -brand-product-name }`
    - Source: `Want to help? <label data-l10n-name="helpus-donateLink">Make a donation</label>, <label data-l10n-name="helpus-shareFirefoxLink">share { -brand-product-name }</label>, or <label data-l10n-name="helpus-getInvolvedLink">g…`
    - Suggest: `empfehlen Sie { -brand-product-name }`
    - The developer comments for the parallel referral strings state that "Share" means recommending/referring the browser; the de tree consistently uses "empfehlen", so "Teilen" (file sharing sense) is inconsistent and misleading.
- `ai-smart-form-fill-error-description` — `browser/browser/aiWindow.ftl` — Instruction refers to the menu item as "Aus Quellen ausfüllen", but the visible label is "Aus Quellen einfügen".
    - Current: `dann Aus Quellen ausfüllen`
    - Source: `Something went wrong. To try again, select a form field and choose Fill from sources.`
    - Suggest: `dann „Aus Quellen einfügen“`
    - The en-US refers to the "Fill from sources" UI label. In German that label is "Aus Quellen einfügen" (ai-smart-form-fill-autocomplete-sources-label), so the user is told to choose an item that doesn't exist under that name.
- `ai-smart-form-fill-no-changes-description` — `browser/browser/aiWindow.ftl` — Instruction refers to the menu item as "Aus Quellen ausfüllen", but the visible label is "Aus Quellen einfügen".
    - Current: `wählen Sie dann Aus Quellen ausfüllen`
    - Source: `Some fields may have changed or were already filled in. To try again, clear a field, select it, and then choose Fill from sources.`
    - Suggest: `wählen Sie dann „Aus Quellen einfügen“`
    - The en-US says to choose "Fill from sources", which is the label of ai-smart-form-fill-autocomplete-sources-label. In German that label is "Aus Quellen einfügen", so this instruction points to a UI label that doesn't exist. The fix can go either way, but the name has to match the label.
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — `preferences-etp-level-warning-message` quotes “Website-Problem beheben” but the string it names, `trustpanel-fix-site-issue-button`, reads “Problem mit der Website beheben”
    - Current: `heading: Achtung! Einige Websites funktionieren möglicherweise nicht wie erwartet. message: Einige Websites integrieren Tracker in ihre Funktionen oder Inhalte. Wenn { -brand-short-name } diese blockiert, sieht die Webs…`
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `Problem mit der Website beheben`
    - In the source this string quotes “Fix site issue”, which is exactly the value of `trustpanel-fix-site-issue-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `errDisallowedProcessingInstructionTarget` — `dom/chrome/layout/htmlparser.properties` — "Processing instruction" is rendered as "Verarbeitungsanleitung" in the second sentence, though the first sentence and the related strings use "Verarbeitungsanweisung".
    - Current: `Verarbeitungsanleitung wird als Kommentar behandelt.`
    - Source: `Processing instruction targets “xml” and “xml-stylesheet” are not allowed. Treating the processing instruction as a comment.`
    - Suggest: `Die Verarbeitungsanweisung wird als Kommentar behandelt.`
    - The same technical term (XML processing instruction) appears twice in this one message. The sibling parser errors use "Verarbeitungsanweisung" throughout and "Die Verarbeitungsanweisung wird als Kommentar behandelt." "Verarbeitungsanleitung" means a set of processing directions (a manual), not the XML construct, and the article is also missing.

### E. Typography, punctuation & spacing

- `helpus-referrals2` — `browser/browser/aboutDialog.ftl` — Superfluous comma before "oder" in the enumeration.
    - Current: `Teilen Sie { -brand-product-name }</label>, oder`
    - Source: `Want to help? <label data-l10n-name="helpus-donateLink">Make a donation</label>, <label data-l10n-name="helpus-shareFirefoxLink">share { -brand-product-name }</label>, or <label data-l10n-name="helpus-getInvolvedLink">g…`
    - Suggest: `Teilen Sie { -brand-product-name }</label> oder`
    - German does not use a comma before "oder" joining the last item of a simple enumeration; the comma is a direct carry-over of the English serial comma.

---

## 4. Appendix

### Dismissed by hand (7)

- `backup-file-moz-browser-restore-step-2-1` — `browser/browser/backupSettings.ftl` — pontoon-rejected (2026-11-03): rejected in Pontoon without comment; reason unclear
- `backup-file-other-browser-restore-step-3-1` — `browser/browser/backupSettings.ftl` — pontoon-rejected (2026-11-03): rejected in Pontoon: d3_a_WJBXT7jM9HiCUG3-gcQQl0: <p>This translation ignores the word "your" in the original string.</p>
- `close-tabs-to-the-end-alt` — `browser/browser/tabContextMenu.ftl` — pontoon-rejected (2026-11-09): rejected in Pontoon without comment; likely reason (inferred): Inferred: the suggestion was identical to the existing translation ("r", the access key only), so it changed nothing and didn't touch the label the finding was about.
- `ip-protection-site-rules-button-1` — `browser/browser/ipProtection.ftl` — pontoon-rejected (2026-11-09): rejected in Pontoon: mZuzEFP7EcmgBBTbvtgJP2LFFTY: <p>This seems to be removing the colon before "oder"</p>; d3_a_WJBXT7jM9HiCUG3-gcQQl0: <p>Yes and this comma shouldn´t be removed there.</p>
- `policy-PasswordManagerEnabled2` — `browser/browser/policies/policies-descriptions.ftl` — pontoon-rejected (2026-11-09): rejected in Pontoon without comment; reason unclear
- `preventedConsoleClear` — `devtools/shared/webconsole.properties` — pontoon-rejected (2026-11-03): rejected in Pontoon: d3_a_WJBXT7jM9HiCUG3-gcQQl0: <p>"Persist Logs" is a plural form in my opinion.</p>
- `translations-panel-revisit-to-label` — `browser/browser/translations.ftl` — pontoon-rejected (2026-11-03): rejected in Pontoon without comment; reason unclear

_One line each in `locales/de/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (16)

- `SecureUpgradeRequest` — `dom/chrome/security/security.properties` — auto-suggest (2026-11-09, string 428f73ae): unreliable finding: An insecure (http) request being upgraded is accurately described as unencrypted; the change is a matter of preference.
- `about-logging-preset-vpn-description` — `toolkit/toolkit/about/aboutLogging.ftl` — auto-suggest (2026-11-09, string f3e49c3c): unreliable finding: The formal imperative is a grammatical, acceptable rendering; the claimed sibling inconsistency cannot be verified and the change would be stylistic.
- `about-pdf-feature-organize-description` — `toolkit/toolkit/about/aboutPDF.ftl` — auto-suggest (2026-11-09, string c6a50e2d): unreliable finding: "Seiten sortieren" is commonly used in German PDF tools for rearranging pages; the meaning is not materially changed.
- `default-browser-guidance-notification-body-instruction-win10` — `browser/browser/defaultBrowserNotification.ftl` — auto-suggest (2026-11-02, string 47f66f8b): The quoted label refers to the Windows 10 Settings > Default apps entry, which German Windows displays as "Webbrowser", not to Firefox's desktop-entry-generic-name.
- `ipprotection-site-inclusions-callout-title-lapsed-users` — `browser/browser/ipProtection.ftl` — auto-suggest (2026-11-09, string 4223ae8d): unreliable finding: "jetzt gezielt für einzelne Websites" conveys the per-site meaning; the finding itself admits the meaning is close.
- `migration-chrome-windows-password-import-step3` — `browser/browser/migrationWizard.ftl` — auto-suggest (2026-11-02, string fa53790f): The step describes Chrome's own password-export button, not Firefox's downloadFile.label, so matching Firefox's 'Datei speichern unter…' would be wrong.
- `pdf-features-notification` — `toolkit/toolkit/about/pdfFeaturesNotification.ftl` — auto-suggest (2026-11-09, string 7ef34357): unreliable finding: "noch einfacher" already conveys an improvement; adding "jetzt" is a stylistic preference.
- `prefs-syncing-off-3` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-09, string 50c3a023): unreliable finding: "auf dieses Gerät zu übertragen" is an acceptable idiomatic rendering of "get ... on this device".
- `restart-required-fix-answer` — `browser/browser/aboutRestartRequired.ftl` — auto-suggest (2026-11-09, string 794066fb): unreliable finding: "Den aktuellen Stand finden Sie im Bugzilla-Fehler" is a natural, acceptable rendering of following progress; the change would be stylistic.
- `smartwindow-group-tabs-loading` — `browser/browser/autoTabGrouping.ftl` — auto-suggest (2026-11-09, string bc0f7db5): unreliable finding: The German mirrors the English "Checking tabs for useful groups" closely; the claimed misreading is equally present in the source.
- `smartwindow-organize-tabs-button` — `browser/browser/autoTabGrouping.ftl` — auto-suggest (2026-11-09, string 8eed8b91): unreliable finding: "Tabs verwalten" is a plausible German rendering of "Organize Tabs"; preferring "organisieren" is a terminology preference.
- `statePartiallyChecked` — `dom/chrome/accessibility/AccessFu.properties` — auto-suggest (2026-11-09, string d661d6e0): unreliable finding: Cannot confirm which term the de locale uses for the checked state elsewhere; "ausgewählt" is commonly used for checkboxes in German UI.
- `sync-syncing-across-devices-heading-3` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-09, string 58ab2cc1): unreliable finding: As a heading over the list of data types synced on this device, the participle phrasing is an acceptable rendering.
- `toolbox-local-mode-notice` — `devtools/client/toolbox.ftl` — auto-suggest (2026-11-09, string fc9d2a5f): unreliable finding: "Lokalen Modus" is the grammatically required accusative inflection of the label "Lokaler Modus" after "über den", so the UI name remains recognizable.
- `user-context-personal2` — `toolkit/toolkit/global/contextual-identity.ftl` — auto-suggest (2026-11-02, string 92c79088): "Freizeit" is the long-established German Firefox name for the Personal container (paired with "Arbeit" for Work). It is a deliberate localization choice that keeps the private-vs-work contrast, not a mistranslation.
- `xslt-bad-value` — `dom/dom/xslt.ftl` — auto-suggest (2026-11-02, string cfe5ead7): The string is an XSLT attribute-value error and contains no history term, so "Chronik" is irrelevant.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/de/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (43)

- `appmenuitem-new-window` — `browser/browser/appmenu.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `toolbar-button-email-link` — `browser/browser/browser.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `toolbar-button-open-file` — `browser/browser/browser.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `toolbar-button-save-page` — `browser/browser/browser.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `urlbar-result-market-opt-in-description` — `browser/browser/browser.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `urlbar-web-notifications-blocked` — `browser/browser/browser.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `genai-settings-chat-chatgpt-links` — `browser/browser/genai.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `genai-shortcuts-selected-warning` — `browser/browser/genai.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `ipprotection-message-bandwidth-warning-mb` — `browser/browser/ipProtection.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `menu-file-new-window` — `browser/browser/menubar.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `newtab-privacy-trackers-blocked-today` — `browser/browser/newtab/newtab.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `newtab-sports-widget-cancelled` — `browser/browser/newtab/newtab.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `newtab-sports-widget-suspended` — `browser/browser/newtab/newtab.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `containers-card-header2` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `containers-disable-alert-title` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `containers-remove-alert-msg` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `content-blocking-rfp-incompatibility-warning` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `preferences-etp-custom-cookie-behavior-block-all-cross-site-cookies` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `preferences-etp-level-standard` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03
- `preferences-etp-rfp-warning-message` — `browser/browser/preferences/preferences.ftl` — raised by `legacy`, withdrawn 2026-09-03

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (68)

- `restart-required-why-now-answer` — `browser/browser/aboutRestartRequired.ftl` — fixed 2026-11-16
- `permissions-allow-app-links` — `browser/browser/preferences/preferences.ftl` — fixed 2026-11-16
- `EditContextCharacterBoundsWarning` — `dom/chrome/dom/dom.properties` — fixed 2026-11-16
- `download-ui-confirm-quit-title` — `toolkit/toolkit/downloads/downloadUI.ftl` — fixed 2026-11-16
- `search-engine-list` — `browser/browser/preferences/preferences.ftl` — fixed 2026-11-09
- `sync-engine-settings2` — `browser/browser/preferences/preferences.ftl` — fixed 2026-11-09
- `sync-engine-tabs2` — `browser/browser/preferences/preferences.ftl` — fixed 2026-11-09
- `tab-context-close-duplicate-tabs-alt` — `browser/browser/tabContextMenu.ftl` — fixed 2026-11-09
- `dom-manifest-scope-not-same-origin` — `dom/dom/manifest.ftl` — fixed 2026-11-09
- `dom-manifest-start-url-should-be-same-origin` — `dom/dom/manifest.ftl` — fixed 2026-11-09
- `newtab-wallpaper-firefox-sky-light` — `browser/browser/newtab/newtab.ftl` — fixed 2026-11-05
- `pdf-features-notification-message` — `toolkit/toolkit/about/pdfFeaturesNotification.ftl` — fixed 2026-11-05
- `restart-required-see-more-button` — `browser/browser/aboutRestartRequired.ftl` — fixed 2026-11-03
- `appmenu-fxa-sign-in-promo-link` — `browser/browser/appmenu.ftl` — fixed 2026-11-03
- `content-analysis-indicator-tooltip` — `browser/browser/browser.ftl` — fixed 2026-11-03
- `ip-protection-description-1` — `browser/browser/ipProtection.ftl` — fixed 2026-11-03
- `ip-protection-site-rules-button-1` — `browser/browser/ipProtection.ftl` — fixed 2026-11-03
- `ipprotection-site-inclusions-callout-description-lapsed-users` — `browser/browser/ipProtection.ftl` — fixed 2026-11-03
- `onboarding-refresh-fro-import-header` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-11-03
- `onboarding-refresh-terms-of-use-with-links` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-11-03
- `speech-recognition-model-download-progress-message` — `browser/browser/permissions.ftl` — fixed 2026-11-03
- `policy-PasswordManagerEnabled2` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-11-03
- `more-from-moz-firefox-enterprise-card` — `browser/browser/preferences/moreFromMozilla.ftl` — fixed 2026-11-03
- `addressbar-skip-result-menu-on-tab` — `browser/browser/preferences/preferences.ftl` — fixed 2026-11-03
- `splitter.label` — `devtools/client/components.properties` — fixed 2026-11-03
- `SpeechRecognitionBlockedByAIControlsWarning` — `dom/chrome/dom/dom.properties` — fixed 2026-11-03
- `ip-protection-description-1` — `browser/browser/ipProtection.ftl` — fixed 2026-09-07
- `containers-sites-card-header` — `browser/browser/preferences/preferences.ftl` — fixed 2026-09-07
- `newtab-stocks-watchlist-full` — `browser/browser/newtab/newtab.ftl` — fixed 2026-09-03
- `webauthn-uv-invalid-long-prompt` — `browser/browser/webauthnDialog.ftl` — fixed 2026-09-03
- `about-logins-import-dialog-items-no-change2` — `browser/browser/aboutLogins.ftl` — fixed 2026-08-24
- `network-proxy-connection-description` — `browser/browser/preferences/preferences.ftl` — fixed 2026-08-24
- `manifest-icon-img-title-no-sizes` — `devtools/client/application.ftl` — fixed 2026-08-24
- `pocket-panel-saved-error-tag-length` — `browser/browser/aboutPocket.ftl` — fixed 2026-07-27
- `site-permission-install-first-prompt-midi-message` — `browser/browser/addonNotifications.ftl` — fixed 2026-07-27
- `popup-warning-exceeded-message` — `browser/browser/browser.ftl` — fixed 2026-07-27
- `content-sharing-modal-sign-in-2` — `browser/browser/contentSharing.ftl` — fixed 2026-07-27
- `customkeys-conflict-confirm-body` — `browser/browser/customkeys.ftl` — fixed 2026-07-27
- `default-browser-guidance-notification-title` — `browser/browser/defaultBrowserNotification.ftl` — fixed 2026-07-27
- `migration-no-permissions-instructions` — `browser/browser/migrationWizard.ftl` — fixed 2026-07-27
