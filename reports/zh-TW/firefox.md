# Firefox l10n QA — zh-TW

| | |
|---|---|
| **Generated** | 2026-12-07 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `a2dc8d6e821d` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `1bf4d2ca5683` |
| **Previous run** | 2026-12-02 @ `f79d92c0b73a` |
| **Mode** | incremental |
| **Strings reviewed this run** | 392 of 17,863 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for zh-TW: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (8)

- `profiler-popup-presets-benchmark-description` — `browser/browser/appmenu.ftl` — The sentence opens with a bare 於, which is ungrammatical and looks like a dropped 用 (用於, "used for").
    - Current: `於分析`
    - Source: `Preset for investigating { -brand-shorter-name } performance on benchmarks such as Speedometer, with low overhead.`
    - Suggest: `用於分析`
    - The en-US says "Preset for investigating…". In Chinese, "for (the purpose of)" needs 用於 or 適用於. A bare 於 at the start of the sentence leaves it without a predicate and reads as truncated.
- `a11y-role-tab` — `dom/dom/accessible.ftl` — Role description for a tab button is translated as the keyboard Tab key.
    - Current: `Tab 鍵`
    - Source: `tab`
    - Suggest: `分頁`
    - The developer comment says this is the role description for a tab button (a UI tab), not the Tab key; 「Tab 鍵」 means the keyboard key.
- `a11y-action-uncheck` — `dom/dom/accessible.ftl` — "Uncheck" action rendered as "do not check" instead of "clear the check".
    - Current: `不勾選`
    - Source: `Uncheck`
    - Suggest: `取消勾選`
    - The action clears a checkbox; 不勾選 reads as "don't check"/"not checked" rather than the action of unchecking.
- `a11y-role-section-footer` — `dom/dom/accessible.ftl` — "Section footer" is rendered as "paragraph footnote".
    - Current: `段落註腳`
    - Source: `section footer`
    - Suggest: `區段頁尾`
    - 註腳 means footnote, a different concept from a footer landmark/role of a section.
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
- `experimental-features-copy-clean-link-description` — `toolkit/toolkit/firefoxlabs/features.ftl` — The feature name 'Copy Clean Link' is written as 「複製乾淨連結」 here but as 「複製乾淨鏈結」 in the label just above it.
    - Current: `「複製乾淨連結」`
    - Source: `Automatically scrub clutter and trackers from your links as you copy them, making the Copy Clean Link feature the default copy.`
    - Suggest: `「複製乾淨鏈結」`
    - This is the name of one feature, quoted in its label and again in its description. Showing two spellings side by side is inconsistent. The label uses 鏈結, which matches the usual zh-TW Mozilla term for 'link', so the description should use the same spelling.
- `perftools-presets-benchmark-description` — `devtools/client/perftools.ftl` — The sentence starts with 於分析, which lacks the verb 用 and leaves the clause ungrammatical.
    - Current: `於分析 { -brand-shorter-name }`
    - Source: `Preset for investigating { -brand-shorter-name } performance on benchmarks such as Speedometer, with low overhead.`
    - Suggest: `用於分析 { -brand-shorter-name }`
    - The en-US "Preset for investigating…" means "used for analysing", which is 用於分析. On its own, 於分析 at the start of the sentence is a broken fragment.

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
| Files | 352 |
| Strings | 17,863 |
| Missing strings | 57 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 13 |
| Text quoting a UI label that no longer matches | 0 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | _skipped for this locale_ |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

**57 strings** are not translated yet, concentrated in:

- `browser/browser/preferences/preferences.ftl` — 17
- `browser/browser/newtab/newtab.ftl` — 11
- `toolkit/toolkit/about/certviewer.ftl` — 11
- `toolkit/toolkit/about/aboutProcesses.ftl` — 6
- `browser/browser/ipProtection.ftl` — 5
- `browser/browser/originControls.ftl` — 2
- `browser/browser/browserContext.ftl` — 1
- `browser/browser/preferences/containers.ftl` — 1
- `browser/browser/policies/policies-descriptions.ftl` — 1
- `toolkit/toolkit/neterror/netError.ftl` — 1
- `toolkit/toolkit/about/aboutLogging.ftl` — 1

**Files present but identical to en-US:**

- `toolkit/toolkit/about/aboutMozilla.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `corner` 956, `straight-double` 25, `curly-single` 9, `curly-double` 6 | **corner** |
| apostrophe | `typographic` 9, `straight` 9 | _mixed_ |
| ellipsis | `char` 422 | **char** |
| dash | `em` 61, `en` 1 | **em** |
| nbsp | `total` 1, `space-before-punctuation` 5 | **space-before-punctuation** |
| fullwidth | `punctuation` 9028 | **punctuation** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

### Proposed conventions — not applied (1)

Recurring reasons in this locale's tool-written dismissals. Nothing here reaches the reviewer until a person adds it to `firefox/locales/zh-TW/conventions.md`; an inferred reason is a model's guess at why a Pontoon reviewer said no.

- 知道了！ is an accepted zh-TW label for a visible "Dismiss" button on a prompt, message or dialog (for example on the save-payment-method prompt, the IP Protection settings message and the edit-URL dialog). Do not flag it as accepting the action or as too informal, and do not suggest 取消: that means "Cancel", which is a different action. Still flag a Dismiss label that is left in English or that clearly says the opposite of closing the message, such as confirming or saving.
    _Behind it: 3 dismissals, 2 of them rejected in Pontoon._

    - `ip_protection_settings_message_dismiss` (android) — _rejected, reason inferred_: The string ID points to a visible dismiss button on a settings message, not an accessibility description, and 知道了！ is a normal, valid acknowledgement label for that button, so the finding was likely wrong.
    - `webcompat_reporter_edit_url_dialog_dismiss` (android) — _rejected, reason inferred_: Likely rejected because 取消 means "Cancel", which is a different action from "Dismiss"; the original 知道了！ is an acceptable, natural wording for closing the dialog, so the finding is a wording preference, not an error.
    - `mozac_feature_prompts_save_payment_method_dismiss` (android) — _model_: unreliable finding: 知道了！ is a common zh-TW Mozilla rendering for Dismiss buttons on prompts, and nothing shows it would be read as accepting the save.

---

## 3. Open findings (24)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 4 |
| 2 | Wrong content (says something other than the English) | 12 |
| 3 | Degraded language (grammar, spelling, terminology) | 3 |
| 4 | Cosmetic (typography, spacing) | 5 |

### A. Functional, markup, variables & plurals

- `account-tabs-closed-remotely` — `browser/browser/accounts.ftl` — The word 'tabs' is missing, so the notification reads 'Closed N Firefox(es)'.
    - Current: `已關閉 { $closedCount } 個 { -brand-short-name }`
    - Source: `{$closedCount ->} [one] { $closedCount } { -brand-short-name } tab closed [other] { $closedCount } { -brand-short-name } tabs closed`
    - Suggest: `已關閉 { $closedCount } 個 { -brand-short-name } 分頁`
    - en-US: '{ $closedCount } { -brand-short-name } tabs closed'. The noun 分頁 was dropped, which changes what was closed.
- `appmenu-update-other-instance-message` — `browser/browser/appMenuNotifications.ftl` — 'A new Firefox update is available' is rendered as 'Firefox has been released'.
    - Current: `{ -brand-shorter-name } 已經推出，但由於`
    - Source: `A new { -brand-shorter-name } update is available, but it can’t be installed because another copy of { -brand-shorter-name } is running. Close it to continue the update, or choose to update anyway (the other copy may no…`
    - Suggest: `已推出新的 { -brand-shorter-name } 更新，但由於`
    - The en-US is about a new update being available. The translation drops 'update' and 'new', so the message is about the product being released.
- `fxa-menu-device-view-all-synced-tabs` — `browser/browser/appmenu.ftl` — `fxa-menu-device-view-all-synced-tabs` (`.label`) has plural variant ['one'], which zh-TW does not have
    - Current: `{$tabCount ->} [one] 檢視 { $tabCount } 個同步的分頁 [other] 檢視全部 { $tabCount } 個同步的分頁`
    - Source: `label: {$tabCount ->} [one] View { $tabCount } Synced Tab [other] View All { $tabCount } Synced Tabs`
    - zh-TW has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `genai-settings-chat-localhost-links` — `browser/browser/genai.ftl` — The sentence is reversed: it tells the user to bring their chatbot's llamafile to Mozilla's Innovation group.
    - Current: `將您本機端的私人聊天機器人的 <a data-l10n-name="link1">llamafile</a> 帶到 { -vendor-short-name } 的創新群組使用。`
    - Source: `Bring your own private local chatbot such as <a data-l10n-name="link1">llamafile</a> from { -vendor-short-name }’s Innovation group.`
    - Suggest: `使用您自己的本機私人聊天機器人，例如 { -vendor-short-name } 創新團隊推出的 <a data-l10n-name="link1">llamafile</a>。`
    - en-US: 'Bring your own private local chatbot such as llamafile from Mozilla's Innovation group.' llamafile comes from the Innovation group and is only an example. The translation gets the relationship backwards.
- `migration-wizard-progress-success-history` — `browser/browser/migrationWizard.ftl` — `migration-wizard-progress-success-history` has plural variant ['one'], which zh-TW does not have
    - Current: `{$maxAgeInDays ->} [one] 昨天以來 [other] 過去 { $maxAgeInDays } 天以來的資料`
    - Source: `{$maxAgeInDays ->} [one] From the last day [other] From the last { $maxAgeInDays } days`
    - zh-TW has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `home-prefs-sections-rows-option-srd` — `browser/browser/newtab/newtab.ftl` — `home-prefs-sections-rows-option-srd` (`.label`) has plural variant ['one'], which zh-TW does not have
    - Current: `{$num ->} [one] { $num } 行 [other] { $num } 行`
    - Source: `label: {$num ->} [one] { $num } row [other] { $num } rows`
    - zh-TW has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `newtab-custom-row-selector2` — `browser/browser/newtab/newtab.ftl` — `newtab-custom-row-selector2` (`.label`) has plural variant ['one'], which zh-TW does not have
    - Current: `{$num ->} [one] { $num } 行 [other] { $num } 行`
    - Source: `label: {$num ->} [one] { $num } row [other] { $num } rows`
    - zh-TW has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `security-visits-number` — `browser/browser/pageInfo.ftl` — `security-visits-number` has plural variant ['one'], which zh-TW does not have
    - Current: `{$visits ->} [0] 沒有 [one] 有，1 次 [other] 有，{ $visits } 次`
    - Source: `{$visits ->} [0] No [one] Yes, once [other] Yes, { $visits } times`
    - zh-TW has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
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
- `a11y-role-section-footer` — `dom/dom/accessible.ftl` — "Section footer" is rendered as "paragraph footnote".
    - Current: `段落註腳`
    - Source: `section footer`
    - Suggest: `區段頁尾`
    - 註腳 means footnote, a different concept from a footer landmark/role of a section.
- `a11y-role-tab` — `dom/dom/accessible.ftl` — Role description for a tab button is translated as the keyboard Tab key.
    - Current: `Tab 鍵`
    - Source: `tab`
    - Suggest: `分頁`
    - The developer comment says this is the role description for a tab button (a UI tab), not the Tab key; 「Tab 鍵」 means the keyboard key.
- `dom-svg-reference-loop` — `dom/dom/dom.ftl` — The tag name and ID variables are swapped, so the ID is shown as the tag and the tag as the ID.
    - Current: `ID 為「{ $tagName }」的 SVG <{ $id }>`
    - Source: `The SVG <{ $tagName }> with ID “{ $id }” has a reference loop.`
    - Suggest: `ID 為「{ $id }」的 SVG <{ $tagName }>`
    - The source reads 'SVG <{ $tagName }> with ID “{ $id }”'. The translation puts each variable in the other's slot.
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

### D. Terminology, register & consistency

- `about-logins-import-report-row-index` — `browser/browser/aboutLogins.ftl` — 'Row N' is rendered as 'N 行', which reads as 'N rows' rather than 'row number N'.
    - Current: `{ $number } 行`
    - Source: `Row { $number }`
    - Suggest: `第 { $number } 行`
    - This labels a single row index in the import report. Chinese needs the ordinal 第 here. Without it the text reads as a count.
- `experimental-features-copy-clean-link-description` — `toolkit/toolkit/firefoxlabs/features.ftl` — The feature name 'Copy Clean Link' is written as 「複製乾淨連結」 here but as 「複製乾淨鏈結」 in the label just above it.
    - Current: `「複製乾淨連結」`
    - Source: `Automatically scrub clutter and trackers from your links as you copy them, making the Copy Clean Link feature the default copy.`
    - Suggest: `「複製乾淨鏈結」`
    - This is the name of one feature, quoted in its label and again in its description. Showing two spellings side by side is inconsistent. The label uses 鏈結, which matches the usual zh-TW Mozilla term for 'link', so the description should use the same spelling.

### E. Typography, punctuation & spacing

_Nothing in this category._

---

## 4. Appendix

### Dismissed by hand (28)

- `PENeverMatchingHostSelector` — `dom/chrome/layout/css.properties` — pontoon-rejected (2026-11-08): rejected in Pontoon without comment; likely reason (inferred): The suggestion left the English word 'featureless' untranslated in the Chinese text, which is a new error.
- `PostMessageSharedMemoryObjectToCrossOriginWarning` — `dom/chrome/dom/dom.properties` — pontoon-rejected (2026-11-08): rejected in Pontoon: 93Rx_ofmgBDhnz4QZD1aHlOg0uY: <p>post is an action verb, not postmessage.</p>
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

### Closed by the fixer (10)

- `STUB_BLURB_FIRST3` — `browser/installer/nsisstrings.properties` — auto-suggest (2026-11-09, string 56cf369f): unreliable finding: Keeping 'Open Web' as a concept term is a plausible stylistic choice, not a clear error.
- `about-networking-ssl-tokens-summary-count` — `toolkit/toolkit/about/aboutNetworking.ftl` — auto-suggest (2026-11-30, string d240f992): unreliable finding: The dead [one] variant mirrors the source structure and is harmless since [other] is shown; removing it is a structural change, not a translation defect.
- `downloads-files-not-downloaded` — `browser/browser/downloads.ftl` — auto-suggest (2026-11-09, string ed64d941): unreliable finding: Dead [one] variant is harmless; the [other] output is correct, and removal requires changing select markup.
- `home-prefs-sections-rows-option` — `browser/browser/preferences/preferences.ftl` — auto-suggest (2026-11-30, string 9e3b965b): An extra [one] variant is harmless in Fluent; the [other] catch-all is correct and always shown.
- `main-context-menu-use-mini-window` — `browser/browser/miniWindow.ftl` — auto-suggest (2026-11-09, string bb628b99): unreliable finding: 段落 is a plausible rendering of Section and the claimed 區域 usage in the overlay header cannot be verified here.
- `menu-share-copy-links` — `browser/browser/browser.ftl` — auto-suggest (2026-11-09, string 8bf28060): unreliable finding: The unused [one] variant is harmless; the [other] output is correct and removing it would require changing select markup.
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

### Fixed to date (222)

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
- `dom-slow-addon-script-dialog-message` — `dom/dom/dialogs.ftl` — fixed 2026-12-02
- `dom-slow-addon-script-dialog-message` — `dom/dom/dialogs.ftl` — fixed 2026-12-02
- `dom-slow-script-dialog-location` — `dom/dom/dialogs.ftl` — fixed 2026-12-02
- `dom-slow-script-dialog-stop-button` — `dom/dom/dialogs.ftl` — fixed 2026-12-02
- `dom-parser-speculation-failed` — `dom/dom/dom.ftl` — fixed 2026-12-02
- `dom-form-validation-pattern-mismatch-with-title` — `dom/dom/form-validation.ftl` — fixed 2026-12-02
- `ipprotection-unlimited-bandwidth-promo` — `browser/browser/ipProtection.ftl` — fixed 2026-11-30
- `permission.register-protocol-handler.label` — `browser/chrome/browser/sitePermissions.properties` — fixed 2026-11-30
- `Revert` — `toolkit/chrome/global/commonDialogs.properties` — fixed 2026-11-23
- `smartwindow-group-tabs-all-sorted` — `browser/browser/autoTabGrouping.ftl` — fixed 2026-11-16
- `decoder-doctor-no-codecs-linux-message` — `browser/browser/browser.ftl` — fixed 2026-11-16
- `identity-https-only-info-turn-on3` — `browser/browser/browser.ftl` — fixed 2026-11-16
- `customkeys-description` — `browser/browser/customkeys.ftl` — fixed 2026-11-16
- `ip-protection-not-opted-in-inclusions-enabled` — `browser/browser/ipProtection.ftl` — fixed 2026-11-16
- `connection-dns-over-https-url-item` — `browser/browser/preferences/preferences.ftl` — fixed 2026-11-16
- `inspector-emulation-panel-reduced-motion-no-preference` — `devtools/client/inspector.ftl` — fixed 2026-11-16
- `styleeditor-new-button` — `devtools/client/styleeditor.ftl` — fixed 2026-11-16
- `url-classifier-content-classifier-col-important` — `toolkit/toolkit/about/url-classifier.ftl` — fixed 2026-11-16
- `password-manager-update-password-button-delete` — `toolkit/toolkit/passwordmgr/passwordmgr.ftl` — fixed 2026-11-16
- `about-logins-add-password-tooltip` — `browser/browser/aboutLogins.ftl` — fixed 2026-11-09
- `about-logins-confirm-export-dialog-message2` — `browser/browser/aboutLogins.ftl` — fixed 2026-11-09
- `about-logins-login-list-empty-search-title2` — `browser/browser/aboutLogins.ftl` — fixed 2026-11-09
- `smart-window-model-custom-info` — `browser/browser/aiFeatures.ftl` — fixed 2026-11-09
