# Firefox l10n QA — zh-TW

| | |
|---|---|
| **Generated** | 2026-12-02 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `f79d92c0b73a` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3cffe8b4bd13` |
| **Previous run** | 2026-11-30 @ `86333dde1d6e` |
| **Mode** | incremental |
| **Strings reviewed this run** | 63 of 17,491 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for zh-TW: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (1)

- `webconsole-menu-open-in-sidebar` — `devtools/shared/webconsole.ftl` — The translation means "inspect the object that is in the sidebar" instead of "inspect the object in the sidebar".
    - Current: `檢測側邊欄中的物件`
    - Source: `accesskey: V label: Inspect object in Sidebar`
    - Suggest: `在側邊欄中檢測物件`
    - In en-US, "in Sidebar" says where the inspection happens: this menu item opens the logged object in the sidebar. The zh-TW makes 側邊欄中 describe the object, which suggests the object is already in the sidebar.

### ✅ Fixed since the last run (23)

- `smartwindow-onboarding-model-label` — `browser/browser/aiWindow.ftl` — Uses informal 你 instead of the polite 您 used throughout the surrounding onboarding strings.
    - Current: `挑選你的 AI 模型`
    - Source: `Pick your AI model`
    - Suggest: `挑選您的 AI 模型`
    - All sibling strings in the Smart Window onboarding flow (e.g. 依照您的喜好設定, 選擇…要如何了解您) address the user with 您; this label breaks the established form of address.
- `toolbar-switcher-customizable-label-v2` — `browser/browser/aiWindow.ftl` — 'Classic Window' is rendered as 經典視窗 here, while the rest of the Smart Window UI uses 傳統視窗.
    - Current: `切換智慧視窗與經典視窗`
    - Source: `label: { -smart-window-brand-name } switcher tooltiptext: Switch between Smart and Classic Windows`
    - Suggest: `切換智慧視窗與傳統視窗`
    - The same file uses 傳統視窗 throughout, including the v1 tooltip of this string and the switcher labels. Users would see two different names for the same window type.
- `smartwindow-nl-retry-message` — `browser/browser/aiWindowContent.ftl` — The phrase 關閉分頁起來 is ungrammatical.
    - Current: `若您還是想要關閉分頁起來`
    - Source: `If you still want to close tabs, choose <strong>Retry</strong> and make your selection in the card that opens.`
    - Suggest: `若您還是想要關閉分頁`
    - The complement 起來 does not combine with 關閉. It looks copied from the group-tabs sibling string (將分頁群組起來).
- `smartwindow-search-loader-text` — `browser/browser/aiWindowContent.ftl` — 'Loaded search results in this tab' is rendered as 'in this window'.
    - Current: `已於此視窗載入搜尋結果。`
    - Source: `Loaded search results in this tab. Analyzing…`
    - Suggest: `已於此分頁載入搜尋結果。`
    - The developer comment says the results were loaded into the current tab and that the tab's content changed. 視窗 (window) points the user to the wrong place.
- `confirmation-hint-tab-group-button-removed` — `browser/browser/confirmationHints.ftl` — "Find" (locate) is rendered as 搜尋 (search), wrongly suggesting the menu lets you search tab groups.
    - Current: `可在此選單搜尋分頁群組`
    - Source: `Find tab groups in this menu`
    - Suggest: `可在此選單找到分頁群組`
    - Per the developer comment, this hint points to the app menu where tab groups can still be found after the toolbar button is removed. 'Find' means 'locate', not 'search'; 搜尋 implies a search function in the menu.
- `ipprotection-message-default-browser-confirmation` — `browser/browser/ipProtection.ftl` — The heading leaves out "more", so the additional locations read as the total number of locations.
    - Current: `您已獲得 { $additionalLocationsCount } 個 VPN 連線位置`
    - Source: `heading: {$additionalLocationsCount ->} [one] You’ve got { $additionalLocationsCount } more VPN location [other] You’ve got { $additionalLocationsCount } more VPN locations message: Thanks for making { -brand-short-name…`
    - Suggest: `您已額外獲得 { $additionalLocationsCount } 個 VPN 連線位置`
    - The en-US says "You've got N more VPN locations", and the developer comment describes the variable as the number of additional locations. The translation says the user has N locations, which gets the count wrong.
- `ipprotection-summer-promo-offramp-subscription-upsell-description` — `browser/browser/ipProtection.ftl` — Date is missing 日 and "Keep … after August 31" is rendered as "from August 31 enjoy", losing the sense of continuing the benefit.
    - Current: `於 8 月 31 起享有`
    - Source: `Keep unlimited bandwidth after August 31, with 300+ locations on 5 devices to make your browsing harder to trace back to you.`
    - Suggest: `8 月 31 日後仍可繼續享有`
    - en-US says to keep unlimited bandwidth after August 31; 「於 8 月 31 起」 omits 日 (other promo strings use 8 月 31 日) and drops 'keep'.
- `policy-Authentication2` — `browser/browser/policies/policies-descriptions.ftl` — The phrase 進行設定相關功能 is ungrammatical.
    - Current: `對支援整合式驗證的網站進行設定相關功能`
    - Source: `Configure integrated authentication for websites that support it, and which HTTP authentication schemes are disabled.`
    - Suggest: `為支援整合式驗證的網站設定該功能`
    - 進行設定相關功能 is a garbled construction. The source means 'configure integrated authentication for websites that support it'.
- `policy-DisableThirdPartyModuleBlocking2` — `browser/browser/policies/policies-descriptions.ftl` — The policy's purpose is misdescribed: the Chinese says the page is blocked in order to block third-party modules
    - Current: `防止使用者開啟第三方模組資訊（about:third-party）頁面，以封鎖第三方模組注入 { -brand-short-name } 程序。`
    - Source: `Prevent the user from using Third-party Module Information (about:third-party) to block third-party modules injected into the { -brand-short-name } process.`
    - Suggest: `防止使用者透過第三方模組資訊（about:third-party）頁面封鎖注入 { -brand-short-name } 程序的第三方模組。`
    - The en-US says the policy stops the user from using about:third-party to block injected modules. The Chinese 以封鎖… turns module blocking into the purpose of the policy, which is the reverse of what it does.
- `tab-context-add-tab-to-group` — `browser/browser/tabbrowser.ftl` — The plural variant uses the possessive 的 where it needs the measure word 個, so it reads 'add the tabs of N to group'.
    - Current: `將 { $tabCount } 的分頁加入至群組`
    - Source: `accesskey: G label: {$tabCount ->} [1] Add to Group [other] Add { $tabCount } Tabs to Group`
    - Suggest: `將 { $tabCount } 個分頁加入至群組`
    - The en-US is 'Add N Tabs to Group'. A number in Chinese needs the classifier 個, as in the sibling string 移動 { $tabCount } 個分頁到. With 的 the phrase is ungrammatical.
- `httpAuthSchemeDisabled` — `browser/chrome/overrides/appstrings.properties` — The agent construction is ungrammatical: 在您的連線設定已停用 lacks 中, or a passive 被.
    - Current: `在您的連線設定已停用`
    - Source: `The authentication method requested by the site has been disabled by your connection settings.`
    - Suggest: `已被您的連線設定停用`
    - The source says the method 'has been disabled by your connection settings'. The Chinese is missing the passive or locative marker.
- `mui-text-welcome-info-text` — `browser/installer/mui.ftl` — The translation says updating system files may require a reboot, but the source says closing other apps lets setup update them without rebooting.
    - Current: `為了更新相關的系統檔案可能必須重新啟動電腦。`
    - Source: `This wizard will guide you through the installation of { $BrandFullNameDA }.  It is recommended that you close all other applications before starting Setup. This will make it possible to update relevant system files wit…`
    - Suggest: `如此一來，更新相關系統檔案時就不必重新啟動電腦。`
    - The en-US gives the reason for closing other applications: it makes it possible to update system files without rebooting. The zh-TW drops that reason and says a reboot may be needed to update system files. That is the opposite of what the en-US says.
- `MUI_TEXT_WELCOME_INFO_TEXT` — `browser/installer/mui.properties` — The meaning is reversed: the en-US says closing other apps lets Setup avoid a reboot, but the Chinese says a reboot may be needed
    - Current: `安裝前建議您關閉其他的常駐程式，為了更新相關的系統檔案可能必須重新啟動電腦。`
    - Source: `This wizard will guide you through the installation of $BrandFullNameDA.  It is recommended that you close all other applications before starting Setup. This will make it possible to update relevant system files without…`
    - Suggest: `安裝前建議您關閉其他所有程式，這樣就可以更新相關的系統檔案而不需要重新啟動電腦。`
    - The en-US says 'This will make it possible to update relevant system files without having to reboot your computer.' The Chinese says the computer may have to be restarted to update system files, which is the opposite.
- `nsis-dir-text` — `browser/installer/override.ftl` — Extra space after the full-width period before the placeable.
    - Current: `選擇其他資料夾。 { $ClickInstructions }`
    - Source: `Setup will install { $BrandFullNameDA } in the following folder. To install in a different folder, click Browse and select another folder. { $ClickInstructions }`
    - Suggest: `選擇其他資料夾。{ $ClickInstructions }`
    - Locale convention forbids spaces adjacent to full-width punctuation; sibling strings (e.g. nsis-license-text-rb) have no space here.
- `webconsole-css-warning-elements` — `devtools/shared/webconsole.ftl` — A half-width colon follows Chinese text, but this locale uses full-width punctuation.
    - Current: `符合選擇器的元素:`
    - Source: `Elements matching selector: { $selector }`
    - Suggest: `符合選擇器的元素：`
    - In the zh-TW tree, full-width punctuation after Chinese characters is the overwhelming norm (8324 counted). The full-width colon also replaces the space that follows the half-width one.
- `httpAuthSchemeDisabled` — `dom/chrome/appstrings.properties` — The locative phrase 在…連線設定 is missing 中, so the sentence is ungrammatical.
    - Current: `在您的連線設定已停用`
    - Source: `The authentication method requested by the site has been disabled by your connection settings.`
    - Suggest: `在您的連線設定中已停用`
    - In Chinese, 在 + noun used as a location needs a locative such as 中. The related netError string correctly says 已在連線設定中停用.
- `KillAddonScriptMessage` — `dom/chrome/dom/dom.properties` — The second paragraph refers to the browser and a 'plugin' (外掛程式) instead of the extension script.
    - Current: `瀏覽器可能還在忙碌中，或是已經無法回應。您可以現在就中斷該指令碼，或是繼續等待外掛程式完成工作。`
    - Source: `A script from the extension “%1$S” is running on this page, and making %2$S unresponsive.  It may be busy, or it may have stopped responding permanently. You can stop the script now, or you can continue to see if it wil…`
    - Suggest: `該指令碼可能還在忙碌中，或是已經永久停止回應。您可以現在就中斷該指令碼，或是繼續等待它完成工作。`
    - In en-US, 'It may be busy … see if it will complete' refers to the extension's script. Plugins are a different and obsolete concept.
- `dom-slow-addon-script-dialog-message` — `dom/dom/dialogs.ftl` — 'it' (the extension script) is rendered as 外掛程式 (plugin).
    - Current: `繼續等待外掛程式完成工作`
    - Source: `A script from the extension “{ $extensionName }” is running on this page, and making { -brand-short-name } unresponsive.  It may be busy, or it may have stopped responding permanently. You can stop the script now, or yo…`
    - Suggest: `繼續等待指令碼完成工作`
    - The source says to continue to see if the script will complete. 外掛程式 means plugin, which is a different thing.
- `dom-slow-script-dialog-location` — `dom/dom/dialogs.ftl` — A half-width colon is used after Chinese text.
    - Current: `指令碼:`
    - Source: `Script: { $location }`
    - Suggest: `指令碼：`
    - The locale convention is full-width punctuation.
- `dom-slow-script-dialog-stop-button` — `dom/dom/dialogs.ftl` — 'Script' is left in English, while the surrounding strings translate it as 指令碼.
    - Current: `停止執行 Script`
    - Source: `Stop script`
    - Suggest: `停止執行指令碼`
    - The same dialog uses 指令碼 for 'script' in its title, message and location strings.
- `dom-parser-speculation-failed` — `dom/dom/dom.ftl` — A half-width colon is used after Chinese text.
    - Current: `請參考:`
    - Source: `An unbalanced tree was written using document.write() causing data from the network to be reparsed. More information: { $url }`
    - Suggest: `請參考：`
    - The locale convention is full-width punctuation.
- `dom-form-validation-pattern-mismatch-with-title` — `dom/dom/form-validation.ftl` — Half-width colon followed by a space is used instead of the full-width colon.
    - Current: `輸入: { $title }`
    - Source: `Please match the requested format: { $title }.`
    - Suggest: `輸入：{ $title }`
    - The zh-TW convention is full-width punctuation with no surrounding spaces, as in （目前長度：{ $textLength }） in the same file.
- `dom-slow-addon-script-dialog-message` — `dom/dom/dialogs.ftl` — The subject 'It may be busy' is rendered as the browser instead of the script.
    - Current: `瀏覽器可能還在忙碌中`
    - Source: `A script from the extension “{ $extensionName }” is running on this page, and making { -brand-short-name } unresponsive.  It may be busy, or it may have stopped responding permanently. You can stop the script now, or yo…`
    - Suggest: `該指令碼可能還在忙碌中`
    - In the source, 'It' refers to the extension script, not the browser.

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
| Files | 347 |
| Strings | 17,491 |
| Missing strings | 0 |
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

**Files present but identical to en-US:**

- `toolkit/toolkit/about/aboutMozilla.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `corner` 950, `straight-double` 25, `curly-single` 9, `curly-double` 6 | **corner** |
| apostrophe | `typographic` 9, `straight` 9 | _mixed_ |
| ellipsis | `char` 417 | **char** |
| dash | `em` 54, `en` 1 | **em** |
| nbsp | `total` 1, `space-before-punctuation` 5 | **space-before-punctuation** |
| fullwidth | `punctuation` 8973 | **punctuation** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (16)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 4 |
| 2 | Wrong content (says something other than the English) | 7 |
| 3 | Degraded language (grammar, spelling, terminology) | 0 |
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
- `dom-svg-reference-loop` — `dom/dom/dom.ftl` — The tag name and ID variables are swapped, so the ID is shown as the tag and the tag as the ID.
    - Current: `ID 為「{ $tagName }」的 SVG <{ $id }>`
    - Source: `The SVG <{ $tagName }> with ID “{ $id }” has a reference loop.`
    - Suggest: `ID 為「{ $id }」的 SVG <{ $tagName }>`
    - The source reads 'SVG <{ $tagName }> with ID “{ $id }”'. The translation puts each variable in the other's slot.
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

### D. Terminology, register & consistency

- `about-logins-import-report-row-index` — `browser/browser/aboutLogins.ftl` — 'Row N' is rendered as 'N 行', which reads as 'N rows' rather than 'row number N'.
    - Current: `{ $number } 行`
    - Source: `Row { $number }`
    - Suggest: `第 { $number } 行`
    - This labels a single row index in the import report. Chinese needs the ordinal 第 here. Without it the text reads as a count.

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
