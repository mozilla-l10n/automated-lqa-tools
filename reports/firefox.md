# Firefox (desktop + shared toolkit/dom strings) — l10n QA

- **Generated:** 2026-12-28
- **Locales tracked:** 30 (30 with recorded state)
- **Findings:** 13,023 raised, 4,861 fixed (37%), 6,846 open
- **Closed by a person:** 137 dismissed, 17 suppressed by rule
- **Closed by the fixer:** 488 — the suggestions workflow's model judged them wrong or could not confirm them; no person has decided, and each lapses when its string changes

Counts come from `state/`, not from the rendered reports, so they always reflect what the pipeline recorded.

## Read these first

### Reads as a deliberate edit (16)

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
- **`uk`** `newtab-privacy-empty-state` — `browser/browser/newtab/newtab.ftl`
    - "Keeping more of your activity private" becomes "keeping your activity private", which claims full privacy.
    - Current: `зберігаючи приватність вашої активності`
    - Suggest: `зберігаючи вашу активність приватнішою`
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

### Broken output — impact 1 (1224)

The value does not render as intended: a blank string, broken markup, a variable the source never passes.

`ar` 191 · `vi` 154 · `el` 127 · `ko` 123 · `sv-SE` 103 · `fi` 102 · `pt-PT` 99 · `uk` 93 · `id` 65 · `ru` 43 · `es-AR` 37 · `cs` 17 · `hu` 16 · `ja` 11 · `pt-BR` 11 · `nl` 9 · `pl` 8 · `en-GB` 5 · `zh-CN` 4 · `tr` 3 · `zh-TW` 2 · `fy-NL` 1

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
- _…and 1209 more, in the per-locale reports linked below._

### Wrong content — impact 2 (3152)

Too many to list here; the per-locale counts are in the table below and every one of them is in `reports/<locale>/firefox.md`.

| Locale | Last run | Mode | Commit | Strings | Missing | Open | Impact 1–2 | Fixed | Dismissed | Suppressed | Closed by fixer |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [ar](ar/firefox.md) | 2026-12-28 | incremental | `118010a0` | 14,745 | 4,310 | **438** | 346 | 0 | 0 | 0 | 10 |
| [cs](cs/firefox.md) | 2026-12-28 | incremental | `118010a0` | 19,055 | 0 | **293** | 175 | 107 | 1 | 0 | 6 |
| [de](de/firefox.md) | 2026-12-28 | incremental | `118010a0` | 19,233 | 0 | **3** | 2 | 146 | 8 | 0 | 17 |
| [el](el/firefox.md) | 2026-12-28 | incremental | `118010a0` | 18,789 | 266 | **281** | 239 | 14 | 2 | 0 | 6 |
| [en-CA](en-CA/firefox.md) | 2026-12-28 | incremental | `118010a0` | 18,970 | 85 | **2** | 0 | 15 | 1 | 0 | 13 |
| [en-GB](en-GB/firefox.md) | 2026-12-28 | incremental | `118010a0` | 19,051 | 4 | **61** | 12 | 17 | 1 | 12 | 1 |
| [es-AR](es-AR/firefox.md) | 2026-12-28 | incremental | `118010a0` | 18,980 | 75 | **397** | 195 | 197 | 0 | 0 | 30 |
| [es-ES](es-ES/firefox.md) | 2026-12-28 | incremental | `118010a0` | 18,386 | 669 | **141** | 58 | 116 | 0 | 0 | 4 |
| [es-MX](es-MX/firefox.md) | 2026-12-28 | incremental | `118010a0` | 18,020 | 1,035 | **251** | 97 | 237 | 0 | 0 | 10 |
| [fi](fi/firefox.md) | 2026-12-28 | incremental | `118010a0` | 17,849 | 1,206 | **177** | 148 | 1 | 0 | 0 | 5 |
| [fr](fr/firefox.md) | 2026-12-28 | incremental | `118010a0` | 19,220 | 1 | **102** | 50 | 181 | 7 | 0 | 19 |
| [fy-NL](fy-NL/firefox.md) | 2026-12-28 | incremental | `118010a0` | 18,950 | 105 | **84** | 29 | 721 | 37 | 0 | 108 |
| [hu](hu/firefox.md) | 2026-12-28 | incremental | `118010a0` | 19,051 | 4 | **261** | 151 | 121 | 1 | 0 | 1 |
| [id](id/firefox.md) | 2026-12-28 | incremental | `118010a0` | 15,402 | 3,653 | **434** | 282 | 4 | 0 | 0 | 2 |
| [it](it/firefox.md) | 2026-12-28 | incremental | `118010a0` | 19,237 | 0 | **0** | 0 | 123 | 9 | 2 | 0 |
| [ja](ja/firefox.md) | 2026-12-28 | incremental | `118010a0` | 18,650 | 417 | **218** | 127 | 278 | 0 | 1 | 0 |
| [ko](ko/firefox.md) | 2026-12-28 | incremental | `118010a0` | 19,055 | 0 | **393** | 336 | 84 | 0 | 0 | 1 |
| [nl](nl/firefox.md) | 2026-12-28 | incremental | `118010a0` | 19,022 | 33 | **311** | 140 | 176 | 7 | 0 | 40 |
| [pl](pl/firefox.md) | 2026-12-28 | incremental | `118010a0` | 18,636 | 419 | **80** | 52 | 211 | 2 | 0 | 2 |
| [pt-BR](pt-BR/firefox.md) | 2026-12-28 | incremental | `118010a0` | 19,055 | 0 | **464** | 219 | 239 | 13 | 0 | 63 |
| [pt-PT](pt-PT/firefox.md) | 2026-12-28 | incremental | `118010a0` | 19,055 | 0 | **371** | 276 | 160 | 3 | 0 | 5 |
| [ru](ru/firefox.md) | 2026-12-28 | incremental | `118010a0` | 19,055 | 0 | **562** | 357 | 295 | 1 | 0 | 60 |
| [sk](sk/firefox.md) | 2026-12-28 | incremental | `118010a0` | 18,989 | 66 | **9** | 5 | 324 | 0 | 0 | 3 |
| [sl](sl/firefox.md) | 2026-12-28 | incremental | `118010a0` | 17,632 | 1,423 | **33** | 19 | 125 | 5 | 2 | 16 |
| [sv-SE](sv-SE/firefox.md) | 2026-12-28 | incremental | `118010a0` | 19,055 | 0 | **322** | 230 | 180 | 0 | 0 | 4 |
| [tr](tr/firefox.md) | 2026-12-28 | incremental | `118010a0` | 18,968 | 87 | **158** | 108 | 261 | 5 | 0 | 22 |
| [uk](uk/firefox.md) | 2026-12-28 | incremental | `118010a0` | 17,454 | 1,601 | **305** | 241 | 30 | 3 | 0 | 7 |
| [vi](vi/firefox.md) | 2026-12-28 | incremental | `118010a0` | 18,641 | 414 | **507** | 412 | 170 | 0 | 0 | 1 |
| [zh-CN](zh-CN/firefox.md) | 2026-12-28 | incremental | `118010a0` | 18,460 | 595 | **167** | 56 | 54 | 0 | 0 | 13 |
| [zh-TW](zh-TW/firefox.md) | 2026-12-28 | incremental | `118010a0` | 19,055 | 0 | **21** | 14 | 274 | 31 | 0 | 19 |

**Impact 1–2** is the queue that matters: broken output and wrong content. Impact 3–4 is language polish and typography.

## Adding a locale

Add its code to `firefox/config.yaml` and run the workflow. The first run has no stored state, so it takes the from-scratch baseline path over the whole tree; every run after that reviews only what changed.

## Flagging a false positive

Write a rule in `firefox/locales/<code>/suppressions.yaml`, or better, a sentence in `firefox/locales/<code>/conventions.md`. Both are re-applied to the entire backlog on the next run, so a rule added today retires findings raised months ago. See `docs/suppressions.md`.
