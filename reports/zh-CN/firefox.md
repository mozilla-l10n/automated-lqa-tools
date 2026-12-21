# Firefox l10n QA — zh-CN

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `5a97c93e7c1b` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3a1edb37dd02` |
| **Previous run** | 2026-12-14 @ `292f03ca723b` |
| **Mode** | incremental |
| **Strings reviewed this run** | 585 of 18,430 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for zh-CN: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (37)

- `csp-trusted-types-sink-violation` — `dom/dom/csp.ftl` — "Assigning to an injection sink" is rendered as "allocating an injection pool" (分配注入池).
    - Current: `页面设置已阻止分配注入池的操作`
    - Source: `Content-Security-Policy: The page’s settings blocked assigning to an injection sink because it violates the following directive: “require-trusted-types-for ’script’“`
    - Suggest: `页面设置已阻止向注入接收点赋值的操作`
    - In the source, a sink is the endpoint that receives a value and "assigning" means assigning a value. 池 means "pool" and 分配 means "allocate", so the message describes a different operation.
- `csp-report-only-trusted-types-sink-violation` — `dom/dom/csp.ftl` — "Assigning to an injection sink" is rendered as "allocating an injection pool" (分配注入池).
    - Current: `页面设置将阻止分配注入池的操作`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block assigning to an injection sink because it violates the following directive: “require-trusted-types-for ’script’“`
    - Suggest: `页面设置将阻止向注入接收点赋值的操作`
    - Same problem as the non-Report-Only string: 分配注入池 means "allocate an injection pool", not "assign to an injection sink".
- `csp-ignoring-sources-for-directive` — `dom/dom/csp.ftl` — "Ignoring srcs for directive X" is rendered as "ignoring src according to directive X".
    - Current: `将根据指令 ‘{ $directive }’ 忽略 src`
    - Source: `Content-Security-Policy: Ignoring srcs for directive ‘{ $directive }’`
    - Suggest: `将忽略指令“{ $directive }”的 src`
    - The source says the directive's own sources are ignored. 根据 ("according to") makes it sound as if the directive tells the browser to ignore something.
- `csp-ignoring-directive-without-values` — `dom/dom/csp.ftl` — The closing quote is an opening single quote (‘…‘).
    - Current: `‘{ $directive }‘`
    - Source: `Content-Security-Policy: Ignoring ‘{ $directive }’ since it does not contain any parameters.`
    - Suggest: `“{ $directive }”`
    - The quotes don't pair up, and the locale's convention is curly double quotes.
- `dom-deprecated-mathml-math-variant` — `dom/dom/deprecations.ftl` — “on MathML elements” is rendered so that the attribute value reads as the name of a MathML element.
    - Current: `MathML 元素“mathvariant='{ $value }'”已弃用`
    - Source: `“mathvariant='{ $value }'” on MathML elements is deprecated and will be removed at a future date.`
    - Suggest: `MathML 元素上的“mathvariant='{ $value }'”已弃用`
    - The en-US says the mathvariant attribute value used on MathML elements is deprecated. Without 上的 the Chinese reads as a MathML element called “mathvariant='…'”.
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — Straight ASCII double quotes used around allowfullscreen instead of the locale's curly double quotes.
    - Current: `"allowfullscreen"`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `“allowfullscreen”`
    - zh-CN convention is curly double quotes “ ”; the en-US uses typographic quotes too.
- `dom-deprecated-window-full-screen` — `dom/dom/deprecations.ftl` — The ordinary English word "attribute" was left untranslated in an otherwise Chinese sentence.
    - Current: `Window.fullScreen attribute 已弃用`
    - Source: `Window.fullScreen attribute is deprecated and will be removed in the future.`
    - Suggest: `Window.fullScreen 属性已弃用`
    - "attribute" is a plain descriptive word, not part of the API identifier. The locale translates it as 属性 elsewhere, for example in the allowfullscreen string.
- `html-parser-encoding-detector-reload` — `dom/dom/htmlparser.ftl` — The phrase "only late" is missing from the translation, so the message no longer explains why the document was reloaded.
    - Current: `因此编码是凭内容猜测出来的。这会导致文档被重新加载。`
    - Source: `The character encoding of the document was not declared, and the encoding was guessable from content only late. This caused the document to be reloaded. The character encoding needs to be declared in the Content-Type HT…`
    - Suggest: `且直到较晚才能从内容中猜测出编码。这导致文档被重新加载。`
    - en-US says the encoding was guessable from content only late, and that is what caused the reload. The Chinese copies the plain 'guessed from content' wording from html-parser-encoding-no-decl, so the cause of the reload is lost.
- `html-parser-encoding-detector-reload-plain` — `dom/dom/htmlparser.ftl` — The phrase "only late" is missing from the translation, so the message no longer explains why the document was reloaded.
    - Current: `因此编码是凭内容猜测出来的。这会导致文档被重新加载。`
    - Source: `The character encoding of the document was not declared, and the encoding was guessable from content only late. This caused the document to be reloaded. The character encoding needs to be declared in the Content-Type HT…`
    - Suggest: `且直到较晚才能从内容中猜测出编码。这导致文档被重新加载。`
    - en-US says the encoding was guessable from content only late, and that is what caused the reload. The Chinese leaves out the 'late' part, so the cause of the reload is lost.
- `html-parser-error-premature-end-of-comment` — `dom/dom/htmlparser.ftl` — There are extra spaces around the fullwidth-quoted “-->”.
    - Current: `请使用 “-->” 结束注释`
    - Source: `Premature end of comment. Use “-->” to end a comment properly.`
    - Suggest: `请使用“-->”结束注释`
    - Fullwidth curly quotes in Chinese text take no surrounding spaces. The sibling parser messages write it without spaces, e.g. “</”之后.
- `html-parser-error-processing-instruction` — `dom/dom/htmlparser.ftl` — The quoted character sequence lost its "<": the message shows only "?" instead of "<?".
    - Current: `发现“?”`
    - Source: `Saw “<?”. Probable cause: Attempt to use an XML processing instruction in HTML. (XML processing instructions are not supported in HTML.)`
    - Suggest: `发现“<?”`
    - The en-US reports "Saw “<?”". That sequence is what marks an XML processing instruction. Showing only "?" tells the developer about the wrong characters, so the error message is misleading.
- `html-parser-error-unclosed-elements` — `dom/dom/htmlparser.ftl` — Translation says the end tag itself is an open element instead of saying other elements were still open.
    - Current: `但那是开放元素`
    - Source: `End tag “{ $name }” seen, but there were open elements.`
    - Suggest: `但仍有未关闭的元素`
    - en-US: 'but there were open elements'. '那是开放元素' means 'but that is an open element', which is a different fact.
- `html-parser-error-image` — `dom/dom/htmlparser.ftl` — Translation says a start tag was found inside 'image' rather than that the start tag 'image' was seen.
    - Current: `在“image”当中发现了起始标签。`
    - Source: `Saw a start tag “image”.`
    - Suggest: `发现了起始标签“image”。`
    - en-US: 'Saw a start tag "image"'. The tag is named image; nothing appears inside it.
- `html-parser-error-non-space-after-frameset` — `dom/dom/htmlparser.ftl` — Uses the Taiwan term 字元 instead of the zh-CN term 字符.
    - Current: `非空白字元`
    - Source: `Non-space after “frameset”.`
    - Suggest: `非空白字符`
    - 字元 is Traditional-Chinese/Taiwan usage. zh-CN uses 字符, and the same file also uses 非空白符号.
- `html-parser-error-non-space-in-frameset` — `dom/dom/htmlparser.ftl` — Uses the Taiwan term 字元 instead of the zh-CN term 字符.
    - Current: `非空白字元`
    - Source: `Non-space in “frameset”.`
    - Suggest: `非空白字符`
    - 字元 is Taiwan usage. zh-CN uses 字符.
- `html-parser-error-non-space-after-body` — `dom/dom/htmlparser.ftl` — Uses the Taiwan term 字元 instead of the zh-CN term 字符.
    - Current: `非空白字元`
    - Source: `Non-space character after body.`
    - Suggest: `非空白字符`
    - 字元 is Taiwan usage. zh-CN uses 字符.
- `html-parser-error-non-space-in-colgroup-in-fragment` — `dom/dom/htmlparser.ftl` — Uses the Taiwan terms 剖析 and 字元 instead of the zh-CN terms 解析 and 字符.
    - Current: `剖析片段时在“colgroup”当中发现非空白字元`
    - Source: `Non-space in “colgroup” when parsing fragment.`
    - Suggest: `解析片段时在“colgroup”当中发现非空白字符`
    - 剖析 and 字元 are Taiwan usage. zh-CN uses 解析 for parsing and 字符 for character.
- `html-parser-error-non-space-in-noscript-in-head` — `dom/dom/htmlparser.ftl` — Uses the Taiwan term 字元 instead of the zh-CN term 字符.
    - Current: `非空白字元`
    - Source: `Non-space character inside “noscript” inside “head”.`
    - Suggest: `非空白字符`
    - 字元 is Taiwan usage. zh-CN uses 字符.
- `html-parser-error-foo-seen-when-foo-open` — `dom/dom/htmlparser.ftl` — Uses the Taiwan term 型别 instead of the zh-CN term 类型.
    - Current: `相同型别`
    - Source: `Start tag “{ $name }” seen but an element of the same type was already open.`
    - Suggest: `相同类型`
    - 型别 is Taiwan usage. zh-CN uses 类型.
- `html-parser-error-form-when-form-open` — `dom/dom/htmlparser.ftl` — Uses the Taiwan term 巢状 instead of 嵌套, which this file already uses for 'nested'.
    - Current: `巢状表单`
    - Source: `Saw a “form” start tag, but there was already an active “form” element. Nested forms are not allowed. Ignoring the tag.`
    - Suggest: `嵌套表单`
    - 巢状 is Taiwan usage. html-parser-error-nested-comment in the same file renders 'nested' as 嵌套.
- `layout-image-map-poly-odd-number-of-coords` — `dom/dom/layout.ftl` — Uses the non-standard variant "座标" instead of the Simplified Chinese "坐标".
    - Current: `座标值`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is missing the last “y” coordinate (the correct format is “x1,y1,x2,y2 …”).`
    - Suggest: `坐标值`
    - "座标" is the Taiwan usage. The standard zh-CN term for coordinate is "坐标".
- `layout-image-map-poly-odd-number-of-coords` — `dom/dom/layout.ftl` — Stray space before a fullwidth parenthesis.
    - Current: `座标值 （`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is missing the last “y” coordinate (the correct format is “x1,y1,x2,y2 …”).`
    - Suggest: `座标值（`
    - Fullwidth punctuation already carries its own spacing, so the extra space is wrong in Chinese typography.
- `layout-image-map-rect-bounds-error` — `dom/dom/layout.ftl` — Uses straight double quotes instead of the locale's curly quotes.
    - Current: `"coords" 属性未遵循 "left,top,right,bottom" 格式`
    - Source: `The “coords” attribute of the <area shape="rect"> tag is not in the “left,top,right,bottom” format.`
    - Suggest: `“coords”属性未遵循“left,top,right,bottom”格式`
    - The zh-CN convention is curly double quotes “ ”, and the en-US source uses curly quotes here too.
- `layout-image-map-circle-wrong-number-of-coords` — `dom/dom/layout.ftl` — Uses straight double quotes instead of the locale's curly quotes.
    - Current: `"coords" 属性未遵循 "center-x,center-y,radius" 格式`
    - Source: `The “coords” attribute of the <area shape="circle"> tag is not in the “center-x,center-y,radius” format.`
    - Suggest: `“coords”属性未遵循“center-x,center-y,radius”格式`
    - The zh-CN convention is curly double quotes “ ”, and the en-US source uses curly quotes here too.
- `layout-image-map-circle-negative-radius` — `dom/dom/layout.ftl` — Uses straight double quotes instead of the locale's curly quotes.
    - Current: `"coords" 属性`
    - Source: `The “coords” attribute of the <area shape="circle"> tag has a negative radius.`
    - Suggest: `“coords”属性`
    - The zh-CN convention is curly double quotes “ ”, and the en-US source uses curly quotes here too.
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — Uses straight double quotes instead of the locale's curly quotes.
    - Current: `"coords" 属性未遵循 "x1,y1,x2,y2 …" 格式`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `“coords”属性未遵循“x1,y1,x2,y2 …”格式`
    - The zh-CN convention is curly double quotes “ ”, and the en-US source uses curly quotes here too.
- `css-declaration-expected` — `dom/dom/layout.ftl` — Uses straight single quotes around the snippet instead of curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Expected declaration but found ‘{ $snippet }’.`
    - Suggest: `“{ $snippet }”`
    - The en-US source uses typographic quotes ‘ ’, and the zh-CN convention is curly double quotes.
- `css-unknown-property` — `dom/dom/layout.ftl` — Uses straight single quotes around the snippet instead of curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Unknown property ‘{ $snippet }’.`
    - Suggest: `“{ $snippet }”`
    - The en-US source uses typographic quotes ‘ ’, and the zh-CN convention is curly double quotes.
- `css-value-parsing-error` — `dom/dom/layout.ftl` — Uses straight single quotes around the snippet instead of curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Error in parsing value for ‘{ $snippet }’.`
    - Suggest: `“{ $snippet }”`
    - The en-US source uses typographic quotes ‘ ’, and the zh-CN convention is curly double quotes.
- `css-unknown-at-rule` — `dom/dom/layout.ftl` — Uses straight single quotes around the snippet instead of curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Unrecognized at-rule or error parsing at-rule ‘{ $snippet }’.`
    - Suggest: `“{ $snippet }”`
    - The en-US source uses typographic quotes ‘ ’, and the zh-CN convention is curly double quotes.
- `css-pseudo-selector-end-or-user-action` — `dom/dom/layout.ftl` — The translation leaves out the alternative "or a user action pseudo-class" and rewords the error so it no longer matches the source.
    - Current: `在伪元素后找到多余符号，但该元素预期为选择器的结束部分： '{ $snippet }'.`
    - Source: `Expected end of selector or a user action pseudo-class after pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `伪元素后预期为选择器结束或用户操作伪类，但却得到 '{ $snippet }'。`
    - The source expects either the end of the selector or a user-action pseudo-class after the pseudo-element. The translation mentions only the end of the selector, so a developer reading the message gets incomplete information.
- `css-pseudo-selector-end-or-user-action` — `dom/dom/layout.ftl` — The sentence ends with an ASCII period instead of a fullwidth one.
    - Current: `'{ $snippet }'.`
    - Source: `Expected end of selector or a user action pseudo-class after pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `'{ $snippet }'。`
    - The locale convention is fullwidth punctuation (。), and the other strings in this file end with 。.
- `css-selector-dangling-combinator` — `dom/dom/layout.ftl` — "Dangling combinator" is translated as "ambiguous combination" (二义性组合).
    - Current: `二义性组合。`
    - Source: `Dangling combinator.`
    - Suggest: `悬空的组合符。`
    - A dangling combinator is a CSS combinator with no selector after it. It has nothing to do with ambiguity, so 二义性 (ambiguity) gives the wrong meaning.
- `security-external-data-error` — `dom/dom/security.ftl` — "May not load" (not permitted) is translated as "possibly cannot load" (可能无法加载).
    - Current: `可能无法加载外部数据`
    - Source: `Security Error: Content at { $source } attempted to load { $target }, but may not load external data when being used as an image.`
    - Suggest: `不可以加载外部数据`
    - The source says loading external data is forbidden when the content is used as an image. 可能无法 says it might fail, which describes possibility rather than a prohibition. The sibling strings correctly use 不可以.
- `accessibility-checks-empty` — `devtools/client/accessibility.ftl` — "不检查此节点" means "do not check this node" instead of "there are no checks for this node".
    - Current: `不检查此节点。`
    - Source: `No checks for this node.`
    - Suggest: `此节点没有检查项。`
    - Per the developer comment, this message appears when the selected node has no accessibility issues. The translation reads as an instruction, or as a statement that the node is not checked, instead of reporting that there are no check results to show.
- `profile-selection-delete-message` — `toolkit/toolkit/global/profileSelection.ftl` — The folder path is wrapped in straight ASCII double quotes instead of the locale's curly double quotes.
    - Current: `"{ $path }"`
    - Source: `Deleting a profile will remove the profile from the list of available profiles and cannot be undone. You may also choose to delete the profile data files, including your settings, certificates and other user-related dat…`
    - Suggest: `“{ $path }”`
    - zh-CN uses curly double quotes “ ” (979 vs 46), and the maintainers specify fullwidth punctuation with “ ”. The en-US source also uses curly quotes here.
- `pipnss-fips140-slot-description` — `security/manager/security/pipnss/pipnss.ftl` — A fullwidth comma separates the items in this list, where Chinese uses the enumeration comma (顿号).
    - Current: `密码，密钥和证书服务`
    - Source: `FIPS 140 Cryptographic, Key and Certificate Services`
    - Suggest: `密码、密钥和证书服务`
    - The en-US lists three parallel things: Cryptographic, Key and Certificate Services. Standard Chinese punctuation separates items like these with 、, not ，.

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
| Strings | 18,430 |
| Missing strings | 510 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 10 |
| Text quoting a UI label that no longer matches | 0 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | _skipped for this locale_ |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 31 |

### Completeness

**510 strings** are not translated yet, concentrated in:

- `browser/browser/aiWindow.ftl` — 195
- `browser/browser/ipProtection.ftl` — 65
- `toolkit/toolkit/about/aboutNetworking.ftl` — 40
- `browser/browser/preferences/preferences.ftl` — 29
- `devtools/client/toolbox-options.ftl` — 18
- `browser/browser/newtab/onboarding.ftl` — 16
- `dom/chrome/dom/dom.properties` — 15
- `browser/browser/autoTabGrouping.ftl` — 13
- `devtools/client/debugger.properties` — 6
- `toolkit/toolkit/about/aboutProcesses.ftl` — 6
- `browser/browser/customkeys.ftl` — 6
- `devtools/client/memory.ftl` — 5

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 1114, `straight-double` 58, `curly-single` 50 | **curly-double** |
| apostrophe | `typographic` 59, `straight` 22 | _mixed_ |
| ellipsis | `char` 431, `ascii` 11 | **char** |
| dash | `em` 61, `en` 2 | **em** |
| fullwidth | `punctuation` 10000 | **punctuation** |
| register | `informal` 28, `formal` 1663 | **formal** |

---

## 2. Systemic items (decisions, not line items)

- **typography — 31 strings** — 31 strings. These deviate from the convention the rest of the tree follows. Whether to normalize them is one decision.
    - Affected: `CookieSameSiteValueInvalid2`, `FullscreenDeniedContainerNotAllowed`, `ImageMapCircleNegativeRadius`, `ImageMapCircleWrongNumberOfCoords`, `ImageMapPolyOddNumberOfCoords`, `ImageMapPolyWrongNumberOfCoords`, `ImageMapRectBoundsError`, `MediaLoadSourceMissingSrc`, `MediaLoadUnsupportedMimeType`, `MimeNotCss`, `MimeNotCssWarn`, `about-debugging-setup-usb-status-updating` …and 19 more

---

## 3. Open findings (172)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 4 |
| 2 | Wrong content (says something other than the English) | 52 |
| 3 | Degraded language (grammar, spelling, terminology) | 35 |
| 4 | Cosmetic (typography, spacing) | 81 |

### A. Functional, markup, variables & plurals

- `pending-crash-reports-message-new` — `browser/browser/contentCrash.ftl` — `pending-crash-reports-message-new` has plural variant ['one'], which zh-CN does not have
    - Current: `{$reportCount ->} [one] 您最近有一份未发送的崩溃报告 [other] 您最近有 { $reportCount } 份未发送的崩溃报告`
    - Source: `{$reportCount ->} [one] You have a recent unsent crash report [other] You have { $reportCount } recent unsent crash reports`
    - zh-CN has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `downloads-files-not-downloaded` — `browser/browser/downloads.ftl` — `downloads-files-not-downloaded` has plural variant ['one'], which zh-CN does not have
    - Current: `{$num ->} [other] 未下载 { $num } 个文件。 [one] 未下载文件。`
    - Source: `{$num ->} [one] File not downloaded. [other] { $num } files not downloaded.`
    - zh-CN has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `firefoxview-search-results-count` — `browser/browser/firefoxView.ftl` — `firefoxview-search-results-count` has plural variant ['one'], which zh-CN does not have
    - Current: `{$count ->} [one] { $count } 个网站 [other] { $count } 个网站`
    - Source: `{$count ->} [one] { $count } site [other] { $count } sites`
    - zh-CN has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `genai-settings-chat-localhost-links` — `browser/browser/genai.ftl` — genai-settings-chat-localhost-links (genai.ftl) — leftover English possessive: "{ -vendor-short-name }’s Innovation…" → drop the ’s.
    - Source: `Bring your own private local chatbot such as <a data-l10n-name="link1">llamafile</a> from { -vendor-short-name }’s Innovation group.`
    - Suggest: `’s`
- `migration-wizard-progress-success-history` — `browser/browser/migrationWizard.ftl` — `migration-wizard-progress-success-history` has plural variant ['one'], which zh-CN does not have
    - Current: `{$maxAgeInDays ->} [one] 昨天以来的数据 [other] 过去 { $maxAgeInDays } 天内的数据`
    - Source: `{$maxAgeInDays ->} [one] From the last day [other] From the last { $maxAgeInDays } days`
    - zh-CN has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `origin-controls-toolbar-button-permission-needed` — `browser/browser/originControls.ftl` — origin-controls-toolbar-button-permission-needed (originControls.ftl) — dev-comment: the second line is intentional; ZH dropped "Permission needed" → add second line 需要授权.
    - Source: `label: { $extensionTitle } tooltiptext: { $extensionTitle } Permission needed`
    - Suggest: `add second line 需要授权.`
- `general-meta-tags` — `browser/browser/pageInfo.ftl` — `general-meta-tags` (`.value`) has plural variant ['one'], which zh-CN does not have
    - Current: `{$tags ->} [one] 元信息（1 个标签） [other] 元信息（{ $tags } 个标签）`
    - Source: `value: {$tags ->} [one] Meta (1 tag) [other] Meta ({ $tags } tags)`
    - zh-CN has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `media-animated-image-type` — `browser/browser/pageInfo.ftl` — `media-animated-image-type` (`.value`) has plural variant ['one'], which zh-CN does not have
    - Current: `{$frames ->} [one] { $type } 图像（动画，{ $frames } 帧） [other] { $type } 图像（动画，{ $frames } 帧）`
    - Source: `value: {$frames ->} [one] { $type } Image (animated, { $frames } frame) [other] { $type } Image (animated, { $frames } frames)`
    - zh-CN has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `properties-general-size` — `browser/browser/pageInfo.ftl` — `properties-general-size` (`.value`) has plural variant ['one'], which zh-CN does not have
    - Current: `{$bytes ->} [one] { $kb } KB ({ $bytes } 字节) [other] { $kb } KB ({ $bytes } 字节)`
    - Source: `value: {$bytes ->} [one] { $kb } KB ({ $bytes } byte) [other] { $kb } KB ({ $bytes } bytes)`
    - zh-CN has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `security-visits-number` — `browser/browser/pageInfo.ftl` — `security-visits-number` has plural variant ['one'], which zh-CN does not have
    - Current: `{$visits ->} [0] 否 [one] 是，1 次 [other] 是，{ $visits } 次`
    - Source: `{$visits ->} [0] No [one] Yes, once [other] Yes, { $visits } times`
    - zh-CN has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `containers-disable-alert-desc` — `browser/browser/preferences/preferences.ftl` — `containers-disable-alert-desc` has plural variant ['one'], which zh-CN does not have
    - Current: `{$tabCount ->} [one] 如果您现在禁用身份标签页，将有 { $tabCount } 个容器标签页被关闭。您确实要禁用身份标签页吗？ [other] 如果您现在禁用身份标签页，将有 { $tabCount } 个容器标签页被关闭。您确实要禁用身份标签页吗？`
    - Source: `{$tabCount ->} [one] If you disable Container Tabs now, { $tabCount } container tab will be closed. Are you sure you want to disable Container Tabs? [other] If you disable Container Tabs now, { $tabCount } container tab…`
    - zh-CN has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `containers-disable-alert-ok-button` — `browser/browser/preferences/preferences.ftl` — `containers-disable-alert-ok-button` has plural variant ['one'], which zh-CN does not have
    - Current: `{$tabCount ->} [one] 关闭 { $tabCount } 个身份标签页 [other] 关闭 { $tabCount } 个身份标签页`
    - Source: `{$tabCount ->} [one] Close { $tabCount } Container Tab [other] Close { $tabCount } Container Tabs`
    - zh-CN has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `about-processes-inference-process` — `toolkit/toolkit/about/aboutProcesses.ftl` — about-processes-inference-process (aboutProcesses.ftl) — "推理进程{ $pid }" drops the pid parentheses used by all sibling process names → 推理（{ $pid }）.
    - Source: `Inference ({ $pid })`
    - Suggest: `推理（{ $pid }）.`
- `about-processes-utility-actor-js-oracle` — `toolkit/toolkit/about/aboutProcesses.ftl` — about-processes-utility-actor-js-oracle (aboutProcesses.ftl) — "JavaScript Oracle" → "Oracle" (dropped "JavaScript") → restore JavaScript Oracle.
    - Source: `JavaScript Oracle`
    - Suggest: `"Oracle"`

### B. Mistranslation, reversed meaning, wrong names & brand

- `restart-required-fix-question` — `browser/browser/aboutRestartRequired.ftl` — The first sentence "This is really annoying!" is dropped from the translation.
    - Current: `{ -brand-short-name } 是否会解决这个问题？`
    - Source: `This is really annoying! Is { -brand-short-name } working on a fix?`
    - Suggest: `这真的很烦人！{ -brand-short-name } 是否会解决这个问题？`
    - The en-US question contains two sentences; the localized string only renders the second, losing the user-voice complaint.
- `aiwindow-starter-writing-proofread` — `browser/browser/aiWindow.ftl` — "message" rendered as "邮件" (email), narrowing the meaning.
    - Current: `校对邮件`
    - Source: `Proofread a message`
    - Suggest: `校对消息`
    - en-US "Proofread a message" refers to a message generally, not specifically an email.
- `smartbar-mentions-list-tab-groups-label` — `browser/browser/aiWindow.ftl` — "Recent groups" refers to tab groups, not social groups.
    - Current: `近期群组`
    - Source: `Recent groups`
    - Suggest: `最近的标签页组`
    - The string id is smartbar-mentions-list-tab-groups-label, so "groups" means tab groups; 群组 means a group of people/chat group.
- `appmenu-fxa-sign-in-promo-dismiss-button` — `browser/browser/appmenu.ftl` — The tooltip "Dismiss" is rendered as "知道了" (Got it) instead of a dismiss/close action.
    - Current: `title: 知道了`
    - Source: `aria-label: Dismiss sign-in promo title: Dismiss`
    - Suggest: `title: 关闭`
    - en-US title is "Dismiss", matching the aria-label; 知道了 means "Got it", a different label, and is inconsistent with the aria-label's 关闭.
- `content-analysis-panel-title2` — `browser/browser/browser.ftl` — "Data loss prevention" rendered as "数据泄露防护" (data leak prevention) instead of 数据丢失防护.
    - Current: `数据泄露防护`
    - Source: `Data loss prevention`
    - Suggest: `数据丢失防护`
    - en-US "Data loss prevention" (DLP) refers to loss of data; 泄露 means leakage/disclosure, a different claim about what is being prevented.
- `identity-description-tls-key-logging-message` — `browser/browser/browser.ftl` — Adds "其他" (other), which the English "An app or service" does not say.
    - Current: `其他应用或服务可能可以看到您来自此网站的加密流量。`
    - Source: `An app or service may see your encrypted traffic from this site.`
    - Suggest: `某个应用或服务可能可以看到您来自此网站的加密流量。`
    - en-US says "An app or service may see"; "其他" implies other apps besides Firefox, a claim the source does not make.
- `safebrowsing-not-an-attack-site-button` — `browser/browser/browser.ftl` — "attack site" is rendered as "有害网站" (harmful site), mixing it up with the separate harmful-site category.
    - Current: `这不是一个有害网站…`
    - Source: `accesskey: A label: This isn’t an attack site…`
    - Suggest: `这不是攻击网站…`
    - Safe Browsing tells attack sites and harmful sites apart, and the matching heading uses "攻击" (safebrowsing-reported-attack-site-message). Using "有害" here names the wrong warning type.
- `safebrowsing-reported-harmful-site-message` — `browser/browser/browser.ftl` — "Reported Harmful Site!" is translated as an imperative "Report a harmful site!" instead of saying the site has been reported.
    - Current: `举报恶意网站！`
    - Source: `Reported Harmful Site!`
    - Suggest: `此网站被举报为恶意网站！`
    - The en-US is a warning heading saying the site has been reported as harmful. "举报恶意网站" reads as an instruction to the user to report a harmful site.
- `downloads-content-analysis-invalid-agent-signature-error` — `browser/browser/downloads.ftl` — "failed signature verification" is rendered as "failed to perform signature verification" rather than "did not pass signature verification".
    - Current: `未能进行签名验证`
    - Source: `File was blocked because { $agent } failed signature verification.`
    - Suggest: `未通过签名验证`
    - The en-US means the agent's signature was checked and found invalid. "未能进行签名验证" says instead that the verification could not be carried out. That is a different error condition.
- `ipprotection-connection-status-blocked-error-description-1` — `browser/browser/ipProtection.ftl` — Adds hedging "可能" (may) not present in the source statement.
    - Current: `VPN 可能并非在所有位置都可用`
    - Source: `Local laws and restrictions limit where you can use VPN. <a data-l10n-name="learn-more-link">Learn more</a>`
    - Suggest: `VPN 并非在所有位置都可用`
    - en-US states plainly that local laws and restrictions limit where VPN can be used; the Chinese adds "可能" (possibly), weakening the assertion.
- `ipprotection-site-inclusions-callout-secondary-button-lapsed-users` — `browser/browser/ipProtection.ftl` — "Dismiss" is rendered as "知道了" ("Got it"), which changes the button's meaning.
    - Current: `知道了`
    - Source: `Dismiss`
    - Suggest: `关闭`
    - en-US "Dismiss" means to close/dismiss the callout; "知道了" means "Got it", an acknowledgement, which is a different label.
- `newtab-carousel-next` — `browser/browser/newtab/newtab.ftl` — "Next" is translated as "上一篇" (previous), duplicating the previous-button label.
    - Current: `上一篇`
    - Source: `aria-label: Next`
    - Suggest: `下一篇`
    - en-US source is "Next" for the button that goes to the next carousel slide; the target says "previous".
- `newtab-seasonal-wallpaper-callout-winter-message` — `browser/browser/newtab/newtab.ftl` — “迎新春” refers to the Lunar New Year (Spring Festival) rather than the calendar New Year.
    - Current: `喜气洋洋迎新春`
    - Source: `Pick your vibe for snowy winter days or sparkly New Year’s celebrations.`
    - Suggest: `喜气洋洋迎新年`
    - The developer comment says “New Year’s” means the celebration at the end of the calendar year and must not refer to any other holiday. In Chinese, 新春 means the Spring Festival (Lunar New Year), which is a different holiday.
- `newtab-wallpaper-your-images-folder` — `browser/browser/newtab/newtab.ftl` — The accessible name drops "Your images" as the tile name and mistranslates the description as "your saved pictures, wallpapers".
    - Current: `aria-label: 您保存的图片、壁纸`
    - Source: `aria-label: Your images, wallpapers that you have saved`
    - Suggest: `aria-label: 您的图片，您保存的壁纸`
    - en-US is "Your images, wallpapers that you have saved" — the folder name "Your images" followed by a description; the Chinese merges them into a list of two nouns and loses the folder name.
- `containers-delete-alert-history-kept` — `browser/browser/preferences/preferences.ftl` — The translation leaves out that the container's browsing history will be kept outside of containers.
    - Current: `此身份的浏览历史将保留，除非您选择删除。`
    - Source: `Browsing history from this container will be kept outside of containers unless you choose to delete it.`
    - Suggest: `此身份的浏览历史将保留在身份之外，除非您选择删除。`
    - The en-US says the history "will be kept outside of containers". The developer comment confirms that the history is moved out of every container. The Chinese only says the history will be kept, so the user isn't told that it moves out of the container.
- `containers-external-links-check` — `browser/browser/preferences/preferences.ftl` — Meaning reversed/garbled: source says links from external apps should not use containers, target reads as "do not use container tabs to open links from external apps" losing the intended structure.
    - Current: `不使用身份标签页打开来自外部应用的链接`
    - Source: `accesskey: D label: Don’t use containers for links opened from external apps`
    - Suggest: `从外部应用打开的链接不使用身份标签页`
    - The en-US label means: for links opened from external apps, don’t use containers. The current wording reads as an instruction about how to open links rather than about which container is used, and the developer comment states such links always open outside of any container.
- `tls-key-logging-notice-nav` — `browser/browser/preferences/preferences.ftl` — Adds "其他" (other), not present in the English "An app or service".
    - Current: `其他应用或服务可能可以看到您的加密流量。`
    - Source: `label: An app or service may see your encrypted traffic.`
    - Suggest: `某个应用或服务可能可以看到您的加密流量。`
    - The source is an indefinite "An app or service", not "other apps or services".
- `avatar-selector-icon-list` — `browser/browser/profiles.ftl` — "Choose an avatar" translated as 选择图标 (choose an icon) rather than 选择头像.
    - Current: `选择图标`
    - Source: `aria-label: Choose an avatar`
    - Suggest: `选择头像`
    - The developer comment says this is the list of profile avatars; 图标 means icon, not avatar, and is inconsistent with the avatar terminology.
- `share-panel-os-share-2` — `browser/browser/sharePanel.ftl` — The [other] variant drops the ellipsis and renders "Share with…" as "共享方式" ("sharing method"), inconsistent with the other variants.
    - Current: `[other] 共享方式`
    - Source: `label: {$sel_1 ->} [windows] Share with Windows… [macos] Share with Mac… [other] Share with…`
    - Suggest: `[other] 共享至…`
    - en-US "Share with…" is an action label with a trailing ellipsis; "共享方式" is a noun phrase meaning "sharing method" and omits the ellipsis present in the other two variants.
- `synced-tabs-context-open-all-in-tabs` — `browser/browser/syncedTabs.ftl` — synced-tabs-context-open-all-in-tabs (syncedTabs.ftl) — "Open All in Tabs" → "打开标签页组" (open tab group) → SUGGEST: "全部打开" (dev-comment says match places.ftl).
    - Source: `accesskey: O label: Open All in Tabs`
    - Suggest: `"打开标签页组"`
- `tab-note-preview-expand` — `browser/browser/tabbrowser.ftl` — tab-note-preview-expand (tabbrowser.ftl) — "Read more" (expand truncated note, per comment) → "详细了解" (Learn more) → SUGGEST: "阅读全文" / "展开".
    - Source: `Read more`
    - Suggest: `"详细了解"`
- `accessibility-checks-empty` — `devtools/client/accessibility.ftl` — "不检查此节点" means "do not check this node" instead of "there are no checks for this node".
    - Current: `不检查此节点。`
    - Source: `No checks for this node.`
    - Suggest: `此节点没有检查项。`
    - Per the developer comment, this message appears when the selected node has no accessibility issues. The translation reads as an instruction, or as a statement that the node is not checked, instead of reporting that there are no check results to show.
- `animation-inspector-rewind-button-title` — `devtools/client/animation-inspector.ftl` — "Rewind" is rendered as "play in reverse" instead of returning the animations to their start.
    - Current: `反向播放动画`
    - Source: `Rewind the animations`
    - Suggest: `倒回动画`
    - The Rewind button in the Animation Inspector sets the animations back to their beginning. "反向播放" means playing them backwards, which is a different action.
- `debugger-reveal-in-tree` — `devtools/client/debugger.ftl` — “树状显示” means “display as a tree”, not “reveal/locate the source in the tree”.
    - Current: `树状显示`
    - Source: `accesskey: r label: Reveal in tree`
    - Suggest: `在树中显示`
    - The developer comment says the command selects the source in the Sources pane. “树状显示” suggests switching to a tree-style view instead of finding the current file in the existing source tree.
- `inspector-emulation-panel-reduced-motion-no-preference` — `devtools/client/inspector.ftl` — The aria-label says not to enable the preference, when it should say to enable emulation of the "no preference" value.
    - Current: `不启用减弱动态效果模拟的首选项`
    - Source: `(value): No preference aria-label: Enable no preference for reduced motion emulation`
    - Suggest: `启用“无偏好”减弱动态效果模拟`
    - en-US "Enable no preference for reduced motion emulation" means this option turns on emulation of prefers-reduced-motion: no-preference. The translation reads as "do not enable the preference of reduced motion emulation". That inverts the action and makes this option sound like the "No emulation" option.
- `memory-dominator-tree-field-label` — `devtools/client/memory.ftl` — The column name "Dominator" is translated as 标签 ("label").
    - Current: `标签`
    - Source: `(value): Dominator title: The label for an object in memory`
    - Suggest: `支配者`
    - The visible value is "Dominator", the column for the node that dominates objects in the dominator tree (rendered elsewhere as 控制树). 标签 is taken from the tooltip wording ("The label for an object"), not from the column name.
- `memory-snapshot-state-error-full` — `devtools/client/memory.ftl` — "Processing" is translated as "saving" (保存), so the message names the wrong failing step.
    - Current: `保存此快照时发生错误。`
    - Source: `There was an error processing this snapshot.`
    - Suggest: `处理此快照时发生错误。`
    - en-US says an error occurred while processing the snapshot. The translation says it occurred while saving it, which is a different operation.
- `memory-snapshot-state-saving-census-full` — `devtools/client/memory.ftl` — "Generating aggregate report…" is translated as "Saving memory census data…".
    - Current: `正在保存内存调查数据…`
    - Source: `Generating aggregate report…`
    - Suggest: `正在生成汇总报告…`
    - en-US describes generating an aggregate report. The translation says census data is being saved, which looks like a leftover from an older source string. Both the action and the object are wrong.
- `memory-toolbar-record-call-stacks-tooltip` — `devtools/client/memory.ftl` — The tooltip is an outdated, garbled text that leaves out that grouping only covers objects created after the option is turned on.
    - Current: `切换分配堆的记录。当分配堆的记录已被激活时，堆(heap)快照将以标签和组对象的形式创建。记录分配堆存在性能开销。`
    - Source: `title: Toggle the recording of the call stack of when an object was allocated. Subsequent snapshots will be able to group and label objects by call stacks, but only with those objects created after toggling this option.…`
    - Suggest: `切换是否记录对象被分配时的调用堆栈。之后的快照将能够按调用堆栈对对象进行分组和标记，但仅限于开启此选项后创建的对象。记录调用堆栈会带来性能开销。`
    - The en-US says this records the call stack of when an object was allocated, and that later snapshots can group and label objects by call stack, but only objects created after the toggle. The zh-CN talks about recording an 'allocation heap', misreads 'group and label objects', and drops the limit to objects created after the toggle.
- `memory-toolbar-view-dominators` — `devtools/client/memory.ftl` — 'Surface' (a verb meaning to bring to light) is translated as the noun 表面, which garbles the tooltip.
    - Current: `查看堆(heap)快照中支配树和表面的最大结构`
    - Source: `(value): Dominators title: View the dominator tree and surface the largest structures in the snapshot`
    - Suggest: `查看支配树并显示堆(heap)快照中最大的结构`
    - The en-US means 'view the dominator tree and bring up the largest structures in the snapshot'. The zh-CN reads as 'the dominator tree and the surface's largest structures'.
- `memory-tree-item-view-individuals-button` — `devtools/client/memory.ftl` — The Chinese ties the retaining paths to the group instead of the nodes, and uses 依赖路径 where the panel says 保留路径.
    - Current: `查看此组及其依赖路径中的单个节点`
    - Source: `title: View individual nodes in this group and their retaining paths`
    - Suggest: `查看此组中的单个节点及其保留路径`
    - The en-US means: view the individual nodes in this group, and those nodes' retaining paths. The Chinese says "view individual nodes in this group and its dependency paths", which gets the structure wrong. It also renders "retaining paths" as 依赖路径, while memory-shortest-paths-header and memory-shortest-paths-select-node use 保留路径.
- `webconsole-input-selector-top` — `devtools/shared/webconsole.ftl` — "Top" (the top-level execution context) is rendered as "顶部", which means a top position or area.
    - Current: `顶部`
    - Source: `Top`
    - Suggest: `顶层`
    - The developer comment says this names the page's main thread of execution in the evaluation context selector, so it means the top-level context. "顶部" means a position on screen, not a level in a hierarchy.
- `webconsole-time-end` — `devtools/shared/webconsole.ftl` — “timer ended” is rendered as “倒计时结束” (countdown ended), but console.time() measures elapsed time and does not count down.
    - Current: `倒计时结束`
    - Source: `{ $name }: { $duration }ms - timer ended`
    - Suggest: `计时结束`
    - console.timeEnd() stops a stopwatch-style timer that measures duration. “倒计时” means countdown, which is a different concept. Elsewhere in this file the timer is “定时器” or timing in general.
- `a11y-android-role-mathmlenclosed` — `dom/dom/accessible.ftl` — The MathML role "enclosed" is translated as "已关闭", which means "closed".
    - Current: `已关闭`
    - Source: `enclosed`
    - Suggest: `封闭`
    - This is the accessibility role for MathML <menclose>, meaning content surrounded by a notation or border. "已关闭" means "has been closed" (like a closed window or state), so screen readers would announce the wrong thing.
- `csp-ignoring-sources-for-directive` — `dom/dom/csp.ftl` — "Ignoring srcs for directive X" is rendered as "ignoring src according to directive X".
    - Current: `将根据指令 ‘{ $directive }’ 忽略 src`
    - Source: `Content-Security-Policy: Ignoring srcs for directive ‘{ $directive }’`
    - Suggest: `将忽略指令“{ $directive }”的 src`
    - The source says the directive's own sources are ignored. 根据 ("according to") makes it sound as if the directive tells the browser to ignore something.
- `csp-report-only-trusted-types-sink-violation` — `dom/dom/csp.ftl` — "Assigning to an injection sink" is rendered as "allocating an injection pool" (分配注入池).
    - Current: `页面设置将阻止分配注入池的操作`
    - Source: `Content-Security-Policy: (Report-Only policy) The page’s settings would block assigning to an injection sink because it violates the following directive: “require-trusted-types-for ’script’“`
    - Suggest: `页面设置将阻止向注入接收点赋值的操作`
    - Same problem as the non-Report-Only string: 分配注入池 means "allocate an injection pool", not "assign to an injection sink".
- `csp-trusted-types-sink-violation` — `dom/dom/csp.ftl` — "Assigning to an injection sink" is rendered as "allocating an injection pool" (分配注入池).
    - Current: `页面设置已阻止分配注入池的操作`
    - Source: `Content-Security-Policy: The page’s settings blocked assigning to an injection sink because it violates the following directive: “require-trusted-types-for ’script’“`
    - Suggest: `页面设置已阻止向注入接收点赋值的操作`
    - In the source, a sink is the endpoint that receives a value and "assigning" means assigning a value. 池 means "pool" and 分配 means "allocate", so the message describes a different operation.
- `dom-deprecated-mathml-math-variant` — `dom/dom/deprecations.ftl` — “on MathML elements” is rendered so that the attribute value reads as the name of a MathML element.
    - Current: `MathML 元素“mathvariant='{ $value }'”已弃用`
    - Source: `“mathvariant='{ $value }'” on MathML elements is deprecated and will be removed at a future date.`
    - Suggest: `MathML 元素上的“mathvariant='{ $value }'”已弃用`
    - The en-US says the mathvariant attribute value used on MathML elements is deprecated. Without 上的 the Chinese reads as a MathML element called “mathvariant='…'”.
- `dom-slow-addon-script-dialog-checkbox` — `dom/dom/dialogs.ftl` — The words "on this page" were dropped, so the checkbox seems to block the script everywhere rather than only on the current page.
    - Current: `在下次重新加载前阻止此附加组件脚本执行`
    - Source: `Prevent the extension script from running on this page until it next reloads`
    - Suggest: `在此网页下次重新加载前阻止此扩展脚本在此网页上执行`
    - The source limits the block to this page, until the page next reloads. The translation has no reference to the page.
- `dom-svg-reference-chain-length-exceeded` — `dom/dom/dom.ftl` — The $tagName and $id variables are swapped, and the string says the element was abandoned rather than the reference chain.
    - Current: `已放弃 ID为“{ $tagName }”的元素上的 SVG <{ $id }>，引用链条太长。`
    - Source: `An SVG <{ $tagName }> reference chain which is too long was abandoned at the element with ID “{ $id }”.`
    - Suggest: `过长的 SVG <{ $tagName }> 引用链已在 ID 为“{ $id }”的元素处被放弃。`
    - The source says an over-long SVG <tagName> reference chain was abandoned at the element with ID “id”. The translation puts the tag name where the ID goes and the ID where the tag name goes.
- `dom-svg-reference-loop` — `dom/dom/dom.ftl` — The $tagName and $id variables are swapped, so the ID appears as the tag name and the tag name as the ID.
    - Current: `ID 为“{ $tagName }”的 SVG <{ $id }> 存在循环引用。`
    - Source: `The SVG <{ $tagName }> with ID “{ $id }” has a reference loop.`
    - Suggest: `ID 为“{ $id }”的 SVG <{ $tagName }> 存在循环引用。`
    - The developer comment says $tagName is the element's tag name, which belongs inside <…>, and $id is its ID, which belongs in the quotes. The translation puts each one in the other's place, so the message is wrong.
- `html-parser-encoding-detector-reload` — `dom/dom/htmlparser.ftl` — The phrase "only late" is missing from the translation, so the message no longer explains why the document was reloaded.
    - Current: `因此编码是凭内容猜测出来的。这会导致文档被重新加载。`
    - Source: `The character encoding of the document was not declared, and the encoding was guessable from content only late. This caused the document to be reloaded. The character encoding needs to be declared in the Content-Type HT…`
    - Suggest: `且直到较晚才能从内容中猜测出编码。这导致文档被重新加载。`
    - en-US says the encoding was guessable from content only late, and that is what caused the reload. The Chinese copies the plain 'guessed from content' wording from html-parser-encoding-no-decl, so the cause of the reload is lost.
- `html-parser-encoding-detector-reload-plain` — `dom/dom/htmlparser.ftl` — The phrase "only late" is missing from the translation, so the message no longer explains why the document was reloaded.
    - Current: `因此编码是凭内容猜测出来的。这会导致文档被重新加载。`
    - Source: `The character encoding of the document was not declared, and the encoding was guessable from content only late. This caused the document to be reloaded. The character encoding needs to be declared in the Content-Type HT…`
    - Suggest: `且直到较晚才能从内容中猜测出编码。这导致文档被重新加载。`
    - en-US says the encoding was guessable from content only late, and that is what caused the reload. The Chinese leaves out the 'late' part, so the cause of the reload is lost.
- `html-parser-error-image` — `dom/dom/htmlparser.ftl` — Translation says a start tag was found inside 'image' rather than that the start tag 'image' was seen.
    - Current: `在“image”当中发现了起始标签。`
    - Source: `Saw a start tag “image”.`
    - Suggest: `发现了起始标签“image”。`
    - en-US: 'Saw a start tag "image"'. The tag is named image; nothing appears inside it.
- `html-parser-error-processing-instruction` — `dom/dom/htmlparser.ftl` — The quoted character sequence lost its "<": the message shows only "?" instead of "<?".
    - Current: `发现“?”`
    - Source: `Saw “<?”. Probable cause: Attempt to use an XML processing instruction in HTML. (XML processing instructions are not supported in HTML.)`
    - Suggest: `发现“<?”`
    - The en-US reports "Saw “<?”". That sequence is what marks an XML processing instruction. Showing only "?" tells the developer about the wrong characters, so the error message is misleading.
- `html-parser-error-unclosed-elements` — `dom/dom/htmlparser.ftl` — Translation says the end tag itself is an open element instead of saying other elements were still open.
    - Current: `但那是开放元素`
    - Source: `End tag “{ $name }” seen, but there were open elements.`
    - Suggest: `但仍有未关闭的元素`
    - en-US: 'but there were open elements'. '那是开放元素' means 'but that is an open element', which is a different fact.
- `css-pseudo-selector-end-or-user-action` — `dom/dom/layout.ftl` — The translation leaves out the alternative "or a user action pseudo-class" and rewords the error so it no longer matches the source.
    - Current: `在伪元素后找到多余符号，但该元素预期为选择器的结束部分： '{ $snippet }'.`
    - Source: `Expected end of selector or a user action pseudo-class after pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `伪元素后预期为选择器结束或用户操作伪类，但却得到 '{ $snippet }'。`
    - The source expects either the end of the selector or a user-action pseudo-class after the pseudo-element. The translation mentions only the end of the selector, so a developer reading the message gets incomplete information.
- `css-selector-dangling-combinator` — `dom/dom/layout.ftl` — "Dangling combinator" is translated as "ambiguous combination" (二义性组合).
    - Current: `二义性组合。`
    - Source: `Dangling combinator.`
    - Suggest: `悬空的组合符。`
    - A dangling combinator is a CSS combinator with no selector after it. It has nothing to do with ambiguity, so 二义性 (ambiguity) gives the wrong meaning.
- `security-external-data-error` — `dom/dom/security.ftl` — "May not load" (not permitted) is translated as "possibly cannot load" (可能无法加载).
    - Current: `可能无法加载外部数据`
    - Source: `Security Error: Content at { $source } attempted to load { $target }, but may not load external data when being used as an image.`
    - Suggest: `不可以加载外部数据`
    - The source says loading external data is forbidden when the content is used as an image. 可能无法 says it might fail, which describes possibility rather than a prohibition. The sibling strings correctly use 不可以.
- `about-glean-label-for-ping-names` — `toolkit/toolkit/about/aboutGlean.ftl` — about-glean-label-for-ping-names (aboutGlean.ftl) — the <code> ping token was changed from events to event, the word "ping" dropped, and the sentence garbled. Restore: the default ping for <code>event</code> metrics is the <code>events</code> ping.
    - Source: `Select from the preceding list the ping your instrumentation is in. If it’s in a <a data-l10n-name="custom-ping-link">custom ping</a>, choose that one. Otherwise, the default for <code>event</code> metrics is the <code>…`
- `certificate-viewer-modulus` — `toolkit/toolkit/about/certviewer.ftl` — certificate-viewer-modulus (certviewer.ftl) — RSA "Modulus" → "模块" (software module) → SUGGEST: "模数".
    - Source: `Modulus`
    - Suggest: `"模块"`
- `user-context-banking2` — `toolkit/toolkit/global/contextual-identity.ftl` — "Banking" is rendered as 金融 (finance) rather than 银行/网银.
    - Current: `金融`
    - Source: `label: Banking`
    - Suggest: `银行`
    - The en-US container name is specifically Banking; 金融 broadens it to finance in general.
- `moz-box-link-opens-in-new-tab` — `toolkit/toolkit/global/mozBoxBase.ftl` — "a new tab" is translated as "新建窗口" (new window) instead of a new tab.
    - Current: `新建窗口打开`
    - Source: `Opens in a new tab`
    - Suggest: `在新标签页中打开`
    - en-US says "Opens in a new tab"; the translation says window, which is a different UI concept.
- `autocomplete-delete-form-history-entry2` — `toolkit/toolkit/main-window/autocomplete.ftl` — "form history" is rendered as plain "历史记录" (history), so the word "form" is lost.
    - Current: `从历史记录删除`
    - Source: `Delete { $entry } from form history`
    - Suggest: `从表单历史记录中删除`
    - The en-US and the developer comment both say the entry is removed from form history. Plain 历史记录 usually means browsing history, so screen reader users could misunderstand what is being deleted.
- `neterror-short-desc-harmful-blocked` — `toolkit/toolkit/neterror/netError.ftl` — The translation is copied from the malware-blocked string: it says the site has attack behaviour instead of being potentially harmful.
    - Current: `的此网页有攻击行为`
    - Source: `The site at { $hostname } has been reported as a potentially harmful site and has been blocked based on your security preferences.`
    - Suggest: `的此网站可能有害`
    - The en-US says the site was reported as a 'potentially harmful site', which is a separate category from the 'attack site' in neterror-short-desc-malware-blocked. The zh-CN repeats the attack-site text word for word.
- `neterror-short-desc-xfo-blocked` — `toolkit/toolkit/neterror/netError.ftl` — The translation calls an X-Frame-Options policy a "content security policy", which is the wrong mechanism.
    - Current: `此页面包含的内容安全策略阻止了在此上下文中进行的加载。`
    - Source: `This page has an X-Frame-Options policy that prevents it from being loaded in this context.`
    - Suggest: `此页面的 X-Frame-Options 策略阻止了在此上下文中进行的加载。`
    - The en-US names the X-Frame-Options policy specifically. "内容安全策略" means Content Security Policy (CSP), a different header, and it is the same wording the separate CSP error string uses. X-Frame-Options is a header name and should stay untranslated.

### C. Grammar, agreement & spelling

- `about-private-browsing-spotlight-basics-no-sell-data` — `browser/browser/aboutPrivateBrowsing.ftl` — "参加网站" is not idiomatic Chinese for "participating sites".
    - Current: `参加网站`
    - Source: `{ -brand-short-name } automatically asks participating sites not to sell or share your personal data.`
    - Suggest: `参与计划的网站`
    - The developer comment explains participating sites are those honoring GPC signals; 参加网站 reads as a verb phrase "attend a site" and is ungrammatical as a noun phrase.
- `urlbar-view-context-menu-search-in-tab` — `browser/browser/browser.ftl` — "新建新标签页搜索" says "新" twice, which makes the label ungrammatical.
    - Current: `新建新标签页搜索`
    - Source: `(value): Search in New Tab accesskey: w`
    - Suggest: `在新标签页中搜索`
    - en-US "Search in New Tab". "新建" plus "新标签页" says "new" twice ("create new new tab search"). The sibling labels do not have this redundancy.
- `layout-image-map-poly-odd-number-of-coords` — `dom/dom/layout.ftl` — Uses the non-standard variant "座标" instead of the Simplified Chinese "坐标".
    - Current: `座标值`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is missing the last “y” coordinate (the correct format is “x1,y1,x2,y2 …”).`
    - Suggest: `坐标值`
    - "座标" is the Taiwan usage. The standard zh-CN term for coordinate is "坐标".

### D. Terminology, register & consistency

- `smart-window-model-flexible-v2` — `browser/browser/aiFeatures.ftl` — The English word "by" is left untranslated inside the Chinese description.
    - Current: `{ $model } by { $ownerName }`
    - Source: `description: Ready for a variety of tasks. Full name: { $model } by { $ownerName } label: { $shortName }: Flexible`
    - Suggest: `{ $ownerName } 的 { $model }`
    - The en-US "Full name: X by Y" names the model and its owner. The zh-CN keeps the English preposition "by" in the middle of a Chinese sentence. Elsewhere the locale translates such connectives, so this reads as untranslated text.
- `smart-window-model-gemini` — `browser/browser/aiFeatures.ftl` — The English word "by" is left untranslated in the middle of the Chinese description.
    - Current: `{ $model } by { $ownerName }`
    - Source: `description: Quick answers when you’re moving fast. Full name: { $model } by { $ownerName } label: { $shortName }`
    - Suggest: `{ $ownerName } 的 { $model }`
    - Only the variables are untranslatable. "by" is ordinary English text and should be rendered in Chinese.
- `smart-window-model-mistral` — `browser/browser/aiFeatures.ftl` — The English word "by" is left untranslated in the middle of the Chinese description.
    - Current: `{ $model } by { $ownerName }`
    - Source: `description: Good if you chat and browse in multiple languages. Full name: { $model } by { $ownerName } label: { $shortName }`
    - Suggest: `{ $ownerName } 的 { $model }`
    - Only the variables are untranslatable. "by" is ordinary English text and should be rendered in Chinese.
- `smart-window-model-qwen` — `browser/browser/aiFeatures.ftl` — The English word "by" is left untranslated in the middle of the Chinese description.
    - Current: `{ $model } by { $ownerName }`
    - Source: `description: Ready for a variety of tasks. Full name: { $model } by { $ownerName } label: { $shortName }`
    - Suggest: `{ $ownerName } 的 { $model }`
    - Only the variables are untranslatable. "by" is ordinary English text and should be rendered in Chinese.
- `smartwindow-footer-history` — `browser/browser/aiWindow.ftl` — The same source word "History" is rendered inconsistently as 历史记录 (aria-label/tooltip) and 历史 (label).
    - Current: `label: 历史`
    - Source: `aria-label: History label: History tooltiptext: History`
    - Suggest: `label: 历史记录`
    - en-US uses the identical string for all three attributes; zh-CN uses 历史记录 elsewhere for History, so the visible label should match.
- `refresh-unused-profile-infobar-message` — `browser/browser/newtab/asrouter.ftl` — Uses informal 你 instead of the locale's formal 您, inconsistent with the parallel string refresh-reinstalled-profile-infobar-message.
    - Current: `看起来你有一段时间没有打开`
    - Source: `It looks like you haven’t started { -brand-short-name } in a while. Do you want to clean it up for a fresh, like-new experience? And by the way, welcome back!`
    - Suggest: `看起来您有一段时间没有打开`
    - The zh-CN convention is the formal 您; the adjacent string refresh-reinstalled-profile-infobar-message uses 您, so this mixes registers.
- `onboarding-many-tabs-title` — `browser/browser/newtab/onboarding.ftl` — onboarding-many-tabs-title (onboarding.ftl) — "你的标签，由你而定" → 您.
    - Source: `Your tabs, your way`
    - Suggest: `您.`
- `browsing-protection-group2` — `browser/browser/preferences/preferences.ftl` — deceptive content: security-browsing-protection 欺诈内容 vs browsing-protection-group2 诈骗内容 — pick one.
    - Source: `description: Dangerous sites and downloads can put your data and device at risk. { -brand-short-name } automatically blocks them, and warns you about risky or unwanted software. label: Deceptive content and dangerous so…`
- `cfr-protections-panel-body` — `browser/browser/protectionsPanel.ftl` — "你的数据只由你掌握。…可保护您…" mixes 你/您 → use 您 throughout.
    - Source: `Keep your data to yourself. { -brand-short-name } protects you from many of the most common trackers that follow what you do online.`
    - Suggest: `use 您 throughout.`
- `reload-tab` — `browser/browser/tabContextMenu.ftl` — reload: reload-tab / reload-tabs (tabContextMenu.ftl) use 刷新 vs 重新加载 elsewhere → 重新加载.
    - Source: `accesskey: R label: Reload Tab`
    - Suggest: `重新加载.`
- `reload-tabs` — `browser/browser/tabContextMenu.ftl` — reload: reload-tab / reload-tabs (tabContextMenu.ftl) use 刷新 vs 重新加载 elsewhere → 重新加载.
    - Source: `accesskey: R label: Reload Tabs`
    - Suggest: `重新加载.`
- `un-survey-checkbox-label` — `browser/installer/custom.ftl` — Informal 你 is used where the locale and the rest of the installer use the formal 您.
    - Current: `告诉 Mozilla 你为什么卸载`
    - Source: `Tell Mozilla why you uninstalled { $BrandShortName }`
    - Suggest: `告诉 Mozilla 您为什么卸载`
    - The zh-CN register is formal 您, and the neighbouring installer strings (options-summary, option-custom-desc and others) use 您. This string mixes in 你.
- `inactive-css-not-grid-or-flex-container-or-multicol-container` — `devtools/client/tooltips.ftl` — multicolumn / flex / grid (devtools): inactive-css-not-grid-or-flex-container-or-multicol-container uses 多栏 + English "Flex 容器、Grid 容器" vs siblings' 多列 + 弹性/网格 → align to 多列 / 弹性容器 / 网格容器.
    - Source: `<strong>{ $property }</strong> has no effect on this element since it’s not a flex container, a grid container, or a multi-column container.`
- `webconsole-commands-start-tracing-to-web-console` — `devtools/shared/webconsole-commands.ftl` — "Web Console" is rendered as 网络控制台 (Network console) instead of the established Web 控制台.
    - Current: `网络控制台`
    - Source: `Started tracing to Web Console`
    - Suggest: `Web 控制台`
    - Elsewhere the locale calls the Web Console "Web 控制台" (for example in webconsole-console-api-disabled). "网络控制台" means "network console", which users could confuse with the Network Monitor.
- `webconsole-evaluation-notification-no-original-variable-mapping` — `devtools/shared/webconsole.ftl` — “Evaluation results” is rendered as “估算结果” (estimation results), which is inconsistent with “评估结果” in webconsole-result-title and wrong for code evaluation.
    - Current: `估算结果可能不准确`
    - Source: ``Original variables name mapping in the debugger is disabled. Evaluation results might not be accurate. Click the `Show original variables` checkbox in the debugger scopes panel to enable.``
    - Suggest: `评估结果可能不准确`
    - In the console, “evaluation” means running the code, not estimating. The same surface translates “Evaluation result” as “评估结果”.
- `dom-deprecated-window-full-screen` — `dom/dom/deprecations.ftl` — The ordinary English word "attribute" was left untranslated in an otherwise Chinese sentence.
    - Current: `Window.fullScreen attribute 已弃用`
    - Source: `Window.fullScreen attribute is deprecated and will be removed in the future.`
    - Suggest: `Window.fullScreen 属性已弃用`
    - "attribute" is a plain descriptive word, not part of the API identifier. The locale translates it as 属性 elsewhere, for example in the allowfullscreen string.
- `html-parser-error-foo-seen-when-foo-open` — `dom/dom/htmlparser.ftl` — Uses the Taiwan term 型别 instead of the zh-CN term 类型.
    - Current: `相同型别`
    - Source: `Start tag “{ $name }” seen but an element of the same type was already open.`
    - Suggest: `相同类型`
    - 型别 is Taiwan usage. zh-CN uses 类型.
- `html-parser-error-form-when-form-open` — `dom/dom/htmlparser.ftl` — Uses the Taiwan term 巢状 instead of 嵌套, which this file already uses for 'nested'.
    - Current: `巢状表单`
    - Source: `Saw a “form” start tag, but there was already an active “form” element. Nested forms are not allowed. Ignoring the tag.`
    - Suggest: `嵌套表单`
    - 巢状 is Taiwan usage. html-parser-error-nested-comment in the same file renders 'nested' as 嵌套.
- `html-parser-error-non-space-after-body` — `dom/dom/htmlparser.ftl` — Uses the Taiwan term 字元 instead of the zh-CN term 字符.
    - Current: `非空白字元`
    - Source: `Non-space character after body.`
    - Suggest: `非空白字符`
    - 字元 is Taiwan usage. zh-CN uses 字符.
- `html-parser-error-non-space-after-frameset` — `dom/dom/htmlparser.ftl` — Uses the Taiwan term 字元 instead of the zh-CN term 字符.
    - Current: `非空白字元`
    - Source: `Non-space after “frameset”.`
    - Suggest: `非空白字符`
    - 字元 is Traditional-Chinese/Taiwan usage. zh-CN uses 字符, and the same file also uses 非空白符号.
- `html-parser-error-non-space-in-colgroup-in-fragment` — `dom/dom/htmlparser.ftl` — Uses the Taiwan terms 剖析 and 字元 instead of the zh-CN terms 解析 and 字符.
    - Current: `剖析片段时在“colgroup”当中发现非空白字元`
    - Source: `Non-space in “colgroup” when parsing fragment.`
    - Suggest: `解析片段时在“colgroup”当中发现非空白字符`
    - 剖析 and 字元 are Taiwan usage. zh-CN uses 解析 for parsing and 字符 for character.
- `html-parser-error-non-space-in-frameset` — `dom/dom/htmlparser.ftl` — Uses the Taiwan term 字元 instead of the zh-CN term 字符.
    - Current: `非空白字元`
    - Source: `Non-space in “frameset”.`
    - Suggest: `非空白字符`
    - 字元 is Taiwan usage. zh-CN uses 字符.
- `html-parser-error-non-space-in-noscript-in-head` — `dom/dom/htmlparser.ftl` — Uses the Taiwan term 字元 instead of the zh-CN term 字符.
    - Current: `非空白字元`
    - Source: `Non-space character inside “noscript” inside “head”.`
    - Suggest: `非空白字符`
    - 字元 is Taiwan usage. zh-CN uses 字符.
- `download-cert-message-desc` — `security/manager/security/pippki/pippki.ftl` — Certificate Authority: download-cert-message 认证机构 vs download-cert-message-desc/edit-trust-ca 颁发机构 → 颁发机构.
    - Source: `Before trusting this CA for any purpose, you should examine its certificate and its policy and procedures (if available).`
    - Suggest: `颁发机构.`
- `user-context-add-container2` — `toolkit/toolkit/global/contextual-identity.ftl` — "container" is rendered as 「身份」 instead of the established zh-CN term 「容器」.
    - Current: `添加新身份`
    - Source: `label: Add new container`
    - Suggest: `添加新容器`
    - Firefox Container Tabs are consistently translated as 容器标签页/容器 in zh-CN; 身份 names a different concept and is inconsistent with the rest of the container UI.
- `user-context-add-container2-panel-item` — `toolkit/toolkit/global/contextual-identity.ftl` — "container" is rendered as 「身份」 instead of the established zh-CN term 「容器」.
    - Current: `添加新身份`
    - Source: `Add new container`
    - Suggest: `添加新容器`
    - Inconsistent with the zh-CN term 容器 used for Firefox container tabs.
- `user-context-manage-containers2` — `toolkit/toolkit/global/contextual-identity.ftl` — "containers" is rendered as 「身份」 instead of the established zh-CN term 「容器」.
    - Current: `管理身份`
    - Source: `label: Manage containers`
    - Suggest: `管理容器`
    - Firefox Container Tabs are consistently translated as 容器 in zh-CN; 身份 names a different concept.
- `user-context-manage-containers2-panel-item` — `toolkit/toolkit/global/contextual-identity.ftl` — "containers" is rendered as 「身份」 instead of the established zh-CN term 「容器」.
    - Current: `管理身份`
    - Source: `Manage containers`
    - Suggest: `管理容器`
    - Inconsistent with the zh-CN term 容器 used for Firefox container tabs.

### E. Typography, punctuation & spacing

- `ai-window-delete-all-memories-message` — `browser/browser/aiFeatures.ftl` — The quotation marks around the option name don't match: an opening curly quote is used where the closing one should be.
    - Current: `“学习“`
    - Source: `Existing memories will be deleted. If you don’t want any new memories created, uncheck the options to “Learn from…” in { -smart-window-brand-name } settings.`
    - Suggest: `“学习”`
    - zh-CN uses curly double quotes “ ”, so the closing mark must be ”, not a second opening “.
- `main-context-menu-video-take-snapshot` — `browser/browser/browserContext.ftl` — `main-context-menu-video-take-snapshot` uses three dots where this locale uses …
    - Current: `视频截图...`
    - Source: `accesskey: S label: Take Snapshot…`
    - The tree uses … 425 times against 11 ASCII runs.
- `main-context-menu-video-take-snapshot` — `browser/browser/browserContext.ftl` — ASCII ... → …. appmenu-fxa-setup-sync (appmenu.ftl), main-context-menu-video-take-snapshot (browserContext.ftl), cfr-doorhanger-bookmark-fxa-link-text (asrouter.ftl), about-debugging-sidebar-item-connect-button-connecting / about-debugging-setup-usb-status-updating (aboutdebugging.ftl), printui-system-dialog-link / printui-print-progress-indicator (printUI.ftl).
    - Current: `...`
    - Source: `accesskey: S label: Take Snapshot…`
    - Suggest: `…`
- `clear-data-for-site-cookies` — `browser/browser/clearDataForSite.ftl` — List-item terminal 。 — clear-data-for-site-cookies (clearDataForSite.ftl) carries a trailing 。 the sibling list items don't → drop for consistency. (minor)
    - Source: `Cookies and site data, which may sign you out of the site`
    - Suggest: `drop for consistency.`
- `firefox-relay-mask-generation-failed` — `browser/browser/firefoxRelay.ftl` — Stray space. options-enable-f12-tooltip (toolbox-options.ftl, space after 「，」); firefox-relay-mask-generation-failed (firefoxRelay.ftl, space after 「。」before HTTP).
    - Source: `{ -relay-brand-name } could not generate a new mask. HTTP error code: { $status }.`
- `ipprotection-come-back-title` — `browser/browser/ipProtection.ftl` — CJK↔Latin spacing (missing space around Latin/acronyms, inconsistent with same file): devmgr-button-enable-fips/-disable-fips/load-device-modname-default + devinfo-hwversion/-fwversion (deviceManager.ftl, e.g. 启用FIPS → 启用 FIPS), xpath-bad-argument-count/-bad-extension-function (xslt.ftl), ipprotection-come-back-title (ipProtection.ftl, 内置VPN → 内置 VPN), about-webrtc-aec-logging-unavailable-sandbox…
    - Source: `Come back to try built-in VPN`
- `cfr-doorhanger-bookmark-fxa-link-text` — `browser/browser/newtab/asrouter.ftl` — `cfr-doorhanger-bookmark-fxa-link-text` uses three dots where this locale uses …
    - Current: `立即同步书签...`
    - Source: `Sync bookmarks now…`
    - The tree uses … 425 times against 11 ASCII runs.
- `cfr-doorhanger-bookmark-fxa-link-text` — `browser/browser/newtab/asrouter.ftl` — ASCII ... → …. appmenu-fxa-setup-sync (appmenu.ftl), main-context-menu-video-take-snapshot (browserContext.ftl), cfr-doorhanger-bookmark-fxa-link-text (asrouter.ftl), about-debugging-sidebar-item-connect-button-connecting / about-debugging-setup-usb-status-updating (aboutdebugging.ftl), printui-system-dialog-link / printui-print-progress-indicator (printUI.ftl).
    - Current: `...`
    - Source: `Sync bookmarks now…`
    - Suggest: `…`
- `amo-picker-subtitle` — `browser/browser/newtab/onboarding.ftl` — Reversed / mismatched curly quotes (opening/closing swapped or mixed): load-module-help-root-certs-module-name (deviceManager.ftl, ”Root Certs“), amo-picker-subtitle (onboarding.ftl, ”小程序“), unified-extensions-item-open-menu (unifiedExtensions.ftl, ”{ $extensionName }”), profiles-delete-profile-confirm (aboutProfiles.ftl, curly “ opened, straight " closed) → use “…”.
    - Source: `Extensions are like apps for your browser, and they let you protect passwords, download videos, find deals, block annoying ads, change how your browser looks, and much more.`
    - Suggest: `use “…”.`
- `prefs-sync-turn-on-syncing` — `browser/browser/preferences/preferences.ftl` — `prefs-sync-turn-on-syncing` uses three dots where this locale uses …
    - Current: `开启同步...`
    - Source: `accesskey: s label: Turn on syncing…`
    - The tree uses … 425 times against 11 ASCII runs.
- `prefs-syncing-button` — `browser/browser/preferences/preferences.ftl` — `prefs-syncing-button` uses three dots where this locale uses …
    - Current: `正在同步...`
    - Source: `label: Syncing…`
    - The tree uses … 425 times against 11 ASCII runs.
- `prefs-syncing-button-2` — `browser/browser/preferences/preferences.ftl` — `prefs-syncing-button-2` uses three dots where this locale uses …
    - Current: `正在同步...`
    - Source: `label: Syncing… title: Sync now`
    - The tree uses … 425 times against 11 ASCII runs.
- `speech-dispatcher-lib-too-old` — `browser/browser/speechDispatcher.ftl` — Wrong terminal punctuation. speech-dispatcher-lib-too-old (speechDispatcher.ftl) ends with 「，」→ 。.
    - Source: `You can’t use speech synthesis because Speech Dispatcher needs to be updated.`
    - Suggest: `。.`
- `unified-extensions-item-open-menu` — `browser/browser/unifiedExtensions.ftl` — Reversed / mismatched curly quotes (opening/closing swapped or mixed): load-module-help-root-certs-module-name (deviceManager.ftl, ”Root Certs“), amo-picker-subtitle (onboarding.ftl, ”小程序“), unified-extensions-item-open-menu (unifiedExtensions.ftl, ”{ $extensionName }”), profiles-delete-profile-confirm (aboutProfiles.ftl, curly “ opened, straight " closed) → use “…”.
    - Source: `aria-label: Open menu for { $extensionName }`
    - Suggest: `use “…”.`
- `options-summary` — `browser/installer/custom.ftl` — A stray space sits before the fullwidth full stop.
    - Current: `［下一步］ 。`
    - Source: `Choose the type of setup you prefer, then click Next.`
    - Suggest: `［下一步］。`
    - Fullwidth punctuation is never preceded by a space in zh-CN, so this space shows up as a visible gap in the text.
- `un-refresh-page-title` — `browser/installer/custom.ftl` — There is a stray space before the fullwidth question mark.
    - Current: `吗 ？`
    - Source: `Refresh { $BrandShortName } Instead?`
    - Suggest: `吗？`
    - In zh-CN, fullwidth punctuation follows the preceding character with no space in between. This space shows up as a visible gap in the title.
- `nsis-error-writing` — `browser/installer/override.ftl` — Extra space after fullwidth colon.
    - Current: `提取： 写文件错误`
    - Source: `Extract: error writing to file{   }`
    - Suggest: `提取：写文件错误`
    - Fullwidth punctuation already carries spacing; the added space is inconsistent with other strings such as 无法写入：.
- `nsis-license-text-rb` — `browser/installer/override.ftl` — Stray half-width period follows the fullwidth period.
    - Current: `协议条款。.`
    - Source: `Please review the license agreement before installing { $BrandFullNameDA }. If you accept all terms of the agreement, select the first option below. { $ClickInstructions }`
    - Suggest: `协议条款。`
    - Duplicated sentence-ending punctuation; zh-CN uses a single fullwidth 。.
- `about-debugging-setup-usb-status-updating` — `devtools/client/aboutdebugging.ftl` — ASCII ... → …. appmenu-fxa-setup-sync (appmenu.ftl), main-context-menu-video-take-snapshot (browserContext.ftl), cfr-doorhanger-bookmark-fxa-link-text (asrouter.ftl), about-debugging-sidebar-item-connect-button-connecting / about-debugging-setup-usb-status-updating (aboutdebugging.ftl), printui-system-dialog-link / printui-print-progress-indicator (printUI.ftl).
    - Current: `...`
    - Source: `Updating…`
    - Suggest: `…`
- `about-debugging-setup-usb-status-updating` — `devtools/client/aboutdebugging.ftl` — `about-debugging-setup-usb-status-updating` uses three dots where this locale uses …
    - Current: `正在更新...`
    - Source: `Updating…`
    - The tree uses … 425 times against 11 ASCII runs.
- `about-debugging-sidebar-item-connect-button-connecting` — `devtools/client/aboutdebugging.ftl` — ASCII ... → …. appmenu-fxa-setup-sync (appmenu.ftl), main-context-menu-video-take-snapshot (browserContext.ftl), cfr-doorhanger-bookmark-fxa-link-text (asrouter.ftl), about-debugging-sidebar-item-connect-button-connecting / about-debugging-setup-usb-status-updating (aboutdebugging.ftl), printui-system-dialog-link / printui-print-progress-indicator (printUI.ftl).
    - Current: `...`
    - Source: `Connecting…`
    - Suggest: `…`
- `about-debugging-sidebar-item-connect-button-connecting` — `devtools/client/aboutdebugging.ftl` — `about-debugging-sidebar-item-connect-button-connecting` uses three dots where this locale uses …
    - Current: `正在连接...`
    - Source: `Connecting…`
    - The tree uses … 425 times against 11 ASCII runs.
- `animation-inspector-tooltip-duration` — `devtools/client/animation-inspector.ftl` — This label uses a half-width colon where zh-CN uses a fullwidth one.
    - Current: `持续时间:`
    - Source: `Duration: { $duration }`
    - Suggest: `持续时间：`
    - zh-CN uses fullwidth punctuation (`：`). The sibling tooltip strings, such as 延迟： and 结束延迟：, all use the fullwidth colon.
- `animation-inspector-tooltip-iteration-count` — `devtools/client/animation-inspector.ftl` — This label uses a half-width colon where zh-CN uses a fullwidth one.
    - Current: `重复:`
    - Source: `Repeats: { $count }`
    - Suggest: `重复：`
    - zh-CN uses fullwidth punctuation (`：`). This is inconsistent with the sibling tooltip strings.
- `animation-inspector-tooltip-playback-rate` — `devtools/client/animation-inspector.ftl` — The colon between the label and the value is missing.
    - Current: `播放速率 { $rate }`
    - Source: `Playback rate: { $rate }`
    - Suggest: `播放速率：{ $rate }`
    - The en-US has 'Playback rate: { $rate }', and every sibling tooltip puts a fullwidth colon between label and value. Without it, the label runs straight into the number.
- `serviceWorkerInfo.activating` — `devtools/client/debugger.properties` — `serviceWorkerInfo.activating` uses three dots where this locale uses …
    - Current: `正在激活...`
    - Source: `activating`
    - The tree uses … 425 times against 11 ASCII runs.
- `options-enable-f12-tooltip` — `devtools/client/toolbox-options.ftl` — Stray space. options-enable-f12-tooltip (toolbox-options.ftl, space after 「，」); firefox-relay-mask-generation-failed (firefoxRelay.ftl, space after 「。」before HTTP).
    - Source: `title: Turning this option on will bind the F12 key to open or close the DevTools toolbox`
- `FullscreenDeniedContainerNotAllowed` — `dom/chrome/dom/dom.properties` — `FullscreenDeniedContainerNotAllowed` uses straight double quotes
    - Current: `请求全屏已拒绝，至少一个文档包含的元素不是一个 iframe，或没有"allowfullscreen"属性。`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - The locale's quote convention is `curly-double` (930 occurrences).
- `IDBObjectStoreMozGetAllWarning` — `dom/chrome/dom/dom.properties` — There is a stray space before the fullwidth full stop at the end of the message.
    - Current: `IDBObjectStore.getAll() 。`
    - Source: `IDBObjectStore.mozGetAll() is deprecated. Use IDBObjectStore.getAll() instead.`
    - Suggest: `IDBObjectStore.getAll()。`
    - In zh-CN, fullwidth punctuation follows the preceding text directly. The sibling strings (IDBIndexMozGetAllWarning, IDBIndexMozGetAllKeysWarning) have no space before 。.
- `MediaLoadSourceMissingSrc` — `dom/chrome/dom/dom.properties` — `MediaLoadSourceMissingSrc` uses straight double quotes
    - Current: `<source> 元素没有 "src" 属性。媒体资源加载失败。`
    - Source: `<source> element has no “src” attribute. Media resource load failed.`
    - The locale's quote convention is `curly-double` (930 occurrences).
- `MediaLoadUnsupportedMimeType` — `dom/chrome/dom/dom.properties` — `MediaLoadUnsupportedMimeType` uses straight double quotes
    - Current: `不支持 HTTP "Content-Type" 设为 "%1$S"。媒体资源 %2$S 加载失败。`
    - Source: `HTTP “Content-Type” of “%1$S” is not supported. Load of media resource %2$S failed.`
    - The locale's quote convention is `curly-double` (930 occurrences).
- `MimeNotCss` — `dom/chrome/layout/css.properties` — `MimeNotCss` uses straight double quotes
    - Current: `样式表单 %1$S 未加载，因为它的 MIME 类型 "%2$S" 不是 "text/css"。`
    - Source: `The stylesheet %1$S was not loaded because its MIME type, “%2$S”, is not “text/css”.`
    - The locale's quote convention is `curly-double` (930 occurrences).
- `MimeNotCssWarn` — `dom/chrome/layout/css.properties` — `MimeNotCssWarn` uses straight double quotes
    - Current: `样式表单 %1$S 已作为 CSS 加载，虽然它的 MIME 类型 "%2$S" 不是 "text/css"。`
    - Source: `The stylesheet %1$S was loaded as CSS even though its MIME type, “%2$S”, is not “text/css”.`
    - The locale's quote convention is `curly-double` (930 occurrences).
- `ImageMapCircleNegativeRadius` — `dom/chrome/layout/layout_errors.properties` — `ImageMapCircleNegativeRadius` uses straight double quotes
    - Current: `<area shape="circle"> 标签的 "coords" 属性不能为负的半径`
    - Source: `The “coords” attribute of the <area shape="circle"> tag has a negative radius.`
    - The locale's quote convention is `curly-double` (930 occurrences).
- `ImageMapCircleWrongNumberOfCoords` — `dom/chrome/layout/layout_errors.properties` — `ImageMapCircleWrongNumberOfCoords` uses straight double quotes
    - Current: `<area shape="circle"> 标签的 "coords" 属性未遵循 "center-x,center-y,radius" 格式。`
    - Source: `The “coords” attribute of the <area shape="circle"> tag is not in the “center-x,center-y,radius” format.`
    - The locale's quote convention is `curly-double` (930 occurrences).
- `ImageMapPolyOddNumberOfCoords` — `dom/chrome/layout/layout_errors.properties` — `ImageMapPolyOddNumberOfCoords` uses straight double quotes
    - Current: `<area shape="poly"> 标签的 "coords" 属性缺少最后的 "y" 座标值 （正确格式为 "x1,y1,x2,y2 …"）。`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is missing the last “y” coordinate (the correct format is “x1,y1,x2,y2 …”).`
    - The locale's quote convention is `curly-double` (930 occurrences).
- `ImageMapPolyWrongNumberOfCoords` — `dom/chrome/layout/layout_errors.properties` — `ImageMapPolyWrongNumberOfCoords` uses straight double quotes
    - Current: `<area shape="poly"> 标签的 "coords" 属性未遵循 "x1,y1,x2,y2 …" 格式。`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - The locale's quote convention is `curly-double` (930 occurrences).
- `ImageMapRectBoundsError` — `dom/chrome/layout/layout_errors.properties` — `ImageMapRectBoundsError` uses straight double quotes
    - Current: `<area shape="rect"> 标签的 "coords" 属性未遵循 "left,top,right,bottom" 格式。`
    - Source: `The “coords” attribute of the <area shape="rect"> tag is not in the “left,top,right,bottom” format.`
    - The locale's quote convention is `curly-double` (930 occurrences).
- `csp-ignoring-directive-without-values` — `dom/dom/csp.ftl` — The closing quote is an opening single quote (‘…‘).
    - Current: `‘{ $directive }‘`
    - Source: `Content-Security-Policy: Ignoring ‘{ $directive }’ since it does not contain any parameters.`
    - Suggest: `“{ $directive }”`
    - The quotes don't pair up, and the locale's convention is curly double quotes.
- `dom-deprecated-idb-object-store-moz-get-all` — `dom/dom/deprecations.ftl` — Stray space before the fullwidth full stop.
    - Current: `IDBObjectStore.getAll() 。`
    - Source: `IDBObjectStore.mozGetAll() is deprecated. Use IDBObjectStore.getAll() instead.`
    - Suggest: `IDBObjectStore.getAll()。`
    - Fullwidth punctuation should not have a space before it; the space shows up as an odd gap in the console message.
- `dom-slow-script-dialog-location` — `dom/dom/dialogs.ftl` — Extra half-width space after the fullwidth colon.
    - Current: `脚本： { $location }`
    - Source: `Script: { $location }`
    - Suggest: `脚本：{ $location }`
    - A fullwidth colon already includes its own spacing, so a space after it is redundant under the locale's fullwidth punctuation convention.
- `dom-fullscreen-denied-container-not-allowed` — `dom/dom/dom.ftl` — Straight ASCII double quotes used around allowfullscreen instead of the locale's curly double quotes.
    - Current: `"allowfullscreen"`
    - Source: `Request for fullscreen was denied because at least one of the document’s containing elements is not an iframe or does not have an “allowfullscreen” attribute.`
    - Suggest: `“allowfullscreen”`
    - zh-CN convention is curly double quotes “ ”; the en-US uses typographic quotes too.
- `dom-performance-observer-unsupported-entry-types` — `dom/dom/dom.ftl` — It uses a half-width colon instead of the locale's fullwidth colon.
    - Current: `entryTypes:`
    - Source: `Ignoring unsupported entryTypes: { $entryTypes }.`
    - Suggest: `entryTypes：`
    - The zh-CN conventions require fullwidth punctuation such as ：.
- `html-parser-error-premature-end-of-comment` — `dom/dom/htmlparser.ftl` — There are extra spaces around the fullwidth-quoted “-->”.
    - Current: `请使用 “-->” 结束注释`
    - Source: `Premature end of comment. Use “-->” to end a comment properly.`
    - Suggest: `请使用“-->”结束注释`
    - Fullwidth curly quotes in Chinese text take no surrounding spaces. The sibling parser messages write it without spaces, e.g. “</”之后.
- `css-declaration-expected` — `dom/dom/layout.ftl` — Uses straight single quotes around the snippet instead of curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Expected declaration but found ‘{ $snippet }’.`
    - Suggest: `“{ $snippet }”`
    - The en-US source uses typographic quotes ‘ ’, and the zh-CN convention is curly double quotes.
- `css-pseudo-selector-end-or-user-action` — `dom/dom/layout.ftl` — The sentence ends with an ASCII period instead of a fullwidth one.
    - Current: `'{ $snippet }'.`
    - Source: `Expected end of selector or a user action pseudo-class after pseudo-element but found ‘{ $snippet }’.`
    - Suggest: `'{ $snippet }'。`
    - The locale convention is fullwidth punctuation (。), and the other strings in this file end with 。.
- `css-unknown-at-rule` — `dom/dom/layout.ftl` — Uses straight single quotes around the snippet instead of curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Unrecognized at-rule or error parsing at-rule ‘{ $snippet }’.`
    - Suggest: `“{ $snippet }”`
    - The en-US source uses typographic quotes ‘ ’, and the zh-CN convention is curly double quotes.
- `css-unknown-property` — `dom/dom/layout.ftl` — Uses straight single quotes around the snippet instead of curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Unknown property ‘{ $snippet }’.`
    - Suggest: `“{ $snippet }”`
    - The en-US source uses typographic quotes ‘ ’, and the zh-CN convention is curly double quotes.
- `css-value-parsing-error` — `dom/dom/layout.ftl` — Uses straight single quotes around the snippet instead of curly quotes.
    - Current: `'{ $snippet }'`
    - Source: `Error in parsing value for ‘{ $snippet }’.`
    - Suggest: `“{ $snippet }”`
    - The en-US source uses typographic quotes ‘ ’, and the zh-CN convention is curly double quotes.
- `layout-image-map-circle-negative-radius` — `dom/dom/layout.ftl` — Uses straight double quotes instead of the locale's curly quotes.
    - Current: `"coords" 属性`
    - Source: `The “coords” attribute of the <area shape="circle"> tag has a negative radius.`
    - Suggest: `“coords”属性`
    - The zh-CN convention is curly double quotes “ ”, and the en-US source uses curly quotes here too.
- `layout-image-map-circle-wrong-number-of-coords` — `dom/dom/layout.ftl` — Uses straight double quotes instead of the locale's curly quotes.
    - Current: `"coords" 属性未遵循 "center-x,center-y,radius" 格式`
    - Source: `The “coords” attribute of the <area shape="circle"> tag is not in the “center-x,center-y,radius” format.`
    - Suggest: `“coords”属性未遵循“center-x,center-y,radius”格式`
    - The zh-CN convention is curly double quotes “ ”, and the en-US source uses curly quotes here too.
- `layout-image-map-poly-odd-number-of-coords` — `dom/dom/layout.ftl` — Stray space before a fullwidth parenthesis.
    - Current: `座标值 （`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is missing the last “y” coordinate (the correct format is “x1,y1,x2,y2 …”).`
    - Suggest: `座标值（`
    - Fullwidth punctuation already carries its own spacing, so the extra space is wrong in Chinese typography.
- `layout-image-map-poly-wrong-number-of-coords` — `dom/dom/layout.ftl` — Uses straight double quotes instead of the locale's curly quotes.
    - Current: `"coords" 属性未遵循 "x1,y1,x2,y2 …" 格式`
    - Source: `The “coords” attribute of the <area shape="poly"> tag is not in the “x1,y1,x2,y2 …” format.`
    - Suggest: `“coords”属性未遵循“x1,y1,x2,y2 …”格式`
    - The zh-CN convention is curly double quotes “ ”, and the en-US source uses curly quotes here too.
- `layout-image-map-rect-bounds-error` — `dom/dom/layout.ftl` — Uses straight double quotes instead of the locale's curly quotes.
    - Current: `"coords" 属性未遵循 "left,top,right,bottom" 格式`
    - Source: `The “coords” attribute of the <area shape="rect"> tag is not in the “left,top,right,bottom” format.`
    - Suggest: `“coords”属性未遵循“left,top,right,bottom”格式`
    - The zh-CN convention is curly double quotes “ ”, and the en-US source uses curly quotes here too.
- `xpath-bad-argument-count` — `dom/dom/xslt.ftl` — CJK↔Latin spacing (missing space around Latin/acronyms, inconsistent with same file): devmgr-button-enable-fips/-disable-fips/load-device-modname-default + devinfo-hwversion/-fwversion (deviceManager.ftl, e.g. 启用FIPS → 启用 FIPS), xpath-bad-argument-count/-bad-extension-function (xslt.ftl), ipprotection-come-back-title (ipProtection.ftl, 内置VPN → 内置 VPN), about-webrtc-aec-logging-unavailable-sandbox…
    - Source: `An XPath function was called with the wrong number of arguments.`
- `CookieSameSiteValueInvalid2` — `netwerk/necko.properties` — `CookieSameSiteValueInvalid2` uses straight double quotes
    - Current: `Cookie "%1$S"的“SameSite“值无效。支持的值为：“Lax“、“Strict“、“None“。`
    - Source: `Invalid “SameSite“ value for cookie “%1$S”. The supported values are: “Lax“, “Strict“, “None“.`
    - The locale's quote convention is `curly-double` (930 occurrences).
- `devinfo-hwversion` — `security/manager/security/certificates/deviceManager.ftl` — CJK↔Latin spacing (missing space around Latin/acronyms, inconsistent with same file): devmgr-button-enable-fips/-disable-fips/load-device-modname-default + devinfo-hwversion/-fwversion (deviceManager.ftl, e.g. 启用FIPS → 启用 FIPS), xpath-bad-argument-count/-bad-extension-function (xslt.ftl), ipprotection-come-back-title (ipProtection.ftl, 内置VPN → 内置 VPN), about-webrtc-aec-logging-unavailable-sandbox…
    - Source: `label: HW Version`
- `devmgr-button-enable-fips` — `security/manager/security/certificates/deviceManager.ftl` — CJK↔Latin spacing (missing space around Latin/acronyms, inconsistent with same file): devmgr-button-enable-fips/-disable-fips/load-device-modname-default + devinfo-hwversion/-fwversion (deviceManager.ftl, e.g. 启用FIPS → 启用 FIPS), xpath-bad-argument-count/-bad-extension-function (xslt.ftl), ipprotection-come-back-title (ipProtection.ftl, 内置VPN → 内置 VPN), about-webrtc-aec-logging-unavailable-sandbox…
    - Source: `accesskey: F label: Enable FIPS`
- `load-device-modname-default` — `security/manager/security/certificates/deviceManager.ftl` — CJK↔Latin spacing (missing space around Latin/acronyms, inconsistent with same file): devmgr-button-enable-fips/-disable-fips/load-device-modname-default + devinfo-hwversion/-fwversion (deviceManager.ftl, e.g. 启用FIPS → 启用 FIPS), xpath-bad-argument-count/-bad-extension-function (xslt.ftl), ipprotection-come-back-title (ipProtection.ftl, 内置VPN → 内置 VPN), about-webrtc-aec-logging-unavailable-sandbox…
    - Source: `value: New PKCS#11 Module`
- `load-module-help-root-certs-module-name` — `security/manager/security/certificates/deviceManager.ftl` — Reversed / mismatched curly quotes (opening/closing swapped or mixed): load-module-help-root-certs-module-name (deviceManager.ftl, ”Root Certs“), amo-picker-subtitle (onboarding.ftl, ”小程序“), unified-extensions-item-open-menu (unifiedExtensions.ftl, ”{ $extensionName }”), profiles-delete-profile-confirm (aboutProfiles.ftl, curly “ opened, straight " closed) → use “…”.
    - Source: `value: ‘Root Certs‘ is reserved and cannot be used as the module name.`
    - Suggest: `use “…”.`
- _…and 11 more; see `state/` for the full list._

---

## 4. Appendix

### Dismissed by hand (0)

_Nothing dismissed._

_One line each in `locales/zh-CN/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (4)

- `about-webrtc-aec-logging-unavailable-sandbox` — `toolkit/toolkit/about/aboutWebrtc.ftl` — auto-suggest (2026-11-30, string 6ee93ea0): unreliable finding: CJK–Latin spacing is not a recorded zh-CN convention and unspaced mixing is acceptable; adding spaces would be stylistic.
- `autofill-country-warning-message-2` — `browser/browser/preferences/formAutofill.ftl` — auto-suggest (2026-11-30, string f6b221e8): unreliable finding: A full sentence ending in 。 is normal Chinese punctuation; not clearly a defect.
- `webconsole-console-api-disabled` — `devtools/shared/webconsole.ftl` — auto-suggest (2026-11-30, string 77d030eb): unreliable finding: Half-width parentheses and commas around a list of Latin code identifiers are commonly accepted in zh-CN; the change is stylistic.
- `xslt-parse-failure` — `dom/dom/xslt.ftl` — auto-suggest (2026-11-30, string 36f155d7): unreliable finding: 样式表单 is an established, if less common, rendering of 'stylesheet'; this is a terminology preference, not a typography defect.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/zh-CN/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (54)

- `appmenu-fxa-setup-sync` — `browser/browser/appmenu.ftl` — fixed 2026-12-14
- `performance-default-content-process-count` — `browser/browser/preferences/preferences.ftl` — fixed 2026-12-02
- `list-empty-get-extensions-promo` — `toolkit/toolkit/about/aboutAddons.ftl` — fixed 2026-11-30
- `url-classifier-content-classifier-loading-url` — `toolkit/toolkit/about/url-classifier.ftl` — fixed 2026-11-05
- `restart-required-heading2` — `browser/browser/aboutRestartRequired.ftl` — fixed 2026-10-12
- `newtab-privacy-across-sites` — `browser/browser/newtab/newtab.ftl` — fixed 2026-09-14
- `newtab-privacy-message-info-1-cta` — `browser/browser/newtab/newtab.ftl` — fixed 2026-09-14
- `link-preview-onboarding-callout-title` — `browser/browser/featureCallout.ftl` — fixed 2026-08-24
- `newtab-sports-widget-loading-more` — `browser/browser/newtab/newtab.ftl` — fixed 2026-08-24
- `fxa-qrcode-pair-step2-signin` — `browser/browser/preferences/fxaPairDevice.ftl` — fixed 2026-08-24
- `do-not-track-removal3` — `browser/browser/preferences/preferences.ftl` — fixed 2026-08-24
- `preferences-etp-level-warning-message` — `browser/browser/preferences/preferences.ftl` — fixed 2026-08-24
- `security-browsing-protection` — `browser/browser/preferences/preferences.ftl` — fixed 2026-08-24
- `security-privacy-issue-warning-fingerprinters` — `browser/browser/preferences/preferences.ftl` — fixed 2026-08-24
- `custom-avatar-alt` — `browser/browser/profiles.ftl` — fixed 2026-08-24
- `safeb-blocked-addon-page-short-desc` — `browser/browser/safebrowsing/blockedSite.ftl` — fixed 2026-08-24
- `screenshots-overlay-preview-face-label` — `browser/browser/screenshots.ftl` — fixed 2026-08-24
- `protocolhandler-mailto-handler-set` — `browser/browser/webProtocolHandler.ftl` — fixed 2026-08-24
- `xpath-unknown-function` — `dom/dom/xslt.ftl` — fixed 2026-08-24
- `delete-ca-cert-impact` — `security/manager/security/certificates/certManager.ftl` — fixed 2026-08-24
- `delete-user-cert-impact` — `security/manager/security/certificates/certManager.ftl` — fixed 2026-08-24
- `edit-trust-ca` — `security/manager/security/certificates/certManager.ftl` — fixed 2026-08-24
- `import-email-cert-prompt` — `security/manager/security/certificates/certManager.ftl` — fixed 2026-08-24
- `client-auth-window` — `security/manager/security/pippki/pippki.ftl` — fixed 2026-08-24
- `download-cert-message` — `security/manager/security/pippki/pippki.ftl` — fixed 2026-08-24
- `plugins-openh264-description` — `toolkit/toolkit/about/aboutAddons.ftl` — fixed 2026-08-24
- `place-database-last-vacuum-date` — `toolkit/toolkit/about/aboutSupport.ftl` — fixed 2026-08-24
- `contentanalysis-block-dialog-body-clipboard` — `toolkit/toolkit/contentanalysis/contentanalysis.ftl` — fixed 2026-08-24
- `about-logins-import-report-description2` — `browser/browser/aboutLogins.ftl` — fixed 2026-07-28
- `spotlight-better-internet-body` — `browser/browser/newtab/asrouter.ftl` — fixed 2026-07-28
- `newtab-sports-widget-message-survey-title` — `browser/browser/newtab/newtab.ftl` — fixed 2026-07-28
- `permissions-for` — `browser/browser/pageInfo.ftl` — fixed 2026-07-28
- `browsing-use-full-keyboard-navigation` — `browser/browser/preferences/preferences.ftl` — fixed 2026-07-28
- `history-remember-option-never2` — `browser/browser/preferences/preferences.ftl` — fixed 2026-07-28
- `update-application-version` — `browser/browser/preferences/preferences.ftl` — fixed 2026-07-28
- `accessibility-text-label-issue-form-visible` — `devtools/client/accessibility.ftl` — fixed 2026-07-28
- `styleeditor-no-stylesheet-tip` — `devtools/client/styleeditor.ftl` — fixed 2026-07-28
- `webconsole-commands-usage-block` — `devtools/shared/webconsole-commands.ftl` — fixed 2026-07-28
- `xpath-unclosed-literal` — `dom/dom/xslt.ftl` — fixed 2026-07-28
- `delete-ca-cert-impact` — `security/manager/security/certificates/certManager.ftl` — fixed 2026-07-28
