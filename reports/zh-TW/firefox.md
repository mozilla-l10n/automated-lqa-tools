# Firefox l10n QA — zh-TW

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `5a97c93e7c1b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3a1edb37dd02` |
| **Previous run** | 2026-12-14 @ `292f03ca723b` |
| **Mode** | incremental |
| **Strings reviewed this run** | 718 of 18,890 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for zh-TW: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (31)

- `csp-report-only-inline-style-violation` — `dom/dom/csp.ftl` — Report-Only message says the inline style was not applied, but the source says it would be blocked.
    - Current: `由於違反了下列指示：「{ $directive }」，未讓頁面中的行內樣式（{ $effectiveDirective }）生效`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block an inline style ({ $effectiveDirective }) from being applied because it violates the following directive: “{ $directive }”. Consider using a…`
    - Suggest: `由於會違反下列指示：「{ $directive }」，將不會讓頁面中的行內樣式（{ $effectiveDirective }）生效`
    - Report-Only policies do not block anything. The en-US says 'would block', and the sibling Report-Only strings use 會…將. This translation says the style was actually blocked.
- `csp-report-only-event-handler-violation` — `dom/dom/csp.ftl` — Report-Only message says the event handler was not executed, but the source says it would be blocked.
    - Current: `由於違反了下列指示：「{ $directive }」，未讓頁面中的事件監聽器（{ $effectiveDirective }）生效`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block an event handler ({ $effectiveDirective }) from being executed because it violates the following directive: “{ $directive }”. Consider using…`
    - Suggest: `由於會違反下列指示：「{ $directive }」，將不會讓頁面中的事件監聽器（{ $effectiveDirective }）生效`
    - The en-US says 'would block' because Report-Only does not enforce the policy. This translation says the handler was actually blocked.
- `csp-report-only-style-violation` — `dom/dom/csp.ftl` — 'a style' at a source URL is translated as an inline style (行內樣式).
    - Current: `的行內樣式`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a style ({ $effectiveDirective }) at { $source } from being applied because it violates the following directive: “{ $directive }”`
    - Suggest: `的樣式`
    - The source refers to an external style located at { $source }, not an inline one. The non-Report-Only sibling correctly uses 樣式.
- `csp-report-only-script-violation` — `dom/dom/csp.ftl` — 'a script' at a source URL is translated as an inline script (行內指令碼).
    - Current: `的行內指令碼`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block a script ({ $effectiveDirective }) at { $source } from being executed because it violates the following directive: “{ $directive }”`
    - Suggest: `的指令碼`
    - The source refers to an external script located at { $source }. The non-Report-Only sibling correctly uses 指令碼.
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
- `csp-strict-dynamic-without-hash-or-nonce` — `dom/dom/csp.ftl` — Curly single quotes used instead of the locale's corner brackets.
    - Current: `‘strict-dynamic’`
    - Source: `Content-Security-Policy: Keyword ‘strict-dynamic’ within “{ $directive }” with no valid nonce or hash might block all scripts from loading`
    - Suggest: `「strict-dynamic」`
    - The locale convention is corner quotes, and sibling strings render quoted keywords as 「…」.
- `csp-invalid-require-trusted-types-for-count` — `dom/dom/csp.ftl` — The count placeholder sits in front of 收到的, which makes the sentence ungrammatical and makes the number read as the subject.
    - Current: `「require-trusted-types-for」指令：{ $count } 收到的 token 數量無效，預期收到 1 組。`
    - Source: `Content-Security-Policy: Received an invalid number of tokens for the ‘require-trusted-types-for‘ directive: { $count }; expected 1`
    - Suggest: `「require-trusted-types-for」指令收到的 token 數量無效：{ $count }，預期應為 1。`
    - The en-US says the directive received an invalid number of tokens, followed by the count, and that 1 was expected. Putting { $count } in front of 收到的 makes it read as '<number> received token count is invalid', which garbles the sentence. The suggested order matches the sibling string csp-invalid-require-trusted-types-for-value.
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
- `dom-fullscreen-denied-moved-document` — `dom/dom/dom.ftl` — The translation says the element moved the document, rather than that the element moved to another document.
    - Current: `請求的元素已經移動了文件`
    - Source: `Request for fullscreen was denied because requesting element has moved document.`
    - Suggest: `請求的元素已經移動到其他文件`
    - "requesting element has moved document" means the element changed documents; 移動了文件 makes the document the object being moved by the element.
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
- `html-parser-error-no-digits-in-ncr` — `dom/dom/htmlparser.ftl` — Uses the Mainland China term 字符 instead of 字元, and drops "numeric".
    - Current: `字符引用當中沒有數字`
    - Source: `No digits in numeric character reference.`
    - Suggest: `數值字元引用當中沒有數字`
    - zh-TW uses 字元 for "character" elsewhere in this file. The source refers specifically to a numeric character reference.
- `html-parser-error-lt-slash-gt` — `dom/dom/htmlparser.ftl` — A half-width colon followed by a space is used in Chinese text.
    - Current: `可能造成的原因:`
    - Source: `Saw “</>”. Probable causes: Unescaped “<” (escape as “&lt;”) or mistyped end tag.`
    - Suggest: `可能造成的原因：`
    - The locale's convention is full-width punctuation in Chinese text.
- `html-parser-error-lt-slash-gt` — `dom/dom/htmlparser.ftl` — There is a space after the full-width closing parenthesis.
    - Current: `「&lt;」） 或是`
    - Source: `Saw “</>”. Probable causes: Unescaped “<” (escape as “&lt;”) or mistyped end tag.`
    - Suggest: `「&lt;」）或是`
    - The locale's convention is no space next to full-width punctuation.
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
- `html-parser-error-quirky-doctype` — `dom/dom/htmlparser.ftl` — There is a stray space before the full-width period.
    - Current: `詭異的 Doctype 。`
    - Source: `Quirky doctype. Expected “<!DOCTYPE html>”.`
    - Suggest: `詭異的 Doctype。`
    - The locale convention puts no space next to full-width punctuation such as 。.
- `html-parser-error-nested-comment` — `dom/dom/htmlparser.ftl` — A half-width colon and space are used in Chinese text where the locale uses a full-width colon.
    - Current: `可能的原因:`
    - Source: `Saw “<!--” within a comment. Probable cause: Nested comment (not allowed).`
    - Suggest: `可能的原因：`
    - The locale uses full-width punctuation throughout, and this string already uses full-width 「」（）。.
- `layout-scroll-linked-effect-found` — `dom/dom/layout.ftl` — "Scroll-linked" is rendered as linked to the scrollbar (滾動列) rather than to scrolling.
    - Current: `與滾動列連結的定位效果`
    - Source: `This site appears to use a scroll-linked positioning effect. This may not work well with asynchronous panning; see { $url } for further details and to join the discussion on related tools and features!`
    - Suggest: `與捲動連結的定位效果`
    - A scroll-linked positioning effect is driven by scrolling. 滾動列 means "scrollbar", so the message names the wrong thing. 捲動 is also the term used elsewhere in this file, for example 捲動錨點.
- `layout-compositor-animation-warning-transform-svg` — `dom/dom/layout.ftl` — The translation drops that this concerns ‘transform’ animations on elements that have SVG transforms.
    - Current: `元素以 SVG 變形的動畫無法在合成器上執行`
    - Source: `Animations of ‘transform’ on elements with SVG transforms cannot be run on the compositor`
    - Suggest: `對具有 SVG 變形的元素進行「transform」動畫，無法在合成器上執行`
    - The English says that animating the ‘transform’ property on elements that carry SVG transforms cannot run on the compositor. The current text reads as "animations of elements done with SVG transforms", which loses the ‘transform’ property and misstates the condition.
- `css-declaration-dropped` — `dom/dom/layout.ftl` — "Dropped" is rendered as 中斷 (interrupted) instead of discarded.
    - Current: `中斷宣告。`
    - Source: `Declaration dropped.`
    - Suggest: `已捨棄宣告。`
    - The source says the declaration was dropped (discarded/ignored), but 中斷 means interrupted or broken off.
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
- `css-namespace-unexpected-token` — `dom/dom/layout.ftl` — A half-width colon is used where the locale uses full-width punctuation.
    - Current: `token:「`
    - Source: `Unexpected token within @namespace: ‘{ $snippet }’.`
    - Suggest: `token：「`
    - The locale convention is full-width punctuation in Chinese text.
- `css-attribute-selector-unexpected-token` — `dom/dom/layout.ftl` — A half-width colon is used where the locale uses full-width punctuation.
    - Current: `token:「`
    - Source: `Unexpected token in attribute selector: ‘{ $snippet }’.`
    - Suggest: `token：「`
    - The locale convention is full-width punctuation in Chinese text.
- `colorpicker-tooltip-alpha-slider-title` — `devtools/client/colorpicker.ftl` — There is a zero-width space (U+200B) between 透 and 明 in the Opacity slider title.
    - Current: `透​明度`
    - Source: `Opacity`
    - Suggest: `透明度`
    - An invisible character inside a word is a stray typing error. It can affect text search, copy-paste and screen-reader output, and is not part of the intended text 透明度.
- `profile-selection-rename-prompt` — `toolkit/toolkit/global/profileSelection.ftl` — The prompt ends in a half-width colon instead of the full-width colon the locale uses.
    - Current: `名稱改為:`
    - Source: `Rename the profile “{ $name }” to:`
    - Suggest: `名稱改為：`
    - zh-TW uses full-width punctuation everywhere. A half-width ':' after Chinese text breaks that convention.
- `create-profile-name-invalid-character` — `toolkit/toolkit/global/createProfileWizard.ftl` — The translation leaves out the second sentence, "Please choose a different name."
    - Current: `字元「{ $character }」不能用於設定檔名稱。`
    - Source: `The character “{ $character }” is not allowed in profile names. Please choose a different name.`
    - Suggest: `字元「{ $character }」不能用於設定檔名稱，請換個名字。`
    - The en-US has two sentences: the error and an instruction to choose a different name. The translation keeps only the error. The sibling string create-profile-name-exists keeps its matching instruction (請換個名字).
- `smartwindow-tasks-notification-expired-no-match-body` — `browser/browser/aiWindow.ftl` — "Task" is rendered as 工作 here, while every other Tasks string in this feature uses 任務.
    - Current: `此工作因連續`
    - Source: `{$days ->} [one] This task was automatically paused after { $days } day without a match. You can resume it anytime. [other] This task was automatically paused after { $days } days without a match. You can resume it anyt…`
    - Suggest: `此任務因連續`
    - The same feature uses 任務 for "task" in the panel, form, buttons and page title (建立任務, 刪除任務, 任務名稱). This notification calls the same object 工作, so it doesn't match the UI where users manage the task.

### ✅ Fixed since the last run (23)

- `about-unloads-last-updated2` — `browser/browser/aboutUnloads.ftl` — Half-width colon used after Chinese text instead of the full-width colon.
    - Current: `最後更新於:`
    - Source: `Last updated: { $date }`
    - Suggest: `最後更新於：`
    - The zh-TW convention is full-width punctuation next to Chinese characters, with no space after it. Here a half-width colon and a space follow 最後更新於.
- `appmenu-update-other-instance-message` — `browser/browser/appMenuNotifications.ftl` — 'A new Firefox update is available' is rendered as 'Firefox has been released'.
    - Current: `{ -brand-shorter-name } 已經推出，但由於`
    - Source: `A new { -brand-shorter-name } update is available, but it can’t be installed because another copy of { -brand-shorter-name } is running. Close it to continue the update, or choose to update anyway (the other copy may no…`
    - Suggest: `已推出新的 { -brand-shorter-name } 更新，但由於`
    - The en-US is about a new update being available. The translation drops 'update' and 'new', so the message is about the product being released.
- `perm-fullscreen-exited` — `browser/browser/permissions.ftl` — This string uses a half-width colon followed by a space instead of the full-width colon used across zh-TW.
    - Current: `已離開 DOM 全螢幕模式:`
    - Source: `Exited DOM fullscreen: permission requests should not be issued while in DOM fullscreen.`
    - Suggest: `已離開 DOM 全螢幕模式：`
    - zh-TW uses full-width punctuation, with no space next to it. The sibling string perm-fullscreen-prompt-canceled correctly uses '：'.
- `notifications-option-when-open` — `browser/browser/preferences/preferences.ftl` — The translation 「啟動時」 usually means "at startup", not "while the browser is open".
    - Current: `當 { -brand-short-name } 啟動時`
    - Source: `label: When { -brand-short-name } is open`
    - Suggest: `當 { -brand-short-name } 開啟時`
    - The developer comment says the site can send notifications only while the browser is running. 「啟動時」 normally means the moment the program launches, so a user could think notifications arrive only at startup. 「開啟時」 or 「執行時」 says "while it is open".
- `about-debugging-browser-version-too-recent` — `devtools/client/aboutdebugging.ftl` — There is a stray space between the full-width closing parenthesis and 還新.
    - Current: `buildID { $localID }） 還新`
    - Source: `The connected browser is more recent ({ $runtimeVersion }, buildID { $runtimeID }) than your { -brand-shorter-name } ({ $localVersion }, buildID { $localID }). This is an unsupported setup and may cause DevTools to fail…`
    - Suggest: `buildID { $localID }）還新`
    - The locale convention says there is never a space between full-width punctuation such as （） and the characters next to it.
- `boxmodel-info-label` — `devtools/client/boxmodel.ftl` — Half-width colon followed by a space used instead of the full-width colon.
    - Current: `尺寸: 寬度`
    - Source: `Dimensions: Width { $width }, height { $height }, position { $position }`
    - Suggest: `尺寸：寬度`
    - Locale convention is full-width punctuation with no surrounding spaces; boxmodel-editable-label in the same file already uses ：.
- `boxmodel-size-label` — `devtools/client/boxmodel.ftl` — Half-width colon followed by a space used instead of the full-width colon.
    - Current: `大小: 寬度`
    - Source: `Size: Width { $width }, height { $height }`
    - Suggest: `大小：寬度`
    - Locale convention is full-width punctuation with no surrounding spaces; boxmodel-editable-label in the same file already uses ：.
- `memory-dominator-tree-state-incremental-fetching-full` — `devtools/client/memory.ftl` — The English word "subtree" is left untranslated inside a translated string, and it isn't in the source.
    - Current: `正在取回 subtree…`
    - Source: `Fetching more…`
    - Suggest: `正在取回更多…`
    - The en-US is "Fetching more…". The translation has untranslated English "subtree" mixed into Chinese text, which is probably left over from an older version of the source.
- `memory-heap-field-total-count` — `devtools/client/memory.ftl` — "Total Count" is rendered as 總計次數 ("total number of times"), but the field counts objects.
    - Current: `總計次數`
    - Source: `(value): Total Count title: The number of reachable objects in this group, including subgroups`
    - Suggest: `總計數量`
    - The tooltip says this is the number of reachable objects, and the sibling field "Count" is 數量. 次數 means a count of occurrences or times, which is wrong here and doesn't match the sibling field.
- `memory-snapshot-state-error-full` — `devtools/client/memory.ftl` — The translation says the error happened while saving the snapshot, but the source says processing.
    - Current: `儲存此快照時發生錯誤。`
    - Source: `There was an error processing this snapshot.`
    - Suggest: `處理此快照時發生錯誤。`
    - en-US 'There was an error processing this snapshot.' is about processing, not saving. 儲存 means 'save', so the error is pinned on the wrong operation.
- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — The translation says census data is being saved, but the source says an aggregate report is being generated.
    - Current: `正在儲存記憶體普查資料…`
    - Source: `Generating aggregate report…`
    - Suggest: `正在產生彙總報告…`
    - en-US 'Generating aggregate report…' describes generating a report, not saving data. The translation appears to be left over from the old 'Saving report…' wording.
- `memory-toolbar-label-by` — `devtools/client/memory.ftl` — The label uses a half-width ASCII colon instead of the full-width colon.
    - Current: `標籤依照:`
    - Source: `Label by:`
    - Suggest: `標籤依照：`
    - zh-TW consistently uses full-width punctuation, so this colon should be '：'.
- `webconsole-menu-open-in-sidebar` — `devtools/shared/webconsole.ftl` — The translation means "inspect the object that is in the sidebar" instead of "inspect the object in the sidebar".
    - Current: `檢測側邊欄中的物件`
    - Source: `accesskey: V label: Inspect object in Sidebar`
    - Suggest: `在側邊欄中檢測物件`
    - In en-US, "in Sidebar" says where the inspection happens: this menu item opens the logged object in the sidebar. The zh-TW makes 側邊欄中 describe the object, which suggests the object is already in the sidebar.
- `a11y-action-uncheck` — `dom/dom/accessible.ftl` — "Uncheck" action rendered as "do not check" instead of "clear the check".
    - Current: `不勾選`
    - Source: `Uncheck`
    - Suggest: `取消勾選`
    - The action clears a checkbox; 不勾選 reads as "don't check"/"not checked" rather than the action of unchecking.
- `a11y-android-role-comboboxlist` — `dom/dom/accessible.ftl` — "Combo box" is rendered with 複選 (multiple-choice), which describes a different kind of control.
    - Current: `複選下拉清單`
    - Source: `combo box list`
    - Suggest: `下拉清單`
    - A combo box is a single-choice dropdown you can also type into, not a multi-select control. 複選 means multiple choice, so screen-reader users hear the wrong control type announced.
- `a11y-android-role-comboboxoption` — `dom/dom/accessible.ftl` — "Combo box option" is rendered with 複選 (multiple-choice), which wrongly calls it a multi-select item.
    - Current: `複選下拉清單項目`
    - Source: `combo box option`
    - Suggest: `下拉清單項目`
    - Same error as comboboxlist: a combo box is not a multi-select control, so 複選 misdescribes the role.
- `a11y-role-tab` — `dom/dom/accessible.ftl` — Role description for a tab button is translated as the keyboard Tab key.
    - Current: `Tab 鍵`
    - Source: `tab`
    - Suggest: `分頁`
    - The developer comment says this is the role description for a tab button (a UI tab), not the Tab key; 「Tab 鍵」 means the keyboard key.
- `about-networking-ssl-tokens-cert-references` — `toolkit/toolkit/about/aboutNetworking.ftl` — Column header for a reference count is translated as 參考資料 ("reference materials").
    - Current: `參考資料`
    - Source: `References`
    - Suggest: `參照次數`
    - Per the developer comment, the column shows the number of times tokens use each certificate, i.e. a reference count; 參考資料 means bibliography/reference materials, which misdescribes the column.
- `about-networking-ssl-tokens-summary-certs-references` — `toolkit/toolkit/about/aboutNetworking.ftl` — "references" (usage references to a stored certificate) is rendered as 參考資料, meaning reference materials.
    - Current: `{ $references } 筆參考資料`
    - Source: `{$references ->} [one] { $references } reference [other] { $references } references`
    - Suggest: `{ $references } 次參照`
    - The developer comment says this is the number of times tokens use a stored certificate, which is a reference count. 參考資料 means reference documents or a bibliography, so the label says something different from the en-US.
- `about-processes-column-cpu-total-tab2` — `toolkit/toolkit/about/aboutProcesses.ftl` — "Tabs that run together" is rendered as tabs "opened together" (一起開啟), which is a different meaning.
    - Current: `一起開啟的分頁`
    - Source: `(value): CPU title: % of total CPU capacity across all cores. Tabs that run together show an estimated share.`
    - Suggest: `同時執行的分頁`
    - The en-US means tabs running together (sharing a process), which is why they can only be measured as a group. 一起開啟 means opened at the same time. The related tooltip about-processes-tab-estimate-tooltip correctly uses 同時執行的分頁.
- `about-processes-column-memory-resident-tab2` — `toolkit/toolkit/about/aboutProcesses.ftl` — "Tabs that run together" is rendered as tabs "opened together" (一起開啟), which is a different meaning.
    - Current: `一起開啟的分頁`
    - Source: `(value): RAM title: Tabs that run together show an estimated share of their memory.`
    - Suggest: `同時執行的分頁`
    - The en-US means tabs running together (sharing a process), not tabs opened at the same time. This is also inconsistent with 同時執行的分頁 in about-processes-tab-estimate-tooltip.
- `profiler-popup-presets-benchmark-description` — `browser/browser/appmenu.ftl` — The sentence opens with a bare 於, which is ungrammatical and looks like a dropped 用 (用於, "used for").
    - Current: `於分析`
    - Source: `Preset for investigating { -brand-shorter-name } performance on benchmarks such as Speedometer, with low overhead.`
    - Suggest: `用於分析`
    - The en-US says "Preset for investigating…". In Chinese, "for (the purpose of)" needs 用於 or 適用於. A bare 於 at the start of the sentence leaves it without a predicate and reads as truncated.
- `perftools-presets-benchmark-description` — `devtools/client/perftools.ftl` — The sentence starts with 於分析, which lacks the verb 用 and leaves the clause ungrammatical.
    - Current: `於分析 { -brand-shorter-name }`
    - Source: `Preset for investigating { -brand-shorter-name } performance on benchmarks such as Speedometer, with low overhead.`
    - Suggest: `用於分析 { -brand-shorter-name }`
    - The en-US "Preset for investigating…" means "used for analysing", which is 用於分析. On its own, 於分析 at the start of the sentence is a broken fragment.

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
| Strings | 18,890 |
| Missing strings | 50 |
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

**50 strings** are not translated yet, concentrated in:

- `browser/browser/aiWindow.ftl` — 40
- `browser/browser/menubar.ftl` — 3
- `dom/dom/layout.ftl` — 2
- `browser/browser/newtab/onboarding.ftl` — 2
- `devtools/client/accessibility.ftl` — 1
- `toolkit/toolkit/about/aboutStudies.ftl` — 1
- `browser/browser/aiWindowContent.ftl` — 1

**Files present but identical to en-US:**

- `toolkit/toolkit/about/aboutMozilla.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `corner` 1210, `straight-double` 25, `curly-single` 10, `curly-double` 6 | **corner** |
| apostrophe | `typographic` 10, `straight` 11 | _mixed_ |
| ellipsis | `char` 459 | **char** |
| dash | `em` 62, `en` 1 | **em** |
| nbsp | `total` 1, `space-before-punctuation` 5 | **space-before-punctuation** |
| fullwidth | `punctuation` 9930 | **punctuation** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

### Proposed conventions — not applied (1)

Recurring reasons in this locale's tool-written dismissals. Nothing here reaches the reviewer until a person adds it to `firefox/locales/zh-TW/conventions.md`; an inferred reason is a model's guess at why a Pontoon reviewer said no.

- 知道了！ is an accepted zh-TW rendering of "Dismiss" on prompt, message and dialog buttons. Do not flag it as unclear or as sounding like acceptance, and do not suggest replacing it. In particular, never suggest 取消, which means "Cancel" and is a different action. Examples: mozac_feature_prompts_save_payment_method_dismiss, ip_protection_settings_message_dismiss and webcompat_reporter_edit_url_dialog_dismiss all keep 知道了！. This applies only to "Dismiss" button labels. A Dismiss string whose translation means something else, such as confirming or saving, is still a defect.
    _Behind it: 3 dismissals, 2 of them rejected in Pontoon._

    - `ip_protection_settings_message_dismiss` (android) — _rejected, reason inferred_: The string ID points to a visible dismiss button on a settings message, not an accessibility description, and 知道了！ is a normal, valid acknowledgement label for that button, so the finding was likely wrong.
    - `webcompat_reporter_edit_url_dialog_dismiss` (android) — _rejected, reason inferred_: Likely rejected because 取消 means "Cancel", which is a different action from "Dismiss"; the original 知道了！ is an acceptable, natural wording for closing the dialog, so the finding is a wording preference, not an error.
    - `mozac_feature_prompts_save_payment_method_dismiss` (android) — _model_: unreliable finding: 知道了！ is a common zh-TW Mozilla rendering for Dismiss buttons on prompts, and nothing shows it would be read as accepting the save.

---

## 3. Open findings (42)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 3 |
| 2 | Wrong content (says something other than the English) | 23 |
| 3 | Degraded language (grammar, spelling, terminology) | 6 |
| 4 | Cosmetic (typography, spacing) | 10 |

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
- `taskbar-tab-title-default` — `browser/browser/taskbartabs.ftl` — The window title '{ $name } in Firefox' reads as the instruction 'Open { $name } with Firefox'.
    - Current: `用 { -brand-full-name } 開啟 { $name }`
    - Source: `{ $name } in { -brand-full-name }`
    - Suggest: `{ $name } — { -brand-full-name }`
    - This is part of the web app's window title. The translation turns a label into a command. taskbar-tab-title-container has the same wording.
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

- `memory-dominator-tree-field-label` — `devtools/client/memory.ftl` — Column label "Dominator" is translated as 標籤 ("label").
    - Current: `標籤`
    - Source: `(value): Dominator title: The label for an object in memory`
    - Suggest: `支配節點`
    - The en-US value is "Dominator", which is the column header in the dominator tree. 標籤 means "label", which only comes from the tooltip text, not from the header itself.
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
- `dom-compat-hack-old-ze` — `dom/dom/deprecations.ftl` — The translation adds "browser detection mechanism", which the en-US does not mention; the source only says the iframe load timing was changed for compatibility with an old ZE editor.
    - Current: `為了相容於舊版 ZE 富格式文字編輯器的瀏覽器偵測機制，`
    - Source: `Altered iframe load event timing for compatibility with an old version of the ZE rich text editor`
    - Suggest: `為了相容於舊版 ZE 富格式文字編輯器，`
    - The en-US says "for compatibility with an old version of the ZE rich text editor" and does not mention browser detection. The phrase seems to have been copied from the Synology File Station string next to it, and it misstates why the compatibility change was made.
- `dom-fullscreen-denied-moved-document` — `dom/dom/dom.ftl` — The translation says the element moved the document, rather than that the element moved to another document.
    - Current: `請求的元素已經移動了文件`
    - Source: `Request for fullscreen was denied because requesting element has moved document.`
    - Suggest: `請求的元素已經移動到其他文件`
    - "requesting element has moved document" means the element changed documents; 移動了文件 makes the document the object being moved by the element.
- `dom-fullscreen-element-removed` — `dom/dom/dom.ftl` — "removed from document" is rendered as removed from the screen (螢幕) instead of the document.
    - Current: `已自螢幕移除全螢幕元素`
    - Source: `Exited fullscreen because fullscreen element was removed from document.`
    - Suggest: `已自文件移除全螢幕元素`
    - The en-US says the fullscreen element was removed from the document; 螢幕 means screen.
- `dom-svg-reference-loop` — `dom/dom/dom.ftl` — The tag name and ID variables are swapped, so the ID is shown as the tag and the tag as the ID.
    - Current: `ID 為「{ $tagName }」的 SVG <{ $id }>`
    - Source: `The SVG <{ $tagName }> with ID “{ $id }” has a reference loop.`
    - Suggest: `ID 為「{ $id }」的 SVG <{ $tagName }>`
    - The source reads 'SVG <{ $tagName }> with ID “{ $id }”'. The translation puts each variable in the other's slot.
- `html-parser-encoding-speculation-fail-meta` — `dom/dom/htmlparser.ftl` — "non-ASCII comments" is rendered as non-ASCII character text instead of comments.
    - Current: `非 ASCII 字元文字`
    - Source: `The start of the document was reparsed, because there were non-ASCII characters before the meta tag that declared the encoding. The meta should be the first child of head without non-ASCII comments before.`
    - Suggest: `非 ASCII 註解`
    - The source specifically says no non-ASCII comments should come before the meta tag. 文字 (text) loses the meaning of an HTML comment, which this locale renders as 註解 elsewhere in this batch.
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
- `css-declaration-dropped` — `dom/dom/layout.ftl` — "Dropped" is rendered as 中斷 (interrupted) instead of discarded.
    - Current: `中斷宣告。`
    - Source: `Declaration dropped.`
    - Suggest: `已捨棄宣告。`
    - The source says the declaration was dropped (discarded/ignored), but 中斷 means interrupted or broken off.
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
- `layout-compositor-animation-warning-transform-svg` — `dom/dom/layout.ftl` — The translation drops that this concerns ‘transform’ animations on elements that have SVG transforms.
    - Current: `元素以 SVG 變形的動畫無法在合成器上執行`
    - Source: `Animations of ‘transform’ on elements with SVG transforms cannot be run on the compositor`
    - Suggest: `對具有 SVG 變形的元素進行「transform」動畫，無法在合成器上執行`
    - The English says that animating the ‘transform’ property on elements that carry SVG transforms cannot run on the compositor. The current text reads as "animations of elements done with SVG transforms", which loses the ‘transform’ property and misstates the condition.
- `layout-scroll-linked-effect-found` — `dom/dom/layout.ftl` — "Scroll-linked" is rendered as linked to the scrollbar (滾動列) rather than to scrolling.
    - Current: `與滾動列連結的定位效果`
    - Source: `This site appears to use a scroll-linked positioning effect. This may not work well with asynchronous panning; see { $url } for further details and to join the discussion on related tools and features!`
    - Suggest: `與捲動連結的定位效果`
    - A scroll-linked positioning effect is driven by scrolling. 滾動列 means "scrollbar", so the message names the wrong thing. 捲動 is also the term used elsewhere in this file, for example 捲動錨點.
- `download-ui-confirm-private-browsing-message` — `toolkit/toolkit/downloads/downloadUI.ftl` — The singular variant uses the plural 「這些檔案」 (these files) for a single download.
    - Current: `[1] 將無法繼續下載這些檔案。`
    - Source: `{$downloadsCount ->} [1] You won’t be able to resume this download. [other] You won’t be able to resume these downloads.`
    - Suggest: `[1] 將無法繼續下載此檔案。`
    - The en-US [1] variant says "this download", but the translation copies the plural wording 「這些」 (these), so it no longer matches the source.
- `create-profile-name-invalid-character` — `toolkit/toolkit/global/createProfileWizard.ftl` — The translation leaves out the second sentence, "Please choose a different name."
    - Current: `字元「{ $character }」不能用於設定檔名稱。`
    - Source: `The character “{ $character }” is not allowed in profile names. Please choose a different name.`
    - Suggest: `字元「{ $character }」不能用於設定檔名稱，請換個名字。`
    - The en-US has two sentences: the error and an instruction to choose a different name. The translation keeps only the error. The sibling string create-profile-name-exists keeps its matching instruction (請換個名字).

### C. Grammar, agreement & spelling

- `restart-required-single-instance-question` — `browser/browser/aboutRestartRequired.ftl` — The product name is hard-coded as 'Firefox' where en-US uses no brand at all.
    - Current: `安裝多種 Firefox`
    - Source: `I don’t use multiple profiles or instances. Why is this happening?`
    - Suggest: `安裝多種 { -brand-short-name }`
    - en-US: 'I don't use multiple profiles or instances.' The locale adds a literal 'Firefox', which will show in Nightly, Developer Edition and other branded builds. The sibling question uses { -brand-short-name }.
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

### D. Terminology, register & consistency

- `about-logins-import-report-row-index` — `browser/browser/aboutLogins.ftl` — 'Row N' is rendered as 'N 行', which reads as 'N rows' rather than 'row number N'.
    - Current: `{ $number } 行`
    - Source: `Row { $number }`
    - Suggest: `第 { $number } 行`
    - This labels a single row index in the import report. Chinese needs the ordinal 第 here. Without it the text reads as a count.
- `smartwindow-tasks-notification-expired-no-match-body` — `browser/browser/aiWindow.ftl` — "Task" is rendered as 工作 here, while every other Tasks string in this feature uses 任務.
    - Current: `此工作因連續`
    - Source: `{$days ->} [one] This task was automatically paused after { $days } day without a match. You can resume it anytime. [other] This task was automatically paused after { $days } days without a match. You can resume it anyt…`
    - Suggest: `此任務因連續`
    - The same feature uses 任務 for "task" in the panel, form, buttons and page title (建立任務, 刪除任務, 任務名稱). This notification calls the same object 工作, so it doesn't match the UI where users manage the task.
- `html-parser-error-char-ref-lacks-semicolon` — `dom/dom/htmlparser.ftl` — Uses the Mainland China term 字符 instead of the zh-TW term 字元 used throughout these strings.
    - Current: `字符引用`
    - Source: `Character reference was not terminated by a semicolon.`
    - Suggest: `字元引用`
    - zh-TW consistently uses 字元 for "character" (e.g. 字元編碼 in the same file); 字符 is the Simplified Chinese term.
- `html-parser-error-no-digits-in-ncr` — `dom/dom/htmlparser.ftl` — Uses the Mainland China term 字符 instead of 字元, and drops "numeric".
    - Current: `字符引用當中沒有數字`
    - Source: `No digits in numeric character reference.`
    - Suggest: `數值字元引用當中沒有數字`
    - zh-TW uses 字元 for "character" elsewhere in this file. The source refers specifically to a numeric character reference.
- `experimental-features-copy-clean-link-description` — `toolkit/toolkit/firefoxlabs/features.ftl` — The feature name 'Copy Clean Link' is written as 「複製乾淨連結」 here but as 「複製乾淨鏈結」 in the label just above it.
    - Current: `「複製乾淨連結」`
    - Source: `Automatically scrub clutter and trackers from your links as you copy them, making the Copy Clean Link feature the default copy.`
    - Suggest: `「複製乾淨鏈結」`
    - This is the name of one feature, quoted in its label and again in its description. Showing two spellings side by side is inconsistent. The label uses 鏈結, which matches the usual zh-TW Mozilla term for 'link', so the description should use the same spelling.

### E. Typography, punctuation & spacing

- `colorpicker-tooltip-alpha-slider-title` — `devtools/client/colorpicker.ftl` — There is a zero-width space (U+200B) between 透 and 明 in the Opacity slider title.
    - Current: `透​明度`
    - Source: `Opacity`
    - Suggest: `透明度`
    - An invisible character inside a word is a stray typing error. It can affect text search, copy-paste and screen-reader output, and is not part of the intended text 透明度.
- `csp-report-invalid-uri` — `dom/dom/csp.ftl` — Half-width colon used instead of a full-width colon.
    - Current: `URI:「`
    - Source: `Content-Security-Policy: Tried to send report to invalid URI: “{ $uri }”`
    - Suggest: `URI：「`
    - The locale uses full-width punctuation, and sibling strings use ：.
- `csp-strict-dynamic-without-hash-or-nonce` — `dom/dom/csp.ftl` — Curly single quotes used instead of the locale's corner brackets.
    - Current: `‘strict-dynamic’`
    - Source: `Content-Security-Policy: Keyword ‘strict-dynamic’ within “{ $directive }” with no valid nonce or hash might block all scripts from loading`
    - Suggest: `「strict-dynamic」`
    - The locale convention is corner quotes, and sibling strings render quoted keywords as 「…」.
- `html-parser-error-lt-slash-gt` — `dom/dom/htmlparser.ftl` — A half-width colon followed by a space is used in Chinese text.
    - Current: `可能造成的原因:`
    - Source: `Saw “</>”. Probable causes: Unescaped “<” (escape as “&lt;”) or mistyped end tag.`
    - Suggest: `可能造成的原因：`
    - The locale's convention is full-width punctuation in Chinese text.
- `html-parser-error-lt-slash-gt` — `dom/dom/htmlparser.ftl` — There is a space after the full-width closing parenthesis.
    - Current: `「&lt;」） 或是`
    - Source: `Saw “</>”. Probable causes: Unescaped “<” (escape as “&lt;”) or mistyped end tag.`
    - Suggest: `「&lt;」）或是`
    - The locale's convention is no space next to full-width punctuation.
- `html-parser-error-nested-comment` — `dom/dom/htmlparser.ftl` — A half-width colon and space are used in Chinese text where the locale uses a full-width colon.
    - Current: `可能的原因:`
    - Source: `Saw “<!--” within a comment. Probable cause: Nested comment (not allowed).`
    - Suggest: `可能的原因：`
    - The locale uses full-width punctuation throughout, and this string already uses full-width 「」（）。.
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
- `css-namespace-unexpected-token` — `dom/dom/layout.ftl` — A half-width colon is used where the locale uses full-width punctuation.
    - Current: `token:「`
    - Source: `Unexpected token within @namespace: ‘{ $snippet }’.`
    - Suggest: `token：「`
    - The locale convention is full-width punctuation in Chinese text.
- `profile-selection-rename-prompt` — `toolkit/toolkit/global/profileSelection.ftl` — The prompt ends in a half-width colon instead of the full-width colon the locale uses.
    - Current: `名稱改為:`
    - Source: `Rename the profile “{ $name }” to:`
    - Suggest: `名稱改為：`
    - zh-TW uses full-width punctuation everywhere. A half-width ':' after Chinese text breaks that convention.

---

## 4. Appendix

### Dismissed by hand (30)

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

### Closed by the fixer (16)

- `STUB_BLURB_FIRST3` — `browser/installer/nsisstrings.properties` — auto-suggest (2026-11-09, string 56cf369f): unreliable finding: Keeping 'Open Web' as a concept term is a plausible stylistic choice, not a clear error.
- `about-networking-ssl-tokens-summary-count` — `toolkit/toolkit/about/aboutNetworking.ftl` — auto-suggest (2026-11-30, string d240f992): unreliable finding: The dead [one] variant mirrors the source structure and is harmless since [other] is shown; removing it is a structural change, not a translation defect.
- `downloads-files-not-downloaded` — `browser/browser/downloads.ftl` — auto-suggest (2026-11-09, string ed64d941): unreliable finding: Dead [one] variant is harmless; the [other] output is correct, and removal requires changing select markup.
- `fxa-menu-device-view-all-synced-tabs` — `browser/browser/appmenu.ftl` — auto-suggest (2026-12-14, string 09526d99): Fluent allows extra variants; the [other] catch-all is correct and is what zh-TW displays, so nothing is wrong.
- `home-prefs-sections-rows-option` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-30, string 9e3b965b): An extra [one] variant is harmless in Fluent; the [other] catch-all is correct and always shown.
- `home-prefs-sections-rows-option-srd` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-12-14, string 9e3b965b): Fluent allows extra variants; the [other] catch-all is correct and is what zh-TW displays.
- `main-context-menu-use-mini-window` — `browser/browser/miniWindow.ftl` — auto-suggest (2026-11-09, string bb628b99): unreliable finding: 段落 is a plausible rendering of Section and the claimed 區域 usage in the overlay header cannot be verified here.
- `memory-tree-map-item-count` — `devtools/client/memory.ftl` — auto-suggest (2026-12-14, string ebcff363): unreliable finding: The [one] variant is identical to [other] and the catch-all is shown, so no user-visible defect exists; removing it would be a structural change.
- `menu-share-copy-links` — `browser/browser/browser.ftl` — auto-suggest (2026-11-09, string 8bf28060): unreliable finding: The unused [one] variant is harmless; the [other] output is correct and removing it would require changing select markup.
- `migration-wizard-progress-success-history` — `browser/browser/migrationWizard.ftl` — auto-suggest (2026-12-14, string 5ad7932b): Fluent allows extra variants; the [other] catch-all is correct and is what zh-TW displays.
- `newtab-custom-row-selector2` — `browser/browser/newtab/newtab.ftl` — auto-suggest (2026-12-14, string 9e3b965b): The [one] and [other] variants are identical, so no text is lost; an extra variant is valid Fluent and the catch-all renders correctly.
- `security-visits-number` — `browser/browser/pageInfo.ftl` — auto-suggest (2026-12-14, string 73239432): For 1 visit the [other] variant renders 有，1 次, identical to the [one] text, so nothing is lost; the extra variant is valid Fluent.
- `site-permissions-open-blocked-popups` — `browser/browser/sitePermissions.ftl` — auto-suggest (2026-11-30, string c3aadeb6): An extra [one] variant is never selected in zh-TW and is harmless; the [other] variant is correct.
- `urlbar-result-dates-countdown` — `browser/browser/browser.ftl` — auto-suggest (2026-11-09, string 95ae0c86): unreliable finding: Dead [one] variant is harmless; the [other] output is correct for all counts, and removal requires changing select markup.
- `urlbar-result-dates-countdown-range` — `browser/browser/browser.ftl` — auto-suggest (2026-11-09, string 71397184): unreliable finding: Dead [one] variant is harmless; the [other] output is correct for all counts, and removal requires changing select markup.
- `urlbar-result-dates-ongoing` — `browser/browser/browser.ftl` — auto-suggest (2026-11-09, string 2ed1f40d): unreliable finding: Dead [one] variant is harmless; the [other] output is correct for all counts, and removal requires changing select markup.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/zh-TW/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (245)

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
- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — fixed 2026-12-21
- `memory-toolbar-label-by` — `devtools/client/memory.ftl` — fixed 2026-12-21
- `perftools-presets-benchmark-description` — `devtools/client/perftools.ftl` — fixed 2026-12-21
- `webconsole-menu-open-in-sidebar` — `devtools/shared/webconsole.ftl` — fixed 2026-12-21
- `a11y-action-uncheck` — `dom/dom/accessible.ftl` — fixed 2026-12-21
- `a11y-android-role-comboboxlist` — `dom/dom/accessible.ftl` — fixed 2026-12-21
- `a11y-android-role-comboboxoption` — `dom/dom/accessible.ftl` — fixed 2026-12-21
- `a11y-role-tab` — `dom/dom/accessible.ftl` — fixed 2026-12-21
- `about-networking-ssl-tokens-cert-references` — `toolkit/toolkit/about/aboutNetworking.ftl` — fixed 2026-12-21
- `about-networking-ssl-tokens-summary-certs-references` — `toolkit/toolkit/about/aboutNetworking.ftl` — fixed 2026-12-21
- `about-processes-column-cpu-total-tab2` — `toolkit/toolkit/about/aboutProcesses.ftl` — fixed 2026-12-21
- `about-processes-column-memory-resident-tab2` — `toolkit/toolkit/about/aboutProcesses.ftl` — fixed 2026-12-21
- `smartwindow-onboarding-model-label` — `browser/browser/aiWindow.ftl` — fixed 2026-12-02
- `toolbar-switcher-customizable-label-v2` — `browser/browser/aiWindow.ftl` — fixed 2026-12-02
- `smartwindow-nl-retry-message` — `browser/browser/aiWindowContent.ftl` — fixed 2026-12-02
- `smartwindow-search-loader-text` — `browser/browser/aiWindowContent.ftl` — fixed 2026-12-02
- `confirmation-hint-tab-group-button-removed` — `browser/browser/confirmationHints.ftl` — fixed 2026-12-02
- `ipprotection-message-default-browser-confirmation` — `browser/browser/ipProtection.ftl` — fixed 2026-12-02
- `ipprotection-summer-promo-offramp-subscription-upsell-description` — `browser/browser/ipProtection.ftl` — fixed 2026-12-02
- `policy-Authentication2` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-02
- `policy-DisableThirdPartyModuleBlocking2` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-12-02
- `tab-context-add-tab-to-group` — `browser/browser/tabbrowser.ftl` — fixed 2026-12-02
- `httpAuthSchemeDisabled` — `browser/chrome/overrides/appstrings.properties` — fixed 2026-12-02
- `mui-text-welcome-info-text` — `browser/installer/mui.ftl` — fixed 2026-12-02
- `MUI_TEXT_WELCOME_INFO_TEXT` — `browser/installer/mui.properties` — fixed 2026-12-02
- `nsis-dir-text` — `browser/installer/override.ftl` — fixed 2026-12-02
- `webconsole-css-warning-elements` — `devtools/shared/webconsole.ftl` — fixed 2026-12-02
- `httpAuthSchemeDisabled` — `dom/chrome/appstrings.properties` — fixed 2026-12-02
- `KillAddonScriptMessage` — `dom/chrome/dom/dom.properties` — fixed 2026-12-02
