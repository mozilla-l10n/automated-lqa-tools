# Firefox l10n QA — el

| | |
|---|---|
| **Generated** | 2026-12-28 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `118010a06852` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `4997043ee311` |
| **Previous run** | 2026-12-22 @ `2c40629392b6` |
| **Mode** | incremental |
| **Strings reviewed this run** | 19 of 18,789 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for el: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (0)

_No new findings._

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
| Files | 366 |
| Strings | 18,789 |
| Missing strings | 266 |
| Obsolete strings | 0 |
| Files absent from the locale | 1 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 0 |
| Text quoting a UI label that no longer matches | 2 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 1 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

**266 strings** are not translated yet, concentrated in:

- `browser/browser/aiWindow.ftl` — 87
- `browser/browser/customWidgets.ftl` — 45
- `browser/browser/newtab/newtab.ftl` — 26
- `browser/browser/preferences/preferences.ftl` — 22
- `toolkit/toolkit/about/aboutNetworking.ftl` — 15
- `browser/browser/newtab/onboarding.ftl` — 9
- `browser/browser/ipProtection.ftl` — 7
- `toolkit/toolkit/about/aboutProcesses.ftl` — 6
- `browser/browser/sidebar.ftl` — 6
- `devtools/client/toolbox.ftl` — 4
- `toolkit/toolkit/firefoxlabs/features.ftl` — 4
- `browser/browser/aiFeatures.ftl` — 4

**Files absent from the locale:**

- `browser/browser/customWidgets.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `guillemet` 1350, `curly-single` 120, `straight-double` 25, `curly-double` 2 | **guillemet** |
| apostrophe | `typographic` 128, `straight` 5 | **typographic** |
| ellipsis | `char` 456 | **char** |
| dash | `em` 72, `en` 2 | **em** |
| nbsp | `total` 21, `before-punctuation` 2, `space-before-punctuation` 6 | **total** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (281)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 127 |
| 2 | Wrong content (says something other than the English) | 112 |
| 3 | Degraded language (grammar, spelling, terminology) | 39 |
| 4 | Cosmetic (typography, spacing) | 3 |

### A. Functional, markup, variables & plurals

- `smart-window-closed-tabs-summary` — `browser/browser/aiWindowContent.ftl` — Plural variant mixes a singular noun with a plural verb.
    - Current: `Αυτό ήταν! Η καρτέλα έκλεισαν.`
    - Source: `{$count ->} [one] Done! Tab closed. [other] Done! Tabs closed.`
    - Suggest: `Αυτό ήταν! Οι καρτέλες έκλεισαν.`
    - The [other] variant of “Done! Tabs closed.” keeps the singular subject «Η καρτέλα» from the [one] variant while using the plural verb «έκλεισαν», so the plural case reads ungrammatically and states the wrong number.
- `taskbar-tabs-gaming-callout-title-v3` — `browser/browser/featureCallout.ftl` — “taskbar” rendered as “toolbar” (γραμμή εργαλείων).
    - Current: `Επιστρέψτε στα παιχνίδια από τη γραμμή εργαλείων`
    - Source: `Get back to gaming from your taskbar`
    - Suggest: `Επιστρέψτε στα παιχνίδια από τη γραμμή εργασιών`
    - en-US is “Get back to gaming from your taskbar”. The matching subtitle and sibling strings use «γραμμή εργασιών»; «γραμμή εργαλείων» names the toolbar instead.
- `taskbar-tabs-media-callout-title` — `browser/browser/featureCallout.ftl` — “taskbar” rendered as “toolbar” (γραμμή εργαλείων) in a Taskbar Tabs callout.
    - Current: `Επιστρέψτε στη ροή από τη γραμμή εργαλείων`
    - Source: `Get back to streaming from your taskbar`
    - Suggest: `Επιστρέψτε στη ροή από τη γραμμή εργασιών`
    - en-US is “Get back to streaming from your taskbar”. Everywhere else in this file the locale renders taskbar as «γραμμή εργασιών»; «γραμμή εργαλείων» is the browser toolbar, pointing the user at the wrong UI element.
- `ipprotection-summer-promo-offramp-set-to-default-primary-button` — `browser/browser/ipProtection.ftl` — Button label is in the past tense, asserting the action already happened.
    - Current: `Ορίστηκε ως προεπιλογή`
    - Source: `Set to default`
    - Suggest: `Ορισμός ως προεπιλογή`
    - en-US “Set to default” is the action label of a button that sets Firefox as default. «Ορίστηκε» means “was set as default”, telling the user the change is already done. Other default-browser buttons in the tree use «Ορισμός ως προεπιλογή».
- `windows-10-eos-callout-addons-title` — `browser/browser/newtab/asrouter.ftl` — The positive "big impacts" is rendered with a word that in Greek denotes negative repercussions.
    - Current: `μεγάλες επιπτώσεις`
    - Source: `Try add-ons: simple upgrades, big impacts`
    - Suggest: `μεγάλα οφέλη`
    - «επιπτώσεις» is standardly used for adverse consequences, so the promotional headline "simple upgrades, big impacts" reads as "simple upgrades, big repercussions".
- `windows-10-eos-sync-callout-privacy-screen-2-subtitle` — `browser/browser/newtab/asrouter.ftl` — "your data and privacy settings" is collapsed into "data and privacy settings", dropping the data itself.
    - Current: `τις ρυθμίσεις δεδομένων και απορρήτου`
    - Source: `Backing up { -brand-shorter-name } makes it easy to bring your data and privacy settings with you.`
    - Suggest: `τα δεδομένα και τις ρυθμίσεις απορρήτου σας`
    - The en-US promises you can bring both your data and your privacy settings; the Greek genitive makes «δεδομένων» a modifier of «ρυθμίσεις», so only settings are carried over.
- `newtab-privacy-message-info-6` — `browser/browser/newtab/newtab.ftl` — The hedged "but other browsers might" is turned into a flat assertion that other browsers do sell user data.
    - Current: `σε αντίθεση με άλλα προγράμματα περιήγησης`
    - Source: `Keep your data with { -brand-short-name }. We never sell it, but other browsers might.`
    - Suggest: `αλλά άλλα προγράμματα περιήγησης ίσως το κάνουν`
    - en-US says "We never sell it, but other browsers might" — a possibility about competitors. «σε αντίθεση με άλλα προγράμματα περιήγησης» ("unlike other browsers") states as fact that the others sell user data, an accusation the source does not make.
- `newtab-section-blocked-button` — `browser/browser/newtab/newtab.ftl` — The "Blocked" state label is translated identically to the "Block" action button, so the toggle gives no indication that the topic is already blocked.
    - Current: `newtab-section-blocked-button = Φραγή`
    - Source: `Blocked`
    - Suggest: `newtab-section-blocked-button = Αποκλεισμένο`
    - en-US distinguishes Block / Blocked / Unblock; el renders both newtab-section-block-button and newtab-section-blocked-button as «Φραγή». The sibling follow trio correctly distinguishes action from state («Ακολουθήστε» vs «Ακολουθείται»), so the blocked state should likewise be a state form, not the action noun.
- `fx-backup-confirmation-screen-all-data-item-text-2` — `browser/browser/newtab/onboarding.ftl` — "Saved to your device" is rendered in the past tense, telling the user the backup has already been written.
    - Current: `fx-backup-confirmation-screen-all-data-item-text-2 = Αποθηκεύτηκε στη συσκευή σας`
    - Source: `Saved to your device`
    - Suggest: `fx-backup-confirmation-screen-all-data-item-text-2 = Αποθήκευση στη συσκευή σας`
    - This screen confirms a scheduled backup («Η δημιουργία του αντιγράφου ασφαλείας σας έχει προγραμματιστεί», starting "in a few minutes"); the aorist «Αποθηκεύτηκε» says it has already happened, unlike the sibling bullets which stay in the present («Περιλαμβάνονται…»).
- `fx-backup-confirmation-screen-easy-setup-item-text-2` — `browser/browser/newtab/onboarding.ftl` — "Saved to your device" is rendered in the past tense, telling the user the backup has already been written.
    - Current: `fx-backup-confirmation-screen-easy-setup-item-text-2 = Αποθηκεύτηκε στη συσκευή σας`
    - Source: `Saved to your device`
    - Suggest: `fx-backup-confirmation-screen-easy-setup-item-text-2 = Αποθήκευση στη συσκευή σας`
    - Same defect as the all-data variant: the backup is only scheduled at this point, but «Αποθηκεύτηκε» states it is already saved.
- `places-by-day-and-site` — `browser/browser/places.ftl` — "By Date and Site" is rendered as "by date and page".
    - Current: `Κατά ημερομηνία και σελίδα`
    - Source: `accesskey: t label: By Date and Site`
    - Suggest: `Κατά ημερομηνία και ιστότοπο`
    - «σελίδα» means page, not site; the adjacent places-by-site in the same menu correctly uses «Κατά ιστότοπο» for "By Site".
- `policy-DisabledCiphers` — `browser/browser/policies/policies-descriptions.ftl` — "Disable ciphers" is rendered as "disable encryption", describing a far broader effect than the policy has.
    - Current: `policy-DisabledCiphers = Απενεργοποίηση κρυπτογράφησης.`
    - Source: `Disable ciphers.`
    - Suggest: `policy-DisabledCiphers = Απενεργοποίηση αλγορίθμων κρυπτογράφησης.`
    - The policy disables individual TLS ciphers, not encryption as such. Elsewhere in the tree "cipher" is rendered «αλγόριθμος κρυπτογράφησης» (toolkit/toolkit/neterror/nsserrors.ftl), so an administrator reading «Απενεργοποίηση κρυπτογράφησης» is told the policy turns encryption off.
- `connection-dns-over-https-url-custom` — `browser/browser/preferences/connection.ftl` — Tooltip says DNS resolution “instead of HTTPS” rather than “over HTTPS”.
    - Current: `Εισάγετε το προτιμώμενο URL σας για επίλυση DNS αντί HTTPS`
    - Source: `accesskey: C label: Custom tooltiptext: Enter your preferred URL for resolving DNS over HTTPS`
    - Suggest: `Εισαγάγετε το προτιμώμενο URL σας για επίλυση DNS μέσω HTTPS`
    - en-US is “Enter your preferred URL for resolving DNS over HTTPS”. “αντί HTTPS” means “instead of HTTPS”, reversing the feature; the sibling string connection-dns-over-https-url-item-default correctly uses “μέσω HTTPS”.
- `connection-proxy-socks` — `browser/browser/preferences/connection.ftl` — “SOCKS Host” rendered as “SOCKS system”.
    - Current: `Σύστημα SOCKS`
    - Source: `(value): SOCKS Host accesskey: C`
    - Suggest: `Διακομιστής SOCKS`
    - The field takes the SOCKS host name/address. “Σύστημα” means “system”, not “host”; the locale renders “hostname” as “όνομα κεντρικού υπολογιστή” elsewhere (permissions-invalid-uri-title).
- `autofill-address-department` — `browser/browser/preferences/formAutofill.ftl` — Administrative “Department” rendered as “Τμήμα” (an office department).
    - Current: `Τμήμα`
    - Source: `Department`
    - Suggest: `Διαμέρισμα`
    - The developer comment narrows this to the primary administrative division of Nicaragua/Colombia; «Τμήμα» means a department/section of an organisation, not a territorial division.
- `autofill-payment-methods-require-device-sign-in-checkbox` — `browser/browser/preferences/preferences.ftl` — Access key `o` of `autofill-payment-methods-require-device-sign-in-checkbox` is not present in its label
    - Current: `o`
    - Source: `accesskey: o label: Require device sign-in to autofill`
    - The label is “Απαιτείται σύνδεση συσκευής για αυτόματη συμπλήρωση”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `browsing-use-full-keyboard-navigation` — `browser/browser/preferences/preferences.ftl` — “form controls” narrowed to “form buttons”.
    - Current: `μετακίνηση της εστίασης μεταξύ κουμπιών φόρμας και συνδέσμων`
    - Source: `accesskey: t label: Use the tab key to move focus between form controls and links`
    - Suggest: `μετακίνηση της εστίασης μεταξύ στοιχείων ελέγχου φόρμας και συνδέσμων`
    - en-US “between form controls and links”; Tab moves focus between all form controls (text fields, checkboxes, selects), not just buttons.
- `containers-remove-alert-title` — `browser/browser/preferences/preferences.ftl` — Dialog title says “Remove container tab?” instead of “Remove this container?”
    - Current: `Αφαίρεση θεματικής καρτέλας;`
    - Source: `Remove This Container?`
    - Suggest: `Αφαίρεση θεματικής ενότητας;`
    - en-US “Remove This Container?”. The dialog removes the container itself, and the body/buttons of the same dialog correctly use “θεματική ενότητα” (containers-remove-ok-button). The title states a different object (a tab).
- `history-remember-option-never2` — `browser/browser/preferences/preferences.ftl` — “Never remember history” rendered as “Delete history”.
    - Current: `Διαγραφή ιστορικού`
    - Source: `description: Every window acts like a private window. When on, extensions need to be allowed. label: Never remember history`
    - Suggest: `Να μην διατηρείται ιστορικό`
    - The option makes every window behave like a private window so history is never recorded; the Greek label tells the user history will be deleted, which is a different action from what the setting does.
- `home-prefs-highlights-option-most-recent-download` — `browser/browser/preferences/preferences.ftl` — Singular “Most recent download” rendered as plural.
    - Current: `Πιο πρόσφατες λήψεις`
    - Source: `label: Most recent download`
    - Suggest: `Πιο πρόσφατη λήψη`
    - en-US is singular “Most recent download”; the option surfaces a single item.
- `set-background-span` — `browser/browser/setDesktopBackground.ftl` — The wallpaper "Span" option is rendered as «Διάστημα» (interval/space).
    - Current: `Διάστημα`
    - Source: `label: Span`
    - Suggest: `Επέκταση`
    - The comment asks to match Windows' own Desktop Background wording; «Διάστημα» means a gap or interval and does not describe a wallpaper stretched across multiple monitors.
- `sidebar-opentabs-sort-option-order` — `browser/browser/sidebar.ftl` — "Tab order" is rendered as "Tab sorting", which does not name the sort option.
    - Current: `Ταξινόμηση καρτελών`
    - Source: `label: Tab order`
    - Suggest: `Σειρά καρτελών`
    - The comment says this option lists tabs in the order they appear on the tab strip; it sits under the heading «Ταξινόμηση κατά», so repeating «Ταξινόμηση» as the option name states no criterion, while the source names the tab-strip order.
- `split-view-menuitem-separate-tabs` — `browser/browser/tabbrowser.ftl` — "Separate Tabs" (undo the split view) is rendered as "Διαχωρισμός καρτελών", which reads as "Split tabs" — the opposite action.
    - Current: `Διαχωρισμός καρτελών`
    - Source: `label: Separate Tabs`
    - Suggest: `Αναίρεση διαχωρισμού προβολής`
    - The developer comment states "Separate" is a verb, as in "separate the split view tabs and display them normally". The locale uses «διαχωρισμός προβολής» throughout this file for *creating* a split view (tab-context-add-split-view = «Έναρξη διαχωρισμού προβολής»), and uses «Αναίρεση διαχωρισμού προβολής» for the equivalent separate action (tab-context-separate-split-view). So «Διαχωρισμός καρτελώ…
- `unblockTypeMalware` — `browser/chrome/browser/downloads/downloads.properties` — Certain harm («will harm») weakened to possible harm («may harm»)
    - Current: `που ενδέχεται να βλάψει τον υπολογιστή σας`
    - Source: `This file contains a virus or other malware that will harm your computer.`
    - Suggest: `που θα βλάψει τον υπολογιστή σας`
    - The en-US asserts the malware will harm the computer; the Greek downgrades it to a possibility, which also makes it indistinguishable from the weaker blockedPotentiallyUnwanted warning.
- `ComponentsText` — `browser/installer/override.properties` — "uncheck the components you don’t want" is rendered as "remove those you don’t want".
    - Current: `καταργήστε αυτά που δεν θέλετε`
    - Source: `Check the components you want to install and uncheck the components you don’t want to install. $_CLICK`
    - Suggest: `αποεπιλέξτε αυτά που δεν θέλετε`
    - «καταργήστε» on its own means abolish/remove, not clear the checkbox; the instruction reads as deleting components rather than deselecting them.
- `about-debugging-runtime-profile-button2` — `devtools/client/aboutdebugging.ftl` — The “Profile performance” action button turned into the noun phrase “profile performance (of the profile)”.
    - Current: `Επιδόσεις προφίλ`
    - Source: `Profile performance`
    - Suggest: `Καταγραφή επιδόσεων`
    - In English this is a verb+object label for the button that opens the profiler; the Greek reads as “the profile’s performance”, so the button no longer names an action.
- `accessibility-text-label-issue-figure` — `devtools/client/accessibility.ftl` — “Figures” (<figure> elements) translated as “numbers”.
    - Current: `Οι αριθμοί με προαιρετικές λεζάντες`
    - Source: `Figures with optional captions should be labeled. <a>Learn more</a>`
    - Suggest: `Τα σχήματα/εικόνες με προαιρετικές λεζάντες`
    - The check is about <figure> elements with captions; «αριθμοί» means numerals, which makes the accessibility advice unintelligible.
- `accessibility.toolbar.displayTabbingOrder.label` — `devtools/client/accessibility.properties` — “Tabbing order” (keyboard Tab focus order) is rendered as the order of browser tabs.
    - Current: `Εμφάνιση σειράς καρτελών`
    - Source: `Show Tabbing Order`
    - Suggest: `Εμφάνιση σειράς εστίασης (Tab)`
    - “Tabbing order” is the sequence in which elements receive focus with the Tab key; «καρτέλες» are browser tabs. The tooltip repeats the error («σειράς καρτελών και του ευρετηρίου καρτελών»), so the whole a11y feature is described as being about tabs.
- `serviceworker-empty-suggestions2` — `devtools/client/application.ftl` — “step through your service worker registration in the Debugger” rendered as “log/record your service worker in the Debugger”.
    - Current: `να καταγράψετε το service worker σας στον <span>Έλεγχο σφαλμάτων</span>`
    - Source: `If the current page should have a service worker, you could look for errors in the <a>Console</a> or step through your service worker registration in the <span>Debugger</span>.`
    - Suggest: `να εκτελέσετε βήμα προς βήμα την εγγραφή του service worker σας στον <span>Έλεγχο σφαλμάτων</span>`
    - The source tells the user to step through the registration code in the debugger; «να καταγράψετε» means to record/log it, which is a different action and loses the word “registration”.
- `boxmodel.offsetParent.title` — `devtools/client/boxmodel.properties` — “Offset parent of the selected element” rendered as “offset of the parent of the selected element”.
    - Current: `Μετατόπιση γονέα επιλεγμένου στοιχείου`
    - Source: `Offset parent of the selected element`
    - Suggest: `Γονικό στοιχείο μετατόπισης (offset parent) του επιλεγμένου στοιχείου`
    - “Offset parent” is a single concept (the positioned ancestor); the Greek makes «μετατόπιση» the head noun, so the tooltip describes a displacement value rather than the previewed DOM node. The matching label uses yet another word («απόσταση»).
- `editor.addLogPoint` — `devtools/client/debugger.properties` — “Add log” (log point) rendered as “Add log file”.
    - Current: `Προσθήκη αρχείου καταγραφής`
    - Source: `Add log`
    - Suggest: `Προσθήκη καταγραφής`
    - The gutter item adds a log point / log message, not a log file; the same wrong «αρχείο καταγραφής» is used in editor.editLogPoint and the log point placeholder.
- `pauseOnCaughtExceptionsItem` — `devtools/client/debugger.properties` — “caught exceptions” rendered as “anticipated/expected exceptions”.
    - Current: `Παύση σε προβλεπόμενες εξαιρέσεις`
    - Source: `Pause on caught exceptions`
    - Suggest: `Παύση σε εξαιρέσεις που εντοπίζονται (caught)`
    - “Caught” means handled by a catch block; «προβλεπόμενες» (foreseen/expected) describes a different condition and misstates when the debugger will pause.
- `watchExpressions.header` — `devtools/client/debugger.properties` — “Watch expressions” rendered as “Watch exceptions”.
    - Current: `Παρακολούθηση εξαιρέσεων`
    - Source: `Watch expressions`
    - Suggest: `Εκφράσεις παρακολούθησης`
    - «εξαιρέσεις» = exceptions, not expressions; the sidebar pane header then names a completely different debugger concept, while related strings correctly use «έκφραση παρακολούθησης».
- `dropShadowPlaceholder` — `devtools/client/filterwidget.properties` — The drop-shadow value order is scrambled and “radius” becomes a genitive modifier of “color”.
    - Current: `χρώμα ακτίνας x y`
    - Source: `x y radius color`
    - Suggest: `x y ακτίνα χρώμα`
    - The placeholder documents the expected CSS argument order (x y radius color); the Greek reverses it and reads as “colour of radius x y”, so it tells the developer to type the values in the wrong order.
- `fontinspector.letterSpacingLabel` — `devtools/client/font-inspector.properties` — Letter spacing labelled «Διάστιχο», which means line spacing.
    - Current: `Διάστιχο`
    - Source: `Spacing`
    - Suggest: `Απόσταση χαρακτήρων`
    - The comment says this control changes letter spacing; «διάστιχο» is the typographic term for leading/line spacing and collides with the adjacent «Ύψος γραμμής» control.
- `eventsTooltip.Capturing` — `devtools/client/inspector.properties` — The DOM event “Capturing” phase rendered as “Recording/registration”.
    - Current: `Εγγραφή`
    - Source: `Capturing`
    - Suggest: `Σύλληψη`
    - Paired with «Διάδοση» for Bubbling, this labels the capture phase of event propagation; «Εγγραφή» means recording or registration and names a different concept.
- `inspectorCopyCSSSelector.label` — `devtools/client/inspector.properties` — “CSS Selector” rendered as “CSS selection/choice”.
    - Current: `Επιλογή CSS`
    - Source: `CSS Selector`
    - Suggest: `Επιλογέας CSS`
    - In the Copy submenu this item copies the element’s CSS selector; «Επιλογή CSS» reads as “Select CSS”. Other files use the correct «Επιλογέας CSS» (e.g. inspectNodeDesc, styleinspector.contextmenu.copySelector).
- `heapview.field.shallowSize` — `devtools/client/memory.properties` — “Shallow Size” rendered as “Shadow size”.
    - Current: `Μέγεθος σκιάς (Bytes)`
    - Source: `Shallow Size (Bytes)`
    - Suggest: `Ρηχό μέγεθος (Bytes)`
    - «σκιά» means shadow; the column shows the object’s own size (per its tooltip), so the header names a non-existent metric.
- `toolbar.viewing-individuals` — `devtools/client/memory.properties` — “individuals” (individual heap nodes) rendered as “persons”.
    - Current: `⁂ Προβολή ατόμων στην ομάδα`
    - Source: `⁂ Viewing individuals in group`
    - Suggest: `⁂ Προβολή μεμονωμένων κόμβων στην ομάδα`
    - «άτομα» means people; tree-item.view-individuals.tooltip in the same panel correctly uses «μεμονωμένων κόμβων».
- `netmonitor.custom.headers` — `devtools/client/netmonitor.properties` — “Request Headers” label rendered as “Response headers”.
    - Current: `Κεφαλίδες απόκρισης:`
    - Source: `Request Headers`
    - Suggest: `Κεφαλίδες αιτήματος:`
    - The comment says this label sits above the request headers entry of the custom request form; the Greek names the opposite side of the exchange.
- `netmonitor.custom.query` — `devtools/client/netmonitor.properties` — “Query String” rendered as “query thread”.
    - Current: `Νήμα ερώτησης`
    - Source: `Query String`
    - Suggest: `Συμβολοσειρά ερωτήματος`
    - “String” here is a character string, not a thread of execution; «νήμα» is the word used for threads elsewhere in DevTools, so the field label names an unrelated concept.
- `netmonitor.search.toolbar.clear` — `devtools/client/netmonitor.properties` — “Clear Search Results” rendered as “Close search results”.
    - Current: `Κλείσιμο αποτελεσμάτων αναζήτησης`
    - Source: `Clear Search Results`
    - Suggest: `Εκκαθάριση αποτελεσμάτων αναζήτησης`
    - The button clears the results list; rendering it as “close” makes it indistinguishable from the adjacent close-panel button, which is also «Κλείσιμο…».
- `netmonitor.toolbar.requestBlocking` — `devtools/client/netmonitor.properties` — “Request Blocking” inverted to “blocking requirement/request for blocking”.
    - Current: `Απαίτηση φραγής`
    - Source: `Request Blocking`
    - Suggest: `Φραγή αιτημάτων`
    - “Request” is the object being blocked, not a demand; the button tooltip now describes a requirement rather than the feature that blocks network requests.
- `netmonitor.toolbar.scheme` — `devtools/client/netmonitor.properties` — The URL “Scheme” column renamed “diagram/outline”.
    - Current: `Σχεδιάγραμμα`
    - Source: `Scheme`
    - Suggest: `Σχήμα (scheme)`
    - The column shows the URL scheme (http, https…); «σχεδιάγραμμα» means a sketch or diagram.
- `perftools-thread-timer` — `devtools/client/perftools.ftl` — “The thread handling timers” reversed into “the timers handling threads”.
    - Current: `Τα χρονόμετρα χειρισμού νημάτων (setTimeout, setInterval, nsITimer)`
    - Source: `title: The thread handling timers (setTimeout, setInterval, nsITimer)`
    - Suggest: `Το νήμα που χειρίζεται τα χρονόμετρα (setTimeout, setInterval, nsITimer)`
    - The head noun and the object are swapped, so the tooltip describes timers that manage threads instead of the thread that runs timers.
- `options-sourceeditor-tabsize-label` — `devtools/client/toolbox-options.ftl` — Editor “Tab size” rendered as “tab (browser tab) size”.
    - Current: `Μέγεθος καρτέλας`
    - Source: `Tab size`
    - Suggest: `Μέγεθος στηλοθέτη`
    - This setting controls the width of the Tab indentation character, not a browser tab; the adjacent tooltip repeats the error («χαρακτήρα καρτέλας»).
- `accessibility.text.label.issue.figure` — `devtools/shared/accessibility.properties` — “Figures” (<figure> elements) translated as “numbers”.
    - Current: `Οι αριθμοί με προαιρετικές λεζάντες πρέπει να φέρουν ετικέτα.`
    - Source: `Figures with optional captions should be labeled.`
    - Suggest: `Τα σχήματα με προαιρετικές λεζάντες πρέπει να φέρουν ετικέτα.`
    - Same defect as accessibility-text-label-issue-figure: <figure> elements are rendered as “numbers”.
- `whypaused-interrupted` — `devtools/shared/debugger-paused-reasons.ftl` — “Paused at Execution” rendered as “Paused on the exception”.
    - Current: `Έγινε παύση στην εξαίρεση`
    - Source: `Paused at Execution`
    - Suggest: `Έγινε παύση κατά την εκτέλεση`
    - The debugger overlay would tell the user it stopped on an exception when it actually paused at a JS execution point; it also duplicates whypaused-exception.
- `screenshotNoSelectorMatchWarning` — `devtools/shared/screenshot.properties` — “selector” rendered as “selection tool”.
    - Current: `Το εργαλείο επιλογής ‘%S’ δεν αντιστοιχεί σε κανένα στοιχείο της σελίδας.`
    - Source: `The ‘%S’ selector does not match any element on the page.`
    - Suggest: `Ο επιλογέας ‘%S’ δεν αντιστοιχεί σε κανένα στοιχείο της σελίδας.`
    - %S is the CSS selector the user passed; the same file renders “CSS selector” correctly as «Επιλογέας CSS» in inspectNodeDesc.
- `rule.selectorSpecificity.title` — `devtools/shared/styleinspector.properties` — CSS “Specificity” rendered as “Accuracy”.
    - Current: `Ακρίβεια: %S`
    - Source: `Specificity: %S`
    - Suggest: `Ειδικότητα: %S`
    - The tooltip shows the computed specificity triple of a selector; «ακρίβεια» means precision/accuracy and names a different property.
- `logpoint.title` — `devtools/shared/webconsole.properties` — “Logpoints” rendered as “connection points”.
    - Current: `Σημεία σύνδεσης από τον έλεγχο σφαλμάτων`
    - Source: `Logpoints from the debugger`
    - Suggest: `Σημεία καταγραφής από τον έλεγχο σφαλμάτων`
    - «σύνδεση» means connection; the tooltip identifies console output coming from debugger log points, so it names an unrelated concept.
- `press` — `dom/chrome/accessibility/mac/accessible.properties` — “Press” rendered as “long press”.
    - Current: `Παρατεταμένο πάτημα`
    - Source: `Press`
    - Suggest: `Πάτημα`
    - The accessibility action is a plain press; «Παρατεταμένο» adds a duration the source does not have and names a different gesture to screen-reader users.
- `press` — `dom/chrome/accessibility/unix/accessible.properties` — “Press” rendered as “long press”.
    - Current: `Παρατεταμένο πάτημα`
    - Source: `Press`
    - Suggest: `Πάτημα`
    - Same defect as in the mac/win variants: the action name describes a long press, not the press action the source names.
- `press` — `dom/chrome/accessibility/win/accessible.properties` — “Press” rendered as “long press”.
    - Current: `Παρατεταμένο πάτημα`
    - Source: `Press`
    - Suggest: `Πάτημα`
    - Same defect as in the mac/unix variants: «Παρατεταμένο» names a different gesture than the accessibility action “Press”.
- `RequestStorageAccessSandboxed` — `dom/chrome/dom/dom.properties` — A prohibition is rendered as a possibility.
    - Current: `Ενδέχεται να μην είναι δυνατή η κλήση του document.requestStorageAccess()`
    - Source: `document.requestStorageAccess() may not be called in a sandboxed iframe without allow-storage-access-by-user-activation in its sandbox attribute.`
    - Suggest: `Το document.requestStorageAccess() δεν μπορεί να κληθεί`
    - en-US “may not be called” is a prohibition, and every sibling string (RequestStorageAccessNested, RequestStorageAccessPermissionsPolicy) renders it as «δεν μπορεί να κληθεί»; here it reads as “it might not be possible”.
- `PESelectorGroupExtraCombinator` — `dom/chrome/layout/css.properties` — “Dangling combinator” rendered as “wavering combination”.
    - Current: `Αμφιταλαντευόμενος συνδυασμός.`
    - Source: `Dangling combinator.`
    - Suggest: `Μετέωρος συνδυαστής.`
    - “Combinator” is a CSS grammar term (>, +, ~), not a “combination”, and “dangling” means left hanging, not «αμφιταλαντευόμενος» (vacillating).
- `PESelectorGroupNoSelector` — `dom/chrome/layout/css.properties` — “Selector” rendered as «διαλογέας» (sorter).
    - Current: `Αναμένεται διαλογέας.`
    - Source: `Selector expected.`
    - Suggest: `Αναμενόταν επιλογέας.`
    - Everywhere else in this file “selector” is «επιλογέας»; «διαλογέας» is a different word (sorting machine) and is not a CSS term.
- `EncSpeculationFailMeta` — `dom/chrome/layout/htmlparser.properties` — “encoding” rendered as “encryption”.
    - Current: `τη μεταετικέτα που δήλωσε την κρυπτογράφηση`
    - Source: `The start of the document was reparsed, because there were non-ASCII characters before the meta tag that declared the encoding. The meta should be the first child of head without non-ASCII comments before.`
    - Suggest: `τη μεταετικέτα που δήλωσε την κωδικοποίηση`
    - The whole string is about character encoding declarations («κωδικοποίηση» throughout the file); «κρυπτογράφηση» means encryption and is a different concept.
- `CompositorAnimationWarningHasRenderingObserver` — `dom/chrome/layout/layout_errors.properties` — SVG “masking” rendered as “disguise”.
    - Current: `απόκομμα/μεταμφίεση SVG`
    - Source: `Animation cannot be run on the compositor because the element has rendering observers (-moz-element or SVG clipping/masking)`
    - Suggest: `αποκοπή/μάσκα SVG`
    - “SVG clipping/masking” are the CSS/SVG operations; «μεταμφίεση» means disguise and is not the SVG term.
- `3` — `dom/chrome/layout/xmlparser.properties` — “no root element found” loses “root”.
    - Current: `δεν βρέθηκε στοιχείο`
    - Source: `no root element found`
    - Suggest: `δεν βρέθηκε ριζικό στοιχείο`
    - The Expat error is specifically about the missing root element; “no element found” describes a different condition.
- _…and 36 more; see `state/` for the full list._

### B. Mistranslation, reversed meaning, wrong names & brand

- `about-logins-confirm-delete-dialog-message2` — `browser/browser/aboutLogins.ftl` — "It" (the saved password) is translated as «το αρχείο» ("the file").
    - Current: `Θα διαγραφεί το αρχείο`
    - Source: `This deletes it from { -brand-short-name } on every device that syncs your passwords. You can’t undo this.`
    - Suggest: `Θα διαγραφεί ο κωδικός πρόσβασης`
    - The developer comment says this dialog deletes one saved password; nothing about it is a file.
- `smart-window-model-section-v2` — `browser/browser/aiFeatures.ftl` — The label is the Italian word "Modello" instead of the Greek "Μοντέλο".
    - Current: `Modello`
    - Source: `description: Models are what power chats and actions. label: Model`
    - Suggest: `Μοντέλο`
    - en-US "Model" is rendered in Italian. Greek uses "μοντέλο", as the description of this same string and the other model strings do.
- `decoder-doctor-unsupported-libavcodec-message` — `browser/browser/browser.ftl` — The hedge "may be vulnerable" is rendered as a definite statement that libavcodec has security vulnerabilities.
    - Current: `παρουσιάζει ευπάθειες ασφάλειας`
    - Source: `libavcodec may be vulnerable or is not supported, and should be updated to play video.`
    - Suggest: `ενδέχεται να παρουσιάζει ευπάθειες`
    - en-US says libavcodec "may be vulnerable or is not supported"; the Greek asserts it is vulnerable, stating as fact what the source presents only as a possibility.
- `toolbar-button-new-private-window-without-shortcut` — `browser/browser/browser.ftl` — The tooltip says "Open in a new private browsing window" when the source says "Open a new private browsing window".
    - Current: `Άνοιγμα σε νέο παράθυρο ιδιωτικής περιήγησης`
    - Source: `label: New private window tooltiptext: Open a new private browsing window`
    - Suggest: `Άνοιγμα νέου παραθύρου ιδιωτικής περιήγησης`
    - The button opens a new private window. It does not open some item inside one. The Greek "σε" turns the action into opening something else in a new window. The jump-list string uses the correct construction, "Άνοιγμα νέου παραθύρου".
- `newtab-clock-widget-input-nickname2` — `browser/browser/newtab/newtab.ftl` — "Nickname" for a saved location is rendered as "Ψευδώνυμο" (pseudonym/alias), which the developer comment explicitly rules out.
    - Current: `Ψευδώνυμο (προαιρετικό)`
    - Source: `aria-label: Nickname (optional) description: {$count ->} [one] { $count } character left [other] { $count } characters left label: Nickname (optional) placeholder: Add a nickname`
    - Suggest: `Ετικέτα (προαιρετικό)`
    - The comment says the nickname is a user-defined label for a saved location such as Home or Office, and must not be translated as an alias. Ψευδώνυμο means pseudonym or alias. A label term such as Ετικέτα fits the meaning; the placeholder would need the same change (Προσθήκη ετικέτας).
- `sidebar-opentabs-sort-option-order2` — `browser/browser/sidebar.ftl` — "Tab order" is rendered as "Ταξινόμηση καρτελών" ("Sort tabs"), which names an action instead of a sort order.
    - Current: `Ταξινόμηση καρτελών`
    - Source: `accesskey: T label: Tab order`
    - Suggest: `Σειρά καρτελών`
    - The developer comment says this sort option lists tabs in the order they appear on the tab strip. The label should name that order ("Σειρά καρτελών"). "Ταξινόμηση καρτελών" reads as a generic sort command and doesn't tell the user which order they get.
- `tab-context-close-duplicate-tabs-alt` — `browser/browser/tabContextMenu.ftl` — "Duplicate Tabs" (an adjective describing tabs) is translated as the action "Copying tabs".
    - Current: `Αντιγραφή καρτελών`
    - Source: `accesskey: x label: Duplicate Tabs`
    - Suggest: `Διπλότυπες καρτέλες`
    - The developer comment says this item, under "Close Multiple", closes all duplicates of the selected tab. «Αντιγραφή καρτελών» means "copying/duplicating tabs", which is the opposite kind of action.
- `debugger-editor-continue-to-here` — `devtools/client/debugger.ftl` — «Συνέχεια εδώ» means 'continue here', not 'continue up to here'.
    - Current: `Συνέχεια εδώ`
    - Source: `accesskey: H label: Continue to here`
    - Suggest: `Συνέχεια έως εδώ`
    - The developer comment says execution resumes until it reaches the line. The Greek drops the 'until/up to' sense.
- `debugger-source-tree-remove-directory-root` — `devtools/client/debugger.ftl` — "Remove directory root" is rendered with "Διαγραφή" (delete), which suggests deleting the directory rather than unsetting it as the root.
    - Current: `Διαγραφή ριζικού καταλόγου`
    - Source: `accesskey: R label: Remove directory root`
    - Suggest: `Αφαίρεση ριζικού καταλόγου`
    - The action only clears the directory-root setting made by "Ορισμός ριζικού καταλόγου"; nothing is deleted. Nearby remove actions in the same file use "Αφαίρεση" (e.g. "Αφαίρεση παράκαμψης σεναρίου").
- `font-inspector-letter-spacing-label` — `devtools/client/font-inspector.ftl` — Letter spacing is translated as «Διάστιχο», which means line spacing (leading).
    - Current: `Διάστιχο`
    - Source: `Spacing`
    - Suggest: `Απόσταση χαρακτήρων`
    - The string id and its place among the font controls show that this label controls the spacing between letters. «Διάστιχο» means the space between lines, so it names a different setting and could be confused with the next label, «Ύψος γραμμής» (Line Height).
- `markup-context-menu-copy-css-selector` — `devtools/client/inspector.ftl` — "CSS Selector" is translated as "Επιλογή CSS", which means "CSS selection" rather than the selector itself.
    - Current: `Επιλογή CSS`
    - Source: `accesskey: S label: CSS Selector`
    - Suggest: `Επιλογέας CSS`
    - This item in the Copy submenu copies the element's CSS selector, which is the selector expression. In Greek a CSS selector is "επιλογέας". "Επιλογή" means a selection or choice, which is a different thing.
- `markup-context-menu-duplicate-node` — `devtools/client/inspector.ftl` — "Duplicate Node" is rendered as "Αντιγραφή κόμβου" (Copy Node), the same verb this menu uses for copying to the clipboard.
    - Current: `Αντιγραφή κόμβου`
    - Source: `accesskey: N label: Duplicate Node`
    - Suggest: `Δημιουργία διπλότυπου κόμβου`
    - Duplicating a node inserts a second copy into the document. In this context menu "Αντιγραφή" consistently means copying to the clipboard, so users can't tell the duplicate action from the copy actions.
- `memory-heap-field-shallow-size` — `devtools/client/memory.ftl` — "Shallow Size" is translated as "shadow size" (Μέγεθος σκιάς).
    - Current: `Μέγεθος σκιάς`
    - Source: `(value): Shallow Size (Bytes) title: The size of the object itself`
    - Suggest: `Ρηχό μέγεθος`
    - The developer comment says shallow size includes only the object itself. "σκιάς" means "of the shadow", which mixes up shallow and shadow.
- `memory-toolbar-view-tree-map` — `devtools/client/memory.ftl` — 'account for' is translated as «εξηγούν» ('explain') instead of 'represent / make up'.
    - Current: `τα μεγαλύτερα μπλοκ εξηγούν το μεγαλύτερο ποσοστό`
    - Source: `(value): Tree Map title: Visualize memory usage: larger blocks account for a larger percent of memory usage`
    - Suggest: `τα μεγαλύτερα μπλοκ αντιστοιχούν σε μεγαλύτερο ποσοστό`
    - In en-US, larger blocks represent a larger share of memory usage. «εξηγούν» means 'explain', which is a literal mistranslation of 'account for'.
- `network-request-list-copy-as-fetch` — `devtools/client/netmonitor.ftl` — The code name "Fetch" (the JavaScript Fetch API / fetch() call) is translated as «Λήψη» ("download").
    - Current: `Αντιγραφή ως «Λήψη»`
    - Source: `accesskey: F label: Copy as Fetch`
    - Suggest: `Αντιγραφή ως Fetch`
    - This command copies the request as a JavaScript fetch() call. "Fetch" is the name of the API and should stay as it is, the same way cURL, PowerShell and HAR stay in English in this menu. «Λήψη» suggests a download, which is not what the command does.
- `network-request-list-use-as-fetch-in-console` — `devtools/client/netmonitor.ftl` — "Fetch" is translated as «Λήψη», and the quotes wrongly take in "in console", which changes the structure of the label.
    - Current: `Χρήση ως «Λήψη σε κονσόλα»`
    - Source: `accesskey: F label: Use as Fetch in Console`
    - Suggest: `Χρήση ως Fetch στην κονσόλα`
    - The source means "use the request as a fetch() call in the Console". The Greek reads as using something called «Download in console»: it translates the API name and puts "in console" inside the quoted name.
- `accessibility-infobar-text-label-issue-figure` — `devtools/shared/highlighters.ftl` — "Figures" (the HTML figure element) is translated as "numbers".
    - Current: `Οι αριθμοί με προαιρετικές λεζάντες`
    - Source: `Figures with optional captions should be labeled.`
    - Suggest: `Οι εικόνες με προαιρετικές λεζάντες`
    - Here "figure" means the illustration/figure element with a caption, not a numeral. "αριθμοί" means numbers.
- `webconsole-input-editor-onboarding` — `devtools/shared/webconsole.ftl` — "Iterate on your code" is translated as "repeat your code", which is the wrong meaning.
    - Current: `Επαναλάβετε τον κώδικά σας ταχύτερα`
    - Source: `Iterate on your code faster with the new multi-line editor mode. Use <span data-l10n-name="enter-key">{ webconsole-enter-key }</span> to add new lines and <span data-l10n-name="run-shortcut">{ $runShortcut }</span> to r…`
    - Suggest: `Βελτιώνετε τον κώδικά σας ταχύτερα`
    - In en-US, "iterate on" means refining the code over repeated passes. «Επαναλάβετε τον κώδικά σας» says "repeat your code", which makes no sense here.
- `webconsole-logpoint-title` — `devtools/shared/webconsole.ftl` — "Logpoints" is translated as «Σημεία σύνδεσης» (connection points) instead of logging points.
    - Current: `Σημεία σύνδεσης`
    - Source: `Logpoints from the debugger`
    - Suggest: `Σημεία καταγραφής`
    - A logpoint is a point where the debugger writes a log message. «σύνδεση» means connection or login, so the label names something else. «καταγραφή» is the term this file already uses for logging (API καταγραφής, αρχεία καταγραφής).
- `webconsole-message-render-error` — `devtools/shared/webconsole.ftl` — The sentence "This shouldn't have happened" is missing from the translation.
    - Current: `Υποβάλετε μια αναφορά σφάλματος`
    - Source: `[DEVTOOLS ERROR] We’re sorry, we couldn’t render the message. This shouldn’t have happened - please file a bug at { $url } with the message metadata in the description.`
    - Suggest: `Αυτό δεν θα έπρεπε να έχει συμβεί. Υποβάλετε μια αναφορά σφάλματος`
    - The en-US says the failure is unexpected before asking for a bug report. The Greek leaves that sentence out.
- `ConnectionAllowlistReportOnlyBlocked` — `dom/chrome/security/security.properties` — "Would block" is translated as a future ("will block") instead of a conditional.
    - Current: `θα αποκλείσουν`
    - Source: `Connection-Allowlist: (Report-Only policy) The page’s settings would block %1$S.`
    - Suggest: `θα απέκλειαν`
    - A report-only policy blocks nothing; the source uses the conditional "would block", which in Greek is «θα απέκλειαν», not the future «θα αποκλείσουν».
- `a11y-action-press` — `dom/dom/accessible.ftl` — "Press" is rendered as "long press".
    - Current: `Παρατεταμένο πάτημα`
    - Source: `Press`
    - Suggest: `Πάτημα`
    - The en-US action is a simple "Press"; "Παρατεταμένο πάτημα" means "long press", a different action.
- `csp-duplicate-directive` — `dom/dom/csp.ftl` — "Directives" is translated as «κατάλογοι» (directories or lists) instead of «οδηγίες».
    - Current: `Ανιχνεύθηκαν διπλοί κατάλογοι «{ $directive }». Θα αγνοηθούν όλοι εκτός από τον πρώτο.`
    - Source: `Content-Security-Policy: Duplicate { $directive } directives detected.  All but the first instance will be ignored.`
    - Suggest: `Ανιχνεύθηκαν διπλές οδηγίες «{ $directive }». Θα αγνοηθούν όλες εκτός από την πρώτη.`
    - The en-US says the CSP directives are duplicated. «κατάλογοι» means directories or lists, and every other string in the file translates directive as «οδηγία».
- `csp-invalid-host` — `dom/dom/csp.ftl` — "Couldn't parse invalid host" is translated as "couldn't receive invalid host".
    - Current: `Δεν ήταν δυνατή η λήψη μη έγκυρου host`
    - Source: `Content-Security-Policy: Couldn’t parse invalid host { $host }`
    - Suggest: `Δεν ήταν δυνατή η ανάλυση μη έγκυρου host`
    - en-US says parse. «λήψη» means receiving or downloading, not parsing.
- `csp-invalid-port` — `dom/dom/csp.ftl` — "Couldn't parse port" is translated as "couldn't receive port".
    - Current: `Δεν ήταν δυνατή η λήψη θύρας`
    - Source: `Content-Security-Policy: Couldn’t parse port in { $source }`
    - Suggest: `Δεν ήταν δυνατή η ανάλυση θύρας`
    - en-US says parse. «λήψη» means receiving or downloading, not parsing.
- `csp-invalid-sandbox-flag` — `dom/dom/csp.ftl` — "Couldn't parse invalid sandbox flag" is translated as "couldn't receive".
    - Current: `Δεν ήταν δυνατή η λήψη μη έγκυρης σημαίας sandbox`
    - Source: `Content-Security-Policy: Couldn’t parse invalid sandbox flag ‘{ $flag }’`
    - Suggest: `Δεν ήταν δυνατή η ανάλυση μη έγκυρης σημαίας sandbox`
    - en-US says parse. «λήψη» means receiving or downloading, not parsing.
- `csp-invalid-source` — `dom/dom/csp.ftl` — "Couldn't parse" is translated as "couldn't receive/download" («λήψη»).
    - Current: `Δεν ήταν δυνατή η λήψη μη έγκυρης πηγής`
    - Source: `Content-Security-Policy: Couldn’t parse invalid source { $source }`
    - Suggest: `Δεν ήταν δυνατή η ανάλυση μη έγκυρης πηγής`
    - en-US says parse. «λήψη» means receiving or downloading. The sibling string csp-unrecognized-source correctly uses «ανάλυσης».
- `csp-report-uri-not-http` — `dom/dom/csp.ftl` — "The report URI" is rendered as «Η αναφορά URI» (the URI report), which flips the head noun.
    - Current: `Η αναφορά URI ({ $uri }) θα έπρεπε να είναι`
    - Source: `Content-Security-Policy: The report URI ({ $uri }) should be an HTTP or HTTPS URI.`
    - Suggest: `Το URI αναφοράς ({ $uri }) θα έπρεπε να είναι`
    - The subject of the sentence is the URI that reports are sent to, not a report. The parse-error string just above it correctly uses «URI αναφοράς».
- `dom-compat-hack-ckeditor4` — `dom/dom/deprecations.ftl` — "browser detection" rendered as «εντοπισμό περιήγησης» (browsing detection), missing «προγράμματος».
    - Current: `εντοπισμό περιήγησης`
    - Source: `Altered iframe load event timing for compatibility with CKEditor 4’s browser detection`
    - Suggest: `εντοπισμό προγράμματος περιήγησης`
    - en-US says browser detection; «περιήγησης» alone means 'browsing'. The parallel GWT string correctly uses «προγράμματος περιήγησης».
- `dom-connection-interrupted` — `dom/dom/dom.ftl` — "Some data may have been transferred" is rendered as "some data may not have been transferred", which reverses the meaning.
    - Current: `Ορισμένα δεδομένα ενδέχεται να μην έχουν μεταφερθεί.`
    - Source: `The connection to { $url } has terminated unexpectedly. Some data may have been transferred.`
    - Suggest: `Ορισμένα δεδομένα ενδέχεται να έχουν μεταφερθεί.`
    - The en-US says some data may have been transferred. The Greek adds a negation (μην) that is not in the source.
- `dom-edit-context-character-bounds-warning` — `dom/dom/dom.ftl` — "synchronously in the event listener" is rendered as "synchronized with the event listener", which changes the meaning.
    - Current: `συγχρονισμένα με τον ακροατή συμβάντων`
    - Source: `EditContext.updateCharacterBounds() was not called synchronously in characterboundsupdate event listener. IME interface may move around unexpectedly for some users. More information: { $url }`
    - Suggest: `συγχρονισμένα στον ακροατή συμβάντων`
    - The en-US says the method must be called synchronously inside the characterboundsupdate listener. "συγχρονισμένα με" means "in sync with" the listener, which is a different condition.
- `dom-fullscreen-denied-moved-document` — `dom/dom/dom.ftl` — The translation says the element moved the document, when the element actually moved to a different document.
    - Current: `έχει μετακινήσει το έγγραφο`
    - Source: `Request for fullscreen was denied because requesting element has moved document.`
    - Suggest: `έχει μετακινηθεί σε άλλο έγγραφο`
    - 'has moved document' means the element was moved into another document. The Greek makes the element the agent that moved the document.
- `html-parser-encoding-detector-reload` — `dom/dom/htmlparser.ftl` — A missing comma merges the three declaration methods, so the Greek says to declare the encoding in the header using a meta tag or BOM.
    - Current: `«Content-Type HTTP» με μεταετικέτα ή σήμα σειράς byte`
    - Source: `The character encoding of the document was not declared, and the encoding was guessable from content only late. This caused the document to be reloaded. The character encoding needs to be declared in the Content-Type HT…`
    - Suggest: `«Content-Type HTTP», με μεταετικέτα ή με σήμα σειράς byte`
    - The source lists three alternatives: the HTTP header, a meta tag, or a byte order mark. The sibling string html-parser-encoding-error-frame renders this correctly with a comma.
- `html-parser-encoding-no-decl` — `dom/dom/htmlparser.ftl` — A missing comma merges the three declaration methods, so the Greek says to declare the encoding in the header using a meta tag or BOM.
    - Current: `«Content-Type HTTP» με μεταετικέτα ή σήμα σειράς byte`
    - Source: `The character encoding of the document was not declared, so the encoding was guessed from content. The character encoding needs to be declared in the Content-Type HTTP header, using a meta tag, or using a byte order mar…`
    - Suggest: `«Content-Type HTTP», με μεταετικέτα ή με σήμα σειράς byte`
    - The source lists three alternatives: the HTTP header, a meta tag, or a byte order mark. The sibling string html-parser-encoding-error-frame renders this correctly with a comma.
- `html-parser-encoding-speculation-fail-meta` — `dom/dom/htmlparser.ftl` — 'encoding' is translated as «κρυπτογράφηση» (encryption).
    - Current: `δήλωσε την κρυπτογράφηση`
    - Source: `The start of the document was reparsed, because there were non-ASCII characters before the meta tag that declared the encoding. The meta should be the first child of head without non-ASCII comments before.`
    - Suggest: `δήλωσε την κωδικοποίηση`
    - The source is about character encoding, which every sibling string renders as «κωδικοποίηση». «κρυπτογράφηση» means encryption.
- `html-parser-error-foo-seen-when-foo-open` — `dom/dom/htmlparser.ftl` — "Seen" is translated as «Προβλήθηκε» ("was displayed") instead of "was found".
    - Current: `Προβλήθηκε ετικέτα έναρξης`
    - Source: `Start tag “{ $name }” seen but an element of the same type was already open.`
    - Suggest: `Βρέθηκε ετικέτα έναρξης`
    - In the en-US, "seen" means the parser came across the tag. «Προβλήθηκε» means "was displayed/screened". The other parser messages in this file correctly use «Βρέθηκε» for "seen".
- `html-parser-error-unquoted-attribute-equals` — `dom/dom/htmlparser.ftl` — "Attributes running together" is translated as attributes being executed together.
    - Current: `Οι ιδιότητες εκτελούνται μαζί`
    - Source: `“=” in an unquoted attribute value. Probable causes: Attributes running together or a URL query string in an unquoted attribute value.`
    - Suggest: `Οι ιδιότητες είναι κολλημένες μεταξύ τους`
    - In the source, "running together" means attributes merged with no separation between them. «εκτελούνται» means "are executed".
- `html-parser-error-unquoted-attribute-quote` — `dom/dom/htmlparser.ftl` — "Attributes running together" is translated as attributes being executed together.
    - Current: `Οι ιδιότητες εκτελούνται μαζί`
    - Source: `Quote in an unquoted attribute value. Probable causes: Attributes running together or a URL query string in an unquoted attribute value.`
    - Suggest: `Οι ιδιότητες είναι κολλημένες μεταξύ τους`
    - In the source, "running together" means attributes merged with no separation between them. «εκτελούνται» means "are executed", which makes no sense in a parser error.
- `css-property-syntax-expected-pipe` — `dom/dom/layout.ftl` — The pipe character is dropped and the message says only "without a connection between them".
    - Current: `χωρίς σύνδεση μεταξύ τους`
    - Source: `@property syntax descriptor ‘{ $snippet }’ contains components without a pipe between them.`
    - Suggest: `χωρίς κάθετο (\|) μεταξύ τους`
    - The source says the components have no pipe between them. "σύνδεση" (connection) does not tell the developer which character is missing.
- `css-ruleset-ignored-bad-selector` — `dom/dom/layout.ftl` — "bad selector" is translated as "bad choice" (κακής επιλογής) instead of the selector term.
    - Current: `λόγω κακής επιλογής`
    - Source: `Ruleset ignored due to bad selector.`
    - Suggest: `λόγω μη έγκυρου επιλογέα`
    - The source refers to a CSS selector, which the rest of the file renders as "επιλογέας". "επιλογή" means choice or selection.
- `css-selector-dangling-combinator` — `dom/dom/layout.ftl` — "Dangling combinator" is translated as "vacillating combination".
    - Current: `Αμφιταλαντευόμενος συνδυασμός`
    - Source: `Dangling combinator.`
    - Suggest: `Μετέωρος συνδυαστής`
    - "Dangling" means left hanging or incomplete, not vacillating ("αμφιταλαντευόμενος"). The CSS term is a combinator ("συνδυαστής"), not a combination.
- `layout-compositor-animation-warning-transform-svg` — `dom/dom/layout.ftl` — The phrase "on the compositor" is missing, so the message now says the animations cannot be run at all.
    - Current: `Δεν είναι δυνατή η εκτέλεση των εφέ κίνησης του «transform» σε στοιχεία με μεταμορφώσεις SVG`
    - Source: `Animations of ‘transform’ on elements with SVG transforms cannot be run on the compositor`
    - Suggest: `Δεν είναι δυνατή η εκτέλεση των εφέ κίνησης του «transform» σε στοιχεία με μεταμορφώσεις SVG στον συνθέτη`
    - The en-US says these animations cannot be run on the compositor, not that they cannot run. All the sibling strings keep this qualifier.
- `security-check-load-uri-error` — `dom/dom/security.ftl` — "may not" (is not permitted to) is translated as "possibly will not".
    - Current: `ενδέχεται να μην φορτώσει ή να μην οδηγήσει στο`
    - Source: `Security Error: Content at { $source } may not load or link to { $target }.`
    - Suggest: `δεν επιτρέπεται να φορτώσει ή να συνδέσει στο`
    - In this security error, "may not" means the content is forbidden from loading. "ενδέχεται να μην" says it might not happen, which is a different meaning.
- `security-check-same-origin-error` — `dom/dom/security.ftl` — "may not" (is not permitted to) is translated as "possibly does not".
    - Current: `ενδέχεται να μην φορτώνει δεδομένα`
    - Source: `Security Error: Content at { $source } may not load data from { $target }.`
    - Suggest: `δεν επιτρέπεται να φορτώσει δεδομένα`
    - In this same-origin security error, "may not" expresses a prohibition, not a possibility.
- `security-create-wrapper-denied` — `dom/dom/security.ftl` — Part of the sentence is left in English, giving a mixed Greek/English string.
    - Current: `wrapper for object of class { $className }`
    - Source: `Permission denied to create wrapper for object of class { $className }`
    - Suggest: `wrapper για το αντικείμενο της κλάσης { $className }`
    - "for object of class" was left untranslated in the middle of a Greek sentence. The sibling string translates it as "για το αντικείμενο της κλάσης".
- `security-external-data-error` — `dom/dom/security.ftl` — "may not" (prohibition) is translated as a possibility, and "when being used as an image" is made to refer to the data instead of the content.
    - Current: `αλλά ενδέχεται να μην είναι δυνατή η φόρτωση εξωτερικών δεδομένων όταν χρησιμοποιούνται ως εικόνα`
    - Source: `Security Error: Content at { $source } attempted to load { $target }, but may not load external data when being used as an image.`
    - Suggest: `αλλά δεν επιτρέπεται να φορτώνει εξωτερικά δεδομένα όταν χρησιμοποιείται ως εικόνα`
    - The source says content used as an image is not allowed to load external data. The Greek says loading might not be possible, and its plural verb refers to the data.
- `pipnss-user-cert-imported` — `security/manager/security/pipnss/pipnss.ftl` — "has been installed" is rendered as "has already been installed", which wrongly suggests the certificate was installed before.
    - Current: `έχει ήδη εγκατασταθεί`
    - Source: `Your personal certificate has been installed. You should keep a backup copy of this certificate.`
    - Suggest: `έχει εγκατασταθεί`
    - The en-US confirms that the install just succeeded. Adding «ήδη» (already) makes it read like the 'already installed' error message instead of a success confirmation.
- `about-networking-ssl-tokens-cert-subject` — `toolkit/toolkit/about/aboutNetworking.ftl` — Certificate "Subject" is translated as «Θέμα» (topic), not the certificate term «Υποκείμενο».
    - Current: `Θέμα`
    - Source: `Subject`
    - Suggest: `Υποκείμενο`
    - In this certificate section, Subject means the entity the certificate identifies. In Greek that is «Υποκείμενο». «Θέμα» means topic, as in an email subject line.
- `about-studies-study-status-complete` — `toolkit/toolkit/about/aboutStudies.ftl` — "Complete" (status of a finished study) is rendered as «Ολόκληρο», which means "whole/entire".
    - Current: `Ολόκληρο`
    - Source: `Complete`
    - Suggest: `Ολοκληρώθηκε`
    - The developer comment says this is shown for a study that is already complete, i.e. finished. «Ολόκληρο» means whole or intact, which is a different meaning.
- `effective-content-sandbox-level` — `toolkit/toolkit/about/aboutSupport.ftl` — "Effective" (actually applied) rendered as «Αποτελεσματικό» (efficacious).
    - Current: `Αποτελεσματικό επίπεδο`
    - Source: `Effective Content Process Sandbox Level`
    - Suggest: `Ισχύον επίπεδο`
    - In en-US "Effective Content Process Sandbox Level" means the level actually in force. «Αποτελεσματικό» means effective in the sense of working well, which is a different meaning.
- `autocomplete-insecure-login-warning` — `toolkit/toolkit/main-window/autocomplete.ftl` — "Logins" (credentials) is translated as «Οι συνδέσεις» (connections), the same word used for "connection" earlier in the sentence.
    - Current: `Οι συνδέσεις που γίνονται εδώ`
    - Source: `This connection is not secure. Logins entered here could be compromised.`
    - Suggest: `Τα στοιχεία σύνδεσης που εισάγονται εδώ`
    - The en-US warns that login details typed into this field could be compromised. As translated, the Greek says the connections made here could be intercepted. That is a different statement, and it gets mixed up with "Αυτή η σύνδεση" (this connection) in the first sentence.
- `neterror-short-desc-net-interrupt` — `toolkit/toolkit/neterror/netError.ftl` — The Greek reverses the second sentence: it says some data may not have been transferred.
    - Current: `Ορισμένα δεδομένα ενδέχεται να μην έχουν μεταφερθεί.`
    - Source: `The connection to { $hostAndPort } has terminated unexpectedly. Some data may have been transferred.`
    - Suggest: `Ορισμένα δεδομένα ενδέχεται να έχουν μεταφερθεί.`
    - en-US says 'Some data may have been transferred'. The Greek adds a negation («να μην»), which reverses the meaning.
- `neterror-short-desc-proxy-connect-failure` — `toolkit/toolkit/neterror/netError.ftl` — "Refused" is translated as "cancelled" (ακυρώθηκε).
    - Current: `Η σύνδεση ακυρώθηκε`
    - Source: `The connection was refused when attempting to contact the proxy server you have configured. Please check your proxy settings and try again.`
    - Suggest: `Η σύνδεση απορρίφθηκε`
    - The en-US says the connection was refused. ακυρώθηκε means cancelled. The parallel string dom-connection-failure correctly uses απορρίφθηκε.
- `psmerr-mitm-detected` — `toolkit/toolkit/neterror/nsserrors.ftl` — "Intercepted" is rendered as "παρεμποδίζεται" (obstructed/hindered) rather than intercepted.
    - Current: `παρεμποδίζεται`
    - Source: `Your connection is being intercepted by a TLS proxy. Uninstall it if possible or configure your device to trust its root certificate.`
    - Suggest: `υποκλέπτεται`
    - The en-US says a TLS proxy is intercepting the connection (a man-in-the-middle). "Παρεμποδίζεται" means the connection is being hindered or blocked, which describes a different situation. "Υποκλέπτεται" (or "αναχαιτίζεται") carries the intended meaning.

### C. Grammar, agreement & spelling

- `about-logins-confirm-delete-all-sync-dialog-message` — `browser/browser/aboutLogins.ftl` — The [other] variant uses the plural article "τα" before the brand name, which should take the singular neuter "το".
    - Current: `Διαγράφει από τα { -brand-short-name }`
    - Source: `{$count ->} [1] This deletes it from { -brand-short-name } on every device that syncs your passwords. You can’t undo this. [other] This deletes them from { -brand-short-name } on every device that syncs your passwords.…`
    - Suggest: `Διαγράφει από το { -brand-short-name }`
    - { -brand-short-name } (Firefox) is singular neuter in Greek, and the other variants of this message correctly use "από το". The plural count refers to the passwords, not the browser, so "τα" is an agreement error.
- `appmenu-remote-tabs-turn-on-sync` — `browser/browser/appmenu.ftl` — “sync” left in English while the rest of the file translates it.
    - Current: `Ενεργοποίηση Sync…`
    - Source: `label: Turn on sync…`
    - Suggest: `Ενεργοποίηση συγχρονισμού…`
    - en-US “Turn on sync…” uses the common noun, not the brand. Every neighbouring string (appmenu-fxa-setup-sync, appmenu-sync-promo-turnonsync-cta, fxa-menu-sync-status-on) renders it as «συγχρονισμός».
- `trustpanel-connection-not-secure-description` — `browser/browser/browser.ftl` — Case disagreement: genitive adjective with nominative/accusative noun in «πιστωτικών κάρτες».
    - Current: `πιστωτικών κάρτες`
    - Source: `Avoid entering info like passwords or credit cards to help protect them from being stolen.`
    - Suggest: `πιστωτικών καρτών`
    - The phrase depends on «πληροφοριών» and is in the genitive plural, so the noun must be «καρτών» to agree with «πιστωτικών».
- `main-context-menu-frame-add-bookmark` — `browser/browser/browserContext.ftl` — “Frame” rendered as «καρέ» (film frame) instead of «πλαίσιο».
    - Current: `Προσθήκη καρέ σε σελιδοδείκτη…`
    - Source: `accesskey: m label: Bookmark Frame…`
    - Suggest: `Προσθήκη πλαισίου σε σελιδοδείκτη…`
    - Every other frame string in the same context menu (main-context-menu-frame, -frame-open-tab, -frame-save-as, -frame-print, -frame-view-source) uses «πλαίσιο»; «καρέ» means a frame of film/video.
- `taskbar-tabs-email-callout-subtitle-v3` — `browser/browser/featureCallout.ftl` — “email” transliterated as «εμαιλ».
    - Current: `Εκκινήστε τους ιστοτόπους εμαιλ σας σαν εφαρμογή`
    - Source: `Launch your email sites like an app in a streamlined window protected by { -brand-short-name }.`
    - Suggest: `Εκκινήστε τους ιστοτόπους email σας σαν εφαρμογή`
    - The tree consistently keeps the Latin form “email” (see taskbar-tabs-email-callout-title/subtitle in this same file); «εμαιλ» is an ad-hoc transliteration that appears nowhere else.
- `ipprotection-feature-introduction-description-private-browsing-3` — `browser/browser/ipProtection.ftl` — Misspelling: "διωτικότητα" is missing the initial iota.
    - Current: `διωτικότητα`
    - Source: `Help hide your location as you browse. Set rules to turn on VPN when you want <a data-l10n-name="learn-more-vpn">extra privacy</a> or location-based browsing, and off when you don’t.`
    - Suggest: `ιδιωτικότητα`
    - The word for privacy is "ιδιωτικότητα", as used in the sibling string ipprotection-site-inclusions-callout-description-lapsed-users.
- `vpn-error-alert-title-1` — `browser/browser/ipProtection.ftl` — Verb is singular but the subject is plural (VPN and rules).
    - Current: `δεν λειτουργεί`
    - Source: `VPN and rules aren’t working right now.`
    - Suggest: `δεν λειτουργούν`
    - The subject "Το VPN και οι κανόνες" is plural, so the verb must be plural, matching the en-US "aren’t working".
- `migration-source-name-ie` — `browser/browser/migrationWizard.ftl` — Brand name "Internet Explorer" starts with a Greek capital iota (Ι) instead of Latin I.
    - Current: `Ιnternet Explorer`
    - Source: `Internet Explorer`
    - Suggest: `Internet Explorer`
    - A Cyrillic/Greek homoglyph inside an otherwise Latin brand name breaks search, sorting and screen-reader pronunciation; the neighbouring migration-wizard-migrator-display-name-ie uses the correct Latin spelling.
- `policy-NoDefaultBookmarks` — `browser/browser/policies/policies-descriptions.ftl` — Misspelling of «συμπεριλαμβάνονται».
    - Current: `συμπεριλαμβάνοται`
    - Source: `Disable creation of the default bookmarks bundled with { -brand-short-name }, and the Smart Bookmarks (Most Visited, Recent Tags). Note: this policy is only effective if used before the first run of the profile.`
    - Suggest: `συμπεριλαμβάνονται`
    - The verb form is missing its «ν»: «συμπεριλαμβάνοται» is not a Greek word.
- `site-storage-persistent` — `browser/browser/preferences/siteDataSettings.ftl` — “Persistent” storage rendered as “Επίμονο” instead of the “μόνιμη” used in the same dialog.
    - Current: `(Επίμονο)`
    - Source: `value: { site-storage-usage.value } (Persistent)`
    - Suggest: `(Μόνιμο)`
    - site-data-settings-description in the same dialog renders persistent storage as «μόνιμη αποθήκευση»; «Επίμονο» (“stubborn/insistent”) is not the storage term and is inconsistent on the same surface.
- `permission.persistent-storage.label` — `browser/chrome/browser/sitePermissions.properties` — «persistent storage» rendered «επίμονη αποθήκευση» instead of «μόνιμη αποθήκευση»
    - Current: `Αποθήκευση δεδομένων στην επίμονη αποθήκευση`
    - Source: `Store data in persistent storage`
    - Suggest: `Αποθήκευση δεδομένων στη μόνιμη αποθήκευση`
    - The same permission prompt in browser.properties (persistentStorage.allowWithSite2) uses «μόνιμη αποθήκευση»; «επίμονη» means insistent/stubborn and is the wrong sense of persistent for the same surface.
- `updater-maintenance-service-description` — `browser/updater/updater.ftl` — "ασφάλεια σας" needs a second accent before the enclitic pronoun: "ασφάλειά σας".
    - Current: `για την ασφάλεια σας στο διαδίκτυο`
    - Source: `The Mozilla Maintenance Service ensures that you have the latest and most secure version of Mozilla Firefox on your computer. Keeping Firefox up to date is very important for your online security, and Mozilla strongly r…`
    - Suggest: `για την ασφάλειά σας στο διαδίκτυο`
    - "ασφάλεια" is stressed on the third syllable from the end. Greek spelling rules say such a word takes a second accent on its last syllable when an unstressed pronoun like "σας" follows it. Without it, the text reads as a spelling error.
- `accessibility.disable.disabledTitle` — `devtools/client/accessibility.properties` — Ungrammatical phrase that also inverts the meaning of “used outside Developer Tools”.
    - Current: `Χρησιμοποιείται εκτός από των εργαλείων ανάπτυξης.`
    - Source: `Accessibility service can not be turned off. It is used outside Developer Tools.`
    - Suggest: `Χρησιμοποιείται εκτός των εργαλείων ανάπτυξης.`
    - «εκτός από» takes the accusative and means “apart from”, not “outside of”; combined with the genitive «των εργαλείων» the sentence is ungrammatical and reads as “besides the developer tools”.
- `manifest-loaded-error` — `devtools/client/application.ftl` — Wrong case after the preposition «κατά τη».
    - Current: `Προέκυψε σφάλμα κατά τη φόρτωσης της δήλωσης:`
    - Source: `There was an error while loading the manifest:`
    - Suggest: `Προέκυψε σφάλμα κατά τη φόρτωση της δήλωσης:`
    - «κατά τη» requires the accusative «φόρτωση»; «φόρτωσης» is genitive and ungrammatical.
- `debugger-editor-jump-to-generated-location` — `devtools/client/debugger.ftl` — Ungrammatical phrase: a finite verb «παράχθηκε» is used instead of an adjective.
    - Current: `Μετάβαση στην τοποθεσία παράχθηκε`
    - Source: `accesskey: m label: Jump to generated location`
    - Suggest: `Μετάβαση στην παραγόμενη τοποθεσία`
    - «Generated location» needs an attributive adjective agreeing with «τοποθεσία». «τοποθεσία παράχθηκε» means 'location was produced' and is not grammatical.
- `debugger-editor-jump-to-original-location` — `devtools/client/debugger.ftl` — Gender and position agreement error: the neuter «αρχικό» follows the feminine «τοποθεσία».
    - Current: `Μετάβαση στην τοποθεσία αρχικό`
    - Source: `accesskey: m label: Jump to original location`
    - Suggest: `Μετάβαση στην αρχική τοποθεσία`
    - The adjective must agree with the feminine noun «τοποθεσία» and normally comes before it.
- `eventsTooltip.toggleButton.label` — `devtools/client/inspector.properties` — «Κωδικός» (code number/PIN) used where source code «κώδικας» is meant.
    - Current: `Κωδικός ανίχνευσης συμβάντος «%S»`
    - Source: `“%S” event listener code`
    - Suggest: `Κώδικας ακροατή συμβάντος «%S»`
    - “Event listener code” is the listener’s source code; «κωδικός» is a passcode. The same error appears in eventsTooltip.codeIframeTitle.
- `memory-heap-field-retained-size` — `devtools/client/memory.ftl` — Case mismatch: "τα μεγέθη" should be in the genitive because it depends on "Το άθροισμα", like "του μεγέθους".
    - Current: `και τα μεγέθη όλων`
    - Source: `(value): Retained Size (Bytes) title: The sum of the size of the object itself, and the sizes of all the other objects kept alive by it`
    - Suggest: `και των μεγεθών όλων`
    - Both parts of the sum are complements of "άθροισμα" and must be in the genitive. As written, the nominative/accusative breaks the grammar.
- `memory-shortest-paths-header` — `devtools/client/memory.ftl` — "απορριμάτων" is misspelled; the correct form has a double μ.
    - Current: `απορριμάτων`
    - Source: `Retaining Paths (from Garbage Collector Roots)`
    - Suggest: `απορριμμάτων`
    - The genitive plural of απόρριμμα is απορριμμάτων.
- `memory-shortest-paths-select-node` — `devtools/client/memory.ftl` — "διατήρησης" is missing its second accent before the following "του".
    - Current: `διατήρησης του`
    - Source: `Select an item to view its retaining paths`
    - Suggest: `διατήρησής του`
    - A proparoxytone word followed by an enclitic pronoun takes a second accent. The sibling string correctly writes "διατήρησής τους".
- `memory-toolbar-clear-snapshots-button` — `devtools/client/memory.ftl` — The genitive plural of «στιγμιότυπο» has the accent in the wrong place.
    - Current: `στιγμιότυπων`
    - Source: `title: Delete all snapshots`
    - Suggest: `στιγμιοτύπων`
    - The correct genitive plural is «στιγμιοτύπων», with the accent shifted. The same file uses that form in memory-toolbar-diff-snapshots-button.
- `shortest-paths.header` — `devtools/client/memory.properties` — Misspelling of «απορριμμάτων».
    - Current: `Διαδρομές διατήρησης (από τις ρίζες συλλογής απορριμάτων)`
    - Source: `Retaining Paths (from Garbage Collector Roots)`
    - Suggest: `Διαδρομές διατήρησης (από τις ρίζες συλλογής απορριμμάτων)`
    - «απορριμάτων» is missing a μ; the correct genitive plural is «απορριμμάτων».
- `netmonitor.actionbar.requestBlockingUsageNotice` — `devtools/client/netmonitor.properties` — Misspelled «αντίστοιχων».
    - Current: `για φραγή αντίστοιχεων αιτημάτων`
    - Source: `Add URL patterns here to block matching requests.`
    - Suggest: `για φραγή αντίστοιχων αιτημάτων`
    - The genitive plural of «αντίστοιχος» is «αντίστοιχων»; «αντίστοιχεων» is not a Greek form.
- `netmonitor.security.notAvailable` — `devtools/client/netmonitor.properties` — Stray Latin letter inside the placeholder text.
    - Current: `<Μη διαθέσιμοe>`
    - Source: `<Not Available>`
    - Suggest: `<Μη διαθέσιμο>`
    - A leftover “e” is displayed to the user in the certificate details.
- `clientSocketMisconfiguration` — `dom/chrome/appstrings.properties` — Missing conjunction makes the sentence ungrammatical.
    - Current: `Το πρόγραμμα-πελάτης δεν έχει ρυθμιστεί σωστά δεν γνωρίζει πώς να επικοινωνήσει με τον διακομιστή.`
    - Source: `The client is misconfigured and doesn’t know how to communicate with the server.`
    - Suggest: `Το πρόγραμμα-πελάτης δεν έχει ρυθμιστεί σωστά και δεν γνωρίζει πώς να επικοινωνήσει με τον διακομιστή.`
    - en-US joins the two clauses with “and”; the Greek runs two finite verbs together with no connective.
- `IIRFilterChannelCountChangeWarning` — `dom/chrome/dom/dom.properties` — Plural subject with singular verb.
    - Current: `Οι αλλαγές αριθμού καναλιών IIRFilterNode ενδέχεται να προκαλέσει δυσλειτουργίες ήχου.`
    - Source: `IIRFilterNode channel count changes may produce audio glitches.`
    - Suggest: `Οι αλλαγές αριθμού καναλιών IIRFilterNode ενδέχεται να προκαλέσουν δυσλειτουργίες ήχου.`
    - «Οι αλλαγές» is plural and requires «προκαλέσουν»; the same error is repeated in BiquadFilterChannelCountChangeWarning.
- `10` — `dom/chrome/layout/xmlparser.properties` — Accent on the monosyllable «Μη».
    - Current: `Μή έγκυρη παράμετρος στην αναφορά οντότητας`
    - Source: `illegal parameter entity reference`
    - Suggest: `Μη έγκυρη παράμετρος στην αναφορά οντότητας`
    - Monosyllabic «μη» takes no accent in modern Greek orthography; the rest of the tree writes «Μη έγκυρη».
- `InsecurePasswordsPresentOnIframe` — `dom/chrome/security/security.properties` — Duplicated article «μία ένα».
    - Current: `σε μία ένα μη ασφαλές iframe`
    - Source: `Password fields present on an insecure (http://) iframe. This is a security risk that allows user login credentials to be stolen.`
    - Suggest: `σε ένα μη ασφαλές iframe`
    - Two articles of different gender are stacked; only «ένα» agrees with «iframe».
- `dom-fullscreen-denied-not-in-document` — `dom/dom/dom.ftl` — Missing enclitic accent: «έγγραφο του» should be «έγγραφό του».
    - Current: `στο έγγραφο του`
    - Source: `Request for fullscreen was denied because requesting element is no longer in its document.`
    - Suggest: `στο έγγραφό του`
    - A proparoxytone noun followed by an enclitic possessive takes a second accent in Greek. Without it, the phrase reads ambiguously.
- `dom-fullscreen-denied-subdocument-fullscreen` — `dom/dom/dom.ftl` — Misspelled compound «υπό-έγγραφο»: it is hyphenated and the prefix carries an accent.
    - Current: `υπό-έγγραφο`
    - Source: `Request for fullscreen was denied because a subdocument of the document requesting fullscreen is already fullscreen.`
    - Suggest: `υποέγγραφο`
    - In Greek, the prefix υπο- joins the noun as one word, with no hyphen and no accent on the prefix.
- `network-connection-status-wrote` — `netwerk/netwerk/necko.ftl` — Status item rendered as a lowercase finite verb, unlike its siblings.
    - Current: `έγραψε { $host }`
    - Source: `Wrote { $host }`
    - Suggest: `Εγγραφή { $host }`
    - Every other item in this status list is a capitalised nominal phrase («Ανάγνωση», «Σύνδεση με…»); «έγραψε» is a third-person past verb starting in lowercase.
- `SEC_ERROR_PKCS11_DEVICE_ERROR` — `security/manager/chrome/pipnss/nsserrors.properties` — Stray accent character before «ότι».
    - Current: `πράγμα που σημαίνει ΄ότι`
    - Source: `A PKCS #11 module returned CKR_DEVICE_ERROR, indicating that a problem has occurred with the token or slot.`
    - Suggest: `πράγμα που σημαίνει ότι`
    - A loose acute-accent character precedes the already-accented «ότι», producing visible garbage in the error text.
- `SSL_ERROR_NEXT_PROTOCOL_DATA_INVALID` — `security/manager/chrome/pipnss/nsserrors.properties` — «άγκυρα» (anchor) typed for «άκυρα» (invalid).
    - Current: `Το SSL έλαβε άγκυρα δεδομένα επέκτασης NPN.`
    - Source: `SSL received invalid NPN extension data.`
    - Suggest: `Το SSL έλαβε άκυρα δεδομένα επέκτασης NPN.`
    - “invalid NPN extension data” requires «άκυρα»; «άγκυρα» is an unrelated word (anchor) and makes the sentence meaningless.
- `delete-ca-cert-confirm` — `security/manager/security/certificates/certManager.ftl` — Typo «τα τα» instead of «να τα».
    - Current: `Θέλετε τα τα διαγράψετε ή να άρετε την εμπιστοσύνη σας;`
    - Source: `You have requested to delete these CA certificates. For built-in certificates all trust will be removed, which has the same effect. Are you sure you want to delete or distrust?`
    - Suggest: `Θέλετε να τα διαγράψετε ή να άρετε την εμπιστοσύνη σας;`
    - The subjunctive particle «να» is replaced by a duplicated «τα», leaving the sentence ungrammatical.
- `delete-ca-cert-title` — `security/manager/security/certificates/certManager.ftl` — Misspelling of «πιστοποιητικών».
    - Current: `Διαγραφή ή άρση εμπιστοσύνης πιστοποητικών CA`
    - Source: `title: Delete or Distrust CA Certificates`
    - Suggest: `Διαγραφή ή άρση εμπιστοσύνης πιστοποιητικών CA`
    - A letter is missing («πιστοποητικών» → «πιστοποιητικών») in a dialog title.
- `restartMessageNoUnlocker2` — `toolkit/chrome/mozapps/profile/profileSelection.properties` — “να” is written where the article “ένα” is needed.
    - Current: `να χρησιμοποιήσετε να διαφορετικό προφίλ`
    - Source: `%S is already running, but is not responding. To use %S, you must first close the existing %S process, restart your device, or use a different profile.`
    - Suggest: `να χρησιμοποιήσετε ένα διαφορετικό προφίλ`
    - Typo producing an ungrammatical phrase in a startup error dialog.
- `delete-submitted-description` — `toolkit/crashreporter/aboutcrashes.ftl` — Participle does not agree in gender with the feminine noun.
    - Current: `τη λίστα των υποβληθέντων αναφορών κατάρρευσης`
    - Source: `This will remove the list of submitted crash reports but will not delete the submitted data. This cannot be undone.`
    - Suggest: `τη λίστα των υποβεβλημένων αναφορών κατάρρευσης`
    - “αναφορές” is feminine; “υποβληθέντων” is the masculine/neuter genitive plural participle.
- `url-classifier-content-classifier-col-important` — `toolkit/toolkit/about/url-classifier.ftl` — “Important” is translated although the developer comment says it must not be, since it is technical filter syntax.
    - Current: `Σημαντικό`
    - Source: `Important`
    - Suggest: `Important`
    - Comment: “"Important" should not be translated as it refers to technical syntax.” The column refers to the literal `important` filter option, so the translated label no longer identifies the syntax keyword.
- `contentanalysis-invalid-agent-signature-message-content` — `toolkit/toolkit/contentanalysis/contentanalysis.ftl` — The verb is placed after the second placeholder, producing a broken sentence.
    - Current: `Η επαλήθευση υπογραφής για το { $agent }. { $content } απέτυχε`
    - Source: `Failed signature verification for { $agent }. { $content }`
    - Suggest: `Η επαλήθευση υπογραφής για το { $agent } απέτυχε. { $content }`
    - $content is a separate localized sentence (e.g. “Paste denied.”); appending “απέτυχε” after it yields “…for X. Paste denied. failed”, and the first clause loses its verb.
- `contentanalysis-slow-agent-dialog-body-clipboard-copy` — `toolkit/toolkit/contentanalysis/contentanalysis.ftl` — Missing accent on “Αυτή”.
    - Current: `Αυτη η διαδικασία μπορεί να διαρκέσει λίγη ώρα.`
    - Source: `{ $agent } is reviewing what you copied against your organization’s data policies. This may take a moment.`
    - Suggest: `Αυτή η διαδικασία μπορεί να διαρκέσει λίγη ώρα.`
    - The word is written without its required accent, unlike every sibling string.
- `contentanalysis-slow-agent-dialog-body-dropped-text` — `toolkit/toolkit/contentanalysis/contentanalysis.ftl` — Singular article with a plural noun.
    - Current: `ελέγχει το κείμενα που αποθέσατε`
    - Source: `{ $agent } is reviewing the text you dropped against your organization’s data policies. This may take a moment.`
    - Suggest: `ελέγχει το κείμενο που αποθέσατε`
    - en-US has the singular “the text you dropped”; “το κείμενα” mixes singular article with plural noun.
- `contentanalysis-slow-agent-dialog-body-file` — `toolkit/toolkit/contentanalysis/contentanalysis.ftl` — Missing “να” before the verb.
    - Current: `Αυτή η διαδικασία ενδέχεται διαρκέσει λίγη ώρα.`
    - Source: `{ $agent } is reviewing “{ $filename }” against your organization’s data policies. This may take a moment.`
    - Suggest: `Αυτή η διαδικασία ενδέχεται να διαρκέσει λίγη ώρα.`
    - “ενδέχεται” requires “να”; the same omission also occurs in contentanalysis-slow-agent-dialog-body-clipboard, -dropped-text and -print, while the -file-and-more variants are correct.
- `experimental-features-link-previews-description-no-ai` — `toolkit/toolkit/firefoxlabs/features.ftl` — “reading time” contains a misspelling of “ανάγνωσης”.
    - Current: `τον χρόνο ανάνγωσης`
    - Source: `{$sel_1 ->} [macos] To learn more about a webpage before you click, hover over a link and press Shift (⇧) plus Option (⌥) or Alt. Previews can include details like title and reading time. <a data-l10n-name="connect">Sha…`
    - Suggest: `τον χρόνο ανάγνωσης`
    - Letters are transposed; the typo appears in both the macos and the default platform variant of this message.
- `credit-card-update-saved-payment-method-doorhanger-header` — `toolkit/toolkit/formautofill/formAutofill.ftl` — Adjective is masculine/neuter but «μεθόδου» is feminine, so they don't agree.
    - Current: `αποθηκευμένου μεθόδου`
    - Source: `Update saved payment method?`
    - Suggest: `αποθηκευμένης μεθόδου`
    - «μέθοδος» is a feminine noun, so its genitive adjective must be «αποθηκευμένης».
- `profile-creation-intro` — `toolkit/toolkit/global/createProfileWizard.ftl` — Wrong verb form after “να”.
    - Current: `Μπορείτε να επιλέξτε το προεπιλεγμένο όνομα`
    - Source: `If you create several profiles you can tell them apart by the profile names. You may use the name provided here or use one of your own.`
    - Suggest: `Μπορείτε να επιλέξετε το προεπιλεγμένο όνομα`
    - The subjunctive after “να” requires “επιλέξετε”; “επιλέξτε” is the imperative.
- `webext-perms-description-proxy` — `toolkit/toolkit/global/extensionPermissions.ftl` — Permission label is in the accusative while all siblings are nominative.
    - Current: `Έλεγχο των ρυθμίσεων διακομιστή μεσολάβησης`
    - Source: `Control browser proxy settings`
    - Suggest: `Έλεγχος των ρυθμίσεων διακομιστή μεσολάβησης`
    - Every other webext-perms-description-* entry is a nominative noun phrase (“Ανάγνωση…”, “Πρόσβαση…”); “Έλεγχο” is a dangling accusative in the permission list.
- `webext-perms-extra-warning-userScripts-long` — `toolkit/toolkit/global/extensionPermissions.ftl` — Adjective is not in the genitive required by the noun.
    - Current: `η εκτέλεση επιβλαβή κώδικα`
    - Source: `Unverified scripts can pose security and privacy risks, such as running harmful code or tracking website activity. Only run scripts from extensions or sources you trust.`
    - Suggest: `η εκτέλεση επιβλαβούς κώδικα`
    - “κώδικα” here is genitive after “εκτέλεση”, so the adjective must be “επιβλαβούς”.
- `webext-colorway-theme-migration-notification-message` — `toolkit/toolkit/global/extensions.ftl` — A noun is used where the past-tense verb is needed.
    - Current: `Το { -brand-shorter-name } ενημέρωση τη συλλογή χρωματικών συνδυασμών.`
    - Source: `<b>Your colorway theme was removed.</b> { -brand-shorter-name } updated its colorways collection. You can find the latest versions on the add-ons site.`
    - Suggest: `Το { -brand-shorter-name } ενημέρωσε τη συλλογή χρωματικών συνδυασμών.`
    - “ενημέρωση” is the noun “update”; the sentence has no verb and does not parse as Greek.
- `wallet-custom-scheme-warning-host-app` — `toolkit/toolkit/global/handlerDialog.ftl` — “συνδέσμου” is written with a stray accent character inside the word.
    - Current: `Το άνοιγμα ενός συνδε΄σμου`
    - Source: `Opening a <strong>{ $scheme }</strong> link allows <strong>{ $host }</strong> to request your real identity with <strong>{ $appName }</strong>. Only continue if you trust this site.`
    - Suggest: `Το άνοιγμα ενός συνδέσμου`
    - A loose acute accent is inserted mid-word; the same corruption appears in wallet-custom-scheme-warning-app, -host and wallet-custom-scheme-warning.
- `profile-locked-message` — `toolkit/toolkit/global/profileStartup.ftl` — Typo: "να" is used where the indefinite article "ένα" is needed before "διαφορετικό προφίλ".
    - Current: `να χρησιμοποιήσετε να διαφορετικό προφίλ`
    - Source: `{$sel_1 ->} [macos] A copy of { -brand-product-name } is already open. Only one copy of { -brand-product-name } can be open at a time. [other] { -brand-product-name } is already running, but is not responding. To use {…`
    - Suggest: `να χρησιμοποιήσετε ένα διαφορετικό προφίλ`
    - The en-US says "use a different profile". The second "να" should be the article "ένα". As written, the Greek sentence is ungrammatical.
- `videocontrols-status-picture-in-picture` — `toolkit/toolkit/global/videocontrols.ftl` — The article starts with a Latin “T” instead of Greek “Τ”.
    - Current: `Tο βίντεο αναπαράγεται`
    - Source: `This video is playing in Picture-in-Picture mode.`
    - Suggest: `Το βίντεο αναπαράγεται`
    - The initial character is U+0054 (Latin T) in an otherwise Greek word, a mixed-script defect.
- `region-name-fi` — `toolkit/toolkit/intl/regionNames.ftl` — Finland is misspelled.
    - Current: `Φιλανδία`
    - Source: `Finland`
    - Suggest: `Φινλανδία`
    - The correct Greek spelling is “Φινλανδία”; languageNames.ftl already uses “Φινλανδικά”.
- `region-name-hk` — `toolkit/toolkit/intl/regionNames.ftl` — Hong Kong is misspelled.
    - Current: `Χονγκ Κογκ`
    - Source: `Hong Kong`
    - Suggest: `Χονγκ Κονγκ`
    - A letter is missing from the second word of the place name.
- `region-name-za` — `toolkit/toolkit/intl/regionNames.ftl` — Adjective does not agree with the feminine noun.
    - Current: `Νότιος Αφρική`
    - Source: `South Africa`
    - Suggest: `Νότια Αφρική`
    - “Αφρική” is feminine and takes “Νότια”; cf. region-name-ss “Νότιο Σουδάν” (neuter) which is correct.
- `fp-certerror-invalid-cert-why-dangerous` — `toolkit/toolkit/neterror/certError.ftl` — Duplicated words make the sentence ungrammatical.
    - Current: `δεν έχει το έχει ρυθμίσει σωστά`
    - Source: `The owner of { $hostname } hasn’t set it up properly and a secure connection can’t be created.`
    - Suggest: `δεν το έχει ρυθμίσει σωστά`
    - “δεν έχει το έχει” repeats the auxiliary; the clause is unreadable as it stands.
- `neterror-http-auth-scheme-disabled` — `toolkit/toolkit/neterror/netError.ftl` — Missing enclitic accent: «συστήματος σας» should be «συστήματός σας».
    - Current: `του συστήματος σας`
    - Source: `If you need to sign in to this site, contact your system administrator.`
    - Suggest: `του συστήματός σας`
    - Greek spelling adds a second accent to a word stressed on the third-last syllable when an unstressed pronoun such as «σας» follows it, so the correct form is «συστήματός σας».
- `neterror-short-desc-client-socket-misconfiguration` — `toolkit/toolkit/neterror/netError.ftl` — The conjunction "και" is missing between the two clauses.
    - Current: `δεν έχει ρυθμιστεί σωστά δεν γνωρίζει`
    - Source: `The client is misconfigured and doesn’t know how to communicate with the server.`
    - Suggest: `δεν έχει ρυθμιστεί σωστά και δεν γνωρίζει`
    - The en-US joins the two clauses with "and". Without και, the Greek sentence is ungrammatical.
- `sec-error-pkcs11-device-error` — `toolkit/toolkit/neterror/nsserrors.ftl` — A stray accent character precedes “ότι”.
    - Current: `πράγμα που σημαίνει ΄ότι`
    - Source: `A PKCS #11 module returned CKR_DEVICE_ERROR, indicating that a problem has occurred with the token or slot.`
    - Suggest: `πράγμα που σημαίνει ότι`
    - A loose acute-accent glyph is rendered before the word, visible to the user.
- `ssl-error-next-protocol-data-invalid` — `toolkit/toolkit/neterror/nsserrors.ftl` — “invalid” is misspelled as “anchor”.
    - Current: `άγκυρα δεδομένα`
    - Source: `SSL received invalid NPN extension data.`
    - Suggest: `άκυρα δεδομένα`
    - en-US: “SSL received invalid NPN extension data.” “άγκυρα” means “anchor”, a typo for “άκυρα”.
- `ssl-error-session-not-found` — `toolkit/toolkit/neterror/nsserrors.ftl` — The article starts with a Latin “T” instead of Greek “Τ”.
    - Current: `To ID συνεδρίας SSL`
    - Source: `Client’s SSL session ID not found in server’s session cache.`
    - Suggest: `Το ID συνεδρίας SSL`
    - The first character is U+0054 (Latin T), making the word a mixed-script string that breaks search, spell-check and screen-reader pronunciation.
- _…and 2 more; see `state/` for the full list._

### D. Terminology, register & consistency

- `account-connection-disconnected` — `browser/browser/accounts.ftl` — Misspelling of «υπολογιστής».
    - Current: `Αυτός ο υπολογιστείς έχει αποσυνδεθεί.`
    - Source: `This computer has been disconnected.`
    - Suggest: `Αυτός ο υπολογιστής έχει αποσυνδεθεί.`
    - «υπολογιστείς» is not a word; the nominative is «υπολογιστής», as used in the neighbouring account-connection-connected-with strings.
- `ai-window-no-memories` — `browser/browser/aiFeatures.ftl` — Wrong article gender before «δραστηριότητά σας».
    - Current: `μαθαίνει από το δραστηριότητά σας`
    - Source: `description: As { -smart-window-brand-name } learns from your activity, you’ll see memories here. label: No memories yet`
    - Suggest: `μαθαίνει από τη δραστηριότητά σας`
    - «δραστηριότητα» is feminine, so the accusative article must be «τη», not «το». The parallel string ai-window-no-memories-learning-off has it right.
- `smart-window-model-custom-info` — `browser/browser/aiFeatures.ftl` — Latin capital “T” used instead of Greek «Τ» at the start of the sentence.
    - Current: `Tο { -smart-window-brand-name }`
    - Source: `message: When you use a custom model, { -smart-window-brand-name } may not work as expected.`
    - Suggest: `Το { -smart-window-brand-name }`
    - The article is written with the Latin letter T followed by a Greek ο, a homoglyph mix that breaks search, spell-check and screen-reader pronunciation.
- `appmenu-sync-promo-connectdevice` — `browser/browser/appmenu.ftl` — Stray accent character inside «τηλεφώνου».
    - Current: `Λάβετε τις καρτέλες του τηλεφ΄ώνου σας`
    - Source: `heading: Grab your mobile tabs`
    - Suggest: `Λάβετε τις καρτέλες του τηλεφώνου σας`
    - A standalone acute accent mark is embedded mid-word, producing «τηλεφ΄ώνου» instead of «τηλεφώνου».
- `default-browser-notification-privacy-body-text` — `browser/browser/backgroundtasks/defaultagent.ftl` — Redundant duplication of «προστασία» renders "privacy and protection" incorrectly
    - Current: `για ενσωματωμένη προστασία απορρήτου και προστασίας`
    - Source: `Your default changed. Come back to { -brand-short-name } for built-in privacy and protection.`
    - Suggest: `για ενσωματωμένο απόρρητο και προστασία`
    - "built-in privacy and protection" becomes "built-in protection of privacy and of protection"; the genitive «προστασίας» after «προστασία» is a dangling coordination, not a stylistic choice.
- `dynamic-shortcut-tooltip-new-tab-always-container` — `browser/browser/browser.ftl` — "Container" is rendered as bare «ενότητα» instead of the locale's established term «θεματική ενότητα».
    - Current: `Επιλέξτε ενότητα`
    - Source: `Select container to open a new tab`
    - Suggest: `Επιλέξτε θεματική ενότητα`
    - Elsewhere in this batch the locale translates container as «Θεματική ενότητα» (fxviewtabrow-container-indicator) and «θεματική καρτέλα». Bare «ενότητα» only means "section", so it no longer clearly refers to containers.
- `identity-description-weak-cipher-intro` — `browser/browser/browser.ftl` — Missing enclitic accent on «σύνδεσή σας».
    - Current: `Η σύνδεση σας με αυτόν τον ιστότοπο`
    - Source: `Your connection to this website uses weak encryption and is not private.`
    - Suggest: `Η σύνδεσή σας με αυτόν τον ιστότοπο`
    - «σύνδεση» is proparoxytone, so the following enclitic «σας» requires a second accent. Neighbouring strings (identity-connection-verified, identity-description-passive-loaded) correctly write «σύνδεσή σας».
- `trustpanel-fingerprinter-list-header` — `browser/browser/browser.ftl` — Duplicated «σας» makes the clause ungrammatical.
    - Current: `προσπαθούν να σας αναλύσουν το ψηφιακό σας αποτύπωμα`
    - Source: `These sites are trying to fingerprint you:`
    - Suggest: `προσπαθούν να αναλύσουν το ψηφιακό σας αποτύπωμα`
    - The sentence carries both an object clitic «σας» and a possessive «σας» for the same referent; only the possessive belongs here.
- `navbar-tooltip-instruction` — `browser/browser/browserContext.ftl` — Typo «προς στα κάτω» in the macOS variant.
    - Current: `Τραβήξτε προς στα κάτω για εμφάνιση του ιστορικού`
    - Source: `value: {$sel_1 ->} [macos] Pull down to show history [other] Right-click or pull down to show history`
    - Suggest: `Τραβήξτε προς τα κάτω για εμφάνιση του ιστορικού`
    - Two prepositions are stacked; the [other] variant of the same message correctly reads «τραβήξτε προς τα κάτω».
- `contextual-manager-passwords-remove-all-message` — `browser/browser/contextual-manager.ftl` — Misspelling «ειδοποιήσης» for «ειδοποιήσεις» in both variants.
    - Current: `καθώς και τυχόν ειδοποιήσης παραβίασης`
    - Source: `{$total ->} [1] This will remove your password saved to { -brand-short-name } and any breach alerts. You cannot undo this action. [other] This will remove the passwords saved to { -brand-short-name } and any breach aler…`
    - Suggest: `καθώς και τυχόν ειδοποιήσεις παραβίασης`
    - «ειδοποιήσης» is not a valid form; the plural accusative is «ειδοποιήσεις», as used in aboutLogins.ftl («τυχόν ειδοποιήσεις παραβιάσεων»).
- `contextual-manager-passwords-remove-all-message-sync` — `browser/browser/contextual-manager.ftl` — Misspelling «ειδοποιήσης» for «ειδοποιήσεις» in both variants.
    - Current: `καθώς και τυχόν ειδοποιήσης παραβίασης`
    - Source: `{$total ->} [1] This will remove the password saved to { -brand-short-name } on all your synced devices and remove any breach alerts. You cannot undo this action. [other] This will remove all passwords saved to { -brand…`
    - Suggest: `καθώς και τυχόν ειδοποιήσεις παραβίασης`
    - Same misspelling as in contextual-manager-passwords-remove-all-message; the plural accusative is «ειδοποιήσεις».
- `taskbar-tabs-media-callout-subtitle-v3` — `browser/browser/featureCallout.ftl` — Missing «σαν» before «μια εφαρμογή».
    - Current: `Εκκινήστε τους ιστοτόπους πολυμέσων σας μια εφαρμογή`
    - Source: `Launch your media sites like an app in a streamlined window protected by { -brand-short-name }.`
    - Suggest: `Εκκινήστε τους ιστοτόπους πολυμέσων σας σαν εφαρμογή`
    - “Launch your media sites like an app” loses the comparative particle, leaving an ungrammatical sequence; the sibling -v3 subtitles all read «σαν εφαρμογή».
- `taskbar-tabs-value-prop-callout-subtitle-v3` — `browser/browser/featureCallout.ftl` — Wrong accusative form «οποιοδήποτε ιστότοπο».
    - Current: `Εκκινήστε οποιοδήποτε ιστότοπο`
    - Source: `Launch any site like an app in a streamlined window protected by { -brand-short-name }.`
    - Suggest: `Εκκινήστε οποιονδήποτε ιστότοπο`
    - «ιστότοπος» is masculine; the masculine accusative of «οποιοσδήποτε» is «οποιονδήποτε», not the neuter «οποιοδήποτε».
- `firefoxview-syncedtabs-adddevice-description-2` — `browser/browser/firefoxView.ftl` — Wrong accusative form «κάποιο άλλο υπολογιστή».
    - Current: `από κάποιο άλλο υπολογιστή`
    - Source: `Sign in to { -brand-product-name } on your phone or another computer to see tabs here. Learn how to <a data-l10n-name="url">connect additional devices</a>.`
    - Suggest: `από κάποιον άλλο υπολογιστή`
    - «υπολογιστής» is masculine, so the determiner must be «κάποιον» in the accusative.
- `ip-protection-bandwidth-warning-infobar-message-90-mb` — `browser/browser/ipProtection.ftl` — Unit “MB” written with Greek letters Μ and Β.
    - Current: `Σας απομένουν { $usageLeft } ΜΒ.`
    - Source: `<strong>You’re almost out of VPN data.</strong> You have { $usageLeft } MB left. Once you use it all, your VPN will pause until your data resets on the first of next month.`
    - Suggest: `Σας απομένουν { $usageLeft } MB.`
    - The unit symbol uses Greek capital Mu and Beta instead of Latin M and B; all other MB/GB occurrences in the file use Latin letters.
- `vpn-error-alert-body` — `browser/browser/ipProtection.ftl` — Wrong verb form «Δοκιμάσετε» instead of the imperative «Δοκιμάστε».
    - Current: `Δοκιμάσετε ξανά αργότερα.`
    - Source: `Try again later.`
    - Suggest: `Δοκιμάστε ξανά αργότερα.`
    - “Try again later.” is an imperative; «Δοκιμάσετε» is a subjunctive/indicative form that cannot stand alone. Every other instance in this file uses «Δοκιμάστε».
- `managed-bookmarks-subfolder` — `browser/browser/places.ftl` — Greek word written with a Latin capital Y homoglyph.
    - Current: `Yποφάκελος`
    - Source: `label: Subfolder`
    - Suggest: `Υποφάκελος`
    - The initial character is Latin U+0059 rather than Greek capital upsilon U+03A5, which breaks search and text-to-speech of an otherwise Greek word.
- `connection-proxy-option-wpad` — `browser/browser/preferences/connection.ftl` — Spelling error: “εεύρεσης”.
    - Current: `Χρήση ρύθμισης αυτόματης εεύρεσης διακομιστή μεσολάβησης ιστού`
    - Source: `accesskey: g label: Use system Web Proxy Auto-Discovery setting`
    - Suggest: `Χρήση ρύθμισης αυτόματης εύρεσης διακομιστή μεσολάβησης ιστού συστήματος`
    - “εεύρεσης” is a typo for “εύρεσης”.
- `permissions-site-app-links-desc` — `browser/browser/preferences/permissions.ftl` — "App links" is rendered as "συνδέσμων από εφαρμογές" (links from apps), which doesn't match the "συνδέσμων εφαρμογών" used in the window title and related strings.
    - Current: `το άνοιγμα συνδέσμων από εφαρμογές`
    - Source: `These sites are blocked from asking to open app links, like email (mailto:). Remove a site to allow it to ask again.`
    - Suggest: `το άνοιγμα συνδέσμων εφαρμογών`
    - App links are links that open an app (e.g. mailto:), not links that come from apps. The window title and permission strings use "συνδέσμων εφαρμογών". The "από" changes the meaning and makes the terminology inconsistent on the same surface.
- `content-blocking-baseline-exceptions-3` — `browser/browser/preferences/preferences.ftl` — Misspelled gerund “άροντας”.
    - Current: `άροντας τον αποκλεισμό μόνο των βασικών στοιχείων`
    - Source: `description: Helps load sites and features by unblocking only essential elements that may contain trackers. Covers most common problems. label: Fix major site issues (recommended)`
    - Suggest: `αίροντας τον αποκλεισμό μόνο των βασικών στοιχείων`
    - The gerund of «αίρω» is «αίροντας»; «άροντας» is not a Greek word.
- `content-blocking-convenience-exceptions-3` — `browser/browser/preferences/preferences.ftl` — Misspelled gerund “άροντας”.
    - Current: `άροντας τον αποκλεισμό των στοιχείων`
    - Source: `description: Restores things like videos in an article or comment sections by unblocking elements that may contain trackers. This can reduce site issues but offers less protection. Must be used with fixes for major issu…`
    - Suggest: `αίροντας τον αποκλεισμό των στοιχείων`
    - The gerund of «αίρω» is «αίροντας»; «άροντας» is not a Greek word.
- `feature-disable-requires-restart` — `browser/browser/preferences/preferences.ftl` — Sentence ends with a doubled full stop.
    - Current: `Θα πρέπει να γίνει επανεκκίνηση του { -brand-short-name } για απενεργοποίηση αυτής της λειτουργίας..`
    - Source: `{ -brand-short-name } must restart to disable this feature.`
    - Suggest: `Θα πρέπει να γίνει επανεκκίνηση του { -brand-short-name } για απενεργοποίηση αυτής της λειτουργίας.`
    - Typographic slip: two periods at the end, while the parallel string feature-enable-requires-restart has one.
- `history-dontremember-description4` — `browser/browser/preferences/preferences.ftl` — Missing second accent in “περιήγησής σας”.
    - Current: `δεν θα διατηρεί το ιστορικό περιήγησης σας`
    - Source: `aria-label: { history-group.label } description: { -brand-short-name } will use the same settings as private browsing, and will not remember any history as you browse the Web.`
    - Suggest: `δεν θα διατηρεί το ιστορικό περιήγησής σας`
    - A proparoxytone noun followed by the enclitic «σας» takes an additional accent on the final syllable; the rest of the file writes «περιήγησής σας» correctly.
- `permissions-block-popups2` — `browser/browser/preferences/preferences.ftl` — Case mismatch: second noun phrase not in the genitive required by “Φραγή”.
    - Current: `Φραγή αναδυόμενων παραθύρων και ανακατευθύνσεις τρίτων`
    - Source: `accesskey: B label: Block pop-ups and third-party redirects`
    - Suggest: `Φραγή αναδυόμενων παραθύρων και ανακατευθύνσεων τρίτων`
    - «Φραγή» governs the genitive; «ανακατευθύνσεις τρίτων» is nominative/accusative and does not agree with the coordinated «αναδυόμενων παραθύρων».
- `preferences-ai-controls-block-confirmation-key-points` — `browser/browser/preferences/preferences.ftl` — Label begins with a Latin capital “K” instead of Greek “Κ”.
    - Current: `Kύρια σημεία στις προεπισκοπήσεις συνδέσμων`
    - Source: `Key points in link previews`
    - Suggest: `Κύρια σημεία στις προεπισκοπήσεις συνδέσμων`
    - Same mixed-script defect: first character is U+004B LATIN CAPITAL LETTER K instead of Greek kappa.
- `preferences-ai-controls-key-points-control` — `browser/browser/preferences/preferences.ftl` — Label begins with a Latin capital “K” instead of Greek “Κ”.
    - Current: `Kύρια σημεία στις προεπισκοπήσεις συνδέσμων`
    - Source: `description: See a quick summary before opening a link. label: Key points in link previews`
    - Suggest: `Κύρια σημεία στις προεπισκοπήσεις συνδέσμων`
    - Mixed-script word: the first character is U+004B LATIN CAPITAL LETTER K, not U+039A GREEK CAPITAL LETTER KAPPA, which breaks search, sorting and screen-reader pronunciation.
- `profiles-cyan-theme-title` — `browser/browser/profiles.ftl` — Missing genitive ending: «θέμα» should be «θέματος».
    - Current: `Εφαρμογή κυανού θέμα`
    - Source: `title: Apply cyan theme`
    - Suggest: `Εφαρμογή κυανού θέματος`
    - Every other theme tooltip in the file uses the genitive «θέματος» after «Εφαρμογή» (e.g. «Εφαρμογή πράσινου θέματος»); the nominative «θέμα» here does not agree with «κυανού».
- `profiles-purple-theme-title` — `browser/browser/profiles.ftl` — «μoβ» is written with a Latin letter o instead of Greek omicron.
    - Current: `Εφαρμογή μoβ θέματος`
    - Source: `title: Apply purple theme`
    - Suggest: `Εφαρμογή μοβ θέματος`
    - The middle character is Latin U+006F, unlike profiles-purple-theme = «Μοβ» which uses the correct Greek omicron.
- `protections-vpn-header-content-subscribed` — `browser/browser/protections.ftl` — Wrong case after «έως και»: genitive «συσκευών» instead of accusative «συσκευές».
    - Current: `σε έως και { $count } συσκευών`
    - Source: `{$count ->} [other] Using the { -mozilla-vpn-brand-name } encrypts all your traffic and hides your location — on up to { $count } devices. Get the most from your subscription — add it from the <a data-l10n-name="playsto…`
    - Suggest: `σε έως και { $count } συσκευές`
    - The preposition «σε … έως και» requires the accusative; the singular variant of the same message correctly reads «έως και { $count } συσκευή».
- `safeb-blocked-phishing-page-learn-more` — `browser/browser/safebrowsing/blockedSite.ftl` — Adjective does not agree with its noun (missing final -ς)
    - Current: `σχετικά με τους παραπλανητικού ιστοτόπους`
    - Source: `Learn more about deceptive sites and phishing at <a data-l10n-name='learn_more_link'>www.antiphishing.org</a>. Learn more about { -brand-short-name }’s Phishing and Malware Protection at <a data-l10n-name='firefox_suppo…`
    - Suggest: `σχετικά με τους παραπλανητικούς ιστοτόπους`
    - Accusative plural requires «παραπλανητικούς»; «παραπλανητικού» is a genitive singular form and does not agree with «τους ιστοτόπους».
- `translations-manage-error-remove` — `browser/browser/translations.ftl` — Article without the required final nu before a vowel: «τη αφαίρεση».
    - Current: `κατά τη αφαίρεση`
    - Source: `There was an error removing the language files. Please try again.`
    - Suggest: `κατά την αφαίρεση`
    - Greek requires «την» before a word beginning with a vowel; the parallel string translations-manage-error-download uses the correct form «κατά τη λήψη» (consonant) so the omission here is an error, not a convention.
- `geolocation.systemSettingsTitle` — `browser/chrome/browser/browser.properties` — Ungrammatical case after the preposition «για»
    - Current: `Σε αναμονή για άδειας τοποθεσίας`
    - Source: `Awaiting Location Permission`
    - Suggest: `Σε αναμονή για άδεια τοποθεσίας`
    - «για» requires the accusative («άδεια»); the genitive «άδειας» is a plain declension error in a user-visible dialog title.
- `copyFunction.label` — `devtools/client/debugger.properties` — JavaScript “function” rendered as «λειτουργία» (feature/operation) instead of «συνάρτηση».
    - Current: `Αντιγραφή λειτουργίας`
    - Source: `Copy function`
    - Suggest: `Αντιγραφή συνάρτησης`
    - Elsewhere in the same panel the debugger correctly uses «συνάρτηση» (outline.placeholder.functions, symbolSearch.search.functionsPlaceholder); «λειτουργία» makes the menu item read as “Copy operation”.
- `outline.noFunctions` — `devtools/client/debugger.properties` — “No functions” rendered with «λειτουργία» instead of «συνάρτηση».
    - Current: `Καμία λειτουργία`
    - Source: `No functions`
    - Suggest: `Καμία συνάρτηση`
    - The Outline pane filter directly above says «Φιλτράρισμα συναρτήσεων», so the empty state uses a different (and wrong) word for the same objects in the same surface.
- `memory-toolbar-record-call-stacks` — `devtools/client/memory.ftl` — 'Call stacks' is rendered with «στοιβάδων» ('layers') instead of «στοιβών» (genitive plural of «στοίβα»).
    - Current: `Καταγραφή στοιβάδων κλήσεων`
    - Source: `Record call stacks`
    - Suggest: `Καταγραφή στοιβών κλήσεων`
    - The term for a stack used throughout this file is «στοίβα». «Στοιβάδα» is a different word meaning layer or pile, and the tooltip for this same option correctly uses «στοιβών κλήσεων».
- `clientSendOOBTitle` — `devtools/shared/debugger.properties` — “Client” is «δέκτης» here but «πελάτης» in the paired dialog in the same file.
    - Current: `Αναγνώριση δέκτη`
    - Source: `Client Identification`
    - Suggest: `Αναγνώριση πελάτη`
    - serverReceiveOOBTitle in the same authentication flow uses «πελάτη» for the same actor, so the two dialogs appear to talk about different parties.
- `MediaStreamAudioSourceNodeCrossOrigin` — `dom/chrome/dom/dom.properties` — Wrong API name: createMediaElementSource instead of createMediaStreamSource.
    - Current: `Το MediaStream, που πέρασε στο createMediaElementSource`
    - Source: `The MediaStream passed to createMediaStreamSource has a cross-origin resource, the node will output silence.`
    - Suggest: `Το MediaStream, που πέρασε στο createMediaStreamSource`
    - The developer comment says “Do not translate MediaStream and createMediaStreamSource”; the Greek names the wrong (copy-pasted) API, sending developers to the wrong call site.
- `PEBadSelectorRSIgnored` — `dom/chrome/layout/css.properties` — “bad selector” rendered as “bad choice”.
    - Current: `Η ομάδα κανόνων αγνοήθηκε λόγω κακής επιλογής.`
    - Source: `Ruleset ignored due to bad selector.`
    - Suggest: `Η ομάδα κανόνων αγνοήθηκε λόγω εσφαλμένου επιλογέα.`
    - «επιλογή» means choice, not selector; the file elsewhere uses «επιλογέας». The same slip appears in PEBadSelectorKeyframeRuleIgnored.
- `CreateWrapperDenied` — `dom/chrome/security/caps.properties` — Half of the message is left in English.
    - Current: `Άρνηση πρόσβασης για τη δημιουργία wrapper for object of class %S`
    - Source: `Permission denied to create wrapper for object of class %S`
    - Suggest: `Άρνηση δικαιώματος για τη δημιουργία wrapper για το αντικείμενο της κλάσης %S`
    - The adjacent CreateWrapperDeniedForOrigin translates the same phrase fully; here “for object of class” remains English inside an otherwise Greek sentence.
- `dom-deprecated-add-search-provider` — `dom/dom/deprecations.ftl` — "is deprecated" rendered as «έχει καταργηθεί» (has been removed).
    - Current: `έχει καταργηθεί`
    - Source: `AddSearchProvider is deprecated.`
    - Suggest: `είναι παρωχημένο`
    - Inconsistent with «παρωχημένο» for 'deprecated' in the same file; «καταργηθεί» is used for 'removed'.
- `dom-deprecated-ambient-light-event` — `dom/dom/deprecations.ftl` — "is deprecated" rendered as «έχει καταργηθεί» (has been removed).
    - Current: `έχει καταργηθεί`
    - Source: `Use of the ambient light sensor is deprecated.`
    - Suggest: `είναι παρωχημένη`
    - Inconsistent with «παρωχημένο» for 'deprecated' in the same file; «καταργηθεί» is used for 'removed'.
- `dom-deprecated-create-image-bitmap-canvas-rendering-context-2d` — `dom/dom/deprecations.ftl` — "is deprecated" rendered as «έχει καταργηθεί» (has been removed), inconsistent with «παρωχημένο» used elsewhere in the file.
    - Current: `έχει καταργηθεί`
    - Source: `Use of CanvasRenderingContext2D in createImageBitmap is deprecated.`
    - Suggest: `είναι παρωχημένη`
    - In this file «καταργηθεί» renders 'removed' (e.g. «θα καταργηθεί στο μέλλον») while 'deprecated' is «παρωχημένο»; «έχει καταργηθεί» tells developers the feature is already removed.
- `dom-deprecated-motion-event` — `dom/dom/deprecations.ftl` — "is deprecated" rendered as «έχει καταργηθεί» (has been removed).
    - Current: `έχει καταργηθεί`
    - Source: `Use of the motion sensor is deprecated.`
    - Suggest: `είναι παρωχημένη`
    - Inconsistent with «παρωχημένο» for 'deprecated' in the same file; «καταργηθεί» is used for 'removed'.
- `dom-deprecated-moz-fullscreen-change` — `dom/dom/deprecations.ftl` — "is deprecated" rendered as «έχει καταργηθεί» (has been removed).
    - Current: `έχει καταργηθεί`
    - Source: `onmozfullscreenchange is deprecated.`
    - Suggest: `είναι παρωχημένο`
    - Inconsistent with «παρωχημένο» for 'deprecated' in the same file; «καταργηθεί» is used for 'removed'.
- `dom-deprecated-moz-fullscreen-error` — `dom/dom/deprecations.ftl` — "is deprecated" rendered as «έχει καταργηθεί» (has been removed).
    - Current: `έχει καταργηθεί`
    - Source: `onmozfullscreenerror is deprecated.`
    - Suggest: `είναι παρωχημένο`
    - Inconsistent with «παρωχημένο» for 'deprecated' in the same file; «καταργηθεί» is used for 'removed'.
- `dom-deprecated-moz-request-full-screen` — `dom/dom/deprecations.ftl` — "is deprecated" rendered as «έχει καταργηθεί» (has been removed).
    - Current: `έχει καταργηθεί`
    - Source: `mozRequestFullScreen() is deprecated.`
    - Suggest: `είναι παρωχημένο`
    - Elsewhere in the file 'deprecated' is «παρωχημένο» and «καταργηθεί» means 'removed'; this states the method is already removed.
- `dom-deprecated-orientation-event` — `dom/dom/deprecations.ftl` — "is deprecated" rendered as «έχει καταργηθεί» (has been removed).
    - Current: `έχει καταργηθεί`
    - Source: `Use of the orientation sensor is deprecated.`
    - Suggest: `είναι παρωχημένη`
    - Inconsistent with «παρωχημένο» for 'deprecated' in the same file; «καταργηθεί» is used for 'removed'.
- `dom-deprecated-proximity-event` — `dom/dom/deprecations.ftl` — "is deprecated" rendered as «έχει καταργηθεί» (has been removed).
    - Current: `έχει καταργηθεί`
    - Source: `Use of the proximity sensor is deprecated.`
    - Suggest: `είναι παρωχημένη`
    - Inconsistent with «παρωχημένο» for 'deprecated' in the same file; «καταργηθεί» is used for 'removed'.
- `html-parser-encoding-protocol-replacement` — `dom/dom/htmlparser.ftl` — 'replacement encoding' is translated as «εναλλακτική κωδικοποίηση» (alternative encoding), not as the specific replacement encoding.
    - Current: `Χρησιμοποιήθηκε εναλλακτική κωδικοποίηση.`
    - Source: `An encoding that is a cross-site scripting hazard was declared on the transfer protocol level. The replacement encoding was used instead.`
    - Suggest: `Χρησιμοποιήθηκε η κωδικοποίηση αντικατάστασης.`
    - 'replacement' is the name of a specific encoding in the Encoding Standard. The sibling string html-parser-encoding-meta-replacement correctly uses «κωδικοποίηση αντικατάστασης».
- `html-parser-error-unquoted-attribute-equals` — `dom/dom/htmlparser.ftl` — "query string" is rendered as «συμβολοσειρά αιτήματος» (request string), unlike the sibling string's «συμβολοσειρά ερωτήματος».
    - Current: `συμβολοσειρά αιτήματος URL`
    - Source: `“=” in an unquoted attribute value. Probable causes: Attributes running together or a URL query string in an unquoted attribute value.`
    - Suggest: `συμβολοσειρά ερωτήματος URL`
    - A URL query string is an «ερώτημα», not an «αίτημα» (request). The identical sentence in html-parser-error-unquoted-attribute-quote uses «ερωτήματος».
- `css-selector-expected` — `dom/dom/layout.ftl` — "Selector" is rendered as "διαλογέας" (sorter), while every other string uses "επιλογέας".
    - Current: `Αναμένεται διαλογέας.`
    - Source: `Selector expected.`
    - Suggest: `Αναμένεται επιλογέας.`
    - "διαλογέας" means sorter. The established term for a CSS selector in this file is "επιλογέας".
- `css-value-parsing-error` — `dom/dom/layout.ftl` — "value" is rendered as "αξία" (worth) instead of "τιμή".
    - Current: `της αξίας`
    - Source: `Error in parsing value for ‘{ $snippet }’.`
    - Suggest: `της τιμής`
    - A property value in CSS is a "τιμή", which other strings in this file also use. "αξία" means value in the sense of worth.
- `layout-compositor-animation-warning-content-too-large` — `dom/dom/layout.ftl` — "Compositor" is rendered as «συμμείκτη» (mixer) instead of the «συνθέτη» used in the sibling strings.
    - Current: `στον συμμείκτη`
    - Source: `Animation cannot be run on the compositor because the frame size ({ $frameWidth }, { $frameHeight }) is too large relative to the viewport (larger than ({ $viewportLimitWidth }, { $viewportLimitHeight })) or larger than…`
    - Suggest: `στον συνθέτη`
    - The sibling compositor-warning strings use «συνθέτης». «Συμμείκτης» means mixer and does not fit this technical term.
- `dom-manifest-scope-url-invalid` — `dom/dom/manifest.ftl` — "Scope" is translated as «πεδίου» here but as «εύρους» in the other manifest strings.
    - Current: `Το URL πεδίου`
    - Source: `The scope URL is invalid.`
    - Suggest: `Το URL εύρους`
    - The same manifest "scope" term is «εύρος» in dom-manifest-scope-not-same-origin and dom-manifest-start-url-outside-scope. Using «πεδίου» here is inconsistent and blurs which property is meant.
- `load-module-help-root-certs-module-name` — `security/manager/security/certificates/deviceManager.ftl` — A do-not-translate literal was translated.
    - Current: `Το ‘Πιστοποιητικά Ρίζας‘ είναι δεσμευμένο`
    - Source: `value: ‘Root Certs‘ is reserved and cannot be used as the module name.`
    - Suggest: `Το ‘Root Certs‘ είναι δεσμευμένο`
    - The developer comment states “Do not translate 'Root Certs'”; it is the literal reserved module name the user must avoid typing, so the translated form tells them the wrong reserved string.
- `addon-updates-installed` — `toolkit/toolkit/about/aboutAddons.ftl` — Missing the required second accent on “πρόσθετα” before the enclitic “σας”.
    - Current: `Τα πρόσθετα σας ενημερώθηκαν.`
    - Source: `Your add-ons have been updated.`
    - Suggest: `Τα πρόσθετά σας ενημερώθηκαν.`
    - Greek orthography requires a second accent on a proparoxytone noun followed by an enclitic possessive; the tree writes “πρόσθετά σας” correctly elsewhere (e.g. blockedSite.ftl, aboutAddons line 111).
- `details-notification-incompatible2` — `toolkit/toolkit/about/aboutAddons.ftl` — The brand name takes a masculine article against the locale's neuter convention.
    - Current: `ασύμβατο με τον { -brand-short-name } { $version }`
    - Source: `message: { $name } is incompatible with { -brand-short-name } { $version }.`
    - Suggest: `ασύμβατο με το { -brand-short-name } { $version }`
    - The tree treats the brand as neuter (“το { -brand-short-name }”) in 267+ places; masculine “τον” occurs only 3 times tree-wide, including this one.
- `list-empty-recent-updates` — `toolkit/toolkit/about/aboutAddons.ftl` — Missing the required second accent on “πρόσθετα” before the enclitic “σας”.
    - Current: `κάποιο από τα πρόσθετα σας`
    - Source: `value: You haven’t recently updated any add-ons`
    - Suggest: `κάποιο από τα πρόσθετά σας`
    - Same orthographic rule as addon-updates-installed; the enclitic “σας” requires the second accent.
- `about-telemetry-page-subtitle` — `toolkit/toolkit/about/aboutTelemetry.ftl` — The brand name takes a masculine article against the locale's neuter convention.
    - Current: `να βελτιώσουμε τον { -brand-full-name }`
    - Source: `This page shows the information about performance, hardware, usage and customizations collected by Telemetry. This information is submitted to { $telemetryServerOwner } to help improve { -brand-full-name }.`
    - Suggest: `να βελτιώσουμε το { -brand-full-name }`
    - Same agreement issue as aboutAddons: the locale consistently uses the neuter article with the brand name.
- `about-webauthn-ctap2-enroll-feedback-merge-failure` — `toolkit/toolkit/about/aboutWebauthn.ftl` — The sentence begins with a genitive “Αποτυχίας” where the nominative is required.
    - Current: `Αποτυχίας συγχώνευσης δείγματος.`
    - Source: `Sample merge failure.`
    - Suggest: `Αποτυχία συγχώνευσης δείγματος.`
    - en-US “Sample merge failure.” is a nominal phrase; the head noun must be nominative “Αποτυχία”, as in the neighbouring feedback strings.
- _…and 4 more; see `state/` for the full list._

### E. Typography, punctuation & spacing

- `monitor-partial-breaches-title` — `browser/browser/protections.ftl` — Missing space between the number placeholder and the following word in the plural variant.
    - Current: `{ $numBreachesResolved }από { $numBreaches } παραβιάσεις`
    - Source: `{$numBreaches ->} [other] { $numBreachesResolved } out of { $numBreaches } breaches marked as resolved`
    - Suggest: `{ $numBreachesResolved } από { $numBreaches } παραβιάσεις`
    - The rendered text runs the count into «από» (e.g. "3από 5 παραβιάσεις"); the singular variant in the same message has the space.
- `MUI_UNTEXT_WELCOME_INFO_TEXT` — `browser/installer/mui.properties` — Stray space between the brand variable and the full stop.
    - Current: `δεν εκτελείται το $BrandFullNameDA .`
    - Source: `This wizard will guide you through the uninstallation of $BrandFullNameDA.  Before starting the uninstallation, make sure $BrandFullNameDA is not running.  $_CLICK`
    - Suggest: `δεν εκτελείται το $BrandFullNameDA.`
    - The space before the period is visible in the uninstaller wizard text; en-US has no space there.
- `csp-invalid-require-trusted-types-for-count` — `dom/dom/csp.ftl` — Malformed single quotes are copied from the source instead of guillemets, and there is a space before the colon.
    - Current: `‘require-trusted-types-for‘ :`
    - Source: `Content-Security-Policy: Received an invalid number of tokens for the ‘require-trusted-types-for‘ directive: { $count }; expected 1`
    - Suggest: `«require-trusted-types-for»:`
    - The locale's quote convention is guillemets, and csp-invalid-trusted-types-expression already uses «…». The space before the colon is a visible typo.
- `csp-invalid-require-trusted-types-for-value` — `dom/dom/csp.ftl` — Malformed single quotes are copied from the source instead of guillemets.
    - Current: `‘require-trusted-types-for‘`
    - Source: `Content-Security-Policy: Received an invalid token for the ‘require-trusted-types-for‘ directive: { $token }; expected ‘script‘`
    - Suggest: `«require-trusted-types-for»`
    - The locale's quote convention is guillemets, and the sibling string csp-invalid-trusted-types-expression uses «trusted-types».
- `html-parser-encoding-meta-utf16` — `dom/dom/htmlparser.ftl` — Stray space before the period after UTF-16.
    - Current: `UTF-16 .`
    - Source: `A meta tag was used to declare the character encoding as UTF-16. This was interpreted as an UTF-8 declaration instead.`
    - Suggest: `UTF-16.`
    - Greek does not put a space before a full stop.

---

## 4. Appendix

### Dismissed by hand (2)

- `about-reader-character-spacing-label` — `toolkit/toolkit/about/aboutReader.ftl` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; reason unclear
- `about-reader-word-spacing-label` — `toolkit/toolkit/about/aboutReader.ftl` — pontoon-rejected (2026-11-30): rejected in Pontoon without comment; reason unclear

_One line each in `locales/el/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (6)

- `about-networking-http-clear-cache-button` — `toolkit/toolkit/about/aboutNetworking.ftl` — auto-suggest (2026-11-30, string 9e98b6f9): unreliable finding: The adjacent strings can't be checked, and «προσωρινή μνήμη» is an acceptable term for cache; this is a terminology preference.
- `default-browser-guidance-notification-body-instruction-win10` — `browser/browser/defaultBrowserNotification.ftl` — auto-suggest (2026-12-23, string 09d948b1): The quoted label is the Windows 10 Settings > Default apps entry, which Greek Windows shows as «Πρόγραμμα περιήγησης Web». It is not the Firefox string desktop-entry-generic-name, so it must match the Windows wording.
- `extensions-warning-update-security2` — `toolkit/toolkit/about/aboutAddons.ftl` — auto-suggest (2026-12-23, string 09654ef2): The translation as displayed has only a single space between «ενημερώσεων» and «προσθέτων».
- `layout-compositor-animation-warning-has-current-color` — `dom/dom/layout.ftl` — auto-suggest (2026-12-23, string 4ffef126): unreliable finding: The en-US source uses the same curly single quotes, and curly single quotes are used about 120 times in the el tree, so mirroring the source is not clearly a defect.
- `tab-context-close-duplicate-tabs2` — `browser/browser/tabContextMenu.ftl` — auto-suggest (2026-12-23, string b1166bd4): unreliable finding: An article-less genitive is normal in compact Greek menu labels and the context makes clear which tab is meant; adding «αυτής της» is a stylistic expansion.
- `toolbox-local-mode-notice` — `devtools/client/toolbox.ftl` — auto-suggest (2026-12-23, string ca1d604e): «Τοπικής λειτουργίας» is simply the genitive of the label «Τοπική λειτουργία», required by «μέσω της»; the label is still recognisable.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/el/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (14)

- `tab-groups-onboarding-auto-saved-title` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-14
- `about-logins-menu-menuitem-export-logins2` — `browser/browser/aboutLogins.ftl` — fixed 2026-12-02
- `bar-tooltip-social` — `browser/browser/protections.ftl` — fixed 2026-12-02
- `mui-untext-welcome-info-text` — `browser/installer/mui.ftl` — fixed 2026-12-02
- `accessibility-text-label-issue-glyph` — `devtools/client/accessibility.ftl` — fixed 2026-12-02
- `MathML_DeprecatedMathVariantWarning` — `dom/chrome/dom/dom.properties` — fixed 2026-12-02
- `CompositorAnimationWarningContentTooLarge2` — `dom/chrome/layout/layout_errors.properties` — fixed 2026-12-02
- `effective-content-sandbox-level` — `toolkit/toolkit/about/aboutSupport.ftl` — fixed 2026-12-02
- `media-codec-support-error` — `toolkit/toolkit/about/aboutSupport.ftl` — fixed 2026-12-02
- `about-telemetry-slow-sql-main` — `toolkit/toolkit/about/aboutTelemetry.ftl` — fixed 2026-12-02
- `third-party-detail-occurrences` — `toolkit/toolkit/about/aboutThirdParty.ftl` — fixed 2026-12-02
- `third-party-tag-background` — `toolkit/toolkit/about/aboutThirdParty.ftl` — fixed 2026-12-02
- `certificate-viewer-organization` — `toolkit/toolkit/about/certviewer.ftl` — fixed 2026-12-02
- `unknowncontenttype-other` — `toolkit/toolkit/global/unknownContentType.ftl` — fixed 2026-12-02
