# Firefox l10n QA — ja

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `5a97c93e7c1b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3a1edb37dd02` |
| **Previous run** | 2026-12-14 @ `292f03ca723b` |
| **Mode** | incremental |
| **Strings reviewed this run** | 533 of 18,622 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for ja: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (23)

- `csp-hostname-might-be-keyword` — `dom/dom/csp.ftl` — "Interpreting" is rendered as 割り込みます ("interrupting") instead of 解釈します.
    - Current: `ホスト名として割り込みます`
    - Source: `Content-Security-Policy: Interpreting { $hostname } as a hostname, not a keyword. If you intended this to be a keyword, use ‘{ $keyword }’ (wrapped in single quotes).`
    - Suggest: `ホスト名として解釈します`
    - The en-US says the value is interpreted as a hostname. 割り込む means to interrupt or cut in, which makes no sense here and is likely a mistyped 解釈.
- `dom-fullscreen-denied-pip` — `dom/dom/dom.ftl` — The translation says the element is a Document in a Picture-in-Picture window, not that it is inside a Document Picture-in-Picture window.
    - Current: `要素がピクチャーインピクチャーウィンドウ内の Document であるため`
    - Source: `Request for fullscreen was denied because the element is in a Document Picture-in-Picture window.`
    - Suggest: `要素が Document Picture-in-Picture ウィンドウ内にあるため`
    - Per the developer comment, 'Document Picture-in-Picture' is the name of a web API, and the source says the element is in such a window. The Japanese misparses it as the element being a Document.
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — 'The document's containing elements' became 'elements contained in the document', reversing the relationship, and 'at least one of' was dropped.
    - Current: `document に含まれる要素が iframe でないか`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `document を含む要素の少なくとも 1 つが iframe でないか`
    - The source refers to the ancestor container elements that contain the document (e.g. iframes), and says at least one of them fails the check. The Japanese talks about elements inside the document, which is the opposite relationship.
- `html-parser-encoding-no-decl` — `dom/dom/htmlparser.ftl` — Two of the three ways to declare the encoding (HTTP header, meta tag) are merged into one: "in the HTTP header using a meta tag".
    - Current: `文字エンコーディングは meta タグを使用して Content-Type HTTP ヘッダー内で宣言するか`
    - Source: `The character encoding of the document was not declared, so the encoding was guessed from content. The character encoding needs to be declared in the Content-Type HTTP header, using a meta tag, or using a byte order mar…`
    - Suggest: `文字エンコーディングは Content-Type HTTP ヘッダー内で宣言するか、meta タグを使用して宣言するか`
    - en-US lists three options: in the Content-Type HTTP header, using a meta tag, or using a BOM. The Japanese says to declare it in the HTTP header by using a meta tag, which is technically wrong.
- `html-parser-encoding-detector-reload` — `dom/dom/htmlparser.ftl` — Two of the three ways to declare the encoding (HTTP header, meta tag) are merged into one.
    - Current: `文字エンコーディングは meta タグを使用して Content-Type HTTP ヘッダー内で宣言するか`
    - Source: `The character encoding of the document was not declared, and the encoding was guessable from content only late. This caused the document to be reloaded. The character encoding needs to be declared in the Content-Type HT…`
    - Suggest: `文字エンコーディングは Content-Type HTTP ヘッダー内で宣言するか、meta タグを使用して宣言するか`
    - en-US gives the HTTP header, a meta tag and a BOM as separate options. The Japanese says to use a meta tag inside the HTTP header.
- `html-parser-encoding-error-frame` — `dom/dom/htmlparser.ftl` — Two of the three ways to declare the encoding (HTTP header, meta tag) are merged into one.
    - Current: `文字エンコーディングは meta タグを使用して Content-Type HTTP ヘッダー内で宣言するか`
    - Source: `The byte stream was erroneous according to the character encoding that was inherited from the parent document. The character encoding needs to be declared in the Content-Type HTTP header, using a meta tag, or using a by…`
    - Suggest: `文字エンコーディングは Content-Type HTTP ヘッダー内で宣言するか、meta タグを使用して宣言するか`
    - en-US gives the HTTP header, a meta tag and a BOM as separate options. The Japanese merges the first two.
- `html-parser-encoding-meta-user-defined` — `dom/dom/htmlparser.ftl` — The reason for treating the declaration as windows-1252 is mistranslated: it is for compatibility with deliberately mis-encoded legacy fonts, not to display the page in old fonts on purpose.
    - Current: `互換性のため意図的に古いフォントで表示するよう、windows-1252 として宣言したと解釈されました。`
    - Source: `A meta tag was used to declare the character encoding as x-user-defined. This was interpreted as a windows-1252 declaration instead for compatibility with intentionally mis-encoded legacy fonts. This site should migrate…`
    - Suggest: `意図的に誤ったエンコーディングを使用する古いフォントとの互換性のため、代わりに windows-1252 の宣言として解釈されました。`
    - en-US: 'interpreted as a windows-1252 declaration instead for compatibility with intentionally mis-encoded legacy fonts'. The Japanese says the browser intentionally displays the page in old fonts.
- `dom-fullscreen-denied-not-focused-tab` — `dom/dom/dom.ftl` — The Japanese says the element is not the focused tab, instead of that it is not in the focused tab.
    - Current: `現在のフォーカスされているタブでない`
    - Source: `Request for fullscreen was denied because requesting element is not in the currently focused tab.`
    - Suggest: `現在フォーカスされているタブ内にない`
    - en-US says the requesting element is not *in* the currently focused tab. 'タブでない' means 'is not the tab', which is ungrammatical here and changes the meaning.
- `html-parser-error-unquoted-attribute-start-equals` — `dom/dom/htmlparser.ftl` — The probable cause "stray duplicate equals sign" was translated as a duplicated quote mark.
    - Current: `誤って引用符を重複させてしまっている可能性があります。`
    - Source: `“=” at the start of an unquoted attribute value. Probable cause: Stray duplicate equals sign.`
    - Suggest: `誤って等号を重複させてしまっている可能性があります。`
    - The en-US blames a stray duplicate equals sign (=), but the Japanese says a quote (引用符) was duplicated, so it points the user at the wrong cause.
- `html-parser-error-eof-in-public-id` — `dom/dom/htmlparser.ftl` — Two particles are stacked ("がの前に"), so the sentence doesn't parse.
    - Current: `公開識別子がの前にファイル終端に達しました。`
    - Source: `End of file inside public identifier.`
    - Suggest: `公開識別子の途中でファイル終端に達しました。`
    - "End of file inside public identifier": the stray が makes the sentence ungrammatical, and "inside" should be 途中で, as in the other EOF messages.
- `html-parser-error-eof-in-end-tag` — `dom/dom/htmlparser.ftl` — "Inside end tag" was translated as "before the end tag".
    - Current: `終了タグの前に`
    - Source: `End of file inside end tag. Ignoring tag.`
    - Suggest: `終了タグの途中で`
    - The en-US says the file ended inside an end tag. 終了タグの前に means it ended before the end tag, which is a different error.
- `html-parser-error-eof-after-lt` — `dom/dom/htmlparser.ftl` — The translation adds "the tag is ignored", which the source doesn't say.
    - Current: `タグは無視されます。`
    - Source: `End of file after “<”.`
    - The en-US is only "End of file after “<”." It has no "Ignoring tag" clause, unlike the neighbouring messages, so the added sentence makes a claim about parser behaviour that the source doesn't. The suggested fix is to delete the sentence.
- `html-parser-error-no-space-between-doctype-system-keyword-and-quote` — `dom/dom/htmlparser.ftl` — Straight double quotes are used around SYSTEM instead of the locale's curly quotes.
    - Current: `"SYSTEM"`
    - Source: `No space between the doctype “SYSTEM” keyword and the quote.`
    - Suggest: `“SYSTEM”`
    - The ja convention is “ ” quotes, the en-US uses curly quotes, and other translated strings in this file (e.g. “<!--”) use curly quotes.
- `html-parser-error-no-space-between-doctype-public-keyword-and-quote` — `dom/dom/htmlparser.ftl` — Straight double quotes are used around PUBLIC instead of the locale's curly quotes.
    - Current: `"PUBLIC"`
    - Source: `No space between the doctype “PUBLIC” keyword and the quote.`
    - Suggest: `“PUBLIC”`
    - The ja convention is “ ” quotes, the en-US uses curly quotes, and other translated strings in this file use curly quotes.
- `layout-compositor-animation-warning-non-scaling-stroke` — `dom/dom/layout.ftl` — The SVG keyword “non-scaling-stroke” is misspelled as “non-scaling-strokes”.
    - Current: `non-scaling-strokes 要素`
    - Source: `Animations of ‘transform’ on content containing non-scaling-stroke elements cannot be run on the compositor`
    - Suggest: `non-scaling-stroke 要素`
    - The en-US says “non-scaling-stroke”, which is a literal SVG vector-effect value. The extra “s” misspells a code identifier that developers would search for.
- `layout-compositor-animation-warning-has-current-color` — `dom/dom/layout.ftl` — The Japanese attaches the ‘current-color’ keyframe to the compositor instead of to the background-color animation.
    - Current: `この ‘current-color’ キーフレームを持つコンポジターでは ‘background-color’ のアニメーションを実行できません。`
    - Source: `Animations of ‘background-color’ cannot be run on the compositor with ‘current-color’ keyframe.`
    - Suggest: `‘current-color’ キーフレームを持つ ‘background-color’ のアニメーションは、このコンポジターでは実行できません。`
    - The en-US means that background-color animations with a current-color keyframe cannot run on the compositor. The translation instead says “on the compositor that has the current-color keyframe”, which is technically wrong.
- `css-import-rule-disallowed` — `dom/dom/layout.ftl` — “not yet valid” is rendered as “not yet validated/verified”, which changes what the error says.
    - Current: `後で構築されたスタイルシート内の @import 規則はまだ検証されていません。`
    - Source: `@import rules are not yet valid in constructed stylesheets.`
    - Suggest: `構築されたスタイルシート内では @import 規則はまだ有効ではありません。`
    - The en-US says @import rules are not yet allowed (valid) in constructed stylesheets. 検証されていません means they have not been checked yet, which is wrong.
- `css-unknown-at-rule` — `dom/dom/layout.ftl` — The sentence is missing its closing 。.
    - Current: `パースエラーが発生しました`
    - Source: `Unrecognized at-rule or error parsing at-rule ‘{ $snippet }’.`
    - Suggest: `パースエラーが発生しました。`
    - Locale convention is that sentences end with 。, and every other message in this file does.
- `accessibility-description-general` — `devtools/client/accessibility.ftl` — The Japanese says screen readers use the feature (the Inspector), but in the English it is the accessibility tree that they use.
    - Current: `この機能はスクリーンリーダーと他の支援技術に利用されます。`
    - Source: `Accessibility Inspector lets you examine the current page’s accessibility tree, which is used by screen readers and other assistive technologies. <a>Learn more</a>`
    - Suggest: `アクセシビリティツリーはスクリーンリーダーや他の支援技術に利用されます。`
    - In en-US, 'which is used by screen readers and other assistive technologies' refers to the accessibility tree, not to Accessibility Inspector. The translation makes the Inspector the thing assistive technologies use.
- `security-create-wrapper-denied-for-origin` — `dom/dom/security.ftl` — The translation no longer says the origin is the one denied permission. It reads as if permission to access the origin is missing.
    - Current: `{ $className } クラスのオブジェクトのラッパーを作成する <{ $origin }> へのアクセス権限がありません。`
    - Source: `Permission denied for <{ $origin }> to create wrapper for object of class { $className }`
    - Suggest: `<{ $origin }> には { $className } クラスのオブジェクトのラッパーを作成する権限がありません。`
    - en-US says permission is denied FOR <origin> to create the wrapper. The Japanese '<origin> へのアクセス権限がありません' means 'there is no permission to access <origin>', which is a different subject and relation.
- `security-external-data-error` — `dom/dom/security.ftl` — 'Used as an image' is attached to the external data, but in the English it describes the content that is trying to load it.
    - Current: `画像として使用される外部データの読み込みは禁止されています。`
    - Source: `Security Error: Content at { $source } attempted to load { $target }, but may not load external data when being used as an image.`
    - Suggest: `画像として使用される場合は外部データを読み込めません。`
    - en-US: content at $source, when being used as an image, may not load external data. The Japanese says loading external data that is used as an image is prohibited, which moves the condition onto the wrong noun.
- `accessibility-filter-all` — `devtools/client/accessibility.ftl` — "All Issues" is translated as "all requirements" (すべての要件) instead of "all issues".
    - Current: `すべての要件`
    - Source: `All Issues`
    - Suggest: `すべての問題`
    - This filter shows accessibility problems (issues). 要件 means "requirements", which names the wrong thing. 問題 (or 課題) is the correct word for "issues".
- `about-studies-status-disabled` — `toolkit/toolkit/about/aboutStudies.ftl` — Colloquial contraction "実行してません" is ungrammatical in UI register and reads as the agent not running studies rather than "no new studies will run".
    - Current: `新しい調査は実行してません。`
    - Source: `This is a list of studies that you have participated in. No new studies will run.`
    - Suggest: `新しい調査は実行されません。`
    - en-US "No new studies will run." calls for a passive/future statement; "してません" is a casual い-dropped contraction inconsistent with the polite UI register used elsewhere.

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
| Files | 365 |
| Strings | 18,622 |
| Missing strings | 332 |
| Obsolete strings | 14 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 3 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 18 |
| Text quoting a UI label that no longer matches | 1 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | _skipped for this locale_ |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

**332 strings** are not translated yet, concentrated in:

- `browser/browser/aiWindow.ftl` — 133
- `toolkit/toolkit/about/aboutNetworking.ftl` — 40
- `browser/browser/preferences/preferences.ftl` — 35
- `browser/browser/newtab/onboarding.ftl` — 16
- `browser/browser/newtab/newtab.ftl` — 13
- `toolkit/toolkit/about/certviewer.ftl` — 11
- `browser/browser/ipProtection.ftl` — 7
- `toolkit/toolkit/about/aboutProcesses.ftl` — 6
- `browser/browser/customkeys.ftl` — 6
- `devtools/client/memory.ftl` — 5
- `browser/browser/menubar.ftl` — 4
- `browser/browser/sidebar.ftl` — 4

**Files present but identical to en-US:**

- `security/manager/chrome/pipnss/nsserrors.properties`
- `toolkit/toolkit/about/aboutMozilla.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 534, `curly-single` 243, `straight-double` 210, `corner` 5 | _mixed_ |
| apostrophe | `typographic` 324, `straight` 21 | **typographic** |
| ellipsis | `ascii` 451 | **ascii** |
| dash | `em` 63, `en` 1 | **em** |
| nbsp | `total` 4, `before-punctuation` 2, `space-before-punctuation` 5 | _mixed_ |
| fullwidth | `punctuation` 6032 | **punctuation** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (218)

> **Reads as a deliberate edit (2).** The translation makes the product assert something the en-US never said. Whether that was intended cannot be told from the text, which is the problem: a user cannot tell either. Read these first.

- `about-private-browsing-spotlight-basics-no-sell-data` — `browser/browser/aboutPrivateBrowsing.ftl` — The translation says the browser checks site involvement and does not sell/share the user's data, instead of automatically asking participating sites not to sell or share it.
    - Current: `{ -brand-short-name } はサイトへの関与を自動的に確認し、あなたの個人データを販売または共有しません。`
    - Source: `{ -brand-short-name } automatically asks participating sites not to sell or share your personal data.`
    - Suggest: `{ -brand-short-name } は対応サイトに対して、あなたの個人データを販売または共有しないよう自動的に要求します。`
    - en-US: "automatically asks participating sites not to sell or share your personal data". The Japanese makes the browser itself the party that does not sell data and drops the request to participating sites.
- `onboarding-refresh-fro-import-subtitle` — `browser/browser/newtab/onboarding.ftl` — "It stays yours" (you keep ownership of the data) is rendered as "user data stays only here", a claim about where the data is kept.
    - Current: `ユーザーデータはここにしか残りません。`
    - Source: `It stays yours. { -brand-product-name } never sells personal data.`
    - Suggest: `データはあなたのものです。`
    - The developer comment says the phrase means the user keeps ownership of the imported data. The Japanese instead says the data never leaves this place. That gives a wrong account of where user data goes, and a guarantee Firefox does not make, since data can be synced.

_Also listed under their own category below._

| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 11 |
| 2 | Wrong content (says something other than the English) | 116 |
| 3 | Degraded language (grammar, spelling, terminology) | 54 |
| 4 | Cosmetic (typography, spacing) | 37 |

### A. Functional, markup, variables & plurals

- `about-logins-confirm-remove-all-dialog-title2` — `browser/browser/aboutLogins.ftl` — `about-logins-confirm-remove-all-dialog-title2` has plural variant ['one'], which ja does not have
    - Current: `{$count ->} [one] { $count } 件のパスワードを消去しますか？ [other] { $count } 件のすべてのパスワードを消去しますか？`
    - Source: `{$count ->} [one] Remove { $count } password? [other] Remove all { $count } passwords?`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `about-logins-confirm-remove-all-sync-dialog-title2` — `browser/browser/aboutLogins.ftl` — `about-logins-confirm-remove-all-sync-dialog-title2` has plural variant ['one'], which ja does not have
    - Current: `{$count ->} [one] { $count } 件のパスワードを全端末から消去しますか？ [other] { $count } 件のすべてのパスワードを全端末から消去しますか？`
    - Source: `{$count ->} [one] Remove { $count } password from all devices? [other] Remove all { $count } passwords from all devices?`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `fxa-menu-device-view-all-synced-tabs` — `browser/browser/appmenu.ftl` — `fxa-menu-device-view-all-synced-tabs` (`.label`) has plural variant ['one'], which ja does not have
    - Current: `{$tabCount ->} [one] { $tabCount } 個の同期したタブを表示 [other] 全 { $tabCount } 個の同期したタブを表示`
    - Source: `label: {$tabCount ->} [one] View { $tabCount } Synced Tab [other] View All { $tabCount } Synced Tabs`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `menu-share-copy-links` — `browser/browser/browser.ftl` — `menu-share-copy-links` (`.label`) has plural variant ['one'], which ja does not have
    - Current: `{$count ->} [one] リンクをコピー [other] { $count } 個のリンクをコピー`
    - Source: `accesskey: L label: {$count ->} [one] Copy Link [other] Copy { $count } Links`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `content-sharing-tabs-title` — `browser/browser/contentSharing.ftl` — `content-sharing-tabs-title` has plural variant ['one'], which ja does not have
    - Current: `{$count ->} [one] { $count } 個のタブ [other] { $count } 個のタブ`
    - Source: `{$count ->} [one] { $count } tab [other] { $count } tabs`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `downloads-files-not-downloaded` — `browser/browser/downloads.ftl` — `downloads-files-not-downloaded` has plural variant ['one'], which ja does not have
    - Current: `{$num ->} [one] ファイルのダウンロードを中止しました。 [other] { $num } 個のファイルのダウンロードを中止しました。`
    - Source: `{$num ->} [one] File not downloaded. [other] { $num } files not downloaded.`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `migration-wizard-progress-success-new-passwords` — `browser/browser/migrationWizard.ftl` — `migration-wizard-progress-success-new-passwords` has plural variant ['one'], which ja does not have
    - Current: `{$newEntries ->} [one] { $newEntries } 件追加しました [other] { $newEntries } 件追加しました`
    - Source: `{$newEntries ->} [one] { $newEntries } added [other] { $newEntries } added`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `migration-wizard-progress-success-updated-passwords` — `browser/browser/migrationWizard.ftl` — `migration-wizard-progress-success-updated-passwords` has plural variant ['one'], which ja does not have
    - Current: `{$updatedEntries ->} [one] { $updatedEntries } 件更新しました [other] { $updatedEntries } 件更新しました`
    - Source: `{$updatedEntries ->} [one] { $updatedEntries } updated [other] { $updatedEntries } updated`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `newtab-privacy-trackers-blocked-today` — `browser/browser/newtab/newtab.ftl` — comment states this is the standalone label under the big number; ja is a fragment ending in 、 that depends on the separate newtab-privacy-across-sites. → a self-contained label, e.g. 今日ブロックしたトラッカー
    - Source: `{$count ->} [one] Tracker blocked today [other] Trackers blocked today`
    - Suggest: `今日ブロックしたトラッカー`
- `info-exposed-passwords-found` — `browser/browser/protections.ftl` — { $count } 件のパスワードが全漏洩データから見つかりました — 件のパスワードが全漏洩データから見つかりました
    - Current: `{ $count } 件のパスワードが全漏洩データから見つかりました`
    - Source: `{$count ->} [one] Password exposed across all breaches [other] Passwords exposed across all breaches`
    - Suggest: `件のパスワードが全漏洩データから見つかりました`
- `info-known-breaches-found` — `browser/browser/protections.ftl` — { $count } 件の既知の漏洩データが見つかりました — 件の既知の漏洩データが見つかりました
    - Current: `{ $count } 件の既知の漏洩データが見つかりました`
    - Source: `{$count ->} [one] Known data breach has exposed your information [other] Known data breaches have exposed your information`
    - Suggest: `件の既知の漏洩データが見つかりました`
- `info-monitored-emails` — `browser/browser/protections.ftl` — { $count } 個のメールアドレスを監視しています — 個のメールアドレスを監視しています
    - Current: `{ $count } 個のメールアドレスを監視しています`
    - Source: `{$count ->} [one] Email address being monitored [other] Email addresses being monitored`
    - Suggest: `個のメールアドレスを監視しています`
- `recently-closed-window-panel-tooltip` — `browser/browser/recentlyClosed.ftl` — `recently-closed-window-panel-tooltip` has plural variant ['one'], which ja does not have
    - Current: `{$tabCount ->} [0] { $winTitle } [one] { $winTitle } ({ $tabCount } 個のタブ、{ $closedAt } に閉じた) [other] { $winTitle } ({ $tabCount } 個のタブ、{ $closedAt } に閉じた)`
    - Source: `{$tabCount ->} [0] { $winTitle } [one] { $winTitle } ({ $tabCount } tab, closed at { $closedAt }) [other] { $winTitle } ({ $tabCount } tabs, closed at { $closedAt })`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `protections-milestone` — `browser/browser/siteProtections.ftl` — `protections-milestone` has plural variant ['one'], which ja does not have
    - Current: `{$trackerCount ->} [one] { $date } 以降、{ -brand-short-name } は { $trackerCount } 個のトラッカーをブロックしました [other] { $date } 以降、{ -brand-short-name } は { $trackerCount } 個以上のトラッカーをブロックしました`
    - Source: `{$trackerCount ->} [one] { -brand-short-name } blocked { $trackerCount } tracker since { $date } [other] { -brand-short-name } blocked over { $trackerCount } trackers since { $date }`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `synced-tabs-context-open-in-window` — `browser/browser/syncedTabs.ftl` — group comment requires these to match places.ftl; en-US is "Open in New Window" with no "link". Current リンクを新しいウィンドウで開く → 新しいウィンドウで開く.
    - Current: `リンクを新しいウィンドウで開く`
    - Source: `accesskey: N label: Open in New Window`
    - Suggest: `新しいウィンドウで開く`
- `tabbrowser-close-tabs-button` — `browser/browser/tabbrowser.ftl` — `tabbrowser-close-tabs-button` (`.tooltiptext`) has plural variant ['one'], which ja does not have
    - Current: `{$tabCount ->} [one] タブを閉じます [other] { $tabCount } 個のタブを閉じます`
    - Source: `tooltiptext: {$tabCount ->} [one] Close tab [other] Close { $tabCount } tabs`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `tabbrowser-mute-tab-audio-background-tooltip` — `browser/browser/tabbrowser.ftl` — `tabbrowser-mute-tab-audio-background-tooltip` (`.label`) has plural variant ['one'], which ja does not have
    - Current: `{$tabCount ->} [one] タブをミュートにします [other] { $tabCount } 個のタブをミュートにします`
    - Source: `label: {$tabCount ->} [one] Mute tab [other] Mute { $tabCount } tabs`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `tabbrowser-mute-tab-audio-tooltip` — `browser/browser/tabbrowser.ftl` — `tabbrowser-mute-tab-audio-tooltip` (`.label`) has plural variant ['one'], which ja does not have
    - Current: `{$tabCount ->} [one] タブをミュートにします ({ $shortcut }) [other] { $tabCount } 個のタブをミュートにします ({ $shortcut })`
    - Source: `label: {$tabCount ->} [one] Mute tab ({ $shortcut }) [other] Mute { $tabCount } tabs ({ $shortcut })`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `tabbrowser-unblock-tab-audio-tooltip` — `browser/browser/tabbrowser.ftl` — `tabbrowser-unblock-tab-audio-tooltip` (`.label`) has plural variant ['one'], which ja does not have
    - Current: `{$tabCount ->} [one] タブの音声を再生します [other] { $tabCount } 個のタブの音声を再生します`
    - Source: `label: {$tabCount ->} [one] Play tab [other] Play { $tabCount } tabs`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `tabbrowser-unmute-tab-audio-background-tooltip` — `browser/browser/tabbrowser.ftl` — `tabbrowser-unmute-tab-audio-background-tooltip` (`.label`) has plural variant ['one'], which ja does not have
    - Current: `{$tabCount ->} [one] タブのミュートを解除します [other] { $tabCount } 個のタブのミュートを解除します`
    - Source: `label: {$tabCount ->} [one] Unmute tab [other] Unmute { $tabCount } tabs`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `tabbrowser-unmute-tab-audio-tooltip` — `browser/browser/tabbrowser.ftl` — `tabbrowser-unmute-tab-audio-tooltip` (`.label`) has plural variant ['one'], which ja does not have
    - Current: `{$tabCount ->} [one] タブのミュートを解除します ({ $shortcut }) [other] { $tabCount } 個のタブのミュートを解除します ({ $shortcut })`
    - Source: `label: {$tabCount ->} [one] Unmute tab ({ $shortcut }) [other] Unmute { $tabCount } tabs ({ $shortcut })`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `option-custom-desc` — `browser/installer/custom.ftl` — `option-custom-desc` references ['BrandShortName'], which en-US does not pass
    - Current: `構成を選択して { $BrandShortName } をインストールします。(上級ユーザー向け)`
    - Source: `You may choose individual options to be installed. Recommended for experienced users.`
    - A variable the code does not pass renders as an empty string, so the sentence loses the value it was built around.
- `mui-text-abort-subtitle` — `browser/installer/mui.ftl` — `mui-text-abort-subtitle` references ['BrandFullNameDA'], which en-US does not pass
    - Current: `{ $BrandFullNameDA } を正常にインストールできませんでした。`
    - Source: `Setup was not completed successfully.`
    - A variable the code does not pass renders as an empty string, so the sentence loses the value it was built around.
- `mui-text-finish-subtitle` — `browser/installer/mui.ftl` — `mui-text-finish-subtitle` references ['BrandFullNameDA'], which en-US does not pass
    - Current: `{ $BrandFullNameDA } が正常にインストールされました。`
    - Source: `Setup was completed successfully.`
    - A variable the code does not pass renders as an empty string, so the sentence loses the value it was built around.
- `dom-svg-reference-chain-length-exceeded` — `dom/dom/dom.ftl` — The $tagName and $id variables are swapped, so the tag name is shown as the ID and the ID as the tag name.
    - Current: `ID “{ $tagName }” を持つ要素で SVG <{ $id }>`
    - Source: `An SVG <{ $tagName }> reference chain which is too long was abandoned at the element with ID “{ $id }”.`
    - Suggest: `ID “{ $id }” を持つ要素で SVG <{ $tagName }>`
    - en-US has SVG <{ $tagName }> and the element with ID “{ $id }”. The translation puts each variable in the other's place.
- `dom-svg-reference-loop` — `dom/dom/dom.ftl` — The $tagName and $id variables are swapped, so the tag name is shown as the ID and the ID as the tag name.
    - Current: `ID “{ $tagName }” を持つ SVG <{ $id }>`
    - Source: `The SVG <{ $tagName }> with ID “{ $id }” has a reference loop.`
    - Suggest: `ID “{ $id }” を持つ SVG <{ $tagName }>`
    - en-US puts $tagName inside the angle brackets and $id in the quotes. The developer comment defines $tagName as the tag name and $id as the ID.
- `xpath-binary-expected` — `dom/dom/xslt.ftl` — A6 — Fluent value-concatenation format broken (dom/dom/xslt.ftl). These strings are concatenated at runtime with the offending URL / character / expression, so en-US ends each with :. ja replaced the colon with 。, orphaning the appended detail. Affects xslt-load-recursion, xpath-illegal-char, xpath-binary-expected. Sibling xpath- strings in the same file correctly keep the colon, confirming these…
    - Source: `XPath parse failure: binary operator expected:`
    - Suggest: `:`
- `xpath-illegal-char` — `dom/dom/xslt.ftl` — A6 — Fluent value-concatenation format broken (dom/dom/xslt.ftl). These strings are concatenated at runtime with the offending URL / character / expression, so en-US ends each with :. ja replaced the colon with 。, orphaning the appended detail. Affects xslt-load-recursion, xpath-illegal-char, xpath-binary-expected. Sibling xpath- strings in the same file correctly keep the colon, confirming these…
    - Source: `XPath parse failure: illegal character found:`
    - Suggest: `:`
- `xslt-load-recursion` — `dom/dom/xslt.ftl` — A6 — Fluent value-concatenation format broken (dom/dom/xslt.ftl). These strings are concatenated at runtime with the offending URL / character / expression, so en-US ends each with :. ja replaced the colon with 。, orphaning the appended detail. Affects xslt-load-recursion, xpath-illegal-char, xpath-binary-expected. Sibling xpath- strings in the same file correctly keep the colon, confirming these…
    - Source: `An XSLT stylesheet directly or indirectly imports or includes itself:`
    - Suggest: `:`
- `about-webauthn-results-pin-invalid-error` — `toolkit/toolkit/about/aboutWebauthn.ftl` — `about-webauthn-results-pin-invalid-error` has plural variant ['one'], which ja does not have
    - Current: `{$retriesLeft ->} [0] エラー: PIN が正しくありません。もう一度試してください。 [one] エラー: PIN が正しくありません。もう一度試してください。試行回数は残り 1 回です。 [other] エラー: PIN が正しくありません。もう一度試してください。試行回数は残り { $retriesLeft } 回です。`
    - Source: `{$retriesLeft ->} [0] Error: Incorrect PIN. Try again. [one] Error: Incorrect PIN. Try again. You have one attempt left. [other] Error: Incorrect PIN. Try again. You have { $retriesLeft } attempts left.`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `about-webauthn-samples-still-needed` — `toolkit/toolkit/about/aboutWebauthn.ftl` — `about-webauthn-samples-still-needed` has plural variant ['one'], which ja does not have
    - Current: `{$repeatCount ->} [one] あと { $repeatCount } 個のサンプルが必要です。 [other] あと { $repeatCount } 個のサンプルが必要です。`
    - Source: `{$repeatCount ->} [one] { $repeatCount } sample still needed. [other] { $repeatCount } samples still needed.`
    - ja has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.

### B. Mistranslation, reversed meaning, wrong names & brand

- `about-logins-copy-password-os-auth-dialog-message-win` — `browser/browser/aboutLogins.ftl` — "To copy your password" is translated as "ログイン情報をコピーする" (copy your login info) instead of password.
    - Current: `ログイン情報をコピーするには`
    - Source: `To copy your password, enter your Windows login credentials. This helps protect the security of your accounts.`
    - Suggest: `パスワードをコピーするには`
    - en-US says "To copy your password"; the parallel contextual-manager string correctly uses パスワードをコピー.
- `about-logins-reveal-password-os-auth-dialog-message-win` — `browser/browser/aboutLogins.ftl` — "To view your password" is translated as "ログイン情報を表示する" (view your login info) instead of password.
    - Current: `ログイン情報を表示するには`
    - Source: `To view your password, enter your Windows login credentials. This helps protect the security of your accounts.`
    - Suggest: `パスワードを表示するには`
    - en-US says "To view your password"; the parallel contextual-manager string correctly uses パスワードを表示.
- `policy-not-fully-applied` — `browser/browser/aboutPolicies.ftl` — "Not fully applied" is a status label for the single policy it appears under, but the Japanese says "there are policies that were not applied".
    - Current: `適用されていないポリシーがあります`
    - Source: `Not fully applied`
    - Suggest: `完全には適用されていません`
    - Per the developer comment this text is shown under the name of one policy when some of its operations failed; it describes that policy's partial application, not a set of unapplied policies.
- `about-private-browsing-felt-privacy-v1-info-header` — `browser/browser/aboutPrivateBrowsing.ftl` — about-private-browsing-felt-privacy-v1-info-header (aboutPrivateBrowsing.ftl) — "Leave no traces on this device" → この端末を追跡させません. → この端末に痕跡を残しません Verified.
    - Source: `Leave no traces on this device`
    - Suggest: `この端末を追跡させません`
- `about-private-browsing-spotlight-basics-activity-seen` — `browser/browser/aboutPrivateBrowsing.ftl` — The hedge "may still be seen" is rendered as a flat statement that sites and others can see activity.
    - Current: `一部のアクティビティはウェブサイトや検索エンジン、インターネットプロバイダーあるいはあなたの雇用者が見ることができます。`
    - Source: `Some activity may still be seen by sites, search engines, internet providers, or your employer.`
    - Suggest: `一部のアクティビティは、ウェブサイトや検索エンジン、インターネットプロバイダー、あるいはあなたの雇用者に見られる可能性があります。`
    - en-US uses "may still be seen"; the Japanese asserts the capability as a certainty, removing the modal hedge.
- `about-private-browsing-spotlight-basics-no-sell-data` — `browser/browser/aboutPrivateBrowsing.ftl` — The translation says the browser checks site involvement and does not sell/share the user's data, instead of automatically asking participating sites not to sell or share it.
    - Current: `{ -brand-short-name } はサイトへの関与を自動的に確認し、あなたの個人データを販売または共有しません。`
    - Source: `{ -brand-short-name } automatically asks participating sites not to sell or share your personal data.`
    - Suggest: `{ -brand-short-name } は対応サイトに対して、あなたの個人データを販売または共有しないよう自動的に要求します。`
    - en-US: "automatically asks participating sites not to sell or share your personal data". The Japanese makes the browser itself the party that does not sell data and drops the request to participating sites.
- `restart-required-fix-answer` — `browser/browser/aboutRestartRequired.ftl` — The acknowledgement "We know this is disruptive" is dropped from the translation.
    - Current: `はい。私たちはこのような動作を改善するよう努力しています。`
    - Source: `Yes. We know this is disruptive, and we’re working on a fix to prevent it. Follow our progress in Bugzilla bug 2072739.`
    - Suggest: `はい。ご迷惑をおかけしていることは承知しており、このような動作が起きないよう修正に取り組んでいます。`
    - en-US: "Yes. We know this is disruptive, and we’re working on a fix to prevent it." The admission that the behavior is disruptive is omitted.
- `restart-required-heading2` — `browser/browser/aboutRestartRequired.ftl` — "needs a quick restart" (a brief restart) is rendered as "needs to be restarted immediately".
    - Current: `{ -brand-short-name } をすぐに再起動する必要があります`
    - Source: `Sorry, { -brand-short-name } needs a quick restart`
    - Suggest: `{ -brand-short-name } を少しの間再起動する必要があります`
    - en-US "a quick restart" means a short restart, not an urgent/immediate one; the Japanese 「すぐに」 changes the meaning to urgency.
- `restart-required-multiple-instances-answer` — `browser/browser/aboutRestartRequired.ftl` — "can be left on an older version" (possibility) is rendered as a certainty.
    - Current: `開いているものが古いバージョンのままになってしまいます`
    - Source: `If one profile or instance updates while another is still open, the open one can be left on an older version. Restarting keeps everything on the same version.`
    - Suggest: `開いているものが古いバージョンのままになることがあります`
    - en-US uses "can be left"; the Japanese states it as a definite outcome.
- `fire-button-panel-choose-description` — `browser/browser/browser.ftl` — The Japanese tells the user to choose the data they want to keep, but the dialog is for choosing which data to delete.
    - Current: `削除したくないデータがある場合は、そのデータの種類を選んでください。`
    - Source: `If you don’t want to delete everything, choose specific data instead.`
    - Suggest: `すべてを削除したくない場合は、代わりに削除するデータを選んでください。`
    - The en-US says 'If you don't want to delete everything, choose specific data instead.' The developer comment on fire-button-panel-choose-link says the next dialog is where the user picks which kinds of data to delete. The Japanese says 'if there is data you don't want to delete, choose that data type', which turns the selection around: it tells the user to pick the data to keep.
- `trustpanel-blocker-description` — `browser/browser/browser.ftl` — trustpanel-blocker-description (browser.ftl) — text copied from trustpanel-etp-description-disabled, adding a condition absent from en-US. → …そのため、できるだけ多くのトラッカーをブロックします。
    - Source: `{ -brand-product-name } thinks companies should follow you less. So we block as many as we can.`
    - Suggest: `…そのため、できるだけ多くのトラッカーをブロックします。`
- `urlbar-result-sports-status-final` — `browser/browser/browser.ftl` — "Final" as a game status (game finished) is translated as 決勝戦 (championship final match).
    - Current: `決勝戦`
    - Source: `Final`
    - Suggest: `試合終了`
    - Here "Final" is a sports status label sitting next to "Live". It means the game is over. 決勝戦 means the final round of a tournament, so every finished game would be wrongly labelled as a championship final.
- `downloads-blocked-potentially-unwanted` — `browser/browser/downloads.ftl` — The hedge "may" is dropped, so the text says the file will definitely harm the computer.
    - Current: `このファイルはあなたのコンピューターに害を及ぼします。`
    - Source: `This file may harm your computer.`
    - Suggest: `このファイルはあなたのコンピューターに害を及ぼす可能性があります。`
    - The en-US says the file "may harm" the computer. The Japanese states the harm as certain.
- `downloads-blocked-uncommon` — `browser/browser/downloads.ftl` — "This file is not commonly downloaded" is rendered as "Opening this file is dangerous".
    - Current: `このファイルを開くのは危険です。`
    - Source: `This file is not commonly downloaded.`
    - Suggest: `このファイルは一般的にダウンロードされていません。`
    - The source only says the file is rarely downloaded. The translation instead says opening it is dangerous, which is a different and much stronger fact.
- `downloads-content-analysis-no-agent-error` — `browser/browser/downloads.ftl` — "is not reachable" is rendered as the agent being unable to reach something.
    - Current: `{ $agent } が到達できなかったため`
    - Source: `File was blocked because { $agent } is not reachable.`
    - Suggest: `{ $agent } に接続できなかったため`
    - The source means the agent cannot be reached. 「が到達できなかった」 makes the agent the one doing the reaching, which reverses who couldn't reach whom.
- `downloads-state-starting` — `browser/browser/downloads.ftl` — An in-progress status ("Starting…") is rendered in the past tense ("Started").
    - Current: `開始しました...`
    - Source: `Starting…`
    - Suggest: `開始しています...`
    - "Starting…" means the download is starting right now. 「開始しました」 says it has already started.
- `downloads-unblock-type-uncommon` — `browser/browser/downloads.ftl` — The clause "may not be safe to open" is missing from the translation.
    - Current: `このファイルは、一般的にはダウンロードされることがないファイルです。`
    - Source: `This file is not commonly downloaded and may not be safe to open. It may contain a virus or make unexpected changes to your programs and settings.`
    - Suggest: `このファイルは一般的にダウンロードされるものではなく、開くと安全でない可能性があります。`
    - The en-US says the file is not commonly downloaded and may not be safe to open. The Japanese drops the safety warning, and it also says the file is generally never downloaded, which is stronger than "not commonly".
- `genai-more-actions-all-off-notice` — `browser/browser/genai.ftl` — The settings path names "Tabs" when the source panel is "Tabs and browsing".
    - Current: `[タブ] から`
    - Source: `You won’t see this menu when you select text. Visit Settings <span data-l10n-name="chevron"></span> Tabs and browsing to show it again.`
    - Suggest: `[タブとブラウジング] から`
    - The source tells users to go to Settings > Tabs and browsing. Cutting the name to "タブ" points them to a section label that does not match the real one.
- `ip-protection-site-rule-duplicate-error` — `browser/browser/ipProtection.ftl` — "rule" is translated as "エラー" (error), so the message says the site already has an error set.
    - Current: `このサイトはすでにエラーが設定されています。`
    - Source: `This site already has a rule.`
    - Suggest: `このサイトにはすでにルールが設定されています。`
    - The en-US is "This site already has a rule.", and the comment says it is shown when the typed site already has a rule. The Japanese uses エラー instead of ルール, which garbles the message.
- `ipprotection-bandwidth-upgrade-title` — `browser/browser/ipProtection.ftl` — ipprotection-bandwidth-upgrade-title (ipProtection.ftl) — "Like built-in VPN?" is a question, read as "similar to". → 組み込み VPN が気に入りましたか？ …
    - Source: `Like built-in VPN? Get even more protection outside { -brand-product-name } with { -mozilla-vpn-brand-name }.`
    - Suggest: `組み込み VPN が気に入りましたか？ …`
- `site-rules-description-exclusion` — `browser/browser/ipProtection.ftl` — Status description rendered as an action/instruction instead of a state statement.
    - Current: `このサイトでは VPN をオフにします`
    - Source: `VPN is off for this site`
    - Suggest: `このサイトでは VPN はオフです`
    - The en-US "VPN is off for this site" describes the current state shown in the panel; the Japanese reads as "will turn the VPN off", an action.
- `site-rules-description-inclusion` — `browser/browser/ipProtection.ftl` — Status description rendered as an action/instruction instead of a state statement.
    - Current: `このサイトでは VPN をオンにします`
    - Source: `VPN is on for this site`
    - Suggest: `このサイトでは VPN はオンです`
    - The en-US "VPN is on for this site" describes the current state shown in the panel; the Japanese reads as "will turn the VPN on", an action.
- `refresh-unused-profile-infobar-message` — `browser/browser/newtab/asrouter.ftl` — The "welcome back" greeting is moved to the front and the original sentence order/content is altered.
    - Current: `お久しぶりです！ { -brand-short-name } はしばらく使われていないようです。プロファイルを掃除して新品のようにきれいにしますか？`
    - Source: `It looks like you haven’t started { -brand-short-name } in a while. Do you want to clean it up for a fresh, like-new experience? And by the way, welcome back!`
    - Suggest: `{ -brand-short-name } はしばらく使われていないようです。新品のような状態にするためにクリーンアップしますか？ ところで、お帰りなさい！`
    - en-US ends with "And by the way, welcome back!"; the Japanese relocates it and drops the "by the way" framing.
- `newtab-nova-customization-callout-message` — `browser/browser/newtab/newtab.ftl` — "make the new { -brand-product-name } feel more like yours" rendered as giving the browser a new appearance, losing the personalization meaning.
    - Current: `{ -brand-product-name } を新たな装いにする壁紙やライトテーマ、ダークテーマ`
    - Source: `Explore light or dark themes and wallpapers that make the new { -brand-product-name } feel more like yours.`
    - Suggest: `新しい { -brand-product-name } をより自分らしく感じられるようにする壁紙やライトテーマ、ダークテーマ`
    - The source says the themes/wallpapers make the new browser feel more like the user's own; the ja instead says they give it a new look, and drops "new" as a modifier of the product.
- `newtab-privacy-empty-state-small-message` — `browser/browser/newtab/newtab.ftl` — "Browse to start blocking" is reduced to "Blocking started", dropping the instruction to browse.
    - Current: `ブロック開始。`
    - Source: `Browse to start blocking.`
    - Suggest: `ブラウジングしてブロックを開始しましょう。`
    - The source tells the user that browsing will start blocking; the translation states only 'start of blocking', losing the condition.
- `newtab-recent-searches-empty-recent` — `browser/browser/newtab/newtab.ftl` — Empty-state message turned into a statement that searches are shown, contradicting the empty state.
    - Current: `ここに表示される最近の検索から選んでいつでも再検索できます。`
    - Source: `Recent searches will show here so you can pick them up again anytime.`
    - Suggest: `最近の検索がここに表示され、いつでも再開できます。`
    - The string is shown when there are no recent searches; en-US uses the future "will show here". The Japanese asserts they are displayed here.
- `newtab-recent-searches-just-now` — `browser/browser/newtab/newtab.ftl` — "Just now" (relative time, less than a minute ago) translated as 直前, which means "immediately before" rather than "just now".
    - Current: `直前`
    - Source: `Just now`
    - Suggest: `たった今`
    - The developer comment says this is a relative time for a search made less than a minute ago; the idiomatic Japanese is たった今 / ついさっき.
- `newtab-wallpaper-firefox-colorful-sky` — `browser/browser/newtab/newtab.ftl` — "Waves of orange" mistranslated as "orange waving tail".
    - Current: `紫色の夜空を横切るオレンジ色の波打つしっぽ`
    - Source: `Waves of orange across a purple night sky`
    - Suggest: `紫色の夜空を横切るオレンジ色の波`
    - en-US says "Waves of orange across a purple night sky"; しっぽ (tail) is not in the source.
- `newtab-wallpaper-firefox-desert-dark` — `browser/browser/newtab/newtab.ftl` — Adds "looking up at the night sky" which is not in the source.
    - Current: `暗い紫色の砂漠に座って夜空を見上げるキツネ`
    - Source: `A fox sitting in a dark purple desert`
    - Suggest: `暗い紫色の砂漠に座るキツネ`
    - en-US is "A fox sitting in a dark purple desert" with no mention of looking at the sky.
- `newtab-wallpaper-firefox-hills-dark` — `browser/browser/newtab/newtab.ftl` — "running over dark hills" rendered as "running beyond/behind the hills".
    - Current: `暗い丘の向こうを走るキツネ`
    - Source: `A fox running over dark hills`
    - Suggest: `暗い丘の上を走るキツネ`
    - en-US "over dark hills" means across/on top of the hills, not on the far side of them.
- `newtab-wallpaper-firefox-hills-light` — `browser/browser/newtab/newtab.ftl` — "running over light hills" rendered as "running beyond/past the hills".
    - Current: `明るい丘の向こうを走るキツネ`
    - Source: `A fox running over light hills`
    - Suggest: `明るい丘の上を走るキツネ`
    - en-US says the fox runs over (on top of) the light hills; 向こう means "on the far side of", changing the described image.
- `newtab-wallpaper-firefox-orange` — `browser/browser/newtab/newtab.ftl` — Adds "gazing at you" which is not in the source.
    - Current: `オレンジ色の背景の右端からこちらを見つめるキツネ`
    - Source: `A fox at the right edge on an orange background`
    - Suggest: `オレンジ色の背景の右端にいるキツネ`
    - en-US is "A fox at the right edge on an orange background"; there is no mention of the fox looking at the viewer.
- `newtab-wallpaper-your-images-folder` — `browser/browser/newtab/newtab.ftl` — The aria-label renders "Your images, wallpapers that you have saved" as "saved images and wallpapers", losing the appositive explanation.
    - Current: `aria-label: 保存された画像と壁紙`
    - Source: `aria-label: Your images, wallpapers that you have saved`
    - Suggest: `aria-label: 保存された画像、あなたが保存した壁紙`
    - The en-US label names the tile ("Your images") and then explains it ("wallpapers that you have saved"); the Japanese instead lists two separate things (images and wallpapers), which misinforms screen reader users about what the tile contains.
- `newtab-widget-wrexhamafc-view-table` — `browser/browser/newtab/newtab.ftl` — Football "Table" (league standings) is translated as 対戦表 (fixture/match chart).
    - Current: `対戦表`
    - Source: `Table`
    - Suggest: `順位表`
    - Alongside Matches and Fixtures, 'Table' is the league standings table; 対戦表 means a match schedule/bracket, duplicating Fixtures.
- `hnt-card-last-card-header-start` — `browser/browser/newtab/onboarding.ftl` — The header "All set. Go do your thing." has been translated as "You can configure it however you like", which loses both the meaning that setup is complete and the idiom.
    - Current: `思いのままに設定できます。`
    - Source: `All set. Go do your thing.`
    - Suggest: `準備完了です。思いのままにブラウジングしましょう。`
    - "All set" means setup is complete. Per the developer comment, "Go do your thing" is an idiom inviting the user to do what interests them. The Japanese instead tells the user they can configure settings freely, which is a different message.
- `onboarding-minimal-tabs-description` — `browser/browser/newtab/onboarding.ftl` — aria-description translated as an action rather than a description of the depicted browser window.
    - Current: `ブラウザーウィンドウの側面に沿って、タブを最小化されたサイドバー内に小さなアイコンのように表示します。`
    - Source: `aria-description: A browser window displaying tabs as small icons along the side of the screen, in a minimized sidebar.`
    - Suggest: `画面の側面に沿って最小化されたサイドバー内に、タブが小さなアイコンとして表示されたブラウザーウィンドウ`
    - en-US describes an image of a browser window; the Japanese rephrases it as "displays tabs along the side of the browser window", changing the subject and meaning.
- `onboarding-minimal-tabs-tooltip` — `browser/browser/newtab/onboarding.ftl` — Image description translated as an action the browser performs rather than a description of a browser window.
    - Current: `ブラウザーウィンドウの側面に沿って、タブを最小化されたサイドバー内に小さなアイコンのように表示します。`
    - Source: `title: A browser window displaying tabs as small icons along the side of the screen, in a minimized sidebar.`
    - Suggest: `画面の側面に沿って最小化されたサイドバー内に、タブが小さなアイコンとして表示されたブラウザーウィンドウ`
    - en-US describes an image ("A browser window displaying tabs as small icons along the side of the screen"); the Japanese turns the subject into the browser window itself and describes it as an action performed on the window's side.
- `onboarding-refresh-fro-import-header` — `browser/browser/newtab/onboarding.ftl` — "Bring in your data" (import data) is rendered as "We protect your personal data".
    - Current: `個人データを守ります`
    - Source: `Bring in your data`
    - Suggest: `データを引き継ぎましょう`
    - The en-US header invites the user to import their data from another browser; the Japanese instead asserts that the product protects the user's personal data, which the source never says here.
- `onboarding-refresh-fro-import-subtitle` — `browser/browser/newtab/onboarding.ftl` — "It stays yours" (you keep ownership of the data) is rendered as "user data stays only here", a claim about where the data is kept.
    - Current: `ユーザーデータはここにしか残りません。`
    - Source: `It stays yours. { -brand-product-name } never sells personal data.`
    - Suggest: `データはあなたのものです。`
    - The developer comment says the phrase means the user keeps ownership of the imported data. The Japanese instead says the data never leaves this place. That gives a wrong account of where user data goes, and a guarantee Firefox does not make, since data can be synced.
- `onboarding-refresh-fro-theme-header` — `browser/browser/newtab/onboarding.ftl` — "Play with your look" (appearance/theme) translated as "layout".
    - Current: `お好みのレイアウトで楽しもう`
    - Source: `Play with your look`
    - Suggest: `お好みの見た目で楽しもう`
    - The string is about the theme/appearance, not the layout; レイアウト is used for the separate tab-layout strings and confuses the two.
- `perm-canvas-site-prompt` — `browser/browser/permissions.ftl` — "{ $host } の" makes the canvas data belong to the site instead of letting the site use the user's data.
    - Current: `{ $host } の HTML5 canvas 画像データの使用を許可しますか？`
    - Source: `Allow { $host } to use your HTML5 canvas image data?`
    - Suggest: `{ $host } に HTML5 canvas 画像データの使用を許可しますか？`
    - The en-US asks whether to allow the host to use the user's canvas image data. With の, the Japanese reads as "allow use of the host's canvas image data".
- `perm-midi-share-sysex-with-file` — `browser/browser/permissions.ftl` — The direction is reversed: the Japanese grants the MIDI devices access to the local file.
    - Current: `MIDI デバイスにローカルファイルへのアクセスと SysEx メッセージの送受信を許可しますか？`
    - Source: `Allow this local file to access your MIDI devices and send/receive SysEx messages?`
    - Suggest: `このローカルファイルに MIDI デバイスへのアクセスと SysEx メッセージの送受信を許可しますか？`
    - The en-US asks whether to allow the local file to access the MIDI devices. The Japanese reverses who gets access.
- `perm-midi-share-sysex-with-site` — `browser/browser/permissions.ftl` — The direction is reversed: the Japanese grants the MIDI devices access to the host.
    - Current: `MIDI デバイスに { $host } へのアクセスと SysEx メッセージの送受信を許可しますか？`
    - Source: `Allow { $host } to access your MIDI devices and send/receive SysEx messages?`
    - Suggest: `{ $host } に MIDI デバイスへのアクセスと SysEx メッセージの送受信を許可しますか？`
    - The en-US asks whether to allow the host to access the MIDI devices and send/receive SysEx messages. The Japanese reverses who gets access.
- `perm-midi-share-with-file` — `browser/browser/permissions.ftl` — The direction is reversed: the Japanese asks whether to let MIDI devices access the local file.
    - Current: `MIDI デバイスにローカルファイルへのアクセスを許可しますか？`
    - Source: `Allow this local file to access your MIDI devices?`
    - Suggest: `このローカルファイルに MIDI デバイスへのアクセスを許可しますか？`
    - The en-US asks whether to allow the local file to access the MIDI devices. The Japanese reverses who gets access.
- `perm-midi-share-with-site` — `browser/browser/permissions.ftl` — The direction is reversed: the Japanese asks whether to let MIDI devices access the site.
    - Current: `MIDI デバイスに { $host } へのアクセスを許可しますか？`
    - Source: `Allow { $host } to access your MIDI devices?`
    - Suggest: `{ $host } に MIDI デバイスへのアクセスを許可しますか？`
    - The en-US asks whether to allow the site to access the user's MIDI devices. The Japanese makes the devices the ones getting access to the host.
- `speech-recognition-model-download-message` — `browser/browser/permissions.ftl` — "the audio never leaves your device" is rendered as "the audio only remains on this device", and "~{ $sizeMB } MB" (approximately) is rendered as "{ $sizeMB } MB or less".
    - Current: `音声はこの端末にしか残りません。セットアップを続けると、音声認識モデル ({ $sizeMB } MB 以下) のデータがダウンロードされます。`
    - Source: `{ -brand-short-name } runs speech recognition locally, so the audio never leaves your device. To set this up, a ~{ $sizeMB } MB download will start when you continue.`
    - Suggest: `音声が端末外に送信されることはありません。セットアップを続けると、音声認識モデル (約 { $sizeMB } MB) のデータがダウンロードされます。`
    - en-US says the audio never leaves the device (not that it is retained on it), and "~" means approximately, not "or less".
- `policy-Authentication2` — `browser/browser/policies/policies-descriptions.ftl` — The policy description wrongly says the HTTP authentication schemes are disabled, when the policy actually configures which schemes are disabled.
    - Current: `ウェブサイトが対応する統合認証を設定します。その HTTP 認証スキームは無効化されます。`
    - Source: `Configure integrated authentication for websites that support it, and which HTTP authentication schemes are disabled.`
    - Suggest: `対応するウェブサイトの統合認証と、無効化する HTTP 認証スキームを設定します。`
    - In en-US, "which HTTP authentication schemes are disabled" is a second thing the policy lets you configure. The Japanese turns it into a statement that those schemes are disabled.
- `containers-sites-card-header` — `browser/browser/preferences/preferences.ftl` — The description translates "a site"/"the site" as "このサイト" (this site), implying a specific site rather than any site in general.
    - Current: `専用コンテナーを選ぶと、{ -brand-short-name } でこのサイトを開く時に毎回このコンテナーが使用されます。`
    - Source: `description: Choose a container for a site and { -brand-short-name } will use it every time the site opens. label: Site-specific containers`
    - Suggest: `サイトごとにコンテナーを選ぶと、{ -brand-short-name } はそのサイトを開くたびに毎回そのコンテナーを使用します。`
    - en-US says "Choose a container for a site and { -brand-short-name } will use it every time the site opens" — generic; the Japanese uses deictic 「この」 referring to a particular site, changing the meaning of this settings card header description.
- `newsletter-sign-up-link` — `browser/browser/preferences/preferences.ftl` — "Sign up" for the newsletter is rendered as account registration instead of subscribing.
    - Current: `アカウント登録`
    - Source: `label: Sign up`
    - Suggest: `購読登録`
    - This link is in the newsletter settings section and signs the user up for the newsletter. It does not create an account.
- `pane-experimental-description4` — `browser/browser/preferences/preferences.ftl` — "could impact how { -brand-short-name } works" is rendered as an assertion that the features will affect Firefox's behavior, dropping the conditional and the "in development and evolving" nuance.
    - Current: `現在開発中ですが、{ -brand-short-name } の動作にインパクトを与えることでしょう。`
    - Source: `Give our experimental features a try! They’re in development and evolving, which could impact how { -brand-short-name } works. We only receive data about your use of these features if you have <a data-l10n-name="data-co…`
    - Suggest: `現在開発中で変化し続けており、{ -brand-short-name } の動作に影響する可能性があります。`
    - en-US states a possibility ("could impact"); the Japanese states it as an expected outcome and omits "evolving".
- `permissions-allow-app-links` — `browser/browser/preferences/preferences.ftl` — The checkbox label became a noun phrase ("sites that allow app links") instead of the action "Allow sites to ask to open app links".
    - Current: `アプリを開くリンクを許可するサイト。`
    - Source: `accesskey: A label: Allow sites to ask to open app links.`
    - Suggest: `サイトがアプリを開くリンクの確認を求めることを許可する`
    - The en-US is a checkbox that lets sites ask to open app links. The Japanese drops both the verb and the 'ask' part, so the setting's meaning is lost.
- `preferences-doh-radio-group` — `browser/browser/preferences/preferences.ftl` — aria-label adds "次のレベルで" (at the following level), which the en-US "using:" does not say.
    - Current: `DNS over HTTPS を次のレベルで有効にします`
    - Source: `aria-label: Enable DNS over HTTPS using:`
    - Suggest: `DNS over HTTPS を次を使用して有効にします`
    - en-US is "Enable DNS over HTTPS using:" — it refers to the provider/method used, not a protection level.
- `security-privacy-issue-warning-safe-browsing` — `browser/browser/preferences/preferences.ftl` — "dangerous and deceptive content" is two categories; ja merges them into one modifier, unlike security-browsing-protection.
    - Source: `description: Your exposure to scams and malware from websites is increased. label: Dangerous and deceptive content is not blocked`
- `settings-keyboard-shortcuts-addressbar-link` — `browser/browser/preferences/preferences.ftl` — "in Search" (the Search settings category) became "when searching".
    - Current: `検索時のアドレスバーの設定をカスタマイズ`
    - Source: `label: Customize address bar settings in Search`
    - Suggest: `[検索] パネルでアドレスバーの設定をカスタマイズ`
    - The developer comment says the link goes to the Search category of settings. "検索時の" means 'address bar settings during search', which is not where the link leads.
- `tabs-group-header2` — `browser/browser/preferences/preferences.ftl` — en-US is the section header "Tabs" ("group" in the ID refers to the preferences groupbox); タブグループ now also collides with the real Tab Groups feature. → タブ Verified.
    - Current: `タブグループ`
    - Source: `label: Tabs`
    - Suggest: `タブ`
- `monitor-breaches-unresolved-description` — `browser/browser/protections.ftl` — monitor-breaches-unresolved-description (protections.ftl) — "taking steps to protect your info" → 段階に進めます ("advance to a stage").
    - Source: `After reviewing breach details and taking steps to protect your info, you can mark breaches as resolved.`
    - Suggest: `段階に進めます`
- `protection-report-page-summary` — `browser/browser/protections.ftl` — dev comment says this variant shows when all protections are off, "which is why we use the word 'can'". ja is byte-identical to protection-report-page-summary-default and asserts active protection. → …プライバシーを保護できます。 Verified.
    - Source: `{ -brand-short-name } can protect your privacy behind the scenes while you browse. This is a personalized summary of those protections, including tools to take control of your online security.`
    - Suggest: `…プライバシーを保護できます。`
- `safeb-blocked-malware-page-short-desc` — `browser/browser/safebrowsing/blockedSite.ftl` — see G and H.
    - Source: `{ -brand-short-name } blocked this page because it might attempt to install malicious software that may steal or delete personal information on your computer.`
- `sidebar-history-sort-option-most-visited` — `browser/browser/sidebar.ftl` — "Most visited" rendered as "most displayed/viewed count" instead of visit count order.
    - Current: `表示回数の多い順`
    - Source: `label: Most visited`
    - Suggest: `訪問回数の多い順`
    - The en-US sorts history by number of visits (visited), not by display count; ja elsewhere uses 訪問回数 for visit count.
- `tab-context-separate-split-view-alt` — `browser/browser/tabbrowser.ftl` — "Separate Tabs" (undo split view) is rendered as "split the tabs", the opposite action.
    - Current: `タブを分割`
    - Source: `accesskey: t label: Separate Tabs`
    - Suggest: `タブの分割を解除`
    - The comment says this separates the two split-view tabs back to normal display; 分割 means 'split', which describes creating the split view, not ending it.
- _…and 67 more; see `state/` for the full list._

### C. Grammar, agreement & spelling

- `browser-neterror-short-desc-unknown-protocol-found` — `browser/browser/aboutNetError.ftl` — Colloquial い-dropping contraction 関連付けられてない in a formal error message.
    - Current: `関連付けられてない`
    - Source: `{ -brand-short-name } doesn’t know how to open this address, because one of the following protocols ({ $protocols }) isn’t associated with any program or is not allowed in this context.`
    - Suggest: `関連付けられていない`
    - The standard written form is 〜ていない; dropping い is casual spoken Japanese and out of place in UI error text.
- `addon-local-install-error-file-access` — `browser/browser/addonNotifications.ftl` — double が: 必要なファイルが変更できなかった → 必要なファイルを変更できなかった (cf. addon-install-error-file-access).
    - Current: `必要なファイルが変更できなかった`
    - Source: `{ $addonName } could not be installed because { -brand-short-name } cannot modify the needed file.`
    - Suggest: `必要なファイルを変更できなかった`
- `backup-service-error-recovery-failed` — `browser/browser/backupSettings.ftl` — { -brand-short-name } に復元できませんでした → は復元できませんでした.
    - Current: `{ -brand-short-name } に復元できませんでした`
    - Source: `heading: { -brand-short-name } couldn’t restore message: Restart { -brand-short-name } and try restoring your backup again.`
    - Suggest: `は復元できませんでした`
- `trustpanel-connection-not-secure-description` — `browser/browser/browser.ftl` — The phrase 盗聴から保護に役立ちます is ungrammatical because it is missing the particle の, and 盗聴 (eavesdropping) does not match "stolen".
    - Current: `盗聴から保護に役立ちます。`
    - Source: `Avoid entering info like passwords or credit cards to help protect them from being stolen.`
    - Suggest: `盗難からの保護に役立ちます。`
    - から保護に is not grammatical Japanese. It needs からの保護に. Also, the source says "stolen", which is 盗難 or 盗まれる, not eavesdropping.
- `contextual-manager-passwords-no-passwords-message` — `browser/browser/contextual-manager.ftl` — active subject 私たち with passive 通知されます → 通知します.
    - Current: `通知されます`
    - Source: `All passwords are encrypted and we’ll watch out for breaches and alerts if you’re affected.`
    - Suggest: `通知します`
- `downloads-blocked-malware` — `browser/browser/downloads.ftl` — Wrong particle: 「このファイルは…が含まれています」 should be 「このファイルには…」.
    - Current: `このファイルはウイルスや`
    - Source: `This file contains a virus or malware.`
    - Suggest: `このファイルにはウイルスや`
    - With 含まれる, the thing that contains something takes 「には」. Using 「は」 here is ungrammatical.
- `ip-protection-bandwidth-left-gb` — `browser/browser/ipProtection.ftl` — browser/browser/ipProtection.ftl — 残り attaches to $maxUsage, giving "of the remaining {max} GB, {left} GB". → { $maxUsage } GB 中、残り { $usageLeft } GB (the pattern already used correctly in ipprotection-message-bandwidth-warning.message).
    - Current: `$maxUsage`
    - Source: `{ $usageLeft } GB of { $maxUsage } GB left`
    - Suggest: `{ $maxUsage } GB 中、残り { $usageLeft } GB`
- `preferences-window-lock-macos` — `browser/browser/preferences/preferences.ftl` — The coordinated list has no verb for the sleep item, so the sentence is ungrammatical.
    - Current: `ロック、スリープ状態、またはスクリーンセーバーが開始された後`
    - Source: `description: { -brand-short-name } will ask for your device password or passkey after your computer locks, goes to sleep, or starts the screen saver. label: Lock Private Windows automatically`
    - Suggest: `ロック、スリープ状態へ移行、またはスクリーンセーバーが開始された後`
    - "スリープ状態" is a bare noun inside a list of events, so it doesn't fit the sentence. The matching lock-screen string (window-lock-private-description-macos) correctly uses "スリープ状態へ移行".
- `protections-vpn-banner-content` — `browser/browser/protections.ftl` — two を: リスクフリーの環境を試してください → 環境で試してください.
    - Current: `リスクフリーの環境を試してください`
    - Source: `Try { -mozilla-vpn-brand-name } risk-free and see why TechRadar says, “its speed, simplicity and low monthly price make it worth a look.”`
    - Suggest: `環境で試してください`
- `report-broken-site-panel-reason-deceptive-moz-box-button` — `browser/browser/reportBrokenSite.ftl` — predicate-less noun (サイトが詐欺) where all siblings are full predicates. → サイトが詐欺的である
    - Current: `サイトが詐欺`
    - Source: `label: Site is deceptive`
    - Suggest: `サイトが詐欺的である`
- `safeb-blocked-malware-page-short-desc` — `browser/browser/safebrowsing/blockedSite.ftl` — あなた個人情報 → あなたの個人情報.
    - Current: `あなた個人情報`
    - Source: `{ -brand-short-name } blocked this page because it might attempt to install malicious software that may steal or delete personal information on your computer.`
    - Suggest: `あなたの個人情報`
- `toolbar-context-menu-reopen-closed-tabs` — `browser/browser/toolbarContextMenu.ftl` — 開きなおす → 開き直す (the form used in tabContextMenu.ftl and recentlyClosed.ftl).
    - Current: `開きなおす`
    - Source: `accesskey: o label: {$tabCount ->} [1] Reopen Closed Tab [other] Reopen Closed Tabs`
    - Suggest: `開き直す`
- `dom-fullscreen-denied-not-focused-tab` — `dom/dom/dom.ftl` — The Japanese says the element is not the focused tab, instead of that it is not in the focused tab.
    - Current: `現在のフォーカスされているタブでない`
    - Source: `Request for fullscreen was denied because requesting element is not in the currently focused tab.`
    - Suggest: `現在フォーカスされているタブ内にない`
    - en-US says the requesting element is not *in* the currently focused tab. 'タブでない' means 'is not the tab', which is ungrammatical here and changes the meaning.
- `html-parser-error-eof-in-public-id` — `dom/dom/htmlparser.ftl` — Two particles are stacked ("がの前に"), so the sentence doesn't parse.
    - Current: `公開識別子がの前にファイル終端に達しました。`
    - Source: `End of file inside public identifier.`
    - Suggest: `公開識別子の途中でファイル終端に達しました。`
    - "End of file inside public identifier": the stray が makes the sentence ungrammatical, and "inside" should be 途中で, as in the other EOF messages.
- `layout-compositor-animation-warning-non-scaling-stroke` — `dom/dom/layout.ftl` — The SVG keyword “non-scaling-stroke” is misspelled as “non-scaling-strokes”.
    - Current: `non-scaling-strokes 要素`
    - Source: `Animations of ‘transform’ on content containing non-scaling-stroke elements cannot be run on the compositor`
    - Suggest: `non-scaling-stroke 要素`
    - The en-US says “non-scaling-stroke”, which is a literal SVG vector-effect value. The extra “s” misspells a code identifier that developers would search for.
- `about-studies-status-disabled` — `toolkit/toolkit/about/aboutStudies.ftl` — Colloquial contraction "実行してません" is ungrammatical in UI register and reads as the agent not running studies rather than "no new studies will run".
    - Current: `新しい調査は実行してません。`
    - Source: `This is a list of studies that you have participated in. No new studies will run.`
    - Suggest: `新しい調査は実行されません。`
    - en-US "No new studies will run." calls for a passive/future statement; "してません" is a casual い-dropped contraction inconsistent with the polite UI register used elsewhere.
- `about-webauthn-logging-scope-note` — `toolkit/toolkit/about/aboutWebauthn.ftl` — The subject 「これは」 does not agree with the passive 「〜のみが記録されます」.
    - Current: `これは { -brand-short-name } ネイティブの CTAP 実装への要求のみが記録されます。`
    - Source: `This only logs requests to the native CTAP implementation of { -brand-short-name }. It does not log requests to platform WebAuthn APIs or browser extensions.`
    - Suggest: `これは { -brand-short-name } ネイティブの CTAP 実装への要求のみを記録します。`
    - The topic 「これは」 needs an active verb such as 「〜のみを記録します」, matching the second sentence 「…は記録しません」. As written, the subject and predicate do not agree.
- `autofill-delete-payment-method-os-prompt-macos` — `toolkit/toolkit/formautofill/formAutofill.ftl` — Typo "支払い時方法" instead of "支払い方法", and the macOS fragment is phrased as a full sentence unlike the source fragment.
    - Current: `保存した支払い時方法情報を削除しようとしています`
    - Source: `delete stored payment method information`
    - Suggest: `保存した支払い方法情報を削除`
    - en-US is the fragment "delete stored payment method information"; the Japanese contains the misspelling 支払い時方法 (extra 時) and adds "しようとしています" which the OS-supplied prefix already provides.
- `narrate-rate-fast` — `toolkit/toolkit/global/narrate.ftl` — The wrong kanji is used for "speed up": 早く (early) is written where 速く (fast) is needed.
    - Current: `ナレーションを早くする`
    - Source: `title: Speed up narration`
    - Suggest: `ナレーションを速くする`
    - The en-US "Speed up narration" is about speaking rate, which Japanese writes as 速い/速く. 早い/早く refers to time (early or soon), so 早くする is a kanji misuse here.

### D. Terminology, register & consistency

- `about-logins-import-dialog-items-no-change2` — `browser/browser/aboutLogins.ftl` — (not imported) left in English while every sibling uses (インポートされませんでした).
    - Current: `(not imported)`
    - Source: `{$count ->} [other] <span>Duplicate entries found:</span> <span data-l10n-name="count">{ $count }</span> <span data-l10n-name="meta">(not imported)</span>`
    - Suggest: `(インポートされませんでした)`
- `aiwindow-input-model-select-button-label-personal` — `browser/browser/aiWindow.ftl` — aiwindow-firstrun-model-personal-label, aiwindow-input-model-select-button-label-personal — browser/browser/aiWindow.ftl — the "Personal" model is パーソナル in aiFeatures.ftl but 私的 here.
    - Source: `Personal`
- `settings-data-toggle-encryption-label2` — `browser/browser/backupSettings.ftl` — same en-US sentence as settings-sensitive-data-encryption-description, but "Back up" → 保護. → バックアップし
    - Source: `description: Back up your passwords and payment methods, plus keep all your data safe with encryption. label: Back up your sensitive data`
    - Suggest: `保護`
- `menu-share-mac-picker-multiple` — `browser/browser/browser.ftl` — The macOS app name "Mail" is left in English, but Japanese macOS calls it "メール", and "Messages" in the same label is localized.
    - Current: `メッセージ、Mail、他...`
    - Source: `accesskey: M label: Messages, Mail, and More…`
    - Suggest: `メッセージ、メール、他...`
    - The developer comment says "Messages" and "Mail" should match the macOS translation of those app names. The Japanese macOS Mail app is named "メール". The same label already localizes Messages as "メッセージ", so leaving Mail in English is inconsistent.
- `urlbar-result-flight-status-status-inflight` — `browser/browser/browser.ftl` — "In flight" is rendered with 航行中, a term mainly used for ships, instead of the standard aviation term 飛行中.
    - Current: `航行中`
    - Source: `In flight`
    - Suggest: `飛行中`
    - For an aircraft that is in the air, the standard Japanese flight status is 飛行中. 航行中 usually describes a ship underway, so it reads oddly in a flight status display.
- `default-browser-guidance-notification-body-instruction-win10` — `browser/browser/defaultBrowserNotification.ftl` — `default-browser-guidance-notification-body-instruction-win10` quotes “Web ブラウザー” but the string it names, `desktop-entry-generic-name`, reads “ウェブブラウザー”
    - Current: `ステップ 1: Windows の [設定] > [アプリ] > [既定のアプリ] を開きます ステップ 2: “Web ブラウザー” まで下へスクロールします ステップ 3: アイコンをクリックし、{ -brand-short-name } を選んでください`
    - Source: `Step 1: Go to Settings > Default apps Step 2: Scroll down to “Web browser” Step 3: Select and choose { -brand-short-name }`
    - Suggest: `ウェブブラウザー`
    - In the source this string quotes “Web browser”, which is exactly the value of `desktop-entry-generic-name` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `july-jam-body` — `browser/browser/newtab/asrouter.ftl` — july-jam-body vs spotlight-peace-mind-body — browser/browser/newtab/asrouter.ftl — same figure formatted 3000 件以上 and 3,000 以上 in one file.
    - Source: `Every month, { -brand-short-name } blocks an average of 3,000+ trackers per user, giving you safe, speedy access to the good internet.`
- `newtab-picture-image-alt` — `browser/browser/newtab/newtab.ftl` — browser/browser/newtab/newtab.ftl — 今日の写真 vs 今日の一枚 in four other strings for the same object.
    - Source: `Wikimedia Commons picture of the day`
    - Suggest: `今日の写真`
- `newtab-stocks-search-input` — `browser/browser/newtab/newtab.ftl` — The placeholder for the search input is rendered as a verb phrase "〜します" instead of a noun/placeholder form.
    - Current: `placeholder: 企業名または銘柄コードで検索します`
    - Source: `aria-label: Search by name or symbol placeholder: Search by name or symbol`
    - Suggest: `placeholder: 企業名または銘柄コードで検索`
    - The developer comment says this is a placeholder text in the input field; the locale convention reserves 〜します for .title tooltips, not placeholders, and the identical aria-label uses the noun form.
- `newtab-weather-menu-change-temperature-units-fahrenheit` — `browser/browser/newtab/newtab.ftl` — browser/browser/newtab/newtab.ftl — ファーレンハイト度 / セルシウス度 vs 華氏 / 摂氏 in the option labels of the same menu.
    - Source: `Switch to Fahrenheit`
    - Suggest: `ファーレンハイト度`
- `safeb-blocked-malware-page-learn-more-sumo` — `browser/browser/safebrowsing/blockedSite.ftl` — "Phishing and Malware Protection" rendered 偽装サイトとマルウェアからの防護機能, differing from its three sibling strings (フィッシング詐欺とマルウェアからの保護機能).
    - Current: `偽装サイトとマルウェアからの防護機能`
    - Source: `Learn more about { -brand-short-name }’s Phishing and Malware Protection at <a data-l10n-name='firefox_support'>support.mozilla.org</a>.`
    - Suggest: `フィッシング詐欺とマルウェアからの保護機能`
- `item-site-prefs` — `browser/browser/sanitize.ftl` — browser/browser/sanitize.ftl — same en-US "Site settings" as サイト設定 and サイトの設定 in one file.
    - Source: `accesskey: i label: Site settings`
    - Suggest: `サイト設定`
- `item-site-settings` — `browser/browser/sanitize.ftl` — browser/browser/sanitize.ftl — same en-US "Site settings" as サイト設定 and サイトの設定 in one file.
    - Source: `accesskey: S label: Site settings`
    - Suggest: `サイト設定`
- `tab-context-reverse-split-view` — `browser/browser/tabbrowser.ftl` — same en-US "Reverse Tabs" is 左右のタブを入れ替える here and タブ順を反転 in split-view-menuitem-reverse-tabs.
    - Current: `左右のタブを入れ替える`
    - Source: `accesskey: r label: Reverse Tabs`
    - Suggest: `タブ順を反転`
- `toolbar-context-menu-bookmark-selected-tab` — `browser/browser/toolbarContextMenu.ftl` — browser/browser/toolbarContextMenu.ftl — ブックマーク... as a verb vs ブックマークに追加... in tabContextMenu.ftl for the same action.
    - Source: `accesskey: T label: Bookmark Selected Tab…`
    - Suggest: `ブックマーク...`
- `boxmodel-properties-hide-label` — `devtools/client/boxmodel.ftl` — This label uses the 〜ます verb form, but the locale convention is the noun or plain form for labels.
    - Current: `隠します`
    - Source: `Hide`
    - Suggest: `非表示`
    - Under the locale conventions, labels use the noun form and only titles use 〜します. This is a short toggle label for Hide.
- `boxmodel-properties-show-label` — `devtools/client/boxmodel.ftl` — This label uses the 〜ます verb form, but the locale convention is the noun form for labels.
    - Current: `表示します`
    - Source: `Show`
    - Suggest: `表示`
    - Under the locale conventions, labels use the noun form and only titles use 〜します. This is a short toggle label for Show.
- `debugger-editor-evaluate-in-console` — `devtools/client/debugger.ftl` — This menu label uses the 〜します form instead of the noun form.
    - Current: `コンソール内で評価します`
    - Source: `accesskey: v label: Evaluate in console`
    - Suggest: `コンソール内で評価`
    - Locale convention: .label uses the noun form and only .title uses 〜します. The neighbouring menu items use the noun form, e.g. 監視式を追加.
- `options-context-inspector` — `devtools/client/toolbox-options.ftl` — the Inspector panel name rendered with the verb for the Inspect action (調査); the same file's tooltips say インスペクター.
    - Current: `調査`
    - Source: `Inspector`
    - Suggest: `インスペクター`
- `toolbox-meatball-menu-splitconsole-label` — `devtools/client/toolbox.ftl` — devtools/client/toolbox.ftl — "Split Console" is 分割コンソール in toolbox-options.ftl. Current コンソールペインを表示/隠す.
    - Source: `Show Split Console`
    - Suggest: `分割コンソール`
- `about-sync-log-search-input` — `toolkit/services/aboutSyncLog.ftl` — The placeholder uses the verb form 「ログを検索します」 instead of the noun/imperative placeholder form.
    - Current: `placeholder: ログを検索します`
    - Source: `aria-label: Search logs placeholder: Search logs`
    - Suggest: `placeholder: ログを検索`
    - The 〜します form is the locale's convention for .title tooltips; a placeholder should use the short noun form as the matching .aria-label does.
- `webext-perms-header-optional-required-perms` — `toolkit/toolkit/global/extensions.ftl` — toolkit/toolkit/global/extensions.ftl — permissions are 権限 elsewhere in the file but 許可/許可設定 here.
    - Source: `New permissions:`
    - Suggest: `権限`

### E. Typography, punctuation & spacing

- `smartwindow-assistant-error-request-blocked-header` — `browser/browser/aiWindowContent.ftl` — { -smart-window-brand-name }がサーバーに → } がサーバーに. Verified.
    - Current: `{ -smart-window-brand-name }がサーバーに`
    - Source: `{ -smart-window-brand-name } couldn’t reach the server. Try a different network, or disable your VPN.`
    - Suggest: `} がサーバーに`
- `downloads-unblock-type-content-analysis-warn` — `browser/browser/downloads.ftl` — The sentence has no closing 。.
    - Current: `安全でないフラグが付けられています`
    - Source: `Your organization uses data-loss prevention software that has flagged this content as unsafe.`
    - Suggest: `安全でないフラグが付けられています。`
    - The locale convention is that sentences end with 。, and the neighbouring strings all do.
- `migration-chrome-windows-password-import-step1` — `browser/browser/migrationWizard.ftl` — browser/browser/migrationWizard.ftl.
    - Source: `Open the main menu <img data-l10n-name="chrome-icon-3dots"/> and go to Passwords and Autofill > Google Password Manager.`
- `mr2022-onboarding-gratitude-subtitle` — `browser/browser/newtab/onboarding.ftl` — I10 — Duplicated text. spotlight-better-internet-body (browser/browser/newtab/asrouter.ftl) — すべての人にとって appears twice in one sentence (cf. mr2022-onboarding-gratitude-subtitle, correct).
    - Source: `Thank you for using { -brand-short-name }, backed by the Mozilla Foundation. With your support, we’re working to make the internet more open, accessible, and better for everyone.`
- `autofill-card-search-term-credit-cards` — `browser/browser/preferences/formAutofill.ftl` — Not a defect: autofill-card-search-term-credit-cards (browser/browser/preferences/formAutofill.ftl) also uses ASCII commas, but its dev comment says it is a never-displayed comma-separated keyword list. Verified.
    - Source: `credit cards, credit, cards, debit cards, debit, wallet, checkout`
- `extension-controlled-enable` — `browser/browser/preferences/preferences.ftl` — translate-attribution, extension-controlled-enable, settings-translations-subpage-never-translate-sites-description, sync-mobile-promo — browser/browser/preferences/preferences.ftl. Verified (translate-attribution).
    - Source: `To enable the extension go to <img data-l10n-name="addons-icon"/> Add-ons in the <img data-l10n-name="menu-icon"/> menu.`
- `settings-translations-subpage-never-translate-sites-description` — `browser/browser/preferences/preferences.ftl` — translate-attribution, extension-controlled-enable, settings-translations-subpage-never-translate-sites-description, sync-mobile-promo — browser/browser/preferences/preferences.ftl. Verified (translate-attribution).
    - Source: `To add a site, open the <img data-l10n-name="translations-icon"/> translation panel, select <img data-l10n-name="settings-icon"/> translation settings, then choose “Never translate this site”`
- `sync-mobile-promo` — `browser/browser/preferences/preferences.ftl` — translate-attribution, extension-controlled-enable, settings-translations-subpage-never-translate-sites-description, sync-mobile-promo — browser/browser/preferences/preferences.ftl. Verified (translate-attribution).
    - Source: `Download Firefox for <img data-l10n-name="android-icon"/> <a data-l10n-name="android-link">Android</a> or <img data-l10n-name="ios-icon"/> <a data-l10n-name="ios-link">iOS</a> to sync with your mobile device.`
- `mui-text-welcome-info-text` — `browser/installer/mui.ftl` — There is a double space after the brand name placeable in user-visible text.
    - Current: `{ $BrandFullNameDA }  のインストール`
    - Source: `This wizard will guide you through the installation of { $BrandFullNameDA }.  It is recommended that you close all other applications before starting Setup. This will make it possible to update relevant system files wit…`
    - Suggest: `{ $BrandFullNameDA } のインストール`
    - A doubled space appears in the displayed text; the locale uses a single space around placeables.
- `debugger-editor-jump-to-generated-location` — `devtools/client/debugger.ftl` — There's a stray space between 生成場所 and の.
    - Current: `生成場所 の位置へジャンプ`
    - Source: `accesskey: m label: Jump to generated location`
    - Suggest: `生成場所の位置へジャンプ`
    - The space looks left over from a placeholder-based string ("%S の位置へ"). Japanese text has no space here, and users can see it.
- `debugger-editor-jump-to-original-location` — `devtools/client/debugger.ftl` — There's a stray space between 元の場所 and の.
    - Current: `元の場所 の位置へジャンプ`
    - Source: `accesskey: m label: Jump to original location`
    - Suggest: `元の場所の位置へジャンプ`
    - The space looks left over from a placeholder-based string. Japanese text has no space here, and users can see it.
- `columnBreakpoint.label` — `devtools/client/debugger.properties` — ASCII comma used between the line and column instead of the fullwidth punctuation convention.
    - Current: `列ブレークポイント: 行 %1$S, 列 %2$S`
    - Source: `Column breakpoint at line %1$S, column %2$S`
    - Suggest: `列ブレークポイント: 行 %1$S、列 %2$S`
    - The ja convention uses fullwidth punctuation; a bare ASCII comma separating clauses in Japanese text is a typography deviation.
- `html-parser-error-no-space-between-doctype-public-keyword-and-quote` — `dom/dom/htmlparser.ftl` — Straight double quotes are used around PUBLIC instead of the locale's curly quotes.
    - Current: `"PUBLIC"`
    - Source: `No space between the doctype “PUBLIC” keyword and the quote.`
    - Suggest: `“PUBLIC”`
    - The ja convention is “ ” quotes, the en-US uses curly quotes, and other translated strings in this file use curly quotes.
- `html-parser-error-no-space-between-doctype-system-keyword-and-quote` — `dom/dom/htmlparser.ftl` — Straight double quotes are used around SYSTEM instead of the locale's curly quotes.
    - Current: `"SYSTEM"`
    - Source: `No space between the doctype “SYSTEM” keyword and the quote.`
    - Suggest: `“SYSTEM”`
    - The ja convention is “ ” quotes, the en-US uses curly quotes, and other translated strings in this file (e.g. “<!--”) use curly quotes.
- `css-unknown-at-rule` — `dom/dom/layout.ftl` — The sentence is missing its closing 。.
    - Current: `パースエラーが発生しました`
    - Source: `Unrecognized at-rule or error parsing at-rule ‘{ $snippet }’.`
    - Suggest: `パースエラーが発生しました。`
    - Locale convention is that sentences end with 。, and every other message in this file does.
- `xslt-aborted` — `dom/dom/xslt.ftl` — dom/dom/xslt.ftl.
    - Source: `XSLT transformation was terminated by <xsl:message>.`
- `console-stacktrace` — `mobile/android/mobile/android/geckoViewConsole.ftl` — two ASCII commas between Japanese-labelled fields. Verified.
    - Source: `Stack trace from { $filename }, function { $functionName }, line { $lineNumber }.`
- `set-password-reenter` — `toolkit/toolkit/preferences/preferences.ftl` — set-password-reenter.label, set-password-reenter-password — toolkit/toolkit/preferences/preferences.ftl — same.
    - Source: `label: Re-enter password:`
- `printui-paper-letter` — `toolkit/toolkit/printing/printUI.ftl` — Not defects — leave as-is: printui-paper-letter / -legal / -tabloid (toolkit/toolkit/printing/printUI.ftl) use " as an inch mark (8.5"x11").
    - Source: `US Letter`
    - Suggest: `-legal`

---

## 4. Appendix

### Dismissed by hand (0)

_Nothing dismissed._

_One line each in `locales/ja/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (0)

_Nothing closed by the fixer._

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/ja/dismissed.txt` brings the finding back now._

### Suppressed as false positives (1)

- **`ja-nsserrors-english`** (1) — nsserrors.ftl is deliberately left untranslated.
    - `psmerr-mitm-detected`

_Suppressions live in `locales/ja/suppressions.yaml`. Removing a rule brings its findings back._

### Withdrawn to date (3)

- `credit-card-doorhanger-save-security-codes-checkbox` — `toolkit/toolkit/formautofill/formAutofill.ftl` — raised by `llm`, withdrawn 2026-11-23
- `ip-protection-site-rules-button` — `browser/browser/ipProtection.ftl` — raised by `llm`, withdrawn 2026-11-05
- `autofill-address-family-name` — `browser/browser/preferences/formAutofill.ftl` — raised by `legacy`, withdrawn 2026-08-21

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (278)

- `tab-groups-onboarding-auto-saved-title` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-12-14
- `webconsole-evaluation-notification-no-original-variable-mapping` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `webconsole-filter-button-chrome-tooltip` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `dom-manifest-image-repeated-purposes` — `dom/dom/manifest.ftl` — fixed 2026-11-16
- `policy-BlockAboutSupport2` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-10-26
- `newtab-stocks-search-button` — `browser/browser/newtab/newtab.ftl` — fixed 2026-10-05
- `newtab-stocks-watchlist-empty-search` — `browser/browser/newtab/newtab.ftl` — fixed 2026-10-05
- `tab-group-editor-action-ungroup` — `browser/browser/tabbrowser.ftl` — fixed 2026-09-14
- `abuse-report-policy-reason-v2` — `toolkit/toolkit/about/abuseReports.ftl` — fixed 2026-08-25
- `about-logins-import-dialog-error-unable-to-read-description` — `browser/browser/aboutLogins.ftl` — fixed 2026-08-24
- `webext-imported-addons` — `browser/browser/addonNotifications.ftl` — fixed 2026-08-24
- `aiwindow-firstrun-memories-subtitle` — `browser/browser/aiWindow.ftl` — fixed 2026-08-24
- `aiwindow-firstrun-memories-title` — `browser/browser/aiWindow.ftl` — fixed 2026-08-24
- `smart-window-confirm-close-tabs` — `browser/browser/aiWindow.ftl` — fixed 2026-08-24
- `aiwindow-memories-callout-description` — `browser/browser/aiWindowContent.ftl` — fixed 2026-08-24
- `smartwindow-nl-retry-group-tabs-message` — `browser/browser/aiWindowContent.ftl` — fixed 2026-08-24
- `sharing-warning-disable-for-session` — `browser/browser/browser.ftl` — fixed 2026-08-24
- `contextual-manager-passwords-vulnerable-password-heading-and-message` — `browser/browser/contextual-manager.ftl` — fixed 2026-08-24
- `customkeys-conflict-confirm` — `browser/browser/customkeys.ftl` — fixed 2026-08-24
- `default-browser-guidance-notification-v2-body` — `browser/browser/defaultBrowserNotification.ftl` — fixed 2026-08-24
- `perplexity-callout-theme-1-subtitle-2` — `browser/browser/featureCallout.ftl` — fixed 2026-08-24
- `windows-10-eos-sync-new-device-title-2` — `browser/browser/featureCallout.ftl` — fixed 2026-08-24
- `firefoxview-dont-remember-history-empty-header-2` — `browser/browser/firefoxView.ftl` — fixed 2026-08-24
- `firefoxview-recentlyclosed-empty-header` — `browser/browser/firefoxView.ftl` — fixed 2026-08-24
- `ip-protection-vpn-upgrade-link` — `browser/browser/ipProtection.ftl` — fixed 2026-08-24
- `menu-history-clear-recent-history` — `browser/browser/menubar.ftl` — fixed 2026-08-24
- `menu-history-synced-tabs` — `browser/browser/menubar.ftl` — fixed 2026-08-24
- `spotlight-better-internet-body` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-08-24
- `spotlight-peace-mind-body` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-08-24
- `mr2022-onboarding-get-started-primary-subtitle` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-08-24
- `onboarding-refresh-pin-set-default-title` — `browser/browser/newtab/onboarding.ftl` — fixed 2026-08-24
- `policy-DisableAppUpdate` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-08-24
- `fonts-langgroup-georgian` — `browser/browser/preferences/fonts.ftl` — fixed 2026-08-24
- `fonts-langgroup-trad-chinese-hk` — `browser/browser/preferences/fonts.ftl` — fixed 2026-08-24
- `appearance-window-density-touch` — `browser/browser/preferences/preferences.ftl` — fixed 2026-08-24
- `home-section` — `browser/browser/preferences/preferences.ftl` — fixed 2026-08-24
- `pane-experimental-description4` — `browser/browser/preferences/preferences.ftl` — fixed 2026-08-24
- `preferences-ai-controls-block-ai-description` — `browser/browser/preferences/preferences.ftl` — fixed 2026-08-24
- `preferences-ai-controls-blocked-message` — `browser/browser/preferences/preferences.ftl` — fixed 2026-08-24
- `preferences-web-appearance-footer` — `browser/browser/preferences/preferences.ftl` — fixed 2026-08-24
