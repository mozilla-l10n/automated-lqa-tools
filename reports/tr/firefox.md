# Firefox l10n QA — tr

| | |
|---|---|
| **Generated** | 2026-12-28 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `118010a06852` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `4997043ee311` |
| **Previous run** | 2026-12-22 @ `2c40629392b6` |
| **Mode** | incremental |
| **Strings reviewed this run** | 139 of 18,968 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for tr: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (4)

- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — `smartwindow-tasks-form-condition` uses a straight apostrophe
    - Current: `Örnek: 3500 TL'nin altında sıfır JBL Tunes 670NC kulaklık (yenilenmiş olmasın). Blog ana sayfasında yeni lazanya tarifi.`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - The tree uses ’ 1102 times against 31 straight.
- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — A straight apostrophe is used in “TL'nin” where the locale uses the typographic apostrophe.
    - Current: `3500 TL'nin`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `3500 TL’nin`
    - The tr conventions call for the typographic apostrophe ’ (U+2019), not the straight '.
- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — The product name is misspelled: the en-US says “JBL Tune 670NC”, but the Turkish has “JBL Tunes 670NC”.
    - Current: `JBL Tunes 670NC`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `JBL Tune 670NC`
    - The source names the model “JBL Tune 670NC”. The extra “s” changes the product name, and the comment's request to adapt the examples does not cover misspelling a model name that was kept.
- `widget-placeholder-building` — `browser/browser/customWidgets.ftl` — The status label "Creating your widget" is translated as an imperative ("Create your widget") instead of a progress state.
    - Current: `Aracınızı oluşturun`
    - Source: `aria-label: Creating your widget`
    - Suggest: `Aracınız oluşturuluyor`
    - The developer comment says this labels the placeholder of a widget while it is being made, so it describes an ongoing process. "Aracınızı oluşturun" tells the user to create the widget, which says something different from the English.

### ✅ Fixed since the last run (27)

- `newtab-clock-widget-custom-timezone-input` — `browser/browser/newtab/newtab.ftl` — "UTC offset" translated as "UTC farklılığına" instead of the standard "UTC farkı/kayması".
    - Current: `Şehre, saat dilimine veya UTC farklılığına göre ara`
    - Source: `aria-label: Time zone label: Time zone placeholder: Search by city, time zone, or UTC offset`
    - Suggest: `Şehre, saat dilimine veya UTC farkına göre ara`
    - "farklılık" means dissimilarity/diversity, not a numeric time offset; the standard Turkish term for UTC offset is "UTC farkı".
- `desktop-to-mobile-subtitle` — `browser/browser/newtab/onboarding.ftl` — `desktop-to-mobile-subtitle` quotes “Mobil cihazla eşitle” but the string it names, `sync-to-mobile-button-label`, reads “Mobil cihazla eşitleyin”
    - Current: `{ -brand-product-name } uygulamasını mobil cihazınıza indirmek için QR kodunu okutun. İndirdikten sonra parolalarınıza, yer imlerinize ve diğer bilgilerinize erişmek için “Mobil cihazla eşitle” seçeneğini seçin.`
    - Source: `Scan the QR code to download { -brand-product-name } for mobile. Once installed, select “Sync to mobile” to access your passwords, bookmarks, and more on the go.`
    - Suggest: `Mobil cihazla eşitleyin`
    - In the source this string quotes “Sync to mobile”, which is exactly the value of `sync-to-mobile-button-label` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — `preferences-etp-level-warning-message` quotes “Site sorununu düzelt” but the string it names, `trustpanel-fix-site-issue-button`, reads “Site sorununu gider”
    - Current: `heading: Dikkat! Bazı siteler beklenildiği gibi çalışmayabilir. message: Bazı siteler özelliklerine veya içeriklerine takip kodları yerleştirir. { -brand-short-name } bunları engellediğinde site bozuk görünebilir. “Site…`
    - Source: `heading: Heads up! Some sites may not work as expected. message: Some sites build trackers into their features or content. When { -brand-short-name } blocks them, the site looks broken. Try using “Fix site issue” or tur…`
    - Suggest: `Site sorununu gider`
    - In the source this string quotes “Fix site issue”, which is exactly the value of `trustpanel-fix-site-issue-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `summary-upgrade-click` — `browser/installer/custom.ftl` — The instruction names a "Güncelle" button, but the button it refers to is labelled "Yükselt".
    - Current: `Güncelle düğmesine`
    - Source: `Click Upgrade to continue.`
    - Suggest: `Yükselt düğmesine`
    - upgrade-button, which replaces the Install button on the summary page, is translated "Yükselt". The instruction should use the button's actual label so the user can find it.
- `nsis-click-install` — `browser/installer/override.ftl` — The instruction tells users to press a "Kur" button, but the Install button is labelled "Yükle".
    - Current: `Kur düğmesine basın`
    - Source: `Click Install to start the installation.`
    - Suggest: `Yükle düğmesine basın`
    - nsis-install-btn is translated "Yükle", so a button called "Kur" does not exist. The instruction points users at a button they cannot find.
- `debugger-editor-jump-to-original-location` — `devtools/client/debugger.ftl` — The label starts with a lowercase letter, unlike the other menu labels.
    - Current: `orijinal konumuna git`
    - Source: `accesskey: m label: Jump to original location`
    - Suggest: `Orijinal konuma git`
    - Every other context-menu label starts with a capital letter. The extra possessive in "konumuna" is also unnecessary.
- `BadOpaqueRedirectInterceptionWithURL` — `dom/chrome/dom/dom.properties` — `BadOpaqueRedirectInterceptionWithURL` uses a straight apostrophe
    - Current: `'%S' yüklenemedi. Bir ServiceWorker, navigasyon dışı bir FetchEvent'i işlerken FetchEvent.respondWith()'e bir opaqueredirect Response aktardı.`
    - Source: `Failed to load ‘%S’. A ServiceWorker passed an opaqueredirect Response to FetchEvent.respondWith() while handling a non-navigation FetchEvent.`
    - The tree uses ’ 1095 times against 36 straight.
- `InterceptedErrorResponseWithURL` — `dom/chrome/dom/dom.properties` — `InterceptedErrorResponseWithURL` uses a straight apostrophe
    - Current: `'%S' yüklenemedi. Bir ServiceWorker, FetchEvent.respondWith()'e bir Error Response aktardı. Bu genellikle ServiceWorker'ın geçersiz bir fetch() çağrısı yaptığını gösterir.`
    - Source: `Failed to load ‘%S’. A ServiceWorker passed an Error Response to FetchEvent.respondWith(). This typically means the ServiceWorker performed an invalid fetch() call.`
    - The tree uses ’ 1095 times against 36 straight.
- `InterceptedUsedResponseWithURL` — `dom/chrome/dom/dom.properties` — `InterceptedUsedResponseWithURL` uses a straight apostrophe
    - Current: `'%S' yüklenemedi. Bir ServiceWorker, FetchEvent.respondWith()'e kullanılmış bir Response aktardı. Bir Response'un gövdesi yalnızca bir kez okunabilir. Gövdeye birden fazla kez ulaşmak için Response.clone() kullanın.`
    - Source: `Failed to load ‘%S’. A ServiceWorker passed a used Response to FetchEvent.respondWith(). The body of a Response may only be read once. Use Response.clone() to access the body multiple times.`
    - The tree uses ’ 1095 times against 36 straight.
- `css-attribute-name-expected` — `dom/dom/layout.ftl` — Uses straight single quotes around the snippet instead of typographic ‘…’.
    - Current: `'{ $snippet }'`
    - Source: `Expected identifier for attribute name but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The source and every sibling string use ‘…’. This string alone uses straight ASCII quotes.
- `css-pseudo-class-argument-not-identifier` — `dom/dom/layout.ftl` — The quote before the snippet is a closing mark (’) where an opening mark (‘) belongs.
    - Current: `’{ $snippet }’`
    - Source: `Expected identifier for pseudo-class parameter but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The source uses ‘…’. Here U+2019 is used as the opening quote.
- `css-pseudo-selector-bad-name` — `dom/dom/layout.ftl` — The quote before the snippet is a closing mark (’) where an opening mark (‘) belongs.
    - Current: `’{ $snippet }’`
    - Source: `Expected identifier for pseudo-class or pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The source uses ‘…’. Here U+2019 is used as the opening quote.
- `css-pseudo-selector-end-or-user-action` — `dom/dom/layout.ftl` — The quote before the snippet is a closing mark (’) where an opening mark (‘) belongs.
    - Current: `’{ $snippet }’`
    - Source: `Expected end of selector or a user action pseudo-class after pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The source uses ‘…’. Here U+2019 is used as the opening quote.
- `css-pseudo-selector-unknown` — `dom/dom/layout.ftl` — The quote before the snippet is a closing mark (’) where an opening mark (‘) belongs.
    - Current: `’{ $snippet }’`
    - Source: `Unknown pseudo-class or pseudo-element ‘{ $snippet }’.`
    - Suggest: `‘{ $snippet }’`
    - The source uses ‘…’. Here U+2019 is used as the opening quote.
- `add-exception-valid-long` — `security/manager/security/certificates/certManager.ftl` — "identification" translated as "tanımlama bilgisi", which is the established Turkish term for "cookie".
    - Current: `geçerli ve doğrulanmış tanımlama bilgisi sunuyor`
    - Source: `This site provides valid, verified identification.  There is no need to add an exception.`
    - Suggest: `geçerli ve doğrulanmış kimlik bilgileri sunuyor`
    - "tanımlama bilgisi" means cookie in Mozilla Turkish terminology; the source refers to site identification/identity information.
- `create-profile-finish-text` — `toolkit/toolkit/global/createProfileWizard.ftl` — The [other] variant is missing the postposition "için", so the purpose clause is ungrammatical.
    - Current: `oluşturmayı bitirmek Bitir düğmesine`
    - Source: `{$sel_1 ->} [macos] Click Done to create this new profile. [other] Click Finish to create this new profile.`
    - Suggest: `oluşturmayı bitirmek için Bitir düğmesine`
    - "X yapmak Bitir düğmesine tıklayın" needs "için" to say "in order to"; without it the sentence is broken Turkish.
- `create-profile-finish-text` — `toolkit/toolkit/global/createProfileWizard.ftl` — The macOS variant calls a profile "kimlik" (identity), while the other variant and the rest of the wizard use "profil".
    - Current: `Bu yeni kimliği oluşturmak`
    - Source: `{$sel_1 ->} [macos] Click Done to create this new profile. [other] Click Finish to create this new profile.`
    - Suggest: `Bu yeni profili oluşturmak`
    - The en-US says "profile" in both variants and the wizard consistently uses "profil". "kimlik" means identity and is inconsistent with that.
- `autocomplete-delete-payment-method-entry` — `toolkit/toolkit/main-window/autocomplete.ftl` — "Delete" is rendered as "kaldır" (remove) here while the parallel address and generic delete strings use "sil".
    - Current: `{ $entry } ödeme yöntemini kaldır`
    - Source: `Delete payment method { $entry }`
    - Suggest: `{ $entry } ödeme yöntemini sil`
    - autocomplete-delete-address-entry and autocomplete-delete-entry both translate "Delete" as "sil"; the same en-US verb on the same surface should be consistent.
- `remove-engine-remove` — `browser/browser/preferences/preferences.ftl` — "Sil" vs the triggering control search-remove-engine "Kaldır".
    - Source: `Remove`
- `styleeditor-stylesheet-all-filtered` — `devtools/client/styleeditor.ftl` — "stil dosyası" vs "stil sayfası" for stylesheet in adjacent strings.
    - Source: `No matching style sheet has been found.`
- `about-telemetry-slow-sql-main` — `toolkit/toolkit/about/aboutTelemetry.ftl` — "(işlem) parçacığı" for thread; bare "parçacık" means particle. The locale's term elsewhere (aboutProcesses.ftl) is "iş parçacığı".
    - Source: `Slow SQL Statements on Main Thread`
- `about-telemetry-slow-sql-other` — `toolkit/toolkit/about/aboutTelemetry.ftl` — "(işlem) parçacığı" for thread; bare "parçacık" means particle. The locale's term elsewhere (aboutProcesses.ftl) is "iş parçacığı".
    - Source: `Slow SQL Statements on Helper Threads`
- `pdfjs-editor-alt-text-settings-create-model-description` — `toolkit/toolkit/pdfviewer/viewer.ftl` — "Görme engelli kişilere" narrows en "people who can't see the image"; pdfjs-editor-alt-text-dialog-description renders the same source correctly.
    - Source: `Suggests descriptions to help people who can’t see the image or when the image doesn’t load.`
- `pdfjs-editor-new-alt-text-description` — `toolkit/toolkit/pdfviewer/viewer.ftl` — "Görme engelli kişilere" narrows en "people who can't see the image"; pdfjs-editor-alt-text-dialog-description renders the same source correctly.
    - Source: `Short description for people who can’t see the image or when the image doesn’t load.`
- `margin-group-label-inches` — `toolkit/toolkit/printing/printDialogs.ftl` — "Kenarlar" (edges) vs printui-margins "Kenar boşlukları".
    - Source: `value: Margins (inches)`
- `margin-group-label-metric` — `toolkit/toolkit/printing/printDialogs.ftl` — "Kenarlar" (edges) vs printui-margins "Kenar boşlukları".
    - Source: `value: Margins (millimeters)`
- `printui-sheets-count` — `toolkit/toolkit/printing/printUI.ftl` — "{ $sheetCount } sayfa" for en "sheets of paper", while "sayfa" is already page; printui-pages-per-sheet uses "yaprak".
    - Source: `{$sheetCount ->} [one] { $sheetCount } sheet of paper [other] { $sheetCount } sheets of paper`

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
| Files | 367 |
| Strings | 18,968 |
| Missing strings | 87 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 0 |
| Text quoting a UI label that no longer matches | 2 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 0 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 1 |

### Completeness

**87 strings** are not translated yet, concentrated in:

- `browser/browser/aiWindow.ftl` — 39
- `browser/browser/customWidgets.ftl` — 8
- `browser/browser/preferences/preferences.ftl` — 8
- `browser/browser/newtab/newtab.ftl` — 6
- `browser/browser/ipProtection.ftl` — 4
- `toolkit/toolkit/about/aboutNetworking.ftl` — 3
- `toolkit/toolkit/about/certviewer.ftl` — 3
- `browser/browser/policies/policies-descriptions.ftl` — 3
- `dom/chrome/dom/dom.properties` — 2
- `toolkit/toolkit/firefoxlabs/features.ftl` — 2
- `dom/dom/deprecations.ftl` — 1
- `dom/dom/layout.ftl` — 1

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 814, `curly-single` 235, `straight-double` 25 | **curly-double** |
| apostrophe | `typographic` 1102, `straight` 31 | **typographic** |
| ellipsis | `char` 454 | **char** |
| dash | `em` 54, `en` 2 | **em** |
| nbsp | `total` 6, `before-punctuation` 2, `space-before-punctuation` 5 | _mixed_ |
| register | `informal` 2, `formal` 50 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (158)

> **Reads as a deliberate edit (2).** The translation makes the product assert something the en-US never said. Whether that was intended cannot be told from the text, which is the problem: a user cannot tell either. Read these first.

- `ai-window-learn-from-browsing-activity` — `browser/browser/aiFeatures.ftl` — "Learn from browsing" is rendered as "use my browsing for training", which suggests model training.
    - Current: `Eğitim için klasik ve { -smart-window-brand-name }deki gezintilerimi kullan`
    - Source: `label: Learn from browsing in Classic and { -smart-window-brand-name }`
    - Suggest: `Klasik ve { -smart-window-brand-name } gezintilerimden öğren`
    - The en-US says Firefox learns from browsing to create memories. "Eğitim için ... kullan" says the browsing data is used for training, which is a different account of how the user's data is used.
- `ai-window-memories-section-v2` — `browser/browser/aiFeatures.ftl` — "Stored locally on your device" is rendered as "never leaves your device", a stronger guarantee than the source gives.
    - Current: `cihazınızdan dışarı çıkmaz`
    - Source: `description: { -brand-short-name } can learn from your activity to create memories. They’re used to help tailor your experience and are stored locally on your device. label: Memories`
    - Suggest: `cihazınızda yerel olarak depolanır`
    - The source only says memories are stored locally. "Dışarı çıkmaz" promises the data never leaves the device, a privacy guarantee the source does not make.

_Also listed under their own category below._

| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 3 |
| 2 | Wrong content (says something other than the English) | 105 |
| 3 | Degraded language (grammar, spelling, terminology) | 47 |
| 4 | Cosmetic (typography, spacing) | 3 |

### A. Functional, markup, variables & plurals

- `autofill-address-country` — `browser/browser/preferences/formAutofill.ftl` — "Ülke" for en "Country or Region"; "or Region" dropped, and it now collides with autofill-address-country-only = "Ülke".
    - Source: `Country or Region`
- `autofill-address-county` — `browser/browser/preferences/formAutofill.ftl` — "İlçe", already used by autofill-address-district (District). County is a first-level division listed next to Province/State.
    - Source: `County`
- `autofill-address-name` — `browser/browser/preferences/formAutofill.ftl` — "Ad", identical to autofill-address-given-name (First Name) → "Ad soyad".
    - Source: `Name`
    - Suggest: `"Ad soyad".`
- `dom-edit-context-character-bounds-warning` — `dom/dom/dom.ftl` — The event name characterboundsupdate is replaced with "spacesupdate".
    - Current: `spacesupdate olay dinleyicisinde`
    - Source: `EditContext.updateCharacterBounds() was not called synchronously in characterboundsupdate event listener. IME interface may move around unexpectedly for some users. More information: { $url }`
    - Suggest: `characterboundsupdate olay dinleyicisinde`
    - The developer comment says not to translate "characterboundsupdate". It must stay unchanged because it is a code identifier.

### B. Mistranslation, reversed meaning, wrong names & brand

- `about-logins-confirm-remove-all-sync-dialog-message3` — `browser/browser/aboutLogins.ftl` — The singular ([1]/[one]) variants say "all passwords" instead of "the password".
    - Current: `[1] Bu işlem { -brand-short-name } tarayıcınıza kaydettiğiniz tüm parolaları eşitlenen tüm cihazlardan silecektir.`
    - Source: `{$count ->} [1] This will remove the password saved to { -brand-short-name } on all your synced devices. This will also remove any breach alerts that appear here. You cannot undo this action. [other] This will remove al…`
    - Suggest: `[1] Bu işlem { -brand-short-name } tarayıcınıza kaydettiğiniz parolayı eşitlenen tüm cihazlardan silecektir.`
    - en-US singular says "This will remove the password saved to…" (one password); the Turkish singular variants say "tüm parolaları" (all passwords), matching the plural form instead.
- `about-private-browsing-spotlight-basics-activity-seen` — `browser/browser/aboutPrivateBrowsing.ftl` — "or your employer" rendered with "ve" (and), turning a list of alternatives into a conjunction.
    - Current: `internet servis sağlayıcınız ve işvereniniz yine de görebilir`
    - Source: `Some activity may still be seen by sites, search engines, internet providers, or your employer.`
    - Suggest: `internet servis sağlayıcınız veya işvereniniz yine de görebilir`
    - The en-US uses "or" for the final list item; "ve" asserts that all of these parties see the activity.
- `about-private-browsing-spotlight-basics-strict-tracking` — `browser/browser/aboutPrivateBrowsing.ftl` — The imperative instruction to switch to Strict in settings is rendered as a vague suggestion that drops "in settings".
    - Current: `Daha güçlü izlenme koruması için “Sıkı” ayarına geçebilirsiniz.`
    - Source: `Switch to Strict in settings for stronger tracking protections.`
    - Suggest: `Daha güçlü izlenme koruması için ayarlardan “Sıkı” seçeneğine geçin.`
    - en-US says "Switch to Strict in settings" — a direct instruction mentioning the settings location; the Turkish drops "in settings" and weakens the call to action to "you can switch".
- `ai-window-learn-from-browsing-activity` — `browser/browser/aiFeatures.ftl` — "Learn from browsing" is rendered as "use my browsing for training", which suggests model training.
    - Current: `Eğitim için klasik ve { -smart-window-brand-name }deki gezintilerimi kullan`
    - Source: `label: Learn from browsing in Classic and { -smart-window-brand-name }`
    - Suggest: `Klasik ve { -smart-window-brand-name } gezintilerimden öğren`
    - The en-US says Firefox learns from browsing to create memories. "Eğitim için ... kullan" says the browsing data is used for training, which is a different account of how the user's data is used.
- `ai-window-memories-section-v2` — `browser/browser/aiFeatures.ftl` — "Stored locally on your device" is rendered as "never leaves your device", a stronger guarantee than the source gives.
    - Current: `cihazınızdan dışarı çıkmaz`
    - Source: `description: { -brand-short-name } can learn from your activity to create memories. They’re used to help tailor your experience and are stored locally on your device. label: Memories`
    - Suggest: `cihazınızda yerel olarak depolanır`
    - The source only says memories are stored locally. "Dışarı çıkmaz" promises the data never leaves the device, a privacy guarantee the source does not make.
- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — The product name is misspelled: the en-US says “JBL Tune 670NC”, but the Turkish has “JBL Tunes 670NC”.
    - Current: `JBL Tunes 670NC`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `JBL Tune 670NC`
    - The source names the model “JBL Tune 670NC”. The extra “s” changes the product name, and the comment's request to adapt the examples does not cover misspelling a model name that was kept.
- `extension-nova-dusk-name` — `browser/browser/appExtensionFields.ftl` — "Dusk" (just after sunset) is translated as "Şafak" (dawn), the opposite time of day.
    - Current: `Şafak`
    - Source: `Dusk`
    - Suggest: `Alacakaranlık`
    - The developer comment says the name refers to the sky just after sunset; "Şafak" means dawn/daybreak.
- `urlbar-result-weather-title` — `browser/browser/browser.ftl` — city and region swapped: { $region }, { $city } → { $city }, { $region } (cf. urlbar-result-weather-title-with-country).
    - Current: `{ $region }, { $city }`
    - Source: `<strong>{ $temperature }°{ $unit }</strong> in { $city }, { $region }`
    - Suggest: `{ $city }, { $region }`
- `widget-placeholder-building` — `browser/browser/customWidgets.ftl` — The status label "Creating your widget" is translated as an imperative ("Create your widget") instead of a progress state.
    - Current: `Aracınızı oluşturun`
    - Source: `aria-label: Creating your widget`
    - Suggest: `Aracınız oluşturuluyor`
    - The developer comment says this labels the placeholder of a widget while it is being made, so it describes an ongoing process. "Aracınızı oluşturun" tells the user to create the widget, which says something different from the English.
- `taskbar-tabs-email-callout-subtitle-v3` — `browser/browser/featureCallout.ftl` — "protected by { -brand-short-name }" is rendered as "{ -brand-short-name } güvencesiyle korunan" ("protected under the guarantee of"), adding a claim of assurance not in the source.
    - Current: `{ -brand-short-name } güvencesiyle korunan yalın bir pencerede`
    - Source: `Launch your email sites like an app in a streamlined window protected by { -brand-short-name }.`
    - Suggest: `{ -brand-short-name } tarafından korunan yalın bir pencerede`
    - The en-US only says the window is protected by the browser; "güvencesiyle" adds a guarantee/warranty claim the source never makes.
- `taskbar-tabs-gaming-callout-subtitle-v3` — `browser/browser/featureCallout.ftl` — Adds a comparative "daha yalın" ("more streamlined") not present in the source, and renders "protected by" as "güvencesiyle".
    - Current: `{ -brand-short-name } güvencesiyle korunan daha yalın bir pencerede`
    - Source: `Launch your gaming sites like an app in a streamlined window protected by { -brand-short-name }.`
    - Suggest: `{ -brand-short-name } tarafından korunan yalın bir pencerede`
    - The en-US says "a streamlined window protected by { -brand-short-name }" with no comparison, and "güvencesiyle" adds a guarantee claim; it is also inconsistent with the parallel email/value-prop strings.
- `ip-protection-vpn-upgrade-link` — `browser/browser/ipProtection.ftl` — "up to five devices" is rendered as "beş ayrı cihazda", dropping the "up to" limit.
    - Current: `beş ayrı cihazda`
    - Source: `description: Choose custom VPN locations and add protection to all your apps on up to five devices, whether you’re at home or on public Wi-Fi. label: Get even more protection outside { -brand-short-name } with { -mozill…`
    - Suggest: `en fazla beş cihazda`
    - The en-US says "on up to five devices"; the Turkish states flatly "on five separate devices", losing the maximum-limit meaning.
- `ipprotection-connection-status-blocked-error-description-1` — `browser/browser/ipProtection.ftl` — Definite statement "limit where you can use VPN" weakened to "may limit".
    - Current: `VPN’i kullanabileceğiniz yerleri sınırlayabilir`
    - Source: `Local laws and restrictions limit where you can use VPN. <a data-l10n-name="learn-more-link">Learn more</a>`
    - Suggest: `VPN’i kullanabileceğiniz yerleri sınırlıyor`
    - en-US "limit" is a factual statement explaining why the connection is blocked; the Turkish "sınırlayabilir" (may limit) weakens it into speculation.
- `ipprotection-holiday-promo-offramp-description` — `browser/browser/ipProtection.ftl` — The opening question leaves out the "or shopping (online)" half of the source and asks only about public Wi-Fi.
    - Current: `Halka açık Wi-Fi ağlarına bağlanıyor musunuz?`
    - Source: `On public Wi-Fi or shopping? Use VPN to help keep your browsing private. Your { $maxUsage } GB monthly limit returns February 1.`
    - Suggest: `Halka açık Wi-Fi ağlarına mı bağlanıyorsunuz, yoksa internetten alışveriş mi yapıyorsunuz?`
    - The en-US asks "On public Wi-Fi or shopping?". The developer comment explains this means "Are you on public Wi-Fi or shopping online?". The Turkish keeps only the Wi-Fi part, so the online-shopping case is lost.
- `ipprotection-summer-promo-offramp-subscriber-description` — `browser/browser/ipProtection.ftl` — Statement of fact "You now get" turned into a possibility "you can have".
    - Current: `artık sınırsız bant genişliğine ve daha fazla konuma sahip olabilirsiniz`
    - Source: `You now get unlimited bandwidth and more locations as a { -mozilla-vpn-brand-name } subscriber.`
    - Suggest: `artık sınırsız bant genişliğine ve daha fazla konuma sahipsiniz`
    - The source tells subscribers they now have these benefits; "sahip olabilirsiniz" makes it a conditional possibility.
- `mr2022-background-update-toast-title` — `browser/browser/newtab/asrouter.ftl` — the fourth sentence "No compromises." is dropped entirely.
    - Source: `New { -brand-short-name }. More private. Fewer trackers. No compromises.`
- `windows-10-eos-challenger-callout-title` — `browser/browser/newtab/asrouter.ftl` — "gereksiz özelliklerle dolu halde gelmez" ≠ en "isn't preloaded like other Big Tech browsers" (= not pre-installed on the device). The second sentence "That's the point." is also dropped.
    - Source: `{ -brand-product-name } isn’t preloaded like other Big Tech browsers. That’s the point.`
- `newtab-custom-widget-wrexhamafc` — `browser/browser/newtab/newtab.ftl` — The club's proper name “Wrexham AFC” is changed to “Wrexham ASC” in .label and .title.
    - Current: `Wrexham ASC`
    - Source: `label: Wrexham AFC menu-label: Open Wrexham AFC menu title: Wrexham AFC`
    - Suggest: `Wrexham AFC`
    - “Wrexham AFC” is the official name of a football club. It should be kept as is, not partly translated or altered. The same message's .menu-label keeps “Wrexham AFC”, so the widget now shows two different names for the same club.
- `newtab-privacy-across-sites` — `browser/browser/newtab/newtab.ftl` — Turkish adds a claim that Firefox protected the user, which the source does not say.
    - Current: `{ $count } sitede sizi koruduk`
    - Source: `{$count ->} [one] Across { $count } site [other] Across { $count } sites`
    - Suggest: `{ $count } sitede engellendi`
    - en-US is just "Across { $count } sites" (developer comment: "Blocked across { $count } sites"); the target asserts "we protected you on { $count } sites", a claim about the product's behaviour that the source never makes.
- `newtab-privacy-empty-state-tally` — `browser/browser/newtab/newtab.ftl` — "See a running tally here." is reduced to "Rakamlara bakın." losing the running/continuously updating total meaning.
    - Current: `Rakamlara bakın.`
    - Source: `See a running tally here.`
    - Suggest: `Güncel toplamı buradan görebilirsiniz.`
    - The developer comment explains the string refers to a continuously updating total shown here; the Turkish only says “Look at the numbers.”, dropping both “running tally” and “here”.
- `newtab-privacy-etp-off-faster-browsing` — `browser/browser/newtab/newtab.ftl` — "Fewer trackers" translated as "Be tracked less" instead of referring to trackers.
    - Current: `Daha az takip edilin.`
    - Source: `Faster browsing. Fewer trackers.`
    - Suggest: `Daha az takip kodu.`
    - en-US "Fewer trackers" is a noun phrase about trackers; the Turkish turns it into an imperative claim about the user being tracked less. Elsewhere in this batch "trackers" is rendered "takip kodları".
- `newtab-privacy-message-info-10` — `browser/browser/newtab/newtab.ftl` — "strong, unique logins" translated as "strong and unique accounts".
    - Current: `güçlü ve benzersiz hesaplar kullanmak`
    - Source: `Save passwords in { -brand-short-name } to use strong, unique logins everywhere.`
    - Suggest: `güçlü ve benzersiz giriş bilgileri kullanmak`
    - "logins" refers to login credentials, not accounts ("hesaplar"); the Turkish changes the meaning of what the user is advised to use.
- `newtab-privacy-message-promo-relay-3` — `browser/browser/newtab/newtab.ftl` — "email masks" translated as "e-posta maskesi" but the sentence drops the "keep private" agent structure and, more importantly, omits that the masks are the thing being obtained free — meaning shifted from "Get 50 free email masks" to a fragment.
    - Current: `Gerçek e-posta adresinizi gizli tutmanızı sağlayacak 50 e-posta maskesi ücretsiz.`
    - Source: `Get 50 free email masks to help keep your real email private.`
    - Suggest: `Gerçek e-posta adresinizi gizli tutmanıza yardımcı olacak 50 ücretsiz e-posta maskesi edinin.`
    - The en-US is an imperative call to action ("Get 50 free email masks…"); the Turkish is a verbless noun phrase and loses the "Get" action.
- `newtab-privacy-message-promo-signin-1` — `browser/browser/newtab/newtab.ftl` — "encrypted" dropped and replaced by vague "güvenle saklayın".
    - Current: `tüm cihazlarınızda güvenle saklayın`
    - Source: `Keep bookmarks, passwords, and tabs encrypted across devices with your { -vendor-short-name } account.`
    - Suggest: `tüm cihazlarınızda şifreli olarak saklayın`
    - The en-US specifically states data is kept encrypted across devices; the Turkish only says "store securely", losing the encryption claim.
- `onboarding-refresh-terms-of-use-with-links` — `browser/browser/newtab/onboarding.ftl` — The product name is dropped from the Terms of Use link text.
    - Current: `<a data-l10n-name="terms_of_use">Kullanım Koşulları</a>`
    - Source: `By continuing, you agree to the <a data-l10n-name="terms_of_use">{ -brand-product-name } Terms of Use</a> and our <a data-l10n-name="privacy_notice">Privacy Notice</a>. To help improve the browser, { -brand-product-name…`
    - Suggest: `<a data-l10n-name="terms_of_use">{ -brand-product-name } Kullanım Koşulları</a>`
    - en-US link text is “{ -brand-product-name } Terms of Use”; the Turkish omits the brand reference, making the link refer to unspecified terms.
- `welcome-back-onboarding-card-label-pdf` — `browser/browser/newtab/onboarding.ftl` — "Highlight" is rendered as "işaretleyin" (mark) and "work with PDFs" as "düzenleyin" (edit).
    - Current: `PDF’leri işaretleyin, imzalayın ve düzenleyin`
    - Source: `Highlight, sign, and work with PDFs`
    - Suggest: `PDF’leri vurgulayın, imzalayın ve PDF’lerle çalışın`
    - en-US says “Highlight, sign, and work with PDFs”; “düzenleyin” asserts editing capability that the source does not claim.
- `media-count` — `browser/browser/pageInfo.ftl` — "Sayaç" (counter/meter) → "Sayı" (en "Count" is a quantity column).
    - Source: `label: Count`
    - Suggest: `"Sayı"`
- `speech-recognition-model-download-message` — `browser/browser/permissions.ftl` — The approximate size marker "~" is dropped, and "when you continue" is rendered as "when you continue with the installation".
    - Current: `Kuruluma devam ettiğinizde { $sizeMB } MB boyutunda bir indirme başlatılacaktır.`
    - Source: `{ -brand-short-name } runs speech recognition locally, so the audio never leaves your device. To set this up, a ~{ $sizeMB } MB download will start when you continue.`
    - Suggest: `Devam ettiğinizde ~{ $sizeMB } MB boyutunda bir indirme başlatılacaktır.`
    - en-US says “a ~{ $sizeMB } MB download will start when you continue”; the tilde indicating an approximate size is missing, so the size is presented as exact.
- `fonts-langgroup-header` — `browser/browser/preferences/fonts.ftl` — "Karakter kümesi" (character set) ≠ en "Fonts for" (a language-group selector).
    - Source: `(value): Fonts for accesskey: F`
- `containers-sites-card-header` — `browser/browser/preferences/preferences.ftl` — The description drops the meaning "choose a container for a site" and instead presupposes the container is already chosen.
    - Current: `Özel kapsayıcı seçtiğiniz siteleri her açtığınızda { -brand-short-name } bu kapsayıcıyı kullanır.`
    - Source: `description: Choose a container for a site and { -brand-short-name } will use it every time the site opens. label: Site-specific containers`
    - Suggest: `Bir site için kapsayıcı seçin; { -brand-short-name } site her açıldığında bu kapsayıcıyı kullansın.`
    - The en-US instructs the user to choose a container for a site; the Turkish only describes what happens afterwards, losing the instruction.
- `settings-keyboard-shortcuts-group` — `browser/browser/preferences/preferences.ftl` — "kolaylaştırın" (make it easier) ≠ en "Control how you move around and interact with".
    - Source: `description: Control how you move around and interact with { -brand-short-name }. label: Keyboard shortcuts`
- `should-restart-ok` — `browser/browser/preferences/preferences.ftl` — "now" dropped; the OK button is now byte-identical to should-restart-title.
    - Source: `Restart { -brand-short-name } now`
- `site-permissions-name-clipboard-read` — `browser/browser/sitePermissions.ftl` — "Panonuzu okuma" can be read as the negative imperative "don't read your clipboard" and breaks the "-ebilir" pattern of the sibling permission names.
    - Current: `Panonuzu okuma`
    - Source: `Read your clipboard`
    - Suggest: `Panonuzu okuyabilir`
    - The source names a granted permission ("Read your clipboard"). All sibling permission names use the "-ebilir" form, e.g. "Konumunuza erişebilir". "okuma" is either a bare noun or the negative imperative "don't read", so a user can take it to mean the opposite.
- `tab-context-close-duplicate-tabs-alt` — `browser/browser/tabContextMenu.ftl` — "Duplicate Tabs" (tabs that are duplicates, under "Close Multiple") is rendered as the verb phrase "duplicate the tabs".
    - Current: `Sekmeleri çoğalt`
    - Source: `accesskey: x label: Duplicate Tabs`
    - Suggest: `Yinelenen sekmeler`
    - Per the developer comment this item closes all duplicates of the selected tab; "Sekmeleri çoğalt" means "Duplicate (copy) the tabs", the opposite action.
- `webrtc-sharing-menu` — `browser/browser/webrtcIndicator.ftl` — "Tabs sharing devices" is rendered as "Sekme paylaşan cihazlar" (devices that share tabs), reversing subject and object.
    - Current: `Sekme paylaşan cihazlar`
    - Source: `accesskey: d label: Tabs sharing devices`
    - Suggest: `Cihaz paylaşan sekmeler`
    - The en-US means tabs that are sharing devices (camera/microphone); the Turkish says devices sharing tabs.
- `reg-app-desc` — `browser/installer/custom.ftl` — "safe, easy web browsing" is rendered as "safe and fast browsing" ("güvenli ve hızlı").
    - Current: `güvenli ve hızlı gezinti`
    - Source: `{ $BrandShortName } delivers safe, easy web browsing. A familiar user interface, enhanced security features including protection from online identity theft, and integrated search let you get the most out of the web.`
    - Suggest: `güvenli ve kolay gezinti`
    - The en-US says "easy". "Hızlı" means "fast", which is a different quality from the one in the source.
- `warn-min-supported-osver-cpu-msg` — `browser/installer/custom.ftl` — The OS version and CPU requirements are merged into one phrase that asks for a "{CPU}-supported {OS} or newer processor".
    - Current: `{ $MinSupportedCPU } destekli { $MinSupportedVer } veya daha yeni bir işlemci gerekiyor`
    - Source: `Sorry, { $BrandShortName } can’t be installed. This version of { $BrandShortName } requires { $MinSupportedVer } or newer and a processor with { $MinSupportedCPU } support. Please click the OK button for additional info…`
    - Suggest: `{ $MinSupportedVer } veya daha yeni bir sürüm ve { $MinSupportedCPU } destekli bir işlemci gerekiyor`
    - The en-US names two separate requirements: { $MinSupportedVer } or newer, plus a processor with { $MinSupportedCPU } support. The Turkish makes the OS version describe the processor, so the requirement it states is wrong.
- `warn-min-supported-osver-cpu-msg2` — `browser/installer/nsisstrings.ftl` — The OS version requirement and the CPU requirement are merged into one wrong phrase, "a processor of version X or newer".
    - Current: `{ $MinSupportedCPU } destekli { $MinSupportedVer } veya daha yeni bir işlemci gerekiyor`
    - Source: `It looks like { $BrandShortName } can’t be installed. This version of { $BrandShortName } requires { $MinSupportedVer } or newer and a processor with { $MinSupportedCPU } support. Please click the OK button for addition…`
    - Suggest: `{ $MinSupportedVer } veya daha yeni bir sürüm ve { $MinSupportedCPU } destekli bir işlemci gerekiyor`
    - The en-US requires { $MinSupportedVer } or newer (an OS version) and, separately, a processor with { $MinSupportedCPU } support. The Turkish turns the OS version into a description of the processor, so the OS requirement is lost.
- `nsis-file-error-no-ignore` — `browser/installer/override.ftl` — The Cancel button is called “Dur” (the Abort label), so the text names a button this dialog does not have.
    - Current: `yüklemeyi durdurmak için Dur düğmesine tıklayın.`
    - Source: `Error opening file for writing:  { $FilePath }  Click Retry to try again, or Cancel to stop the installation.`
    - Suggest: `yüklemeyi durdurmak için İptal düğmesine tıklayın.`
    - en-US says 'Cancel to stop the installation'. This is a Retry/Cancel dialog. “Dur” is the label used for Abort in nsis-file-error, so the user is told to click a button that is not shown.
- `nsis-symbol-not-found` — `browser/installer/override.ftl` — “symbol” (a DLL code symbol) is translated as “Simge”, which means icon.
    - Current: `Simge bulunamadı:`
    - Source: `Could not find symbol:{   }`
    - Suggest: `Sembol bulunamadı:`
    - In this installer error, 'symbol' is an exported function or symbol in a DLL. “Simge” means icon or graphic symbol, which is the wrong concept. The technical term is “sembol”.
- `animation-inspector-running-on-compositor` — `devtools/client/animation-inspector.ftl` — "compositor thread" is rendered as "compositor işleminde" (compositor process) instead of thread.
    - Current: `compositor işleminde`
    - Source: `This animation is running on compositor thread`
    - Suggest: `compositor iş parçacığında`
    - The en-US says "compositor thread". In Turkish, "işlem" means "process", which is a different technical concept. "Thread" is normally "iş parçacığı".
- `colorpicker-tooltip-alpha-slider-title` — `devtools/client/colorpicker.ftl` — "Opacity" is translated as "Saydamlık", which means transparency, the opposite quantity.
    - Current: `Saydamlık`
    - Source: `Opacity`
    - Suggest: `Opaklık`
    - The en-US label is "Opacity". "Saydamlık" names transparency, so the slider's direction reads inverted. "Opaklık" matches the source.
- `debugger-editor-continue-to-here` — `devtools/client/debugger.ftl` — "Buradan devam et" means "continue from here" rather than "continue to here".
    - Current: `Buradan devam et`
    - Source: `accesskey: H label: Continue to here`
    - Suggest: `Buraya kadar devam et`
    - The developer comment says execution resumes until it reaches the line. That means continuing up to this line, not starting from it.
- `inspector-emulation-panel-reduced-motion-no-preference` — `devtools/client/inspector.ftl` — The aria-label says "do not specify any preference" instead of "Enable no preference for reduced motion emulation", dropping the "enable" action.
    - Current: `Daha az hareket öykünümü için herhangi bir tercih belirtme`
    - Source: `(value): No preference aria-label: Enable no preference for reduced motion emulation`
    - Suggest: `Azaltılmış hareket öykünümü için “tercih yok” seçeneğini etkinleştir`
    - en-US is "Enable no preference for reduced motion emulation"; the Turkish renders it as a negative imperative ("do not specify a preference") and omits "Enable". It also uses "Daha az hareket" whereas the sibling strings consistently use "Azaltılmış hareket".
- `markup-context-menu-select-element` — `devtools/client/inspector.ftl` — The id selector "#{ $id }" is rendered as an ordinal "{ $id }.", so the label reads "select the {id}th element".
    - Current: `{ $id }. elemanı seç`
    - Source: `accesskey: m label: Select Element #{ $id }`
    - Suggest: `#{ $id } elemanını seç`
    - The en-US label means the element whose id is $id (CSS '#id' notation). In Turkish, a period after a number or variable marks an ordinal, so the label now says 'select the Nth element'. That is a different action from the one the source describes.
- `memory-census-display-inverted-call-stack` — `devtools/client/memory.ftl` — "Inverted" is rendered as "evrilmiş" (evolved) instead of "ters çevrilmiş".
    - Current: `evrilmiş JavaScript çağrı yığınına`
    - Source: `title: Group items by the inverted JavaScript call stack recorded when the object was created`
    - Suggest: `ters çevrilmiş JavaScript çağrı yığınına`
    - en-US says "inverted JavaScript call stack". "Evrilmiş" means "evolved", so this names the wrong kind of call stack. "Ters çevrilmiş" means inverted.
- `memory-heap-field-retained-size` — `devtools/client/memory.ftl` — The tooltip has the relationship backwards: it describes the objects that keep this object alive instead of the objects this object keeps alive.
    - Current: `onu canlı tutan diğer nesnelerin`
    - Source: `(value): Retained Size (Bytes) title: The sum of the size of the object itself, and the sizes of all the other objects kept alive by it`
    - Suggest: `onun canlı tuttuğu diğer nesnelerin`
    - The en-US says "all the other objects kept alive by it", and the developer comment confirms that retained size includes the objects it keeps alive. "onu canlı tutan" means "that keep it alive", which describes the wrong set of objects.
- `webconsole-message-render-error` — `devtools/shared/webconsole.ftl` — The instruction to put the message metadata in the bug description comes out as "with the metadata that is in the description".
    - Current: `Açıklamadaki meta verileriyle birlikte`
    - Source: `[DEVTOOLS ERROR] We’re sorry, we couldn’t render the message. This shouldn’t have happened - please file a bug at { $url } with the message metadata in the description.`
    - Suggest: `İleti meta verilerini açıklamaya ekleyerek`
    - The en-US asks the user to file a bug and include the message metadata in the bug's description. The Turkish says to file a bug together with the metadata that is already in the description, so it no longer tells the user to add the metadata.
- `MediaEMENoCodecsDeprecatedWarning` — `dom/chrome/dom/dom.properties` — The warning reverses the condition: "aktarmadan" says the call is made without passing the configuration, and "ve" replaces "or".
    - Current: `contentType olmadan “codecs” ifadesine sahip audioCapabilities ve videoCapabilities içeren MediaKeySystemConfiguration adayını aktarmadan`
    - Source: `Calling navigator.requestMediaKeySystemAccess() (at %S) passing a candidate MediaKeySystemConfiguration containing audioCapabilities or videoCapabilities without a contentType with a “codecs” string is deprecated and wi…`
    - Suggest: `“codecs” ifadesi içeren bir contentType olmadan audioCapabilities veya videoCapabilities içeren bir MediaKeySystemConfiguration adayı aktararak`
    - The source deprecates passing a configuration whose capabilities lack a contentType with a codecs string. The Turkish says calling the API without passing such a configuration is deprecated, uses "and" instead of "or", and attaches "without contentType" to the wrong phrase.
- `NavigationChangeFloodingPrevented` — `dom/chrome/dom/dom.properties` — The Turkish drops "navigate" as a separate action and attaches "gezinme" to "history", changing the meaning.
    - Current: `Kısa süre içinde history üzerinde çok fazla gezinme veya değişiklik yapma girişiminde bulunuldu.`
    - Source: `Too many attempts to navigate or modify history within a short timeframe.`
    - Suggest: `Kısa süre içinde çok fazla gezinme veya history değiştirme girişiminde bulunuldu.`
    - The en-US says "navigate or modify history": navigation is not limited to history. The Turkish says "too many attempts to navigate or modify within history".
- `PushMessageBadSalt` — `dom/chrome/dom/dom.properties` — The translation adds a requirement about uncompressed/raw form and 65 bytes that is not in the source; it was copied from the dh key message.
    - Current: `“sıkıştırılmamış” veya “ham” biçimde olmalıdır. (Kodlamadan önce 65 bayt.)`
    - Source: `The ServiceWorker for scope ‘%1$S’ failed to decrypt a push message. The ‘salt‘ parameter in the ‘Encryption‘ header must be base64url-encoded (https://tools.ietf.org/html/rfc7515#appendix-C), and be at least 16 bytes b…`
    - The en-US salt message only says the salt must be base64url-encoded and at least 16 bytes before encoding. The sentence about uncompressed/raw form and 65 bytes belongs to PushMessageBadSenderKey, so this error message misstates the salt requirements.
- `SpeechRecognitionBlockedByAIControlsWarning` — `dom/chrome/dom/dom.properties` — The Turkish drops the subject "SpeechRecognition" reporting itself as unavailable and turns "refuses to start" into a passive "could not be started".
    - Current: `SpeechRecognition kullanılamadığını bildirdi ve başlatılamadı`
    - Source: `On-device speech recognition is turned off in the user’s AI Controls settings, so SpeechRecognition reports itself as unavailable and refuses to start.`
    - Suggest: `SpeechRecognition kendisini kullanılamaz olarak bildiriyor ve başlatılmayı reddediyor`
    - en-US: “SpeechRecognition reports itself as unavailable and refuses to start.” The Turkish says the API reported that something (unspecified) is unavailable and that it could not be started, changing both the reflexive meaning and the deliberate refusal into a failure.
- `ConnectionAllowlistReportOnlyBlocked` — `dom/chrome/security/security.properties` — The conditional "would block" is rendered as a future/definite "engelleyecektir" (will block), which loses the hypothetical meaning a Report-Only policy needs.
    - Current: `engelleyecektir`
    - Source: `Connection-Allowlist: (Report-Only policy) The page’s settings would block %1$S.`
    - Suggest: `engellerdi`
    - Under a Report-Only policy the resource is not actually blocked, so the en-US uses "would block". The Turkish "engelleyecektir" says the settings will block the resource, which tells developers it really gets blocked.
- `ConnectionAllowlistReportOnlyRedirectBlocked` — `dom/chrome/security/security.properties` — The do-not-translate identifier "Connection-Allowlist" is partially translated as "Bağlantı-Allowlist".
    - Current: `Bağlantı-Allowlist:`
    - Source: `Connection-Allowlist: (Report-Only policy) The page’s settings would block a redirect of %1$S.`
    - Suggest: `Connection-Allowlist:`
    - The localization note says not to translate Connection-Allowlist; the sibling string keeps it in English.
- `a11y-android-role-mathmlenclosed` — `dom/dom/accessible.ftl` — The role name "enclosed" is translated as the verb "kapsar" ("it encloses/covers") instead of an adjective.
    - Current: `kapsar`
    - Source: `enclosed`
    - Suggest: `çevrelenmiş`
    - The en-US "enclosed" is an adjective naming the MathML menclose role. "kapsar" is the third-person present tense of a verb, so a screen reader announces a sentence fragment instead of a role.
- `a11y-key-option` — `dom/dom/accessible.ftl` — The Apple Option key is given as the phonetic spelling "Opşın", which is not a standard key name.
    - Current: `Opşın`
    - Source: `Option`
    - Suggest: `Seçenek`
    - Apple's Turkish name for the Option key is "Seçenek". The same file uses Apple's Turkish "Komut" for Command. "Opşın" is a made-up transliteration that users won't recognise.
- `csp-worker-violation` — `dom/dom/csp.ftl` — The enforced-policy worker message wrongly begins with the “(Report-Only ilkesi)” label, which is not in the source.
    - Current: `Content-Security-Policy: (Report-Only ilkesi) { $source }`
    - Source: `Content-Security-Policy: The page’s settings blocked a worker script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `Content-Security-Policy: { $source }`
    - The en-US string is the non-Report-Only variant: the policy actually blocked the worker script. Adding “(Report-Only ilkesi)” makes it look like a report-only policy, which contradicts the past-tense “engelledi” and confuses the message with csp-report-only-worker-violation.
- `dom-deprecated-create-image-bitmap-canvas-rendering-context-2d` — `dom/dom/deprecations.ftl` — The function name createImageBitmap was capitalized to CreateImageBitmap.
    - Current: `CreateImageBitmap içinde`
    - Source: `Use of CanvasRenderingContext2D in createImageBitmap is deprecated.`
    - Suggest: `createImageBitmap içinde`
    - The API name is case-sensitive and the source uses createImageBitmap. The capital letter was probably added because the word starts the sentence.
- `dom-deprecated-create-image-bitmap-canvas-rendering-context-2d` — `dom/dom/deprecations.ftl` — "is deprecated" is rendered as "kaldırılmıştır" (has been removed).
    - Current: `kullanımı kaldırılmıştır`
    - Source: `Use of CanvasRenderingContext2D in createImageBitmap is deprecated.`
    - Suggest: `kullanımı eskimiştir`
    - The source says this use is deprecated, not removed. On its own, "kaldırılmıştır" says the feature has been removed. The rest of the file uses "kullanımdan kaldırılmıştır" or "eskimiştir" for deprecated.
- `dom-deprecated-css-container-rule-single-condition` — `dom/dom/deprecations.ftl` — The code identifier containerQuery was lowercased to containerquery.
    - Current: `CSSContainerRule.containerquery`
    - Source: `CSSContainerRule.containerName and CSSContainerRule.containerQuery don’t support multiple conditions. Use CSSContainerRule.conditions instead.`
    - Suggest: `CSSContainerRule.containerQuery`
    - JavaScript property names are case-sensitive. With the changed capitalization, the message names an API that does not exist.
- _…and 53 more; see `state/` for the full list._

### C. Grammar, agreement & spelling

- `backup-folder-name` — `browser/browser/backupSettings.ftl` — Geri Yukleme — Geri Yükleme
    - Source: `Restore { -brand-product-name }`
- `ipprotection-site-inclusions-callout-description-lapsed-users` — `browser/browser/ipProtection.ftl` — The noun "gizlilik" and the verb "gezinmek" are joined to the same "istediğinizde", which is ungrammatical.
    - Current: `konuma dayalı gezinmek istediğinizde`
    - Source: `Set rules to turn on VPN when you want extra privacy or location-based browsing, and off when you don’t.`
    - Suggest: `konuma dayalı gezinme istediğinizde`
    - "Ekstra gizlilik veya ... gezinmek istediğinizde" joins a noun and a verb in one list. Use the noun "gezinme", as the sibling string does.
- `ipprotection-site-inclusions-callout-primary-button` — `browser/browser/ipProtection.ftl` — Button label uses the imperative plural form "Kuralları ayarlayın" with a definite object where the source is a short generic button "Set rules".
    - Current: `Kuralları ayarlayın`
    - Source: `Set rules`
    - Suggest: `Kural belirle`
    - en-US “Set rules” is an indefinite button label; Turkish UI buttons use the short imperative without the accusative definite marker.
- `newtab-stocks-in-watchlist` — `browser/browser/newtab/newtab.ftl` — Sentence is incomplete/ungrammatical and adds "zaten" (already), which the source does not say.
    - Current: `{ $name } zaten takip listenize`
    - Source: `{ $name } is in your watchlist`
    - Suggest: `{ $name } takip listenizde`
    - en-US "{ $name } is in your watchlist" states the stock is in the watchlist; the Turkish uses the dative "listenize" with no verb, leaving a broken fragment, and inserts "zaten".
- `newtab-wallpaper-firefox-seasonal-new-year-light` — `browser/browser/newtab/newtab.ftl` — "silüet" is misspelled; the standard Turkish spelling is "siluet".
    - Current: `şehir silüetinin`
    - Source: `Kit blowing a party horn as fireworks go off over a city skyline in a bright sky`
    - Suggest: `şehir siluetinin`
    - TDK spells the word "siluet" (from French silhouette). "silüet" is a common misspelling.
- `restored-profile-page-learn-more` — `browser/browser/profiles.ftl` — "Learn more" rendered as the informal singular "Daha fazla bilgi al" where the locale otherwise uses "Daha fazla bilgi alın": protections-panel-description-shim-allowed-learn-more (browser/protectionsPanel.ftl), restored-profile-page-learn-more (browser/profiles.ftl), translations-panel-learn-more-link (browser/translations.ftl), existing-user-tou-learn-more (browser/termsofuse.ftl). (The locale…
    - Source: `Learn more`
- `protections-panel-description-shim-allowed-learn-more` — `browser/browser/protectionsPanel.ftl` — "Learn more" rendered as the informal singular "Daha fazla bilgi al" where the locale otherwise uses "Daha fazla bilgi alın": protections-panel-description-shim-allowed-learn-more (browser/protectionsPanel.ftl), restored-profile-page-learn-more (browser/profiles.ftl), translations-panel-learn-more-link (browser/translations.ftl), existing-user-tou-learn-more (browser/termsofuse.ftl). (The locale…
    - Source: `Learn more`
- `item-cached-content-description2` — `browser/browser/sanitize.ftl` — "Sitelerinin" wrongly adds a possessive ("their sites'"); it should be "Sitelerin".
    - Current: `Sitelerinin daha hızlı`
    - Source: `Helps sites load faster`
    - Suggest: `Sitelerin daha hızlı`
    - en-US "Helps sites load faster" has no possessor; the third-person possessive suffix -i- is a grammatical error.
- `existing-user-tou-learn-more` — `browser/browser/termsofuse.ftl` — "Learn more" rendered as the informal singular "Daha fazla bilgi al" where the locale otherwise uses "Daha fazla bilgi alın": protections-panel-description-shim-allowed-learn-more (browser/protectionsPanel.ftl), restored-profile-page-learn-more (browser/profiles.ftl), translations-panel-learn-more-link (browser/translations.ftl), existing-user-tou-learn-more (browser/termsofuse.ftl). (The locale…
    - Source: `Learn more`
- `translations-panel-learn-more-link` — `browser/browser/translations.ftl` — "Learn more" rendered as the informal singular "Daha fazla bilgi al" where the locale otherwise uses "Daha fazla bilgi alın": protections-panel-description-shim-allowed-learn-more (browser/protectionsPanel.ftl), restored-profile-page-learn-more (browser/profiles.ftl), translations-panel-learn-more-link (browser/translations.ftl), existing-user-tou-learn-more (browser/termsofuse.ftl). (The locale…
    - Source: `Learn more`
- `mui-innertext-startmenu-top` — `browser/installer/mui.ftl` — The object of “oluşturmak” has the wrong case: it takes the dative “klasöre” when it should be the indefinite object “klasör”.
    - Current: `Yeni bir klasöre oluşturmak`
    - Source: `Select the Start Menu folder in which you would like to create the program’s shortcuts. You can also enter a name to create a new folder.`
    - Suggest: `Yeni bir klasör oluşturmak`
    - The source says “enter a name to create a new folder”. In Turkish, “oluşturmak” takes a direct object, so the correct form is “bir klasör oluşturmak”. The dative “klasöre oluşturmak” is ungrammatical.
- `animation-inspector-tooltip-fill` — `devtools/client/animation-inspector.ftl` — The tooltip label "Fill" is given as the command "Doldur" instead of the noun "Dolgu".
    - Current: `Doldur: { $fill }`
    - Source: `Fill: { $fill }`
    - Suggest: `Dolgu: { $fill }`
    - The label names the CSS fill mode (e.g. forwards), like the nearby labels Süre and Gecikme. "Doldur" is a command meaning "fill!", not a property name.
- `debugger-editor-jump-to-generated-location` — `devtools/client/debugger.ftl` — Uses the finite verb "oluşturuldu" where a participle is needed, and the label starts lowercase.
    - Current: `oluşturuldu konumuna git`
    - Source: `accesskey: m label: Jump to generated location`
    - Suggest: `Oluşturulan konuma git`
    - "oluşturuldu" means "was generated" and cannot modify a noun. The participle "oluşturulan" is needed to say "generated location". The label also starts lowercase, unlike the other labels.
- `whypaused-breakpoint` — `devtools/shared/debugger-paused-reasons.ftl` — the identical en pattern "Paused on X" takes three different verb forms in one file.
    - Source: `Paused on breakpoint`
- `whypaused-event-breakpoint` — `devtools/shared/debugger-paused-reasons.ftl` — the identical en pattern "Paused on X" takes three different verb forms in one file.
    - Source: `Paused on event breakpoint`
- `whypaused-promise-rejection` — `devtools/shared/debugger-paused-reasons.ftl` — the identical en pattern "Paused on X" takes three different verb forms in one file.
    - Source: `Paused on promise rejection`
- `webconsole-filter-button-css-inactive-tooltip` — `devtools/shared/webconsole.ftl` — The postposition “için” is missing after “kontrol etmek”, so the purpose clause doesn't parse.
    - Current: `Hataları kontrol etmek stil dosyaları yeniden işlenecektir.`
    - Source: `Stylesheets will be reparsed to check for errors. Refresh the page to also see errors from stylesheets modified from Javascript.`
    - Suggest: `Hataları kontrol etmek için stil dosyaları yeniden işlenecektir.`
    - The en-US says “Stylesheets will be reparsed to check for errors”. In Turkish, “to check” needs “kontrol etmek için”. Without “için”, the sentence is ungrammatical.
- `webconsole-level-debug` — `devtools/shared/webconsole.ftl` — The Debug log-level label is rendered as the imperative verb "Hata ayıkla" instead of a noun.
    - Current: `Hata ayıkla`
    - Source: `Debug`
    - Suggest: `Hata ayıklama`
    - This label names a message level, alongside the nouns Hata, Uyarı, Bilgi and Kayıt. "Hata ayıkla" is a command ("debug!"), so it doesn't fit as a level name. The noun form "Hata ayıklama" does.
- `a11y-android-role-mathmlsquareroot` — `dom/dom/accessible.ftl` — "kare kök" is misspelled; the standard spelling is the single word "karekök".
    - Current: `kare kök`
    - Source: `square root`
    - Suggest: `karekök`
    - TDK spells the mathematical term "karekök" as one word.
- `a11y-role-highlight` — `dom/dom/accessible.ftl` — The role description is given as the command "vurgula" ("highlight!") instead of a noun.
    - Current: `vurgula`
    - Source: `highlight`
    - Suggest: `vurgu`
    - The developer comment says this names the role of the HTML mark element, so it needs a noun like the other roles (ipucu, ayraç, özet). "vurgula" is the command form of the verb.
- `dom-slow-addon-script-dialog-message` — `dom/dom/dialogs.ftl` — The verb "durdurabilir" (can stop, transitive) is misspelled as "durabilir" (can stand still / come to a stop), so the sentence is ungrammatical.
    - Current: `Betiği şimdi durabilir`
    - Source: `A script from the extension “{ $extensionName }” is running on this page, and making { -brand-short-name } unresponsive.  It may be busy, or it may have stopped responding permanently. You can stop the script now, or yo…`
    - Suggest: `Betiği şimdi durdurabilir`
    - The en-US says "You can stop the script now". That needs the transitive verb "durdurmak". "Durmak" is intransitive and cannot take "Betiği" as its object. The same dialog uses "durdurabilir" correctly in dom-slow-script-dialog-message.
- `dom-edit-context-character-bounds-warning` — `dom/dom/dom.ftl` — The verb is conjugated in the second person ("you may move") although the subject is the IME interface.
    - Current: `yer değiştirebilirsiniz`
    - Source: `EditContext.updateCharacterBounds() was not called synchronously in characterboundsupdate event listener. IME interface may move around unexpectedly for some users. More information: { $url }`
    - Suggest: `yer değiştirebilir`
    - The source says the IME interface may move around. The 2nd-person plural ending is a grammar error and changes who does the moving.
- `html-parser-encoding-detector-reload` — `dom/dom/htmlparser.ftl` — A stray "başlığında" makes the last sentence ungrammatical.
    - Current: `bayt sıra işaretiyle başlığında bildirilmesi`
    - Source: `The character encoding of the document was not declared, and the encoding was guessable from content only late. This caused the document to be reloaded. The character encoding needs to be declared in the Content-Type HT…`
    - Suggest: `bayt sıra işaretiyle bildirilmesi`
    - "başlığında" ("in its header") does not attach to anything and is not in the source.
- `html-parser-encoding-detector-reload-plain` — `dom/dom/htmlparser.ftl` — A stray "başlığında" makes the last sentence ungrammatical.
    - Current: `bayt sıra işaretiyle başlığında bildirilmesi`
    - Source: `The character encoding of the document was not declared, and the encoding was guessable from content only late. This caused the document to be reloaded. The character encoding needs to be declared in the Content-Type HT…`
    - Suggest: `bayt sıra işaretiyle bildirilmesi`
    - "başlığında" does not attach to anything and is not in the source.
- `security-create-wrapper-denied-for-origin` — `dom/dom/security.ftl` — The origin is dropped into the sentence with no case marking or postposition, so the sentence does not parse.
    - Current: `Wrapper oluşturulması <{ $origin }> isteği engellendi`
    - Source: `Permission denied for <{ $origin }> to create wrapper for object of class { $className }`
    - Suggest: `<{ $origin }> için Wrapper oluşturma izni reddedildi`
    - The en-US says permission was denied for the origin to create a wrapper. In the Turkish, "<origin> isteği" just sits after "oluşturulması" with no grammatical link to it. The result is ungrammatical and does not say that the origin is the one being refused.
- `contentanalysis-slow-agent-dialog-body-clipboard-copy` — `toolkit/toolkit/contentanalysis/contentanalysis.ftl` — Ungrammatical phrase “kopyalarınız içeriği” instead of “kopyaladığınız içeriği”.
    - Current: `kopyalarınız içeriği`
    - Source: `{ $agent } is reviewing what you copied against your organization’s data policies. This may take a moment.`
    - Suggest: `kopyaladığınız içeriği`
    - The source says “what you copied”; the Turkish relative clause is malformed and does not parse as “the content you copied”.
- `ssl-error-cert-kea-mismatch` — `toolkit/toolkit/neterror/nsserrors.ftl` — anahtar değiş algoritması — anahtar değişim algoritması
    - Source: `The certificate provided cannot be used with the selected key exchange algorithm.`

### D. Terminology, register & consistency

- `about-private-browsing-spotlight-basics-learn-more` — `browser/browser/aboutPrivateBrowsing.ftl` — Informal imperative "al" breaks the locale's formal (siz) register.
    - Current: `Daha fazla bilgi al`
    - Source: `Learn more`
    - Suggest: `Daha fazla bilgi alın`
    - The tr convention is formal siz; other imperatives in this batch use formal forms ("kullanın", "deneyin").
- `appmenu-fxa-sign-in-promo-link` — `browser/browser/appmenu.ftl` — Informal imperative "Giriş yap" breaks the locale's formal (siz) register.
    - Current: `Giriş yap`
    - Source: `Sign in`
    - Suggest: `Giriş yapın`
    - The established register for tr is formal siz.
- `fire-button-toolbar-button2` — `browser/browser/browser.ftl` — The tooltip uses first person ('verilerimin', my data) where the source says 'your', which breaks the formal siz form of address.
    - Current: `Gezinti verilerimin`
    - Source: `label: Delete some or all data tooltiptext: Delete some or all of your browsing data`
    - Suggest: `Gezinti verilerinizin`
    - en-US 'of your browsing data'; the locale's form of address is formal siz, so the possessive should be -iniz.
- `toolbar-button-history-without-shortcut` — `browser/browser/browser.ftl` — Tooltip says “show my history” instead of the formal “show your history”.
    - Current: `Geçmişimi göster`
    - Source: `label: History tooltiptext: Show your history`
    - Suggest: `Geçmişinizi göster`
    - en-US “Show your history” addresses the user; the locale’s established register is formal siz, so the possessive should be -inizi, not first-person -imi.
- `toolbar-button-stop-reload-2` — `browser/browser/browserContext.ftl` — "Reload" is rendered as "Tazele" instead of the established Turkish term "Yeniden yükle".
    - Current: `title: Tazele`
    - Source: `title: Reload`
    - Suggest: `title: Yeniden yükle`
    - Firefox tr consistently translates the reload button as “Yeniden yükle”; “Tazele” is inconsistent terminology for the same surface.
- `contextual-manager-password-login-line-with-alert` — `browser/browser/contextual-manager.ftl` — "(Dikkat)" vs "(Uyarı)" in the two parallel strings.
    - Source: `aria-label: Copy password (Warning) title: Copy password (Warning)`
- `default-browser-guidance-notification-body-instruction-win10` — `browser/browser/defaultBrowserNotification.ftl` — `default-browser-guidance-notification-body-instruction-win10` quotes “Web tarayıcısı” but the string it names, `desktop-entry-generic-name`, reads “Web Tarayıcısı”
    - Current: `1. adım: Ayarlar > Varsayılan uygulamalar kısmına gidin 2. adım: Aşağı inerek “Web tarayıcısı” ayarını bulun 3. adım: Bu ayara girip { -brand-short-name } tarayıcısını seçin`
    - Source: `Step 1: Go to Settings > Default apps Step 2: Scroll down to “Web browser” Step 3: Select and choose { -brand-short-name }`
    - Suggest: `Web Tarayıcısı`
    - In the source this string quotes “Web browser”, which is exactly the value of `desktop-entry-generic-name` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `menu-application-set-as-default` — `browser/browser/menubar.ftl` — "saptanmış tarayıcı"; every other string in the locale uses "varsayılan".
    - Source: `label: Set { -brand-shorter-name } as Default Browser`
- `migration-wizard-safari-permissions-sub-header` — `browser/browser/migrationWizard.ftl` — "yer işaretleri"; the only occurrence in the whole locale — everywhere else bookmarks are "yer imleri".
    - Source: `To import Safari bookmarks and browsing history:`
- `set-default-menu-message-split-layout-subtitle` — `browser/browser/newtab/asrouter.ftl` — "saptanmış tarayıcı"; every other string in the locale uses "varsayılan".
    - Source: `{$sel_1 ->} [macos] Make it your default and keep it in your Dock. [other] Get faster browsing and automatic privacy protection.`
- `wizard-macos-button-next` — `toolkit/toolkit/global/wizard.ftl` — "İleri" for the macOS "Continue" variant, while profile-creation-explanation-4 tells macOS users to press "Devam düğmesine".
    - Source: `accesskey: C label: Continue`

### E. Typography, punctuation & spacing

- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — `smartwindow-tasks-form-condition` uses a straight apostrophe
    - Current: `Örnek: 3500 TL'nin altında sıfır JBL Tunes 670NC kulaklık (yenilenmiş olmasın). Blog ana sayfasında yeni lazanya tarifi.`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - The tree uses ’ 1102 times against 31 straight.
- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — A straight apostrophe is used in “TL'nin” where the locale uses the typographic apostrophe.
    - Current: `3500 TL'nin`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `3500 TL’nin`
    - The tr conventions call for the typographic apostrophe ’ (U+2019), not the straight '.
- `PushMessageBadCryptoError` — `dom/chrome/dom/dom.properties` — Straight apostrophes are used around the scope placeholder instead of the typographic single quotes used in the source and the sibling strings.
    - Current: `'%1$S'`
    - Source: `The ServiceWorker for scope ‘%1$S’ failed to decrypt a push message. For help with encryption, please see https://developer.mozilla.org/docs/Web/API/Push_API/Using_the_Push_API#Encryption`
    - Suggest: `‘%1$S’`
    - The source and the other push messages use ‘…’. The locale's convention is typographic quotes.

---

## 4. Appendix

### Dismissed by hand (5)

- `about-telemetry-slow-sql-statement` — `toolkit/toolkit/about/aboutTelemetry.ftl` — pontoon-rejected (2026-12-23): rejected in Pontoon without comment; reason unclear
- `newtab-clock-widget-input-nickname` — `browser/browser/newtab/newtab.ftl` — pontoon-rejected (2026-12-23): rejected in Pontoon without comment; reason unclear
- `newtab-sports-widget-match-aria-label-upcoming-suspended` — `browser/browser/newtab/newtab.ftl` — pontoon-rejected (2026-12-23): rejected in Pontoon without comment; reason unclear
- `pdfjs-editor-alt-text-button-label` — `toolkit/toolkit/pdfviewer/viewer.ftl` — pontoon-rejected (2026-12-24): rejected in Pontoon: U34abrLq06f2c9x-pVR_mw7UoiM: <p>"Alternatif metin" is the correct translation. "Alt metin" means "subtext"</p>
- `protected-auth-prompt` — `security/manager/security/pippki/pippki.ftl` — pontoon-rejected (2026-12-24): rejected in Pontoon without comment; reason unclear

_One line each in `locales/tr/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (22)

- `about-glean-about-data-header` — `toolkit/toolkit/about/aboutGlean.ftl` — auto-suggest (2026-12-23, string e803a5a6): unreliable finding: The finding names no concrete defect; "Veriler Hakkında" is a correct translation of the header.
- `about-glean-category-about-data` — `toolkit/toolkit/about/aboutGlean.ftl` — auto-suggest (2026-12-23, string 0f507443): unreliable finding: The finding names no concrete defect; "Veriler hakkında" is a correct translation and the casing may differ deliberately for a category label.
- `add-engine-dialog2` — `browser/browser/search.ftl` — auto-suggest (2026-12-23, string 205f7a64): unreliable finding: The finding names no defect. It only says "see also S4", and the translation looks correct.
- `autofill-addresses-add-button` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-12-23, string d5c55466): unreliable finding: The finding gives no defect, only a cross-reference, and "Yeni adres ekle" is a correct translation.
- `certificate-viewer-given-name` — `toolkit/toolkit/about/certviewer.ftl` — auto-suggest (2026-12-23, string bd1e9b9f): unreliable finding: "Adı" is the normal Turkish word for a given name, and the suggested "Ön adı" is not clearly an established alternative, so the right fix is unclear.
- `main-thread-no-omtc` — `toolkit/toolkit/about/aboutSupport.ftl` — auto-suggest (2026-12-23, string 9c465c2e): unreliable finding: The string already uses the qualified "işlem parçacığı", an accepted Turkish term for thread; switching to "iş parçacığı" is a preference.
- `neterror-search-cta-learn-more` — `toolkit/toolkit/neterror/netError.ftl` — auto-suggest (2026-12-23, string ee0db254): unreliable finding: "Daha fazla bilgi al" is a common short form for link labels, not clearly a register error.
- `neterror-search-cta-reload-button` — `toolkit/toolkit/neterror/netError.ftl` — auto-suggest (2026-12-23, string aba734ac): unreliable finding: There is no evidence that "Yeniden yükle" is the established term, and "Tazele" is a plausible translation of Reload.
- `newtab-spaces-tab-widgets` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-12-23, string f9756b5a): unreliable finding: "Araçlar" for widgets may be a deliberate locale choice, and nothing shows an established Turkish alternative term.
- `newtab-widget-section-show-widgets` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-12-23, string 3b46f6a5): unreliable finding: "Araçlar" for widgets may be a deliberate locale choice, and nothing shows an established Turkish alternative term.
- `options-context-triggers-page-refresh-persists` — `devtools/client/toolbox-options.ftl` — auto-suggest (2026-12-23, string ba7cdabf): unreliable finding: "sayfayı tazeler" is a correct rendering of "reloads the page"; aligning it with the siblings would be stylistic.
- `options-stylesheets-in-the-debugger-label` — `devtools/client/toolbox-options.ftl` — auto-suggest (2026-12-23, string f398b3bd): unreliable finding: The adjacent strings aren't visible, so it can't be confirmed which stylesheet term is the established one.
- `pdfjs-editor-undo-bar-message-stamp` — `toolkit/toolkit/pdfviewer/viewer.ftl` — auto-suggest (2026-12-23, string 3fff0369): unreliable finding: "Görsel" is a correct, common Turkish word for image, and I can't check the claim that every other image string uses "Resim".
- `preferences-ai-controls-translations-control` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-12-23, string 3a1dccf4): unreliable finding: The singular "Çeviri" is an acceptable feature label, and the claimed inconsistency cannot be verified here.
- `print-setup` — `toolkit/toolkit/printing/printDialogs.ftl` — auto-suggest (2026-12-23, string 86506d0c): unreliable finding: "Sayfa Yapısı" is the usual Turkish name for a Page Setup dialog, and it's unclear which of the two terms should change, so this is a preference call.
- `safeb-blocked-unwanted-page-learn-more` — `browser/browser/safebrowsing/blockedSite.ftl` — auto-suggest (2026-12-23, string 36bf4f1f): unreliable finding: "Kötü amaçlı yazılım" is the standard Turkish term for malware, and the finding shows no inconsistency that would need a change here.
- `security-privacy-issue-warning-safe-browsing` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-12-23, string f8c4d03d): unreliable finding: The finding gives no evidence for which term the tree prefers for "deceptive". "Yanıltıcı" is a valid translation here.
- `styleeditor-new-button` — `devtools/client/styleeditor.ftl` — auto-suggest (2026-12-23, string c96f2454): This string already uses "stil sayfası", the term most of the style editor strings use.
- `styleeditor-save-button` — `devtools/client/styleeditor.ftl` — auto-suggest (2026-12-23, string 23f0d110): This string already uses "stil sayfası", the term most of the style editor strings use.
- `styleeditor-visibility-toggle` — `devtools/client/styleeditor.ftl` — auto-suggest (2026-12-23, string 5f065071): This string already uses "stil sayfası", the term most of the style editor strings use.
- `styleeditor-visibility-toggle-system` — `devtools/client/styleeditor.ftl` — auto-suggest (2026-12-23, string 9a0ef44b): unreliable finding: The adjacent strings aren't visible, so it can't be confirmed which of "stil dosyası" and "stil sayfası" the locale has settled on; both are used for stylesheet.
- `toolbox-local-mode-notice` — `devtools/client/toolbox.ftl` — auto-suggest (2026-12-23, string 61a9609c): unreliable finding: “yerel modu”nu is the label "Yerel mod" with the possessive/accusative suffixes that Turkish grammar requires, so the user can still recognise it; the change would be stylistic.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/tr/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (1)

- `fxa-signout-dialog-body-aiwindow` — `browser/browser/aiWindow.ftl` — raised by `term_params`, withdrawn 2026-09-02

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (261)

- `newtab-clock-widget-custom-timezone-input` — `browser/browser/newtab/newtab.ftl` — fixed 2026-12-28
- `desktop-to-mobile-subtitle` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-28
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-28
- `remove-engine-remove` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-28
- `summary-upgrade-click` — `browser/installer/custom.ftl` — fixed 2026-12-28
- `nsis-click-install` — `browser/installer/override.ftl` — fixed 2026-12-28
- `debugger-editor-jump-to-original-location` — `devtools/client/debugger.ftl` — fixed 2026-12-28
- `styleeditor-stylesheet-all-filtered` — `devtools/client/styleeditor.ftl` — fixed 2026-12-28
- `BadOpaqueRedirectInterceptionWithURL` — `dom/chrome/dom/dom.properties` — fixed 2026-12-28
- `InterceptedErrorResponseWithURL` — `dom/chrome/dom/dom.properties` — fixed 2026-12-28
- `InterceptedUsedResponseWithURL` — `dom/chrome/dom/dom.properties` — fixed 2026-12-28
- `css-attribute-name-expected` — `dom/dom/layout.ftl` — fixed 2026-12-28
- `css-pseudo-class-argument-not-identifier` — `dom/dom/layout.ftl` — fixed 2026-12-28
- `css-pseudo-selector-bad-name` — `dom/dom/layout.ftl` — fixed 2026-12-28
- `css-pseudo-selector-end-or-user-action` — `dom/dom/layout.ftl` — fixed 2026-12-28
- `css-pseudo-selector-unknown` — `dom/dom/layout.ftl` — fixed 2026-12-28
- `add-exception-valid-long` — `security/manager/security/certificates/certManager.ftl` — fixed 2026-12-28
- `about-telemetry-slow-sql-main` — `toolkit/toolkit/about/aboutTelemetry.ftl` — fixed 2026-12-28
- `about-telemetry-slow-sql-other` — `toolkit/toolkit/about/aboutTelemetry.ftl` — fixed 2026-12-28
- `create-profile-finish-text` — `toolkit/toolkit/global/createProfileWizard.ftl` — fixed 2026-12-28
- `create-profile-finish-text` — `toolkit/toolkit/global/createProfileWizard.ftl` — fixed 2026-12-28
- `autocomplete-delete-payment-method-entry` — `toolkit/toolkit/main-window/autocomplete.ftl` — fixed 2026-12-28
- `pdfjs-editor-alt-text-settings-create-model-description` — `toolkit/toolkit/pdfviewer/viewer.ftl` — fixed 2026-12-28
- `pdfjs-editor-new-alt-text-description` — `toolkit/toolkit/pdfviewer/viewer.ftl` — fixed 2026-12-28
- `margin-group-label-inches` — `toolkit/toolkit/printing/printDialogs.ftl` — fixed 2026-12-28
- `margin-group-label-metric` — `toolkit/toolkit/printing/printDialogs.ftl` — fixed 2026-12-28
- `printui-sheets-count` — `toolkit/toolkit/printing/printUI.ftl` — fixed 2026-12-28
- `reader-view-enter-button` — `browser/browser/browser.ftl` — fixed 2026-12-02
- `reader-view-enter-button` — `browser/browser/browser.ftl` — fixed 2026-12-02
- `menu-view-enter-readerview` — `browser/browser/menubar.ftl` — fixed 2026-12-02
- `menu-view-enter-readerview` — `browser/browser/menubar.ftl` — fixed 2026-12-02
- `mr2022-onboarding-pin-primary-button-label` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-02
- `policy-DisableSafeMode` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-02
- `policy-DisableSafeMode` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-02
- `connection-dns-over-https-url-item-default` — `browser/browser/preferences/connection.ftl` — fixed 2026-12-02
- `connection-dns-over-https-url-item-default` — `browser/browser/preferences/connection.ftl` — fixed 2026-12-02
- `permissions-block-popups-exceptions-button4` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-02
- `BlockAutoplayWebAudioStartError` — `dom/chrome/dom/dom.properties` — fixed 2026-12-02
- `LenientThisWarning` — `dom/chrome/dom/dom.properties` — fixed 2026-12-02
- `ManifestIdIsInvalid` — `dom/chrome/dom/dom.properties` — fixed 2026-12-02
