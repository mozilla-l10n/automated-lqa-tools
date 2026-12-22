# Firefox (desktop + shared toolkit/dom strings) — l10n QA

- **Generated:** 2026-12-22
- **Locales tracked:** 30 (30 with recorded state)
- **Findings:** 12,915 raised, 3,895 fixed (30%), 7,959 open
- **Closed by a person:** 113 dismissed, 17 suppressed by rule
- **Closed by the fixer:** 257 — the suggestions workflow's model judged them wrong or could not confirm them; no person has decided, and each lapses when its string changes

Counts come from `state/`, not from the rendered reports, so they always reflect what the pipeline recorded.

## Read these first

### Reads as a deliberate edit (15)

The translation makes the product assert something the en-US never said. Nothing here says the change was intended — that cannot be read off the text, which is exactly the problem, because a user cannot read it off either.

- **`cs`** `perm-midi-share-with-site` — `browser/browser/permissions.ftl`
    - The permission prompt asks for access to the user's contacts instead of their MIDI devices, and the verb "povolit" is missing.
    - Current: `Chcete { $host } přístup k vašim kontaktům?`
    - Suggest: `Chcete serveru { $host } povolit přístup k vašim MIDI zařízením?`
- **`es-MX`** `toolbar-button-forget` — `browser/browser/browser.ftl`
    - Tooltip drops "some", claiming the button forgets the browsing history as a whole.
    - Current: `Olvidar el historial de navegación`
    - Suggest: `Olvidar parte del historial de navegación`
- **`fr`** `smartwindow-tasks-chat-limit-reached` — `browser/browser/aiWindow.ftl`
    - The singular variant calls the watch tasks "tâches espionnes" (spy tasks) and uses the plural for a count of one.
    - Current: `{ $count } tâches espionnes actives`
    - Suggest: `{ $count } tâche de surveillance active`
- **`hu`** `about-private-browsing-private-window-redesign-subheader` — `browser/browser/aboutPrivateBrowsing.ftl`
    - "is designed to protect your privacy" rendered as an unconditional "protects your privacy".
    - Current: `a beépített követés elleni védelmének köszönhetően megvédi a magánszféráját`
    - Suggest: `úgy lett tervezve, hogy a beépített követés elleni védelemmel megvédje a magánszféráját böngészés közben`
- **`hu`** `autofill-delete-payment-method-os-prompt-windows` — `toolkit/toolkit/formautofill/formAutofill.ftl`
    - "delete stored payment method information" was rendered as "akar használni" (wants to use) instead of "törölni akarja" (wants to delete).
    - Current: `A { -brand-short-name } tárolt fizetésimód-információkat akar használni.`
    - Suggest: `A { -brand-short-name } törölni akarja a tárolt fizetésimód-információkat.`
- **`ja`** `about-private-browsing-spotlight-basics-no-sell-data` — `browser/browser/aboutPrivateBrowsing.ftl`
    - The translation says the browser checks site involvement and does not sell/share the user's data, instead of automatically asking participating sites not to sell or share it.
    - Current: `{ -brand-short-name } はサイトへの関与を自動的に確認し、あなたの個人データを販売または共有しません。`
    - Suggest: `{ -brand-short-name } は対応サイトに対して、あなたの個人データを販売または共有しないよう自動的に要求します。`
- **`ja`** `onboarding-refresh-fro-import-subtitle` — `browser/browser/newtab/onboarding.ftl`
    - "It stays yours" (you keep ownership of the data) is rendered as "user data stays only here", a claim about where the data is kept.
    - Current: `ユーザーデータはここにしか残りません。`
    - Suggest: `データはあなたのものです。`
- **`ru`** `about-private-browsing-spotlight-basics-subtitle` — `browser/browser/aboutPrivateBrowsing.ftl`
    - "don’t clear all of your data" reversed into "do not delete any of your data".
    - Current: `не удаляют какие-либо ваши данные`
    - Suggest: `не удаляют все ваши данные`
- **`sv-SE`** `neterror-short-desc-inadequate-security` — `toolkit/toolkit/neterror/netError.ftl`
    - "inadequate" is translated as "lämplig" (adequate), which reverses the meaning.
    - Current: `en lämplig nivå av säkerhet`
    - Suggest: `en otillräcklig säkerhetsnivå`
- **`tr`** `ai-window-learn-from-browsing-activity` — `browser/browser/aiFeatures.ftl`
    - "Learn from browsing" is rendered as "use my browsing for training", which suggests model training.
    - Current: `Eğitim için klasik ve { -smart-window-brand-name }deki gezintilerimi kullan`
    - Suggest: `Klasik ve { -smart-window-brand-name } gezintilerimden öğren`
- **`tr`** `ai-window-memories-section-v2` — `browser/browser/aiFeatures.ftl`
    - "Stored locally on your device" is rendered as "never leaves your device", a stronger guarantee than the source gives.
    - Current: `cihazınızdan dışarı çıkmaz`
    - Suggest: `cihazınızda yerel olarak depolanır`
- **`vi`** `about-logins-confirm-delete-dialog-message2` — `browser/browser/aboutLogins.ftl`
    - The message says all saved passwords will be deleted, but the dialog deletes only one password.
    - Current: `Hành động này sẽ xóa mọi mật khẩu đã lưu cho { -brand-short-name } trên các thiết bị khác.`
    - Suggest: `Hành động này sẽ xoá mật khẩu này khỏi { -brand-short-name } trên mọi thiết bị đồng bộ mật khẩu của bạn.`
- **`vi`** `security-technical-encrypted-description` — `browser/browser/pageInfo.ftl`
    - "It is therefore unlikely that anyone read this page" is rendered as an absolute "no one could read this page".
    - Current: `Do đó, không ai có thể đọc trang này khi nó di chuyển trên mạng.`
    - Suggest: `Do đó, khó có khả năng ai đó đã đọc được trang này khi nó di chuyển trên mạng.`
- **`vi`** `pageInfo_Privacy_Encrypted2` — `security/manager/chrome/pippki/pippki.properties`
    - "It is unlikely that anyone read this page" was rendered as "no one could read this page", which turns a likelihood into a guarantee.
    - Current: `Do đó, không ai có thể đọc trang này khi nó di chuyển trên mạng.`
    - Suggest: `Do đó, khó có khả năng ai đó đã đọc được trang này khi nó di chuyển trên mạng.`
- **`vi`** `reset-primary-password-text` — `security/manager/security/pippki/pippki.ftl`
    - The translation adds "form data" to the list of things deleted when resetting the Primary Password, which the source never mentions.
    - Current: `toàn bộ các mật khẩu web, email, dữ liệu biểu mẫu, chứng chỉ và khóa cá nhân đã lưu`
    - Suggest: `toàn bộ các mật khẩu web và email, chứng chỉ cá nhân và khóa riêng đã lưu`

### Broken output — impact 1 (1491)

The value does not render as intended: a blank string, broken markup, a variable the source never passes.

`ar` 193 · `vi` 191 · `sv-SE` 185 · `pt-PT` 165 · `ko` 150 · `el` 129 · `fi` 106 · `uk` 101 · `id` 65 · `es-AR` 47 · `ru` 43 · `cs` 23 · `hu` 21 · `sk` 17 · `ja` 11 · `pt-BR` 11 · `nl` 9 · `pl` 8 · `en-GB` 5 · `zh-CN` 4 · `tr` 3 · `zh-TW` 3 · `fy-NL` 1

- **`ar`** `about-logins-import-report-row-description-modified2` — `browser/browser/aboutLogins.ftl`
    - Gender disagreement: feminine verb and adjective with the masculine noun “الولوج”.
    - Current: `حُدّثت الولوج الموجودة`
    - Suggest: `حُدّث الولوج الموجود`
- **`ar`** `about-logins-intro-import3` — `browser/browser/aboutLogins.ftl`
    - Misspelled hamza in “لإضافة”.
    - Current: `لاضافة`
    - Suggest: `لإضافة`
- **`cs`** `appmenuitem-new-ai-window` — `browser/browser/aiWindow.ftl`
    - `appmenuitem-new-ai-window` (`.value`) calls `-smart-window-brand-name` with ['capitalization'], but that term selects on ['case', 'plural-form']
    - Current: `Nové { -smart-window-brand-name }`
- **`cs`** `appmenuitem-new-ai-window` — `browser/browser/aiWindow.ftl`
    - `appmenuitem-new-ai-window` (`.label`) calls `-smart-window-brand-name` with ['capitalization'], but that term selects on ['case', 'plural-form']
    - Current: `Nové { -smart-window-brand-name }`
- **`el`** `account-connection-disconnected` — `browser/browser/accounts.ftl`
    - Misspelling of «υπολογιστής».
    - Current: `Αυτός ο υπολογιστείς έχει αποσυνδεθεί.`
    - Suggest: `Αυτός ο υπολογιστής έχει αποσυνδεθεί.`
- **`el`** `ai-window-no-memories` — `browser/browser/aiFeatures.ftl`
    - Wrong article gender before «δραστηριότητά σας».
    - Current: `μαθαίνει από το δραστηριότητά σας`
    - Suggest: `μαθαίνει από τη δραστηριότητά σας`
- **`en-GB`** `urlbar-result-menu-remove-top-site` — `browser/browser/browser.ftl`
    - Access key changed from uppercase "T" to lowercase "t", which no longer matches the source's access key.
    - Current: `accesskey: t`
    - Suggest: `accesskey: T`
- **`en-GB`** `policy-AllowFileSelectionDialogs` — `browser/browser/policies/policies-descriptions.ftl`
    - UI term "dialog" spelled "dialogues" here, against the tree's dominant "dialog".
    - Current: `Allow file selection dialogues.`
    - Suggest: `Allow file selection dialogs.`
- **`es-AR`** `mathmltable` — `dom/chrome/accessibility/AccessFu.properties`
    - “math table” rendered as the truncated non-word “tabla mat”.
    - Current: `mathmltable = tabla mat`
    - Suggest: `mathmltable = tabla matemática`
- **`es-AR`** `clientSocketMisconfiguration` — `dom/chrome/appstrings.properties`
    - Missing accent on the interrogative “cómo”.
    - Current: `no sabe como comunicarse con el servidor`
    - Suggest: `no sabe cómo comunicarse con el servidor`
- **`fi`** `about-logins-intro-import3` — `browser/browser/aboutLogins.ftl`
    - Stray " a>" fragment appears as visible text at the end of the sentence.
    - Current: `tiedostosta</a> a>.`
    - Suggest: `tiedostosta</a>.`
- **`fi`** `about-logins-vulnerable-alert-text2` — `browser/browser/aboutLogins.ftl`
    - Misspelled verb form "vuosivat" instead of "vuotivat".
    - Current: `jonka tiedot todennäköisesti vuosivat`
    - Suggest: `jonka tiedot todennäköisesti vuotivat`
- **`fy-NL`** `styleeditor-pretty-print-button` — `devtools/client/styleeditor.ftl`
    - Left in English ("Stylesheet Pretty Print") while both siblings are translated
- **`hu`** `about-logins-confirm-remove-all-sync-dialog-message3` — `browser/browser/aboutLogins.ftl`
    - The singular branches say “passwords” instead of “password”.
    - Current: `[1] Ez eltávolítja a { -brand-short-name }ba mentett jelszavakat az összes szinkronizált eszközéről.`
    - Suggest: `[1] Ez eltávolítja a { -brand-short-name }ba mentett jelszót az összes szinkronizált eszközéről.`
- **`hu`** `smart-window-opened-tabs-summary-group` — `browser/browser/aiWindowContent.ftl`
    - The action is attributed to the user rather than reported as completed by the assistant.
    - Current: `Létrehozta a(z) „{ $label }” csoportot, és megnyitott { $count } lapot.`
    - Suggest: `A(z) „{ $label }” csoport létrehozva és { $count } lap megnyitva.`
- _…and 1476 more, in the per-locale reports linked below._

### Wrong content — impact 2 (3341)

Too many to list here; the per-locale counts are in the table below and every one of them is in `reports/<locale>/firefox.md`.

| Locale | Last run | Mode | Commit | Strings | Missing | Open | Impact 1–2 | Fixed | Dismissed | Suppressed | Closed by fixer |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [ar](ar/firefox.md) | 2026-12-22 | incremental | `2c406293` | 14,726 | 4,306 | **441** | 349 | 0 | 0 | 0 | 7 |
| [cs](cs/firefox.md) | 2026-12-22 | incremental | `2c406293` | 18,851 | 181 | **352** | 215 | 35 | 0 | 0 | 2 |
| [de](de/firefox.md) | 2026-12-22 | incremental | `2c406293` | 19,210 | 0 | **44** | 18 | 105 | 8 | 0 | 17 |
| [el](el/firefox.md) | 2026-12-22 | incremental | `2c406293` | 18,770 | 262 | **286** | 243 | 14 | 2 | 0 | 1 |
| [en-CA](en-CA/firefox.md) | 2026-12-22 | incremental | `2c406293` | 18,951 | 81 | **15** | 0 | 15 | 1 | 0 | 0 |
| [en-GB](en-GB/firefox.md) | 2026-12-22 | incremental | `2c406293` | 19,032 | 0 | **62** | 12 | 17 | 1 | 12 | 0 |
| [es-AR](es-AR/firefox.md) | 2026-12-22 | incremental | `2c406293` | 18,942 | 90 | **454** | 208 | 147 | 0 | 0 | 18 |
| [es-ES](es-ES/firefox.md) | 2026-12-22 | incremental | `2c406293` | 18,367 | 665 | **145** | 58 | 116 | 0 | 0 | 0 |
| [es-MX](es-MX/firefox.md) | 2026-12-22 | incremental | `2c406293` | 17,967 | 1,065 | **275** | 96 | 220 | 0 | 0 | 1 |
| [fi](fi/firefox.md) | 2026-12-22 | incremental | `2c406293` | 17,830 | 1,202 | **181** | 152 | 1 | 0 | 0 | 1 |
| [fr](fr/firefox.md) | 2026-12-22 | incremental | `2c406293` | 19,197 | 1 | **105** | 51 | 181 | 7 | 0 | 16 |
| [fy-NL](fy-NL/firefox.md) | 2026-12-22 | incremental | `2c406293` | 18,931 | 101 | **86** | 29 | 721 | 37 | 0 | 106 |
| [hu](hu/firefox.md) | 2026-12-22 | incremental | `2c406293` | 18,951 | 81 | **350** | 193 | 30 | 1 | 0 | 0 |
| [id](id/firefox.md) | 2026-12-22 | incremental | `2c406293` | 15,383 | 3,649 | **436** | 284 | 4 | 0 | 0 | 0 |
| [it](it/firefox.md) | 2026-12-22 | incremental | `2c406293` | 19,207 | 0 | **0** | 0 | 123 | 9 | 2 | 0 |
| [ja](ja/firefox.md) | 2026-12-22 | incremental | `2c406293` | 18,631 | 413 | **218** | 127 | 278 | 0 | 1 | 0 |
| [ko](ko/firefox.md) | 2026-12-22 | incremental | `2c406293` | 19,032 | 0 | **456** | 376 | 17 | 0 | 0 | 1 |
| [nl](nl/firefox.md) | 2026-12-22 | incremental | `2c406293` | 19,003 | 29 | **365** | 140 | 159 | 0 | 0 | 9 |
| [pl](pl/firefox.md) | 2026-12-22 | incremental | `2c406293` | 18,617 | 415 | **78** | 52 | 211 | 2 | 0 | 2 |
| [pt-BR](pt-BR/firefox.md) | 2026-12-22 | incremental | `2c406293` | 18,940 | 92 | **542** | 219 | 218 | 6 | 0 | 10 |
| [pt-PT](pt-PT/firefox.md) | 2026-12-22 | incremental | `2c406293` | 18,759 | 273 | **480** | 349 | 28 | 1 | 0 | 2 |
| [ru](ru/firefox.md) | 2026-12-22 | incremental | `2c406293` | 19,032 | 0 | **666** | 361 | 231 | 0 | 0 | 20 |
| [sk](sk/firefox.md) | 2026-12-22 | incremental | `2c406293` | 18,951 | 81 | **77** | 52 | 249 | 0 | 0 | 3 |
| [sl](sl/firefox.md) | 2026-12-22 | incremental | `2c406293` | 17,613 | 1,419 | **59** | 30 | 99 | 5 | 2 | 16 |
| [sv-SE](sv-SE/firefox.md) | 2026-12-22 | incremental | `2c406293` | 19,031 | 1 | **439** | 324 | 53 | 0 | 0 | 3 |
| [tr](tr/firefox.md) | 2026-12-22 | incremental | `2c406293` | 18,869 | 163 | **208** | 110 | 234 | 0 | 0 | 0 |
| [uk](uk/firefox.md) | 2026-12-22 | incremental | `2c406293` | 17,293 | 1,739 | **316** | 248 | 20 | 3 | 0 | 2 |
| [vi](vi/firefox.md) | 2026-12-22 | incremental | `cecab41b` | 18,417 | 615 | **604** | 453 | 70 | 0 | 0 | 0 |
| [zh-CN](zh-CN/firefox.md) | 2026-12-22 | incremental | `cecab41b` | 18,441 | 591 | **176** | 56 | 54 | 0 | 0 | 4 |
| [zh-TW](zh-TW/firefox.md) | 2026-12-22 | incremental | `cecab41b` | 18,901 | 131 | **43** | 27 | 245 | 30 | 0 | 16 |

**Impact 1–2** is the queue that matters: broken output and wrong content. Impact 3–4 is language polish and typography.

## Adding a locale

Add its code to `firefox/config.yaml` and run the workflow. The first run has no stored state, so it takes the from-scratch baseline path over the whole tree; every run after that reviews only what changed.

## Flagging a false positive

Write a rule in `firefox/locales/<code>/suppressions.yaml`, or better, a sentence in `firefox/locales/<code>/conventions.md`. Both are re-applied to the entire backlog on the next run, so a rule added today retires findings raised months ago. See `docs/suppressions.md`.
