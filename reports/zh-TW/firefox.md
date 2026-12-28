# Firefox l10n QA — zh-TW

| | |
|---|---|
| **Generated** | 2026-12-28 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `118010a06852` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `4997043ee311` |
| **Previous run** | 2026-12-22 @ `cecab41b2b34` |
| **Mode** | incremental |
| **Strings reviewed this run** | 185 of 19,055 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for zh-TW: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (11)

- `toolbox-onboarding-page-title` — `devtools/client/toolbox.ftl` — The title says "be careful before adjusting settings!" instead of "Proceed with Caution" about opening Developer Tools.
    - Current: `調整設定前請務必小心！`
    - Source: `Proceed with Caution`
    - Suggest: `請謹慎操作`
    - The en-US title is a general caution before opening Developer Tools. The translation is about adjusting settings, which this page has nothing to do with. It looks like it was copied from another warning page.
- `smartwindow-tasks-page-blocked-title` — `browser/browser/aiWindow.ftl` — "tasks" is dropped, so the title says the whole Smart Window feature is blocked rather than just its tasks.
    - Current: `已封鎖{ -smart-window-brand-name }功能`
    - Source: `{ -smart-window-brand-name } tasks are blocked in AI controls`
    - Suggest: `已封鎖{ -smart-window-brand-name }任務功能`
    - The source says Smart Window tasks are blocked in AI controls. The translation says the Smart Window feature is blocked, which covers more than the source does. Elsewhere the term is rendered 任務功能.
- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — "例如：" shares a line with the first example, although the comment asks for "Examples:" on its own line.
    - Current: `例如：全新 JBL Tune 670NC 耳機`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `例如： 全新 JBL Tune 670NC 耳機`
    - The developer comment says the line breaks are kept on display and asks for "Examples:" and each example to be on separate lines.
- `smartwindow-tasks-chat-setup` — `browser/browser/aiWindow.ftl` — Uses informal 你 instead of the locale's established polite 您.
    - Current: `說明你想查詢的內容`
    - Source: `Let’s create a task to watch this page. The more detail you include about what you’re looking for, the better.`
    - Suggest: `說明您想查詢的內容`
    - All surrounding Smart Window strings address the user with 您; this one switches to 你, breaking the established register.
- `identity-extension-tooltip` — `browser/browser/browser.ftl` — Half-width colon followed by a space instead of a full-width colon.
    - Current: `由擴充套件載入:`
    - Source: `Loaded by extension: { $extensionName }`
    - Suggest: `由擴充套件載入：`
    - The locale uses full-width punctuation (e.g. 驗證機構：{ $issuer } in the neighbouring string); a half-width colon with a trailing space is inconsistent.
- `widget-composer-example-plants` — `browser/browser/customWidgets.ftl` — The Chinese name for monstera is misspelled as 龜貝芋 instead of 龜背芋.
    - Current: `龜貝芋`
    - Source: `label: A plant watering schedule prompt: Make a plant watering schedule that starts with three plants due today: a monstera every 7 days, basil every 2 days and a cactus every 3 weeks. I can add, edit and remove plants…`
    - Suggest: `龜背芋`
    - Monstera is called 龜背芋 (turtle-back taro) in Chinese. Writing 貝 for 背 is a spelling error.
- `widget-composer-example-books` — `browser/browser/customWidgets.ftl` — The character 包 is a typo that makes the clause about rating books ungrammatical.
    - Current: `並且包完成閱讀的書籍打分數`
    - Source: `label: A book reading log prompt: Make a book reading log that starts with Pride and Prejudice at page 120 of 432 and The Hobbit finished with 5 stars. I can add, edit and remove books, update my page and rate finished…`
    - Suggest: `並且為完成閱讀的書籍打分數`
    - The source says 'rate finished books'. 包 makes no sense here. It should be 為 or 幫.
- `widget-composer-example-books` — `browser/browser/customWidgets.ftl` — 'update my page' is translated as updating a web page (頁面) instead of updating the current page number in a book.
    - Current: `更新我的頁面`
    - Source: `label: A book reading log prompt: Make a book reading log that starts with Pride and Prejudice at page 120 of 432 and The Hobbit finished with 5 stars. I can add, edit and remove books, update my page and rate finished…`
    - Suggest: `更新我讀到的頁數`
    - In a reading log, 'update my page' means updating the page the reader has reached, like 'page 120 of 432'. 頁面 means a web page or screen.
- `widget-composer-example-word` — `browser/browser/customWidgets.ftl` — The translation says the user picks the new word each day, but in the source the widget picks it.
    - Current: `讓您可以每天從內建的 30 個詞彙當中挑選出一個新詞彙`
    - Source: `label: A word of the day prompt: Make a word of the day widget that picks a new word each day from a built-in list of 30 words and shows its meaning and an example sentence, with arrows to go back through the past week’…`
    - Suggest: `每天從內建的 30 個詞彙當中挑選出一個新詞彙`
    - The source says the widget 'picks a new word each day from a built-in list'. The translation moves that choice to the user.
- `widget-studio-sign-in-calendar-title` — `browser/browser/customWidgets.ftl` — There are two spaces between 已連續 and the number.
    - Current: `已連續  { $days }`
    - Source: `{$days ->} [one] Morning workout streak: { $days } day [other] Morning workout streak: { $days } days`
    - Suggest: `已連續 { $days }`
    - The locale convention is one space between Chinese characters and a placeholder for a number. Users would see a double space.
- `widget-placeholder-building` — `browser/browser/customWidgets.ftl` — The progress label reads as the command 'Create widget' instead of the status 'Creating your widget'.
    - Current: `建立小工具`
    - Source: `aria-label: Creating your widget`
    - Suggest: `正在建立您的小工具`
    - The developer comment says this labels the placeholder of a widget that is being made. Without 正在, the label sounds like the Create widget button.

### ✅ Fixed since the last run (29)

- `smartwindow-tasks-notification-expired-no-match-body` — `browser/browser/aiWindow.ftl` — "Task" is rendered as 工作 here, while every other Tasks string in this feature uses 任務.
    - Current: `此工作因連續`
    - Source: `{$days ->} [one] This task was automatically paused after { $days } day without a match. You can resume it anytime. [other] This task was automatically paused after { $days } days without a match. You can resume it anyt…`
    - Suggest: `此任務因連續`
    - The same feature uses 任務 for "task" in the panel, form, buttons and page title (建立任務, 刪除任務, 任務名稱). This notification calls the same object 工作, so it doesn't match the UI where users manage the task.
- `csp-invalid-require-trusted-types-for-count` — `dom/dom/csp.ftl` — The count placeholder sits in front of 收到的, which makes the sentence ungrammatical and makes the number read as the subject.
    - Current: `「require-trusted-types-for」指令：{ $count } 收到的 token 數量無效，預期收到 1 組。`
    - Source: `Content-Security-Policy: Received an invalid number of tokens for the ‘require-trusted-types-for‘ directive: { $count }; expected 1`
    - Suggest: `「require-trusted-types-for」指令收到的 token 數量無效：{ $count }，預期應為 1。`
    - The en-US says the directive received an invalid number of tokens, followed by the count, and that 1 was expected. Putting { $count } in front of 收到的 makes it read as '<number> received token count is invalid', which garbles the sentence. The suggested order matches the sibling string csp-invalid-require-trusted-types-for-value.
- `csp-obsolete-block-all-mixed-content` — `dom/dom/csp.ftl` — Misspelling: 混和式 should be 混合式.
    - Current: `混和式內容`
    - Source: `Content-Security-Policy: Ignoring ‘{ $directive }’ because mixed content display upgrading makes block-all-mixed-content obsolete.`
    - Suggest: `混合式內容`
    - The term for 'mixed content' is 混合式內容. 混和 is a typo.
- `csp-report-invalid-uri` — `dom/dom/csp.ftl` — Half-width colon used instead of a full-width colon.
    - Current: `URI:「`
    - Source: `Content-Security-Policy: Tried to send report to invalid URI: “{ $uri }”`
    - Suggest: `URI：「`
    - The locale uses full-width punctuation, and sibling strings use ：.
- `csp-report-only-event-handler-violation` — `dom/dom/csp.ftl` — Report-Only message says the event handler was not executed, but the source says it would be blocked.
    - Current: `由於違反了下列指示：「{ $directive }」，未讓頁面中的事件監聽器（{ $effectiveDirective }）生效`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block an event handler ({ $effectiveDirective }) from being executed because it violates the following directive: “{ $directive }”. Consider using…`
    - Suggest: `由於會違反下列指示：「{ $directive }」，將不會讓頁面中的事件監聽器（{ $effectiveDirective }）生效`
    - The en-US says 'would block' because Report-Only does not enforce the policy. This translation says the handler was actually blocked.
- `csp-report-only-inline-style-violation` — `dom/dom/csp.ftl` — Report-Only message says the inline style was not applied, but the source says it would be blocked.
    - Current: `由於違反了下列指示：「{ $directive }」，未讓頁面中的行內樣式（{ $effectiveDirective }）生效`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block an inline style ({ $effectiveDirective }) from being applied because it violates the following directive: “{ $directive }”. Consider using a…`
    - Suggest: `由於會違反下列指示：「{ $directive }」，將不會讓頁面中的行內樣式（{ $effectiveDirective }）生效`
    - Report-Only policies do not block anything. The en-US says 'would block', and the sibling Report-Only strings use 會…將. This translation says the style was actually blocked.
- `csp-report-only-script-violation` — `dom/dom/csp.ftl` — 'a script' at a source URL is translated as an inline script (行內指令碼).
    - Current: `的行內指令碼`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `的指令碼`
    - The source refers to an external script located at { $source }. The non-Report-Only sibling correctly uses 指令碼.
- `csp-report-only-style-violation` — `dom/dom/csp.ftl` — 'a style' at a source URL is translated as an inline style (行內樣式).
    - Current: `的行內樣式`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a style ({ $effectiveDirective }) at { $source } from being applied because it violates the following directive: “{ $directive }”`
    - Suggest: `的樣式`
    - The source refers to an external style located at { $source }, not an inline one. The non-Report-Only sibling correctly uses 樣式.
- `csp-strict-dynamic-without-hash-or-nonce` — `dom/dom/csp.ftl` — Curly single quotes used instead of the locale's corner brackets.
    - Current: `‘strict-dynamic’`
    - Source: `Content-Security-Policy: Keyword ‘strict-dynamic’ within “{ $directive }” with no valid nonce or hash might block all scripts from loading`
    - Suggest: `「strict-dynamic」`
    - The locale convention is corner quotes, and sibling strings render quoted keywords as 「…」.
- `dom-compat-hack-old-ze` — `dom/dom/deprecations.ftl` — The translation adds "browser detection mechanism", which the en-US does not mention; the source only says the iframe load timing was changed for compatibility with an old ZE editor.
    - Current: `為了相容於舊版 ZE 富格式文字編輯器的瀏覽器偵測機制，`
    - Source: `Altered iframe load event timing for compatibility with an old version of the ZE rich text editor`
    - Suggest: `為了相容於舊版 ZE 富格式文字編輯器，`
    - The en-US says "for compatibility with an old version of the ZE rich text editor" and does not mention browser detection. The phrase seems to have been copied from the Synology File Station string next to it, and it misstates why the compatibility change was made.
- `dom-fullscreen-element-removed` — `dom/dom/dom.ftl` — "removed from document" is rendered as removed from the screen (螢幕) instead of the document.
    - Current: `已自螢幕移除全螢幕元素`
    - Source: `Exited fullscreen because fullscreen element was removed from document.`
    - Suggest: `已自文件移除全螢幕元素`
    - The en-US says the fullscreen element was removed from the document; 螢幕 means screen.
- `html-parser-encoding-speculation-fail-meta` — `dom/dom/htmlparser.ftl` — "non-ASCII comments" is rendered as non-ASCII character text instead of comments.
    - Current: `非 ASCII 字元文字`
    - Source: `The start of the document was reparsed, because there were non-ASCII characters before the meta tag that declared the encoding. The meta should be the first child of head without non-ASCII comments before.`
    - Suggest: `非 ASCII 註解`
    - The source specifically says no non-ASCII comments should come before the meta tag. 文字 (text) loses the meaning of an HTML comment, which this locale renders as 註解 elsewhere in this batch.
- `html-parser-error-char-ref-lacks-semicolon` — `dom/dom/htmlparser.ftl` — Uses the Mainland China term 字符 instead of the zh-TW term 字元 used throughout these strings.
    - Current: `字符引用`
    - Source: `Character reference was not terminated by a semicolon.`
    - Suggest: `字元引用`
    - zh-TW consistently uses 字元 for "character" (e.g. 字元編碼 in the same file); 字符 is the Simplified Chinese term.
- `html-parser-error-eof-without-gt` — `dom/dom/htmlparser.ftl` — Translation says no earlier tag ended with ">" instead of saying the last tag before the end of the file was not closed with ">".
    - Current: `但先前沒有標籤以「>」結束`
    - Source: `Saw end of file without the previous tag ending with “>”. Ignoring tag.`
    - Suggest: `但前一個標籤沒有以「>」結束`
    - en-US "without the previous tag ending with '>'" is about one tag: the one just before the end of the file. 先前沒有標籤 means no earlier tag at all ended with ">", which is a different statement.
- `html-parser-error-image` — `dom/dom/htmlparser.ftl` — The Chinese says a start tag was found inside "image" instead of saying a start tag named "image" was found.
    - Current: `在「image」當中發現了起始標籤。`
    - Source: `Saw a start tag “image”.`
    - Suggest: `發現了「image」起始標籤。`
    - en-US "Saw a start tag 'image'" means the tag itself is <image>. 在「image」當中 means "inside image", which describes a different error.
- `html-parser-error-lt-slash-gt` — `dom/dom/htmlparser.ftl` — There is a space after the full-width closing parenthesis.
    - Current: `「&lt;」） 或是`
    - Source: `Saw “</>”. Probable causes: Unescaped “<” (escape as “&lt;”) or mistyped end tag.`
    - Suggest: `「&lt;」）或是`
    - The locale's convention is no space next to full-width punctuation.
- `html-parser-error-lt-slash-gt` — `dom/dom/htmlparser.ftl` — A half-width colon followed by a space is used in Chinese text.
    - Current: `可能造成的原因:`
    - Source: `Saw “</>”. Probable causes: Unescaped “<” (escape as “&lt;”) or mistyped end tag.`
    - Suggest: `可能造成的原因：`
    - The locale's convention is full-width punctuation in Chinese text.
- `html-parser-error-nested-comment` — `dom/dom/htmlparser.ftl` — A half-width colon and space are used in Chinese text where the locale uses a full-width colon.
    - Current: `可能的原因:`
    - Source: `Saw “<!--” within a comment. Probable cause: Nested comment (not allowed).`
    - Suggest: `可能的原因：`
    - The locale uses full-width punctuation throughout, and this string already uses full-width 「」（）。.
- `html-parser-error-no-digits-in-ncr` — `dom/dom/htmlparser.ftl` — Uses the Mainland China term 字符 instead of 字元, and drops "numeric".
    - Current: `字符引用當中沒有數字`
    - Source: `No digits in numeric character reference.`
    - Suggest: `數值字元引用當中沒有數字`
    - zh-TW uses 字元 for "character" elsewhere in this file. The source refers specifically to a numeric character reference.
- `html-parser-error-quirky-doctype` — `dom/dom/htmlparser.ftl` — There is a stray space before the full-width period.
    - Current: `詭異的 Doctype 。`
    - Source: `Quirky doctype. Expected “<!DOCTYPE html>”.`
    - Suggest: `詭異的 Doctype。`
    - The locale convention puts no space next to full-width punctuation such as 。.
- `css-attribute-selector-unexpected-token` — `dom/dom/layout.ftl` — A half-width colon is used where the locale uses full-width punctuation.
    - Current: `token:「`
    - Source: `Unexpected token in attribute selector: ‘{ $snippet }’.`
    - Suggest: `token：「`
    - The locale convention is full-width punctuation in Chinese text.
- `css-declaration-dropped` — `dom/dom/layout.ftl` — "Dropped" is rendered as 中斷 (interrupted) instead of discarded.
    - Current: `中斷宣告。`
    - Source: `Declaration dropped.`
    - Suggest: `已捨棄宣告。`
    - The source says the declaration was dropped (discarded/ignored), but 中斷 means interrupted or broken off.
- `css-namespace-unexpected-token` — `dom/dom/layout.ftl` — A half-width colon is used where the locale uses full-width punctuation.
    - Current: `token:「`
    - Source: `Unexpected token within @namespace: ‘{ $snippet }’.`
    - Suggest: `token：「`
    - The locale convention is full-width punctuation in Chinese text.
- `css-never-matching-host-selector` — `dom/dom/layout.ftl` — "Is not featureless" is mistranslated as 會有作用 (will have an effect), which contradicts the rest of the sentence.
    - Current: `當中的 :host 選擇器會有作用，不會符合任何項目`
    - Source: `:host selector in ‘{ $snippet }’ is not featureless and will never match. Maybe you intended to use :host()?`
    - Suggest: `當中的 :host 選擇器並非無特徵（featureless），永遠不會符合任何項目`
    - The source says the :host selector is not featureless and so will never match. The translation says it will have an effect, which is wrong and self-contradictory.
- `css-pseudo-class-argument-not-identifier` — `dom/dom/layout.ftl` — Adds "or string", which is not in the source.
    - Current: `應為識別符或字串`
    - Source: `Expected identifier for pseudo-class parameter but found ‘{ $snippet }’.`
    - Suggest: `應為識別符`
    - The source says only that an identifier was expected for the pseudo-class parameter. The added 或字串 changes which values the error message says are allowed.
- `layout-scroll-linked-effect-found` — `dom/dom/layout.ftl` — "Scroll-linked" is rendered as linked to the scrollbar (滾動列) rather than to scrolling.
    - Current: `與滾動列連結的定位效果`
    - Source: `This site appears to use a scroll-linked positioning effect. This may not work well with asynchronous panning; see { $url } for further details and to join the discussion on related tools and features!`
    - Suggest: `與捲動連結的定位效果`
    - A scroll-linked positioning effect is driven by scrolling. 滾動列 means "scrollbar", so the message names the wrong thing. 捲動 is also the term used elsewhere in this file, for example 捲動錨點.
- `mathml-sub-sup-mismatch` — `dom/dom/layout.ftl` — "Incomplete" subscript/superscript pair is translated as "invalid" (無效的) instead of "incomplete".
    - Current: `無效的 subscript/superscript 對`
    - Source: `Invalid markup: Incomplete subscript/superscript pair in <mmultiscripts/>.`
    - Suggest: `不完整的 subscript/superscript 對`
    - The en-US says the pair is incomplete, meaning one half is missing. 無效的 means "invalid", which says the pair is malformed rather than missing a part. That changes what the error message tells the developer.
- `create-profile-name-invalid-character` — `toolkit/toolkit/global/createProfileWizard.ftl` — The translation leaves out the second sentence, "Please choose a different name."
    - Current: `字元「{ $character }」不能用於設定檔名稱。`
    - Source: `The character “{ $character }” is not allowed in profile names. Please choose a different name.`
    - Suggest: `字元「{ $character }」不能用於設定檔名稱，請換個名字。`
    - The en-US has two sentences: the error and an instruction to choose a different name. The translation keeps only the error. The sibling string create-profile-name-exists keeps its matching instruction (請換個名字).
- `profile-selection-rename-prompt` — `toolkit/toolkit/global/profileSelection.ftl` — The prompt ends in a half-width colon instead of the full-width colon the locale uses.
    - Current: `名稱改為:`
    - Source: `Rename the profile “{ $name }” to:`
    - Suggest: `名稱改為：`
    - zh-TW uses full-width punctuation everywhere. A half-width ':' after Chinese text breaks that convention.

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
| Strings | 19,055 |
| Missing strings | 0 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 14 |
| Text quoting a UI label that no longer matches | 0 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | _skipped for this locale_ |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

**Files present but identical to en-US:**

- `toolkit/toolkit/about/aboutMozilla.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `corner` 1223, `straight-double` 25, `curly-single` 9, `curly-double` 6 | **corner** |
| apostrophe | `typographic` 9, `straight` 11 | _mixed_ |
| ellipsis | `char` 460 | **char** |
| dash | `em` 64, `en` 1 | **em** |
| nbsp | `total` 1, `space-before-punctuation` 5 | **space-before-punctuation** |
| fullwidth | `punctuation` 10111 | **punctuation** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

### Proposed conventions — not applied (1)

Recurring reasons in this locale's tool-written dismissals. Nothing here reaches the reviewer until a person adds it to `firefox/locales/zh-TW/conventions.md`; an inferred reason is a model's guess at why a Pontoon reviewer said no.

- For a visible "Dismiss" button on a prompt, message or dialog, 知道了！ is an accepted zh-TW rendering. Do not flag it, and do not suggest replacing it with 取消. 取消 means "Cancel", which is a different action from dismissing. Examples: mozac_feature_prompts_save_payment_method_dismiss, ip_protection_settings_message_dismiss and webcompat_reporter_edit_url_dialog_dismiss all keep 知道了！. Still flag a Dismiss label whose wording would read as accepting or confirming the action the prompt offers, such as agreeing to save.
    _Behind it: 3 dismissals, 2 of them rejected in Pontoon._

    - `ip_protection_settings_message_dismiss` (android) — _rejected, reason inferred_: The string ID points to a visible dismiss button on a settings message, not an accessibility description, and 知道了！ is a normal, valid acknowledgement label for that button, so the finding was likely wrong.
    - `webcompat_reporter_edit_url_dialog_dismiss` (android) — _rejected, reason inferred_: Likely rejected because 取消 means "Cancel", which is a different action from "Dismiss"; the original 知道了！ is an acceptable, natural wording for closing the dialog, so the finding is a wording preference, not an error.
    - `mozac_feature_prompts_save_payment_method_dismiss` (android) — _model_: unreliable finding: 知道了！ is a common zh-TW Mozilla rendering for Dismiss buttons on prompts, and nothing shows it would be read as accepting the save.

---

## 3. Open findings (21)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 2 |
| 2 | Wrong content (says something other than the English) | 12 |
| 3 | Degraded language (grammar, spelling, terminology) | 3 |
| 4 | Cosmetic (typography, spacing) | 4 |

### A. Functional, markup, variables & plurals

- `account-tabs-closed-remotely` — `browser/browser/accounts.ftl` — The word 'tabs' is missing, so the notification reads 'Closed N Firefox(es)'.
    - Current: `已關閉 { $closedCount } 個 { -brand-short-name }`
    - Source: `{$closedCount ->} [one] { $closedCount } { -brand-short-name } tab closed [other] { $closedCount } { -brand-short-name } tabs closed`
    - Suggest: `已關閉 { $closedCount } 個 { -brand-short-name } 分頁`
    - en-US: '{ $closedCount } { -brand-short-name } tabs closed'. The noun 分頁 was dropped, which changes what was closed.
- `genai-settings-chat-localhost-links` — `browser/browser/genai.ftl` — The sentence is reversed: it tells the user to bring their chatbot's llamafile to Mozilla's Innovation group.
    - Current: `將您本機端的私人聊天機器人的 <a data-l10n-name="link1">llamafile</a> 帶到 { -vendor-short-name } 的創新群組使用。`
    - Source: `Bring your own private local chatbot such as <a data-l10n-name="link1">llamafile</a> from { -vendor-short-name }’s Innovation group.`
    - Suggest: `使用您自己的本機私人聊天機器人，例如 { -vendor-short-name } 創新團隊推出的 <a data-l10n-name="link1">llamafile</a>。`
    - en-US: 'Bring your own private local chatbot such as llamafile from Mozilla's Innovation group.' llamafile comes from the Innovation group and is only an example. The translation gets the relationship backwards.
- `MUI_UNTEXT_WELCOME_INFO_TEXT` — `browser/installer/mui.properties` — The uninstall wizard tells the user to close Firefox 'before installing' instead of before uninstalling
    - Current: `安裝前請確定 $BrandFullNameDA 已經關閉。`
    - Source: `This wizard will guide you through the uninstallation of $BrandFullNameDA.  Before starting the uninstallation, make sure $BrandFullNameDA is not running.  $_CLICK`
    - Suggest: `開始移除前請確定 $BrandFullNameDA 已經關閉。`
    - The en-US says 'Before starting the uninstallation, make sure … is not running.' This page belongs to the uninstall wizard, but the Chinese says 安裝前 (before installing).
- `about-glean-label-for-ping-names` — `toolkit/toolkit/about/aboutGlean.ftl` — The code literal 'events' was changed to 'event', and the sentence no longer says the default is a ping
    - Current: `否則預設的 <code>event</code> 指標是 <code>event</code>`
    - Source: `Select from the preceding list the ping your instrumentation is in. If it’s in a <a data-l10n-name="custom-ping-link">custom ping</a>, choose that one. Otherwise, the default for <code>event</code> metrics is the <code>…`
    - Suggest: `否則 <code>event</code> 指標的預設值為 <code>events</code> ping`
    - en-US: 'the default for event metrics is the events ping'. Text inside <code> must not be translated, and the ping is named 'events', not 'event'. The zh-TW also reads as 'the default event metric is event'. A developer following this would pick a ping that doesn't exist.

### B. Mistranslation, reversed meaning, wrong names & brand

- `smartwindow-tasks-page-blocked-title` — `browser/browser/aiWindow.ftl` — "tasks" is dropped, so the title says the whole Smart Window feature is blocked rather than just its tasks.
    - Current: `已封鎖{ -smart-window-brand-name }功能`
    - Source: `{ -smart-window-brand-name } tasks are blocked in AI controls`
    - Suggest: `已封鎖{ -smart-window-brand-name }任務功能`
    - The source says Smart Window tasks are blocked in AI controls. The translation says the Smart Window feature is blocked, which covers more than the source does. Elsewhere the term is rendered 任務功能.
- `widget-composer-example-books` — `browser/browser/customWidgets.ftl` — 'update my page' is translated as updating a web page (頁面) instead of updating the current page number in a book.
    - Current: `更新我的頁面`
    - Source: `label: A book reading log prompt: Make a book reading log that starts with Pride and Prejudice at page 120 of 432 and The Hobbit finished with 5 stars. I can add, edit and remove books, update my page and rate finished…`
    - Suggest: `更新我讀到的頁數`
    - In a reading log, 'update my page' means updating the page the reader has reached, like 'page 120 of 432'. 頁面 means a web page or screen.
- `widget-composer-example-word` — `browser/browser/customWidgets.ftl` — The translation says the user picks the new word each day, but in the source the widget picks it.
    - Current: `讓您可以每天從內建的 30 個詞彙當中挑選出一個新詞彙`
    - Source: `label: A word of the day prompt: Make a word of the day widget that picks a new word each day from a built-in list of 30 words and shows its meaning and an example sentence, with arrows to go back through the past week’…`
    - Suggest: `每天從內建的 30 個詞彙當中挑選出一個新詞彙`
    - The source says the widget 'picks a new word each day from a built-in list'. The translation moves that choice to the user.
- `widget-placeholder-building` — `browser/browser/customWidgets.ftl` — The progress label reads as the command 'Create widget' instead of the status 'Creating your widget'.
    - Current: `建立小工具`
    - Source: `aria-label: Creating your widget`
    - Suggest: `正在建立您的小工具`
    - The developer comment says this labels the placeholder of a widget that is being made. Without 正在, the label sounds like the Create widget button.
- `toolbox-onboarding-page-title` — `devtools/client/toolbox.ftl` — The title says "be careful before adjusting settings!" instead of "Proceed with Caution" about opening Developer Tools.
    - Current: `調整設定前請務必小心！`
    - Source: `Proceed with Caution`
    - Suggest: `請謹慎操作`
    - The en-US title is a general caution before opening Developer Tools. The translation is about adjusting settings, which this page has nothing to do with. It looks like it was copied from another warning page.
- `dom-svg-reference-loop` — `dom/dom/dom.ftl` — The tag name and ID variables are swapped, so the ID is shown as the tag and the tag as the ID.
    - Current: `ID 為「{ $tagName }」的 SVG <{ $id }>`
    - Source: `The SVG <{ $tagName }> with ID “{ $id }” has a reference loop.`
    - Suggest: `ID 為「{ $id }」的 SVG <{ $tagName }>`
    - The source reads 'SVG <{ $tagName }> with ID “{ $id }”'. The translation puts each variable in the other's slot.
- `layout-compositor-animation-warning-transform-svg` — `dom/dom/layout.ftl` — The translation drops that this concerns ‘transform’ animations on elements that have SVG transforms.
    - Current: `元素以 SVG 變形的動畫無法在合成器上執行`
    - Source: `Animations of ‘transform’ on elements with SVG transforms cannot be run on the compositor`
    - Suggest: `對具有 SVG 變形的元素進行「transform」動畫，無法在合成器上執行`
    - The English says that animating the ‘transform’ property on elements that carry SVG transforms cannot run on the compositor. The current text reads as "animations of elements done with SVG transforms", which loses the ‘transform’ property and misstates the condition.
- `download-ui-confirm-private-browsing-message` — `toolkit/toolkit/downloads/downloadUI.ftl` — The singular variant uses the plural 「這些檔案」 (these files) for a single download.
    - Current: `[1] 將無法繼續下載這些檔案。`
    - Source: `{$downloadsCount ->} [1] You won’t be able to resume this download. [other] You won’t be able to resume these downloads.`
    - Suggest: `[1] 將無法繼續下載此檔案。`
    - The en-US [1] variant says "this download", but the translation copies the plural wording 「這些」 (these), so it no longer matches the source.

### C. Grammar, agreement & spelling

- `restart-required-single-instance-question` — `browser/browser/aboutRestartRequired.ftl` — The product name is hard-coded as 'Firefox' where en-US uses no brand at all.
    - Current: `安裝多種 Firefox`
    - Source: `I don’t use multiple profiles or instances. Why is this happening?`
    - Suggest: `安裝多種 { -brand-short-name }`
    - en-US: 'I don't use multiple profiles or instances.' The locale adds a literal 'Firefox', which will show in Nightly, Developer Edition and other branded builds. The sibling question uses { -brand-short-name }.
- `widget-composer-example-books` — `browser/browser/customWidgets.ftl` — The character 包 is a typo that makes the clause about rating books ungrammatical.
    - Current: `並且包完成閱讀的書籍打分數`
    - Source: `label: A book reading log prompt: Make a book reading log that starts with Pride and Prejudice at page 120 of 432 and The Hobbit finished with 5 stars. I can add, edit and remove books, update my page and rate finished…`
    - Suggest: `並且為完成閱讀的書籍打分數`
    - The source says 'rate finished books'. 包 makes no sense here. It should be 為 or 幫.
- `widget-composer-example-plants` — `browser/browser/customWidgets.ftl` — The Chinese name for monstera is misspelled as 龜貝芋 instead of 龜背芋.
    - Current: `龜貝芋`
    - Source: `label: A plant watering schedule prompt: Make a plant watering schedule that starts with three plants due today: a monstera every 7 days, basil every 2 days and a cactus every 3 weeks. I can add, edit and remove plants…`
    - Suggest: `龜背芋`
    - Monstera is called 龜背芋 (turtle-back taro) in Chinese. Writing 貝 for 背 is a spelling error.

### D. Terminology, register & consistency

- `about-logins-import-report-row-index` — `browser/browser/aboutLogins.ftl` — 'Row N' is rendered as 'N 行', which reads as 'N rows' rather than 'row number N'.
    - Current: `{ $number } 行`
    - Source: `Row { $number }`
    - Suggest: `第 { $number } 行`
    - This labels a single row index in the import report. Chinese needs the ordinal 第 here. Without it the text reads as a count.
- `smartwindow-tasks-chat-setup` — `browser/browser/aiWindow.ftl` — Uses informal 你 instead of the locale's established polite 您.
    - Current: `說明你想查詢的內容`
    - Source: `Let’s create a task to watch this page. The more detail you include about what you’re looking for, the better.`
    - Suggest: `說明您想查詢的內容`
    - All surrounding Smart Window strings address the user with 您; this one switches to 你, breaking the established register.

### E. Typography, punctuation & spacing

- `smartwindow-tasks-form-condition` — `browser/browser/aiWindow.ftl` — "例如：" shares a line with the first example, although the comment asks for "Examples:" on its own line.
    - Current: `例如：全新 JBL Tune 670NC 耳機`
    - Source: `description: Describe in detail the change you want to watch for. label: Notify me when placeholder: Examples: New JBL Tune 670NC headphones under $50 (not refurbished). Lasagna recipe appears on blog home.`
    - Suggest: `例如： 全新 JBL Tune 670NC 耳機`
    - The developer comment says the line breaks are kept on display and asks for "Examples:" and each example to be on separate lines.
- `identity-extension-tooltip` — `browser/browser/browser.ftl` — Half-width colon followed by a space instead of a full-width colon.
    - Current: `由擴充套件載入:`
    - Source: `Loaded by extension: { $extensionName }`
    - Suggest: `由擴充套件載入：`
    - The locale uses full-width punctuation (e.g. 驗證機構：{ $issuer } in the neighbouring string); a half-width colon with a trailing space is inconsistent.
- `widget-studio-sign-in-calendar-title` — `browser/browser/customWidgets.ftl` — There are two spaces between 已連續 and the number.
    - Current: `已連續  { $days }`
    - Source: `{$days ->} [one] Morning workout streak: { $days } day [other] Morning workout streak: { $days } days`
    - Suggest: `已連續 { $days }`
    - The locale convention is one space between Chinese characters and a placeholder for a number. Users would see a double space.
- `colorpicker-tooltip-alpha-slider-title` — `devtools/client/colorpicker.ftl` — There is a zero-width space (U+200B) between 透 and 明 in the Opacity slider title.
    - Current: `透​明度`
    - Source: `Opacity`
    - Suggest: `透明度`
    - An invisible character inside a word is a stray typing error. It can affect text search, copy-paste and screen-reader output, and is not part of the intended text 透明度.

---

## 4. Appendix

### Dismissed by hand (31)

- `PENeverMatchingHostSelector` — `dom/chrome/layout/css.properties` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; likely reason (inferred): The suggestion left the English word 'featureless' untranslated in the Chinese text, which is a new error.
- `PostMessageSharedMemoryObjectToCrossOriginWarning` — `dom/chrome/dom/dom.properties` — pontoon-rejected (2026-11-08): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>post is an action verb, not postmessage.</p>
- `a11y-role-section-footer` — `dom/dom/accessible.ftl` — pontoon-rejected (2026-12-18): rejected in Pontoon without comment; reason unclear
- `about-webauthn-auth-info-certifications` — `toolkit/toolkit/about/aboutWebauthn.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `ai-window-learn-from-browsing-activity` — `browser/browser/aiFeatures.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>learn = 了解 is more accurate for this string</p>
- `aiwindow-starter-scroll-start` — `browser/browser/aiWindow.ftl` — pontoon-rejected (2026-12-01): rejected in Pontoon without comment; likely reason (inferred): The finding says the paired "Scroll forward" string is rendered as "scroll down", so changing only this one to 向前捲動 would break the pair; the original 向上捲動 matches its sibling.
- `appmenu-remote-tabs-opensettings` — `browser/browser/appmenu.ftl` — pontoon-rejected (2026-12-01): rejected in Pontoon without comment; reason unclear
- `colorpicker-tooltip-alpha-slider-title` — `devtools/client/inspector.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>no difference from approved string?</p>
- `comboboxlist` — `dom/chrome/accessibility/AccessFu.properties` — pontoon-rejected (2026-11-12): rejected in Pontoon without comment; reason unclear
- `contentanalysis-error-message-dropped-text` — `toolkit/toolkit/contentanalysis/contentanalysis.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `credit-card-label-with-security-code-2` — `toolkit/toolkit/payments/payments.ftl` — pontoon-rejected (2026-11-12): rejected in Pontoon without comment; likely reason (inferred): The suggestion was exactly the same as the original and fixed nothing; the translation has no aria-label for the finding to apply to, so there was nothing new to accept.
- `customize-mode-toolbarspring` — `browser/browser/customizeMode.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `dom-document-write-ignored` — `dom/dom/dom.ftl` — pontoon-rejected (2026-12-01): rejected in Pontoon without comment; reason unclear
- `dom-fullscreen-denied-moved-document` — `dom/dom/dom.ftl` — pontoon-rejected (2026-12-25): rejected in Pontoon without comment; reason unclear
- `experimental-features-media-jxl` — `toolkit/toolkit/firefoxlabs/features.ftl` — pontoon-rejected (2026-11-12): rejected in Pontoon without comment; reason unclear
- `finduri-AgeInMonths-isgreater` — `toolkit/chrome/places/places.properties` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; likely reason (inferred): The suggestion didn't fix the finding: 個月以前 still means '%S months ago', just like the original, so the 'older than' meaning is still missing.
- `memory-toolbar-view-dominators` — `devtools/client/memory.ftl` — pontoon-rejected (2026-12-18): rejected in Pontoon without comment; likely reason (inferred): The suggestion was identical to the existing value, and the 放到表面 wording the finding targets isn't in the translation shown, so the suggestion fixed nothing.
- `menu-application-settings` — `browser/browser/menubar.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `mr2022-onboarding-gratitude-subtitle` — `browser/browser/newtab/onboarding.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `nsis-dir-browse-text` — `browser/installer/override.ftl` — pontoon-rejected (2026-12-01): rejected in Pontoon without comment; reason unclear
- `permission-dialog-remember-file` — `toolkit/toolkit/global/handlerDialog.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `policy-OfferToSaveLoginsDefault` — `browser/browser/policies/policies-descriptions.ftl` — pontoon-rejected (2026-11-12): rejected in Pontoon without comment; reason unclear
- `policy-SkipTermsOfUse2` — `browser/browser/policies/policies-descriptions.ftl` — pontoon-rejected (2026-11-12): rejected in Pontoon without comment; reason unclear
- `preferences-ai-controls-pdfjs-control` — `browser/browser/preferences/preferences.ftl` — pontoon-rejected (2026-12-01): rejected in Pontoon without comment; reason unclear
- `protections-panel-shim-allowed-indicator` — `browser/browser/protectionsPanel.ftl` — pontoon-rejected (2026-12-01): rejected in Pontoon without comment; reason unclear
- `protections-vpn-banner-content` — `browser/browser/protections.ftl` — pontoon-rejected (2026-12-01): rejected in Pontoon without comment; reason unclear
- `support-remote-settings-status-broken` — `toolkit/toolkit/about/aboutSupport.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `sync-engine-tabs2` — `browser/browser/preferences/preferences.ftl` — pontoon-rejected (2026-12-01): rejected in Pontoon without comment; likely reason (inferred): The finding is about the tooltip, but the translation shown is the access key "t" and the suggestion is identical to it, so the fix changes nothing.
- `tab` — `dom/chrome/accessibility/mac/accessible.properties` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; reason unclear
- `underscript` — `dom/chrome/accessibility/AccessFu.properties` — pontoon-rejected (2026-11-12): rejected in Pontoon without comment; reason unclear
- `webauthn-related-origin-create-header` — `toolkit/toolkit/webauthnDialog.ftl` — pontoon-rejected (2026-11-08): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>should keep Passkey intact, as per glossary.</p>

_One line each in `locales/zh-TW/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (19)

- `STUB_BLURB_FIRST3` — `browser/installer/nsisstrings.properties` — auto-suggest (2026-11-09, string 56cf369f): unreliable finding: Keeping 'Open Web' as a concept term is a plausible stylistic choice, not a clear error.
- `about-networking-ssl-tokens-summary-count` — `toolkit/toolkit/about/aboutNetworking.ftl` — auto-suggest (2026-11-30, string d240f992): unreliable finding: The dead [one] variant mirrors the source structure and is harmless since [other] is shown; removing it is a structural change, not a translation defect.
- `downloads-files-not-downloaded` — `browser/browser/downloads.ftl` — auto-suggest (2026-11-09, string ed64d941): unreliable finding: Dead [one] variant is harmless; the [other] output is correct, and removal requires changing select markup.
- `experimental-features-copy-clean-link-description` — `toolkit/toolkit/firefoxlabs/features.ftl` — auto-suggest (2026-12-22, string e9f8aadb): unreliable finding: The label cannot be seen here to confirm it uses 鏈結, and this string itself uses 連結 consistently; 連結 and 鏈結 are equally valid synonyms.
- `fxa-menu-device-view-all-synced-tabs` — `browser/browser/appmenu.ftl` — auto-suggest (2026-12-14, string 09526d99): Fluent allows extra variants; the [other] catch-all is correct and is what zh-TW displays, so nothing is wrong.
- `home-prefs-sections-rows-option` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-30, string 9e3b965b): An extra [one] variant is harmless in Fluent; the [other] catch-all is correct and always shown.
- `home-prefs-sections-rows-option-srd` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-12-14, string 9e3b965b): Fluent allows extra variants; the [other] catch-all is correct and is what zh-TW displays.
- `main-context-menu-use-mini-window` — `browser/browser/miniWindow.ftl` — auto-suggest (2026-11-09, string bb628b99): unreliable finding: 段落 is a plausible rendering of Section and the claimed 區域 usage in the overlay header cannot be verified here.
- `memory-dominator-tree-field-label` — `devtools/client/memory.ftl` — auto-suggest (2026-12-22, string 9847563b): unreliable finding: The column displays object labels and 標籤 looks like a deliberate choice for the header; changing it is a terminology decision, not a clear error.
- `memory-tree-map-item-count` — `devtools/client/memory.ftl` — auto-suggest (2026-12-14, string ebcff363): unreliable finding: The [one] variant is identical to [other] and the catch-all is shown, so no user-visible defect exists; removing it would be a structural change.
- `menu-share-copy-links` — `browser/browser/browser.ftl` — auto-suggest (2026-11-09, string 8bf28060): unreliable finding: The unused [one] variant is harmless; the [other] output is correct and removing it would require changing select markup.
- `migration-wizard-progress-success-history` — `browser/browser/migrationWizard.ftl` — auto-suggest (2026-12-14, string 5ad7932b): Fluent allows extra variants; the [other] catch-all is correct and is what zh-TW displays.
- `newtab-custom-row-selector2` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-12-14, string 9e3b965b): The [one] and [other] variants are identical, so no text is lost; an extra variant is valid Fluent and the catch-all renders correctly.
- `security-visits-number` — `browser/browser/pageInfo.ftl` — auto-suggest (2026-12-14, string 73239432): For 1 visit the [other] variant renders 有，1 次, identical to the [one] text, so nothing is lost; the extra variant is valid Fluent.
- `site-permissions-open-blocked-popups` — `browser/browser/sitePermissions.ftl` — auto-suggest (2026-11-30, string c3aadeb6): An extra [one] variant is never selected in zh-TW and is harmless; the [other] variant is correct.
- `taskbar-tab-title-default` — `browser/browser/taskbartabs.ftl` — auto-suggest (2026-12-22, string 0ca962ed): unreliable finding: Reading the title as a command rather than a label is a stylistic judgment; the current wording is plausibly acceptable for a taskbar tab title.
- `urlbar-result-dates-countdown` — `browser/browser/browser.ftl` — auto-suggest (2026-11-09, string 95ae0c86): unreliable finding: Dead [one] variant is harmless; the [other] output is correct for all counts, and removal requires changing select markup.
- `urlbar-result-dates-countdown-range` — `browser/browser/browser.ftl` — auto-suggest (2026-11-09, string 71397184): unreliable finding: Dead [one] variant is harmless; the [other] output is correct for all counts, and removal requires changing select markup.
- `urlbar-result-dates-ongoing` — `browser/browser/browser.ftl` — auto-suggest (2026-11-09, string 2ed1f40d): unreliable finding: Dead [one] variant is harmless; the [other] output is correct for all counts, and removal requires changing select markup.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/zh-TW/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (274)

- `smartwindow-tasks-notification-expired-no-match-body` — `browser/browser/aiWindow.ftl` — fixed 2026-12-28
- `csp-invalid-require-trusted-types-for-count` — `dom/dom/csp.ftl` — fixed 2026-12-28
- `csp-obsolete-block-all-mixed-content` — `dom/dom/csp.ftl` — fixed 2026-12-28
- `csp-report-invalid-uri` — `dom/dom/csp.ftl` — fixed 2026-12-28
- `csp-report-only-event-handler-violation` — `dom/dom/csp.ftl` — fixed 2026-12-28
- `csp-report-only-inline-style-violation` — `dom/dom/csp.ftl` — fixed 2026-12-28
- `csp-report-only-script-violation` — `dom/dom/csp.ftl` — fixed 2026-12-28
- `csp-report-only-style-violation` — `dom/dom/csp.ftl` — fixed 2026-12-28
- `csp-strict-dynamic-without-hash-or-nonce` — `dom/dom/csp.ftl` — fixed 2026-12-28
- `dom-compat-hack-old-ze` — `dom/dom/deprecations.ftl` — fixed 2026-12-28
- `dom-fullscreen-element-removed` — `dom/dom/dom.ftl` — fixed 2026-12-28
- `html-parser-encoding-speculation-fail-meta` — `dom/dom/htmlparser.ftl` — fixed 2026-12-28
- `html-parser-error-char-ref-lacks-semicolon` — `dom/dom/htmlparser.ftl` — fixed 2026-12-28
- `html-parser-error-eof-without-gt` — `dom/dom/htmlparser.ftl` — fixed 2026-12-28
- `html-parser-error-image` — `dom/dom/htmlparser.ftl` — fixed 2026-12-28
- `html-parser-error-lt-slash-gt` — `dom/dom/htmlparser.ftl` — fixed 2026-12-28
- `html-parser-error-lt-slash-gt` — `dom/dom/htmlparser.ftl` — fixed 2026-12-28
- `html-parser-error-nested-comment` — `dom/dom/htmlparser.ftl` — fixed 2026-12-28
- `html-parser-error-no-digits-in-ncr` — `dom/dom/htmlparser.ftl` — fixed 2026-12-28
- `html-parser-error-quirky-doctype` — `dom/dom/htmlparser.ftl` — fixed 2026-12-28
- `css-attribute-selector-unexpected-token` — `dom/dom/layout.ftl` — fixed 2026-12-28
- `css-declaration-dropped` — `dom/dom/layout.ftl` — fixed 2026-12-28
- `css-namespace-unexpected-token` — `dom/dom/layout.ftl` — fixed 2026-12-28
- `css-never-matching-host-selector` — `dom/dom/layout.ftl` — fixed 2026-12-28
- `css-pseudo-class-argument-not-identifier` — `dom/dom/layout.ftl` — fixed 2026-12-28
- `layout-scroll-linked-effect-found` — `dom/dom/layout.ftl` — fixed 2026-12-28
- `mathml-sub-sup-mismatch` — `dom/dom/layout.ftl` — fixed 2026-12-28
- `create-profile-name-invalid-character` — `toolkit/toolkit/global/createProfileWizard.ftl` — fixed 2026-12-28
- `profile-selection-rename-prompt` — `toolkit/toolkit/global/profileSelection.ftl` — fixed 2026-12-28
- `about-unloads-last-updated2` — `browser/browser/aboutUnloads.ftl` — fixed 2026-12-21
- `appmenu-update-other-instance-message` — `browser/browser/appMenuNotifications.ftl` — fixed 2026-12-21
- `profiler-popup-presets-benchmark-description` — `browser/browser/appmenu.ftl` — fixed 2026-12-21
- `perm-fullscreen-exited` — `browser/browser/permissions.ftl` — fixed 2026-12-21
- `notifications-option-when-open` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-21
- `about-debugging-browser-version-too-recent` — `devtools/client/aboutdebugging.ftl` — fixed 2026-12-21
- `boxmodel-info-label` — `devtools/client/boxmodel.ftl` — fixed 2026-12-21
- `boxmodel-size-label` — `devtools/client/boxmodel.ftl` — fixed 2026-12-21
- `memory-dominator-tree-state-incremental-fetching-full` — `devtools/client/memory.ftl` — fixed 2026-12-21
- `memory-heap-field-total-count` — `devtools/client/memory.ftl` — fixed 2026-12-21
- `memory-snapshot-state-error-full` — `devtools/client/memory.ftl` — fixed 2026-12-21
