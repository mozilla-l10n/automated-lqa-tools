# Firefox l10n QA — id

| | |
|---|---|
| **Generated** | 2026-12-02 |
| **Locale tree** | `https://github.com/mozilla-l10n/firefox-l10n` @ `4e2b4346c9a7` |
| **en-US reference** | `https://github.com/mozilla-l10n/firefox-l10n-source` @ `3cffe8b4bd13` |
| **Previous run** | 2026-11-30 @ `86333dde1d6e` |
| **Mode** | incremental |
| **Strings reviewed this run** | 0 of 14,319 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for id: [Firefox for Android](android.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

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
| Files | 339 |
| Strings | 14,319 |
| Missing strings | 3,172 |
| Obsolete strings | 0 |
| Files absent from the locale | 8 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 7 |
| Text quoting a UI label that no longer matches | 6 |
| Source-language spellings left unchanged | 0 |
| Access keys not in their label | 13 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 80 |

### Completeness

**3,172 strings** are not translated yet, concentrated in:

- `browser/browser/newtab/newtab.ftl` — 498
- `browser/browser/preferences/preferences.ftl` — 473
- `browser/browser/ipProtection.ftl` — 168
- `browser/browser/newtab/onboarding.ftl` — 153
- `browser/browser/browser.ftl` — 89
- `toolkit/toolkit/pdfviewer/viewer.ftl` — 89
- `browser/browser/newtab/asrouter.ftl` — 87
- `browser/browser/aiWindow.ftl` — 64
- `toolkit/toolkit/about/aboutAddons.ftl` — 63
- `browser/browser/featureCallout.ftl` — 62
- `browser/browser/profiles.ftl` — 57
- `toolkit/toolkit/neterror/netError.ftl` — 46

**Files absent from the locale:**

- `browser/browser/autoTabGrouping.ftl`
- `browser/browser/miniWindow.ftl`
- `browser/browser/sharePanel.ftl`
- `browser/browser/windowLock.ftl`
- `toolkit/services/aboutSyncLog.ftl`
- `toolkit/toolkit/about/pdfFeaturesNotification.ftl`
- `toolkit/toolkit/global/mozPromo.ftl`
- `toolkit/toolkit/pdfviewer/embedFallback.ftl`

_Completeness is reported, never raised as a finding: a missing string needs translating, not fixing._

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `curly-double` 423, `straight-double` 114, `curly-single` 79 | **curly-double** |
| apostrophe | `typographic` 89, `straight` 41 | _mixed_ |
| ellipsis | `char` 364, `ascii` 9 | **char** |
| dash | `em` 52, `en` 1 | **em** |
| nbsp | `total` 8, `before-punctuation` 2, `space-before-punctuation` 6 | _mixed_ |

---

## 2. Systemic items (decisions, not line items)

- **typography — 80 strings** — 80 strings. These deviate from the convention the rest of the tree follows. Whether to normalize them is one decision.
    - Affected: `BlockMixedActiveContent`, `CookieBlockedAll`, `CookieBlockedByPermission`, `CookieInvalidMaxAgeAttribute`, `CookiePartitionedForeign2`, `FeaturePolicyInvalidEmptyAllowValue`, `FullscreenDeniedContainerNotAllowed`, `HTTPSOnlyFailedDowngradeAgain`, `HTTPSOnlyNoUpgradeException`, `IframeSandboxBlockedDownload`, `ImageMapCircleNegativeRadius`, `ImageMapCircleWrongNumberOfCoords` …and 65 more

---

## 3. Open findings (308)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 65 |
| 2 | Wrong content (says something other than the English) | 161 |
| 3 | Degraded language (grammar, spelling, terminology) | 59 |
| 4 | Cosmetic (typography, spacing) | 22 |

### A. Functional, markup, variables & plurals

- `account-tabs-closed-remotely` — `browser/browser/accounts.ftl` — `account-tabs-closed-remotely` has plural variant ['one'], which id does not have
    - Current: `{$closedCount ->} [one] { $closedCount } { -brand-short-name } tab ditutup [other] { $closedCount } { -brand-short-name } tabs ditutup`
    - Source: `{$closedCount ->} [one] { $closedCount } { -brand-short-name } tab closed [other] { $closedCount } { -brand-short-name } tabs closed`
    - id has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `appmenu-help-not-deceptive` — `browser/browser/appmenu.ftl` — Access key `d` of `appmenu-help-not-deceptive` is not present in its label
    - Current: `d`
    - Source: `accesskey: d label: This isn’t a deceptive site…`
    - The label is “Ini bukan situs tipuan…”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `default-browser-agent-task-description` — `browser/browser/backgroundtasks/defaultagent.ftl` — "Default Browser Agent" rendered as "Agen Peramban Baru" (New Browser Agent) instead of "Baku" (default).
    - Current: `Tugas Agen Peramban Baru bertugas memeriksa`
    - Source: `The Default Browser Agent task checks when the default changes from { -brand-short-name } to another browser. If the change happens under suspicious circumstances, it will prompt users to change back to { -brand-short-n…`
    - Suggest: `Tugas Agen Peramban Baku bertugas memeriksa`
    - The task name is "Default Browser Agent"; the same string uses "peramban baku" correctly a few words later, so "Baru" names the wrong thing.
- `trustpanel-list-label-tracking-content` — `browser/browser/browser.ftl` — Category label "Tracking content" turned into the verb phrase "tracking content"
    - Current: `Melacak konten`
    - Source: `Tracking content`
    - Suggest: `Konten pelacak`
    - en-US "Tracking content" is a noun phrase naming a blocked category, alongside "Kuki pelacak lintas situs" and "Pelacak media sosial". "Melacak konten" reads as the action "to track content".
- `urlbar-search-tips-redirect-2` — `browser/browser/browser.ftl` — "address bar" translated as "toolbar"
    - Current: `Mulai pencarian Anda di bilah alat`
    - Source: `Start your search in the address bar to see suggestions from { $engineName } and your browsing history.`
    - Suggest: `Mulai pencarian Anda di bilah alamat`
    - en-US says "Start your search in the address bar". "bilah alat" is the toolbar; the locale consistently uses "bilah alamat" for the address bar (e.g. urlbar-search-tips-onboard, bookmark-overlay-keyword-caption-label-2).
- `urlbar-web-authn-anchor` — `browser/browser/browser.ftl` — Imperative "Open … panel" turned into a statement
    - Current: `Panel Autentikasi Web Terbuka`
    - Source: `tooltiptext: Open Web Authentication panel`
    - Suggest: `Buka panel Autentikasi Web`
    - en-US is "Open Web Authentication panel"; the Indonesian reads "Web Authentication panel is open". All neighbouring anchors in the same block use "Buka panel …".
- `confirmation-hint-duplicate-tabs-closed` — `browser/browser/confirmationHints.ftl` — `confirmation-hint-duplicate-tabs-closed` has plural variant ['one'], which id does not have
    - Current: `{$tabCount ->} [one] Tutup { $tabCount } tab [other] Tutup { $tabCount } tabs`
    - Source: `{$tabCount ->} [one] Closed { $tabCount } tab [other] Closed { $tabCount } tabs`
    - Suggest: `{ $tabCount } tab ditutup`
    - id has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `firefoxview-search-results-count` — `browser/browser/firefoxView.ftl` — `firefoxview-search-results-count` has plural variant ['one'], which id does not have
    - Current: `{$count ->} [one] { $count } situs [other] { $count } situs`
    - Source: `{$count ->} [one] { $count } site [other] { $count } sites`
    - id has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `firefoxview-search-text-box-history` — `browser/browser/firefoxView.ftl` — "Search history" (verb) rendered as the noun "search history"
    - Current: `Riwayat pencarian`
    - Source: `placeholder: Search history`
    - Suggest: `Cari riwayat`
    - The dev comment explicitly states "search" is a verb; sibling placeholders correctly use "Cari markah", "Cari tab". The current text means "history of searches".
- `fxviewtabrow-forget-about-this-site` — `browser/browser/fxviewTabList.ftl` — Access key `F` of `fxviewtabrow-forget-about-this-site` is not present in its label
    - Current: `F`
    - Source: `(value): Forget About This Site… accesskey: F`
    - The label is “Lupakan Situs Ini…”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `fxviewtabrow-move-tab` — `browser/browser/fxviewTabList.ftl` — Access key `V` of `fxviewtabrow-move-tab` is not present in its label
    - Current: `V`
    - Source: `(value): Move Tab accesskey: v`
    - The label is “Pindahkan Tab”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `fxviewtabrow-move-tab-start` — `browser/browser/fxviewTabList.ftl` — Access key `S` of `fxviewtabrow-move-tab-start` is not present in its label
    - Current: `S`
    - Source: `(value): Move to Start accesskey: S`
    - The label is “Pindahkan ke Awal”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `fxviewtabrow-move-tab-window` — `browser/browser/fxviewTabList.ftl` — Access key `W` of `fxviewtabrow-move-tab-window` is not present in its label
    - Current: `W`
    - Source: `(value): Move to New Window accesskey: W`
    - The label is “Pindahkan ke Jendela Baru”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `fxviewtabrow-mute-tab` — `browser/browser/fxviewTabList.ftl` — Access key `M` of `fxviewtabrow-mute-tab` is not present in its label
    - Current: `M`
    - Source: `(value): Mute Tab accesskey: M`
    - The label is “Senyapkan Tab”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `fxviewtabrow-pin-tab` — `browser/browser/fxviewTabList.ftl` — Access key `P` of `fxviewtabrow-pin-tab` is not present in its label
    - Current: `P`
    - Source: `(value): Pin Tab accesskey: P`
    - The label is “Sematkan Tab”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `fxviewtabrow-unmute-tab` — `browser/browser/fxviewTabList.ftl` — Access key `m` of `fxviewtabrow-unmute-tab` is not present in its label
    - Current: `m`
    - Source: `(value): Unmute Tab accesskey: m`
    - The label is “Bunyikan Tab”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `menu-help-not-deceptive` — `browser/browser/menubar.ftl` — Access key `d` of `menu-help-not-deceptive` is not present in its label
    - Current: `d`
    - Source: `accesskey: D label: This Isn’t a Deceptive Site…`
    - The label is “Ini bukan situs tipuan…”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `menu-history-search` — `browser/browser/menubar.ftl` — "Search History" (verb + object) is rendered as the noun phrase "search history".
    - Current: `Riwayat Pencarian`
    - Source: `label: Search History`
    - Suggest: `Cari Riwayat`
    - The developer comment states "Search" is a verb, as in "Search in History"; the parallel item menu-bookmarks-search is correctly "Cari Markah".
- `migration-wizard-progress-success-bookmarks` — `browser/browser/migrationWizard.ftl` — `migration-wizard-progress-success-bookmarks` has plural variant ['one'], which id does not have
    - Current: `{$quantity ->} [one] { $quantity } markah [other] { $quantity } markah`
    - Source: `{$quantity ->} [one] { $quantity } bookmark [other] { $quantity } bookmarks`
    - id has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `migration-wizard-progress-success-extensions` — `browser/browser/migrationWizard.ftl` — `migration-wizard-progress-success-extensions` has plural variant ['one'], which id does not have
    - Current: `{$quantity ->} [one] { $quantity } ekstensi [other] { $quantity } ekstensi`
    - Source: `{$quantity ->} [one] { $quantity } extension [other] { $quantity } extensions`
    - id has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `migration-wizard-progress-success-favorites` — `browser/browser/migrationWizard.ftl` — `migration-wizard-progress-success-favorites` has plural variant ['one'], which id does not have
    - Current: `{$quantity ->} [one] { $quantity } favorit [other] { $quantity } favorit`
    - Source: `{$quantity ->} [one] { $quantity } favorite [other] { $quantity } favorites`
    - id has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `migration-wizard-progress-success-new-bookmarks` — `browser/browser/migrationWizard.ftl` — `migration-wizard-progress-success-new-bookmarks` has plural variant ['one'], which id does not have
    - Current: `{$newEntries ->} [one] { $newEntries } markah [other] { $newEntries } markah`
    - Source: `{$newEntries ->} [one] { $newEntries } bookmark [other] { $newEntries } bookmarks`
    - id has the categories ['other']. A variant whose category the language never produces is never selected, so the text written there never appears. Nothing is broken -- the catch-all is shown -- but the variant is dead.
- `cfr-doorhanger-bookmark-fxa-close-btn-tooltip` — `browser/browser/newtab/asrouter.ftl` — The .title tooltip is the single letter “T” instead of a translation of “Close”.
    - Current: `.title = T`
    - Source: `aria-label: Close button title: Close`
    - Suggest: `.title = Tutup`
    - en-US is “.title = Close”; the aria-label above it is correctly “Tombol tutup”. “T” appears to be a stray access-key-style fragment and renders as a meaningless one-letter tooltip.
- `cfr-doorhanger-doh-secondary-button` — `browser/browser/newtab/asrouter.ftl` — Access key `D` of `cfr-doorhanger-doh-secondary-button` is not present in its label
    - Current: `D`
    - Source: `(value): Disable accesskey: D`
    - The label is “Nonaktifkan”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `fxa-sync-cfr-secondary` — `browser/browser/newtab/asrouter.ftl` — Access key `R` of `fxa-sync-cfr-secondary` is not present in its label
    - Current: `R`
    - Source: `(value): Remind me later accesskey: R`
    - The label is “Ingatkan saya nanti”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `newtab-discovery-empty-section-topstories-timed-out` — `browser/browser/newtab/newtab.ftl` — The sentence is self-contradictory and does not render “We almost loaded this section, but not quite.”
    - Current: `Ups! Kami belum selesai memuat bagian ini, tetapi ternyata belum.`
    - Source: `Oops! We almost loaded this section, but not quite.`
    - Suggest: `Ups! Kami hampir selesai memuat bagian ini, tetapi belum berhasil.`
    - en-US says loading almost succeeded; the id text says “we have not finished loading this section, but apparently not yet”, which repeats the negation and reads as nonsense.
- `newtab-wallpaper-category-title-colors` — `browser/browser/newtab/newtab.ftl` — “Solid colors” is rendered as “Warna-warni rata” (assorted/multicoloured flat colours).
    - Current: `Warna-warni rata`
    - Source: `Solid colors`
    - Suggest: `Warna solid`
    - The reduplicated “warna-warni” means “multicoloured/assorted”, the opposite of the single solid colours this category contains.
- `mr2022-onboarding-mobile-download-image-alt` — `browser/browser/newtab/onboarding.ftl` — “lily pads” is translated as “bunga bakung” (lily flowers).
    - Current: `Katak melompat melintasi bunga bakung`
    - Source: `aria-label: Frogs hopping across lily pads with a QR code to download { -brand-product-name } for mobile in the center`
    - Suggest: `Katak melompat melintasi daun teratai`
    - Lily pads are the floating leaves of a water lily (“daun teratai”), not the “bakung” lily flower; the alt text describes the wrong image for screen-reader users.
- `onboarding-live-language-installing` — `browser/browser/newtab/onboarding.ftl` — “Installing the language pack” is rendered as “Downloading”, duplicating the download string.
    - Current: `Mengunduh paket bahasa untuk { $negotiatedLanguage }…`
    - Source: `Installing the language pack for { $negotiatedLanguage }…`
    - Suggest: `Memasang paket bahasa untuk { $negotiatedLanguage }…`
    - en-US: “Installing the language pack for { $negotiatedLanguage }…”. The id text is identical to onboarding-live-language-button-label-downloading, so the install phase is reported as a download.
- `security-view-privacy-viewpasswords` — `browser/browser/pageInfo.ftl` — The verb is dropped: the button label "View Saved Passwords" becomes the noun phrase "Saved Passwords".
    - Current: `Sandi Tersimpan`
    - Source: `accesskey: w label: View Saved Passwords`
    - Suggest: `Lihat Sandi Tersimpan`
    - It is a button that opens the password manager; the sibling button security-view keeps its verb ("Tampilkan Sertifikat").
- `places-view-sortby-date` — `browser/browser/places.ftl` — "Sort by Most Recent Visit" is rendered as "Sort by The Newest & Visit".
    - Current: `Urut berdasarkan Yang Terbaru & Kunjungan`
    - Source: `accesskey: V label: Sort by Most Recent Visit`
    - Suggest: `Urut berdasarkan Kunjungan Terakhir`
    - The ampersand turns one criterion into two; the matching column places-view-sort-col-most-recent-visit is correctly "Kunjungan Terakhir".
- `policy-DisplayMenuBar` — `browser/browser/policies/policies-descriptions.ftl` — “by default” is translated as “secara otomatis” (automatically).
    - Current: `Tampilkan Bilah Menu secara otomatis.`
    - Source: `Display the Menu Bar by default.`
    - Suggest: `Tampilkan Bilah Menu secara baku.`
    - en-US: “Display the Menu Bar by default.” The immediately preceding policy-DisplayBookmarksToolbar correctly renders the same “by default” as “secara baku”.
- `connection-dns-over-https-url-item-default` — `browser/browser/preferences/connection.ftl` — "resolving DNS" mistranslated as "troubleshooting DNS problems"
    - Current: `Gunakan URL baku untuk memecahkan masalah DNS atas HTTPS`
    - Source: `label: { $name } (Default) tooltiptext: Use the default URL for resolving DNS over HTTPS`
    - Suggest: `Gunakan URL baku untuk meresolusi DNS lewat HTTPS`
    - "Resolving DNS over HTTPS" is DNS name resolution, not troubleshooting; "memecahkan masalah" means "solve a problem". The sibling string connection-dns-over-https-url-custom correctly uses "mendapatkan DNS lewat HTTPS".
- `autofill-address-post-town` — `browser/browser/preferences/formAutofill.ftl` — "Post town" rendered as "city code"
    - Current: `Kode kota`
    - Source: `Post town`
    - Suggest: `Kota pos`
    - "Post town" (GB/NO/SE) is the town name used in a postal address, not a numeric code; "Kode kota" means "city code" and collides conceptually with autofill-address-postal-code ("Kode Pos").
- `content-blocking-all-windows-tracking-content` — `browser/browser/preferences/preferences.ftl` — "Tracking content" (noun phrase) rendered as the verb "to track content"
    - Current: `Melacak konten di seluruh jendela`
    - Source: `Tracking content in all windows`
    - Suggest: `Konten pelacak di semua jendela`
    - Same defect as content-blocking-private-windows: the blocked-items list entry "Tracking content in all windows" becomes an action phrase in Indonesian.
- `content-blocking-private-windows` — `browser/browser/preferences/preferences.ftl` — "Tracking content" (noun phrase) rendered as the verb "to track content"
    - Current: `Melacak konten di Jendela Pribadi`
    - Source: `Tracking content in Private Windows`
    - Suggest: `Konten pelacak di Jendela Pribadi`
    - This is an item in the list of what { -brand-short-name } blocks. "Melacak konten" reads as the action "tracking content", implying the browser tracks content; the source means content that tracks. The related label content-blocking-tracking-content-label correctly uses a noun phrase ("Pelacakan konten").
- `site-data-settings-description` — `browser/browser/preferences/siteDataSettings.ftl` — "The following websites" rendered as "this website" (singular, deictic)
    - Current: `Situs web ini menyimpan kuki dan data situs pada komputer Anda.`
    - Source: `The following websites store cookies and site data on your computer. { -brand-short-name } keeps data from websites with persistent storage until you delete it, and deletes data from websites with non-persistent storage…`
    - Suggest: `Situs web berikut menyimpan kuki dan data situs pada komputer Anda.`
    - en-US is "The following websites store cookies and site data on your computer" — it introduces the list below. "Situs web ini" means "this website", pointing at nothing and losing the reference to the list.
- `delete-profile-tabs` — `browser/browser/profiles.ftl` — "Open tabs" (adjective + noun) is rendered as the command "Open tab".
    - Current: `Buka tab`
    - Source: `Open tabs`
    - Suggest: `Tab terbuka`
    - The developer comment says "Open is an adjective, as in browser tabs currently open".
- `delete-profile-windows` — `browser/browser/profiles.ftl` — "Open windows" (adjective + noun) is rendered as the command "Open window".
    - Current: `Buka jendela`
    - Source: `Open windows`
    - Suggest: `Jendela terbuka`
    - The developer comment explicitly says "Open is an adjective, as in browser windows currently open"; the string is a data row in the delete-profile table, not an action.
- `graph-week-summary-private-window` — `browser/browser/protections.ftl` — Word order makes it read as "{brand}'s trackers blocked this week" instead of "Trackers {brand} blocked this week".
    - Current: `Pelacak { -brand-short-name } diblokir pekan ini`
    - Source: `Trackers { -brand-short-name } blocked this week`
    - Suggest: `Pelacak yang diblokir { -brand-short-name } pekan ini`
    - In Indonesian a bare noun followed by a name reads as a possessive, attributing the trackers to the browser.
- `protections-panel-description-shim-allowed` — `browser/browser/protectionsPanel.ftl` — Meaning reversed: en-US says the trackers were partially *unblocked*, the Indonesian says they were partially *blocked*.
    - Current: `telah diblokir sebagian pada laman ini karena Anda berinteraksi dengan mereka`
    - Source: `Some trackers marked below have been partially unblocked on this page because you interacted with them.`
    - Suggest: `sebagian tidak diblokir pada laman ini karena Anda berinteraksi dengan mereka`
    - "partially unblocked" ≠ "diblokir sebagian"; the companion tooltip protections-panel-shim-allowed-indicator correctly says "sebagian tidak diblokir".
- `protections-blocking-cookies-trackers` — `browser/browser/siteProtections.ftl` — "Cross-Site Tracking Cookies Blocked" drops "Situs", leaving the dangling "Lintas".
    - Current: `Kuki Pelacakan Lintas Diblokir`
    - Source: `title: Cross-Site Tracking Cookies Blocked`
    - Suggest: `Kuki Pelacakan Lintas Situs Diblokir`
    - Same incomplete term as protections-not-blocking-cross-site-tracking-cookies; the full form is used in the labels above.
- `tracking-protection-icon-active` — `browser/browser/siteProtections.ftl` — "cross-site tracking cookies" loses "site": "kuki pelacakan lintas" is an incomplete term.
    - Current: `kuki pelacakan lintas`
    - Source: `Blocking social media trackers, cross-site tracking cookies, and fingerprinters.`
    - Suggest: `kuki pelacakan lintas situs`
    - "lintas" (across) needs its object; content-blocking-cookies-blocking-trackers-label in the same file correctly says "Kuki Pelacakan Lintas Situs".
- `synced-tabs-context-manage-devices` — `browser/browser/syncedTabs.ftl` — Access key `D` of `synced-tabs-context-manage-devices` is not present in its label
    - Current: `D`
    - Source: `accesskey: D label: Manage Devices…`
    - The label is “Kelola Perangkat…”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `tabbrowser-context-unmute-selected-tabs` — `browser/browser/tabbrowser.ftl` — Access key `S` of `tabbrowser-context-unmute-selected-tabs` is not present in its label
    - Current: `S`
    - Source: `accesskey: m label: Unmute Tabs`
    - The label is “Bunyikan Tab”. An access key not in the label cannot be underlined and is unreachable by keyboard.
- `webrtc-sharing-menu` — `browser/browser/webrtcIndicator.ftl` — "Tabs sharing devices" (tabs that are sharing devices) becomes "Sharing tabs & devices".
    - Current: `Berbagi tab & perangkat`
    - Source: `accesskey: d label: Tabs sharing devices`
    - Suggest: `Tab yang berbagi perangkat`
    - The menu lists tabs currently sharing a device; the translation turns it into an action of sharing both tabs and devices.
- `safebrowsing.reportedHarmfulSite` — `browser/chrome/browser/browser.properties` — "Reported Harmful Site!" turned into an imperative "Report Harmful Site!".
    - Current: `Laporkan Situs Berbahaya!`
    - Source: `Reported Harmful Site!`
    - Suggest: `Telah Dilaporkan Sebagai Situs Berbahaya!`
    - This is a notification-bar label stating the site has been reported, matching safebrowsing.reportedAttackSite ("Telah Dilaporkan Sebagai Situs Penyerang!"); "Laporkan" is a command to the user.
- `dialogTitleAddMulti` — `browser/chrome/browser/places/bookmarkProperties.properties` — Dialog title says "Bookmark All Tabs" instead of "New Bookmarks".
    - Current: `Buat Markah Semua Tab`
    - Source: `New Bookmarks`
    - Suggest: `Markah Baru`
    - en-US is "New Bookmarks", a title parallel to dialogTitleAddBookmark/dialogTitleAddFolder; the translation retains the older action-phrase wording.
- `state.current.allowedForSession` — `browser/chrome/browser/sitePermissions.properties` — "Allowed for Session" reversed into "Session allowed".
    - Current: `Sesi Diizinkan`
    - Source: `Allowed for Session`
    - Suggest: `Diizinkan untuk Sesi Ini`
    - The head noun in Indonesian comes first, so "Sesi Diizinkan" states that the session is allowed rather than that the permission is granted for the session; compare state.current.allowedTemporarily ("Diizinkan sementara").
- `externalProtocolChkMsg` — `browser/chrome/overrides/appstrings.properties` — "Remember my choice" rendered as "Remind" ("Ingatkan") instead of "Remember" ("Ingat").
    - Current: `Ingatkan memakai pilihan ini untuk semua tautan yang jenisnya sama.`
    - Source: `Remember my choice for all links of this type.`
    - Suggest: `Ingat pilihan ini untuk semua tautan yang jenisnya sama.`
    - "Ingatkan" means "remind (someone)"; the checkbox stores the choice. Comparable strings elsewhere use "Ingat pilihan ini".
- `CONTEXT_OPTIONS` — `browser/installer/custom.properties` — The “$BrandShortName Options” context-menu entry is rendered as “component options”.
    - Current: `&Pilihan komponen $BrandShortName`
    - Source: `$BrandShortName &Options`
    - Suggest: `&Pilihan $BrandShortName`
    - en-US is “$BrandShortName &Options”, i.e. the browser's Options/preferences; “komponen” adds a meaning that is not in the source and misdescribes the command.
- `OPTIONS_SUMMARY` — `browser/installer/custom.properties` — The setup-type prompt is translated as a component-selection prompt.
    - Current: `Pilih komponen tambahan yang ingin Anda pasang, kemudian tekan Lanjut.`
    - Source: `Choose the type of setup you prefer, then click Next.`
    - Suggest: `Pilih jenis pemasangan yang Anda inginkan, lalu klik Lanjut.`
    - en-US: “Choose the type of setup you prefer, then click Next.” The page offers Standard/Custom setup types, not a list of extra components.
- `OPTION_CUSTOM_RADIO` — `browser/installer/custom.properties` — “Custom” setup type is translated as “Kesukaan” (favourite/liking).
    - Current: `&Kesukaan`
    - Source: `&Custom`
    - Suggest: `&Ubahsuai`
    - en-US “&Custom” pairs with “&Standard”; “Kesukaan” means “favourite/preference” and does not convey a custom installation. The tree uses “Ubahsuai”/“Khusus” for “custom” elsewhere (e.g. newtab-topsites-image-url-label “URL Gambar Khusus”).
- `MUI_TEXT_FINISH_SUBTITLE` — `browser/installer/mui.properties` — “Setup was completed successfully.” is rendered as “Setup was successfully installed.”
    - Current: `Setup telah berhasil dipasang.`
    - Source: `Setup was completed successfully.`
    - Suggest: `Penyiapan berhasil diselesaikan.`
    - en-US says the setup process finished; the id text says the setup program itself was installed, which is not what happened.
- `about-debugging-runtime-profile-button2` — `devtools/client/aboutdebugging.ftl` — "Profile performance" rendered as the noun phrase "performance profile".
    - Current: `Kinerja profil`
    - Source: `Profile performance`
    - Suggest: `Profilkan kinerja`
    - en-US is a verb phrase labelling a button that starts profiling; "Kinerja profil" reads as "the profile's performance" and also has the head noun in the wrong position.
- `player.animationEndDelayLabel` — `devtools/client/animationinspector.properties` — "End delay" (a value label) translated as the imperative "Stop delay".
    - Current: `Hentikan jeda:`
    - Source: `End delay:`
    - Suggest: `Jeda akhir:`
    - The comment says this labels the animation endDelay value; "Hentikan" is the verb "stop", turning a value label into a command.
- `compatibility-close-settings-button` — `devtools/client/compatibility.ftl` — The "Close settings" button tooltip states "Settings closed" instead of the action.
    - Current: `Pengaturan tertutup`
    - Source: `title: Close settings`
    - Suggest: `Tutup pengaturan`
    - en-US "Close settings" is an imperative describing what the button does; the translation is a passive statement of state.
- `copyFunction.label` — `devtools/client/debugger.properties` — "Copy function" rendered with reversed word order as "Function Copy".
    - Current: `Fungsi Salin`
    - Source: `Copy function`
    - Suggest: `Salin fungsi`
    - All neighbouring copy commands use "Salin <object>" (Salin teks sumber, Salin URI sumber); "Fungsi Salin" is ungrammatical for the intended action.
- `scopes.block` — `devtools/client/debugger.properties` — The noun "Block" (a code block) translated as the verb "to block".
    - Current: `Blokir`
    - Source: `Block`
    - Suggest: `Blok`
    - The comment says it refers to a block of code in the scopes pane; "Blokir" means "block/ban (something)".
- `sourceFooter.prettyPrint.hasSourceMapMessage` — `devtools/client/debugger.properties` — "valid sourcemaps" mistranslated as "valid sourced applications".
    - Current: `aplikasi bersumber yang valid`
    - Source: `Can’t pretty print generated sources with valid sourcemaps. Please use the original sources.`
    - Suggest: `peta sumber yang valid`
    - en-US is "Can’t pretty print generated sources with valid sourcemaps"; "aplikasi bersumber" introduces an "application" that does not exist in the source.
- _…and 64 more; see `state/` for the full list._

### B. Mistranslation, reversed meaning, wrong names & brand

- `aiwindow-firstrun-memories-checkbox-chats` — `browser/browser/aiWindow.ftl` — Noun "Chats" translated as the verb "Mengobrol" in a checkbox label listing memory sources.
    - Current: `Mengobrol di { -smart-window-brand-name }`
    - Source: `Chats in { -smart-window-brand-name }`
    - Suggest: `Obrolan di { -smart-window-brand-name }`
    - en-US "Chats in { -smart-window-brand-name }" is a noun phrase naming a data source; elsewhere in this file "Chats" is consistently "Obrolan".
- `aiwindow-memories-on` — `browser/browser/aiWindow.ftl` — "when helpful" mistranslated as "saat membantu" (when it is helping) instead of "bila bermanfaat".
    - Current: `Gunakan memori dalam tanggapan saat membantu`
    - Source: `aria-label: Memories on tooltiptext: Use memories in responses when helpful`
    - Suggest: `Gunakan memori dalam tanggapan bila bermanfaat`
    - en-US "when helpful" means when doing so is useful; "saat membantu" reads as "while helping", changing the meaning.
- `fxa-signout-dialog-body-aiwindow` — `browser/browser/aiWindow.ftl` — "Classic Windows" (browser windows) rendered as "Windows Klasik" with capitalized "Windows", reading as the Microsoft Windows brand.
    - Current: `akan beralih ke Windows Klasik`
    - Source: `Synced data will remain in your account. Open { -smart-window-brand-name } will switch to Classic Windows.`
    - Suggest: `akan beralih ke Jendela Klasik`
    - en-US "Classic Windows" refers to classic browser windows; elsewhere in this file the same concept is translated "Jendela ... Klasik" (see aiwindow-firstrun-default-subtitle). Leaving "Windows" evokes the Microsoft OS brand.
- `main-context-menu-open-link-new-smart-window` — `browser/browser/aiWindow.ftl` — Untranslated-brand phrase loses the word "Window"; "Open Link in New Smart Window" becomes "Open Link in New <brand>".
    - Current: `Buka Tautan di { -smart-window-brand-name } Baru`
    - Source: `accesskey: S label: Open Link in New { -smart-window-brand-name }`
    - Suggest: `Buka Tautan di Jendela { -smart-window-brand-name } Baru`
    - en-US reads "Open Link in New { -smart-window-brand-name }"; if the brand term alone is used, the word order places "Baru" after the brand token which is acceptable, but the sibling strings translate "Window" as "Jendela" — inconsistent handling.
- `smartbar-placeholder-hint-1` — `browser/browser/aiWindow.ftl` — "mention" is rendered as "menyinggung" (to allude to/offend), not the @-mention sense.
    - Current: `Gunakan @ untuk menyinggung tab terbaru…`
    - Source: `Use @ to mention recent tabs…`
    - Suggest: `Gunakan @ untuk menyebut tab terbaru…`
    - In en-US "mention recent tabs" refers to @-mentioning a tab; "menyinggung" means to allude to or to offend, which is the wrong sense.
- `action-log-read-page` — `browser/browser/aiWindowContent.ftl` — Past-tense "Read page content" is translated as an imperative/present "Baca isi laman".
    - Current: `Baca isi laman`
    - Source: `Read page content`
    - Suggest: `Isi laman telah dibaca`
    - The developer comment states "Read is past tense, to indicate that the action has been completed"; "Baca isi laman" reads as a command to read the page, unlike the other completed-action labels which use "telah …".
- `appmenu-referrals2` — `browser/browser/appmenu.ftl` — "Share" is translated as "Sembunyikan" (Hide), which is a completely different action.
    - Current: `Sembunyikan { -brand-product-name }`
    - Source: `accesskey: r label: Share { -brand-product-name }`
    - Suggest: `Bagikan { -brand-product-name }`
    - The en-US source is "Share { -brand-product-name }" and the developer comment says "Share" means recommending/referring the browser; "Sembunyikan" means "Hide". Other identical strings use "Bagikan".
- `appmenu-search-history` — `browser/browser/appmenu.ftl` — "Search History" (the action of searching your history) is translated as the noun phrase "history of searches".
    - Current: `Riwayat pencarian`
    - Source: `label: Search History`
    - Suggest: `Cari Riwayat`
    - The developer comment says this item lets the user search through the browser's history. "Riwayat pencarian" means "search history", i.e. a record of past searches.
- `backup-error-retry` — `browser/browser/backupSettings.ftl` — The translation adds "nanti" (later), which is not in the English "Please try again".
    - Current: `Silakan coba lagi nanti.`
    - Source: `Something went wrong. Please try again.`
    - Suggest: `Silakan coba lagi.`
    - The en-US says "Please try again" — invite to retry immediately; "nanti" means "later", changing the instruction.
- `safebrowsing-reported-harmful-site-message` — `browser/browser/browser.ftl` — The warning title is translated as an instruction ("Report Harmful Site!") instead of the statement "Reported Harmful Site!".
    - Current: `Laporkan Situs Berbahaya!`
    - Source: `Reported Harmful Site!`
    - Suggest: `Telah Dilaporkan Sebagai Situs Berbahaya!`
    - The en-US "Reported Harmful Site!" is a warning that the site has already been reported as harmful. "Laporkan" is an imperative telling the user to report it. The sibling strings use "Telah Dilaporkan Sebagai…".
- `contextual-manager-passwords-os-auth-dialog-caption` — `browser/browser/contextual-manager.ftl` — Brand term duplicated in OS auth dialog caption
    - Current: `{ -brand-full-name }{ -brand-full-name }`
    - Source: `{ -brand-full-name }`
    - Suggest: `{ -brand-full-name }`
    - en-US contains a single { -brand-full-name }; the duplication makes the OS authentication dialog caption read "Mozilla FirefoxMozilla Firefox".
- `downloads-unblock-type-potentially-unwanted` — `browser/browser/downloads.ftl` — "helpful" is translated as "penting" (important) instead of "helpful/useful".
    - Current: `unduhan yang penting`
    - Source: `This file is disguised as a helpful download, but it can make unexpected changes to your programs and settings.`
    - Suggest: `unduhan yang bermanfaat`
    - The en-US says the file is disguised as a helpful download, but "penting" means important. The intended meaning is that it pretends to be useful.
- `taskbar-tabs-email-callout-title` — `browser/browser/featureCallout.ftl` — "Keep" rendered as "Simpan" (save/store) instead of keeping the email accessible in the taskbar.
    - Current: `Simpan surel Anda di bilah tugas`
    - Source: `Keep your email in your taskbar`
    - Suggest: `Tetap buka surel Anda di bilah tugas`
    - The source "Keep your email in your taskbar" means keeping the email app pinned/available in the taskbar, not saving/storing email there; "Simpan" suggests storing data in the taskbar.
- `security-technical-broken-encryption` — `browser/browser/pageInfo.ftl` — “bit” is rendered as “bita” (byte), which reports the key size in the wrong unit.
    - Current: `kunci { $keySize } bita`
    - Source: `value: Broken Encryption ({ $algorithm }, { $keySize } bit keys, { $protocol })`
    - Suggest: `kunci { $keySize } bit`
    - en-US says 'bit keys'. In Indonesian 'bita' means byte, which is a different unit.
- `security-technical-encrypted` — `browser/browser/pageInfo.ftl` — “bit” is rendered as “bita” (byte), which reports the key size in the wrong unit.
    - Current: `kunci { $keySize } bita`
    - Source: `value: Connection Encrypted ({ $algorithm }, { $keySize } bit keys, { $protocol })`
    - Suggest: `kunci { $keySize } bit`
    - en-US says 'bit keys'. In Indonesian 'bita' means byte, so a 256-bit key would read as 256 bytes.
- `appearance-browser-icon-pride` — `browser/browser/preferences/browserIcon.ftl` — "Pride" translated as the emotion rather than kept as the name
    - Current: `Kebanggaan`
    - Source: `label: Pride`
    - Suggest: `Pride`
    - In this icon list "Pride" names the LGBTQ+ Pride (rainbow) icon, a proper name that is normally kept as "Pride" in Indonesian; "Kebanggaan" is the abstract feeling of pride and does not identify the icon.
- `fonts-langgroup-ethiopic` — `browser/browser/preferences/fonts.ftl` — Script name "Ethiopic" rendered as the country, spelled in English
    - Current: `Ethiopia`
    - Source: `label: Ethiopic`
    - Suggest: `Etiopik`
    - "Ethiopic" is the writing system (Ge'ez script), not the country; additionally the Indonesian spelling of the country is "Etiopia", not the English "Ethiopia".
- `fonts-langgroup-simpl-chinese` — `browser/browser/preferences/fonts.ftl` — Country name "Tiongkok" used instead of the language/script name
    - Current: `Tiongkok Sederhana`
    - Source: `label: Simplified Chinese`
    - Suggest: `Tionghoa Sederhana`
    - In Indonesian, "Tiongkok" is the country China; the language/script is "Tionghoa" (bahasa/aksara Tionghoa). The label names a font language group, so it must name the language, not the country.
- `fonts-langgroup-thai` — `browser/browser/preferences/fonts.ftl` — Country "Thailand" used instead of the language name "Thai"
    - Current: `Thailand`
    - Source: `label: Thai`
    - Suggest: `Thai`
    - The entry names a font language group (Thai). In Indonesian the language is "bahasa Thai"; "Thailand" is the country, matching the wrong-name category (country instead of language).
- `fonts-langgroup-trad-chinese` — `browser/browser/preferences/fonts.ftl` — Country name "Tiongkok" used instead of the language/script name
    - Current: `Tiongkok Tradisional (Taiwan)`
    - Source: `label: Traditional Chinese (Taiwan)`
    - Suggest: `Tionghoa Tradisional (Taiwan)`
    - "Tiongkok" is the country China; the language/script name in Indonesian is "Tionghoa".
- `fonts-langgroup-trad-chinese-hk` — `browser/browser/preferences/fonts.ftl` — Country name "Tiongkok" used instead of the language/script name
    - Current: `Tiongkok Tradisional (Hong Kong)`
    - Source: `label: Traditional Chinese (Hong Kong)`
    - Suggest: `Tionghoa Tradisional (Hong Kong)`
    - "Tiongkok" is the country China; the language/script name in Indonesian is "Tionghoa".
- `autofill-address-townland` — `browser/browser/preferences/formAutofill.ftl` — Irish "townland" rendered as "small town"
    - Current: `Kota kecil`
    - Source: `Townland`
    - Suggest: `Townland`
    - Per the developer comment this is the Irish sublocality unit "townland", a rural land division, not a small town ("kota kecil"); it is normally kept as "Townland".
- `option-custom-radio` — `browser/installer/custom.ftl` — "Custom" setup type is translated as "Kesukaan" (favourite/liking).
    - Current: `Kesukaan`
    - Source: `(value): Custom accesskey: C`
    - Suggest: `Khusus`
    - The en-US "Custom" names the custom installation type, where the user picks the options. "Kesukaan" means "favourite" or "preference", so it doesn't name that option. "Khusus" (or "Ubahsuai") would be correct.
- `options-summary` — `browser/installer/custom.ftl` — The translation asks the user to choose additional components instead of the setup type.
    - Current: `Pilih komponen tambahan yang ingin Anda pasang`
    - Source: `Choose the type of setup you prefer, then click Next.`
    - Suggest: `Pilih jenis pemasangan yang Anda inginkan`
    - The en-US says "Choose the type of setup you prefer". The page offers a choice between Standard and Custom setup. The Indonesian says "choose additional components you want to install", which describes a different action.
- `mui-text-finish-subtitle` — `browser/installer/mui.ftl` — The translation says Setup itself "has been successfully installed" instead of saying the setup process finished successfully.
    - Current: `Setup telah berhasil dipasang.`
    - Source: `Setup was completed successfully.`
    - Suggest: `Setup telah berhasil diselesaikan.`
    - en-US "Setup was completed successfully" means the setup process finished. "dipasang" (installed) makes Setup the thing that was installed, which is a different statement. It also doesn't match the paired string mui-text-abort-subtitle, which uses "diselesaikan".
- `accessibility-text-label-issue-document-title` — `devtools/client/accessibility.ftl` — The HTML element name inside <code> was translated.
    - Current: `<code>judul</code>`
    - Source: `Documents must have a <code>title</code>. <a>Learn more</a>`
    - Suggest: `<code>title</code>`
    - en-US is "Documents must have a <code>title</code>"; the content of <code> is the literal HTML element/attribute name and must stay in English, as it is kept in all sibling strings (fieldset, legend, alt, optgroup).
- `network-menu-summary-tooltip-load` — `devtools/client/netmonitor.ftl` — The DOM event name "load" was translated as the common noun "beban" (burden).
    - Current: `peristiwa “beban”`
    - Source: `title: Time when “load” event occurred`
    - Suggest: `peristiwa “load”`
    - en-US is "Time when “load” event occurred"; "load" is the literal event name, kept untranslated in the sibling string for “DOMContentLoaded”.
- `options-default-color-unit-rgb` — `devtools/client/toolbox-options.ftl` — The CSS color-function name RGB(A) was translated to MHB(A).
    - Current: `MHB(A)`
    - Source: `RGB(A)`
    - Suggest: `RGB(A)`
    - This label selects the CSS output unit; "rgb()"/"rgba()" are code identifiers, and neighbouring units HSL(A) and HWB were correctly left untouched.
- `inactive-css-not-for-internal-table-elements-fix` — `devtools/client/tooltips.ftl` — The CSS value table-footer-group was partially translated to tabel-footer-group.
    - Current: `<strong>tabel-footer-group</strong>`
    - Source: `Try setting its <strong>display</strong> property to something else than <strong>table-cell</strong>, <strong>table-column</strong>, <strong>table-row</strong>, <strong>table-column-group</strong>, <strong>table-row-gro…`
    - Suggest: `<strong>table-footer-group</strong>`
    - CSS display values inside <strong> must not be translated (see file comment); the other values in the same list were left in English, so the advice is unusable as written.
- `inactive-css-not-multicol-container-fix` — `devtools/client/tooltips.ftl` — The CSS property names column-count and column-width were translated inside <strong>.
    - Current: `Coba tambahkan <strong>jumlah kolom</strong> atau <strong>lebar kolom</strong>.`
    - Source: `Try adding either <strong>column-count</strong> or <strong>column-width</strong>. { learn-more }`
    - Suggest: `Coba tambahkan <strong>column-count</strong> atau <strong>column-width</strong>.`
    - The section comment states CSS properties and values in <strong> tags must not be translated; inactive-css-column-span-fix in the same file keeps them in English.
- `webconsole-commands-usage-block` — `devtools/shared/webconsole-commands.ftl` — The console command name :block was translated to :blokir.
    - Current: `:blokir URL_STRING`
    - Source: `:block URL_STRING  Start blocking network requests    It accepts only one URL_STRING argument, an unquoted string which will be used to block all requests whose URL includes this string.   Use :unblock or the Network Mo…`
    - Suggest: `:block URL_STRING`
    - `:block` is a literal Web Console command the user must type; the same string later refers to `:unblock` untranslated, so the usage text now documents a command that does not exist.
- `webconsole-commands-usage-unblock` — `devtools/shared/webconsole-commands.ftl` — The console command name :unblock was translated to ":buka blokir".
    - Current: `:buka blokir URL_STRING`
    - Source: `:unblock URL_STRING  Stop blocking network requests    It accepts only one argument, the exact same string previously passed to :block.`
    - Suggest: `:unblock URL_STRING`
    - `:unblock` is a literal command name; ":buka blokir" is not a valid command and even contains a space, so it cannot be typed as shown.
- `browserconsole-parent-process-title` — `devtools/shared/webconsole.ftl` — Word order makes the title mean 'parent process of the Browser Console' instead of 'Browser Console (parent process)'.
    - Current: `Proses induk Konsol Peramban`
    - Source: `Parent process Browser Console`
    - Suggest: `Konsol Peramban Proses Induk`
    - The en-US names a Browser Console that logs the parent process. In Indonesian the head noun comes first, so the current text makes 'parent process' the head noun. It should mirror the sibling 'Konsol Peramban Multiproses'.
- `webconsole-close-split-console-button-tooltip` — `devtools/shared/webconsole.ftl` — "Split Console" is rendered as "Konsol Pemisah" ("separator console") rather than "split/separate console".
    - Current: `Konsol Pemisah`
    - Source: `Close Split Console (Esc)`
    - Suggest: `Konsol Terpisah`
    - "Split Console" is the console shown in a split pane. "Pemisah" means "separator/divider", so the name now describes a different thing. "Terpisah" (split/separate) says what the source means.
- `webconsole-filter-button-css-inactive-tooltip` — `devtools/shared/webconsole.ftl` — "Refresh the page" is rendered as "Segarkan aman" ("refresh safe"); "aman" should be "halaman".
    - Current: `Segarkan aman`
    - Source: `Stylesheets will be reparsed to check for errors. Refresh the page to also see errors from stylesheets modified from Javascript.`
    - Suggest: `Segarkan halaman`
    - In the en-US the user is told to refresh the page. "aman" means "safe", which makes the instruction meaningless. It looks like a typo for "halaman" (page).
- `dom-performance-observer-unsupported-entry-types` — `dom/dom/dom.ftl` — "Ignoring" (a status report) is translated as the imperative "Abaikan" ("Ignore").
    - Current: `Abaikan entryTypes`
    - Source: `Ignoring unsupported entryTypes: { $entryTypes }.`
    - Suggest: `Mengabaikan entryTypes`
    - The en-US says the browser is ignoring the unsupported entry types. The imperative form tells the developer to ignore them.
- `dom-manifest-id-is-invalid` — `dom/dom/manifest.ftl` — “resolve” is translated as “memutuskan” (to decide), which makes no sense in this context.
    - Current: `tidak memutuskan ke URL yang valid`
    - Source: `The id member did not resolve to a valid URL.`
    - Suggest: `tidak menghasilkan URL yang valid`
    - Here 'resolve to a valid URL' means the id produces or resolves into a valid URL. 'Memutuskan' means to decide or make a decision.
- `text-action-copy-clean-link-to-highlight-2` — `toolkit/toolkit/global/textActions.ftl` — "Clean" was dropped, so the label is the same as the plain "Copy Link to Highlight" item.
    - Current: `Salin Tautan ke Sorotan`
    - Source: `accesskey: k label: Copy Clean Link to Highlight`
    - Suggest: `Salin Tautan Bersih ke Sorotan`
    - The source says "Copy Clean Link to Highlight", a variant that strips trackers. Without "Bersih", the menu shows two items with the same name that do different things.
- `language-name-lo` — `toolkit/toolkit/intl/languageNames.ftl` — Lao is rendered "Laothia", which is not an Indonesian word or language name.
    - Current: `Laothia`
    - Source: `Lao`
    - Suggest: `Laos`
    - en-US `language-name-lo = Lao`; Indonesian uses "bahasa Laos" (cf. region-name-la = Laos). "Laothia" names nothing.
- `language-name-sco` — `toolkit/toolkit/intl/languageNames.ftl` — The Scots language is named "Skotlandia", which is the country Scotland.
    - Current: `Skotlandia`
    - Source: `Scots`
    - Suggest: `Skots`
    - en-US `language-name-sco = Scots`. "Skotlandia" is the Indonesian name of the country, not of the Germanic language spoken there.
- `language-name-sg` — `toolkit/toolkit/intl/languageNames.ftl` — Sango is rendered "Sangro", which is not the language name.
    - Current: `Sangro`
    - Source: `Sango`
    - Suggest: `Sango`
    - en-US `language-name-sg = Sango`, the national language of the Central African Republic; "Sangro" names an Italian river.
- `language-name-su` — `toolkit/toolkit/intl/languageNames.ftl` — The Sundanese language is named "Sudan", which is a country, not the language.
    - Current: `Sudan`
    - Source: `Sundanese`
    - Suggest: `Sunda`
    - en-US `language-name-su = Sundanese`. In Indonesian the language is "Sunda"; "Sudan" is the African country (and is correctly used at region-name-sd).
- `language-name-zh` — `toolkit/toolkit/intl/languageNames.ftl` — Chinese (the language) is named with the country name "Tiongkok".
    - Current: `Tiongkok`
    - Source: `Chinese`
    - Suggest: `Tionghoa`
    - en-US is `Chinese` (a language). "Tiongkok" is the country and is already used for region-name-cn; the language name in Indonesian is "Tionghoa" (or "Mandarin").
- `region-name-sx` — `toolkit/toolkit/intl/regionNames.ftl` — Sint Maarten (SX) is labelled "Saint Martin", duplicating the name given to MF.
    - Current: `Saint Martin`
    - Source: `Sint Maarten`
    - Suggest: `Sint Maarten`
    - en-US has `region-name-mf = Saint Martin` and `region-name-sx = Sint Maarten`; the locale gives both entries the same name, so the Dutch territory is mislabelled.

### C. Grammar, agreement & spelling

- `about-logins-import-file-picker-tsv-filter-title` — `browser/browser/aboutLogins.ftl` — macOS "TSV Document" rendered as "Berkas TSV" (File)
    - Current: `[macos] Berkas TSV`
    - Source: `{$sel_1 ->} [macos] TSV Document [other] TSV File`
    - Suggest: `[macos] Dokumen TSV`
    - en-US distinguishes "TSV Document" (macOS) from "TSV File"; the CSV filter right above correctly uses "Dokumen CSV" vs "Berkas CSV", so the TSV macOS variant is wrong.
- `toolbar-button-share-tab` — `browser/browser/browser.ftl` — Stray capitalization of "Ini" mid-sentence in the tooltip.
    - Current: `Bagikan laman Ini`
    - Source: `label: Share tooltiptext: Share this page`
    - Suggest: `Bagikan laman ini`
    - "ini" is a demonstrative in the middle of a sentence; capitalizing it is a spelling/capitalization error not present in the en-US sentence case.
- `toolbar-edit-controls` — `browser/browser/browser.ftl` — "Edit Kontrol" uses English word order and reads as the instruction "edit the controls".
    - Current: `Edit Kontrol`
    - Source: `label: Edit controls title: Edit controls`
    - Suggest: `Kontrol Edit`
    - This labels the group of edit buttons (cut/copy/paste). An Indonesian noun phrase puts the head noun first, so it should be "Kontrol Edit". The current order reads as a verb phrase.
- `urlbar-result-explanation-last-visited-absolute` — `browser/browser/browser.ftl` — Passive/active mismatch: "Terakhir Anda kunjungi" is ungrammatical mixing of active and passive forms.
    - Current: `Terakhir Anda kunjungi pada { $date }`
    - Source: `You last visited on { $date }`
    - Suggest: `Terakhir dikunjungi pada { $date }`
    - en-US "You last visited on { $date }"; the other variants of the same message use "Terakhir dikunjungi" or "Anda terakhir mengunjungi". "Terakhir Anda kunjungi" is grammatically incorrect Indonesian and inconsistent with the sibling strings.
- `contextual-manager-passwords-import-file-picker-tsv-filter-title` — `browser/browser/contextual-manager.ftl` — macOS "TSV Document" rendered as "Berkas TSV" (File)
    - Current: `[macos] Berkas TSV`
    - Source: `{$sel_1 ->} [macos] TSV Document [other] TSV File`
    - Suggest: `[macos] Dokumen TSV`
    - en-US macOS variant is "TSV Document"; the CSV filter in the same file uses "Dokumen CSV" for macOS, so this variant is inconsistent and wrong.
- `downloads-blocked-potentially-unwanted` — `browser/browser/downloads.ftl` — Misspelling of "mungkin" as "meungkin".
    - Current: `meungkin`
    - Source: `This file may harm your computer.`
    - Suggest: `mungkin`
    - "meungkin" is not an Indonesian word; the correct spelling of "may/might" is "mungkin".
- `firefoxview-opentabs-bookmarked-tab` — `browser/browser/firefoxView.ftl` — "Bookmarked" rendered as "Ditandai" instead of "Dimarkahi"
    - Current: `(Ditandai) { $url }`
    - Source: `title: (Bookmarked) { $url }`
    - Suggest: `(Dimarkahi) { $url }`
    - The parallel tooltip firefoxview-opentabs-bookmarked-pinned-tab uses "(Dimarkahi)", and the locale consistently uses "markah" for bookmarks; "Ditandai" just means "marked".
- `genai-chatbot-summarize-footer-provider-subtitle` — `browser/browser/genai.ftl` — Quoted button name does not match the button translation
    - Current: `pilih "Ringkas halaman" di bagian bawah`
    - Source: `Open your AI chatbot in the sidebar and choose “Summarize page” at the bottom.`
    - Suggest: `pilih “Ringkas laman” di bagian bawah`
    - The dev comment requires consistency with genai-page-button-summarize, which is translated "Ringkas laman" (not "halaman").
- `genai-chatbot-summarize-sidebar-generic-subtitle` — `browser/browser/genai.ftl` — Menu name quoted here does not match the menu item translation
    - Current: `pilih "Ringkas Halaman"`
    - Source: `Right-click the sparkles button in the sidebar and choose “Summarize Page”. The first time, you’ll also choose an AI chatbot.`
    - Suggest: `pilih “Ringkaskan Laman”`
    - The dev comment requires this quoted command to match genai-menu-summarize-page, which is translated "Ringkaskan Laman"; the sibling string genai-chatbot-summarize-sidebar-provider-subtitle uses yet another form ("Ringkas Laman"), so users are told to look for a menu entry that does not exist.
- `amo-picker-subtitle` — `browser/browser/newtab/onboarding.ftl` — “browser” is left in English twice where the file consistently uses “peramban”.
    - Current: `Ekstensi adalah seperti aplikasi untuk browser Anda`
    - Source: `Extensions are like apps for your browser, and they let you protect passwords, download videos, find deals, block annoying ads, change how your browser looks, and much more.`
    - Suggest: `Ekstensi adalah seperti aplikasi untuk peramban Anda`
    - Every other occurrence of “browser” in this file is translated as “peramban” (e.g. mr1-return-to-amo-addon-title, mr2-onboarding-thank-you-text); leaving it untranslated here is inconsistent with the locale's established term.
- `security-technical-weak-cipher` — `browser/browser/pageInfo.ftl` — Typo: “leman” should be “lemah” (weak).
    - Current: `enkripsi leman`
    - Source: `Your connection to this website uses weak encryption and is not private. Other people can view your information or modify the website’s behavior.`
    - Suggest: `enkripsi lemah`
    - en-US 'weak encryption'; 'leman' is not an Indonesian word, it is a misspelling of 'lemah'.
- `fingerprinter-tab-content` — `browser/browser/protections.ftl` — "browser" is left in English where the locale consistently uses "peramban".
    - Current: `pengaturan dari browser dan komputer Anda`
    - Source: `Fingerprinters collect settings from your browser and computer to create a profile of you. Using this digital fingerprint, they can track you across different websites. <a data-l10n-name="learn-more-link">Learn more</a>`
    - Suggest: `pengaturan dari peramban dan komputer Anda`
    - The tree renders "browser" as "peramban" throughout (menubar.ftl, migration.ftl, protections.ftl mobile-app-card-content).
- `safeb-blocked-harmful-page-short-desc` — `browser/browser/safebrowsing/blockedSite.ftl` — Misspelling of "informasi".
    - Current: `menghapus infomasi Anda`
    - Source: `{ -brand-short-name } blocked this page because it might try to install dangerous apps that steal or delete your information (for example, photos, passwords, messages and credit cards).`
    - Suggest: `menghapus informasi Anda`
    - "infomasi" is a typo; the correct spelling "informasi" is used in the parallel malware string.
- `speech-dispatcher-open-fail` — `browser/browser/speechDispatcher.ftl` — The product name "Speech Dispatcher" is rendered as "Switch Dispatcher", although the file comment says the name must not be localized.
    - Current: `Switch Dispatcher tidak akan terbuka`
    - Source: `You can’t use speech synthesis because Speech Dispatcher won’t open.`
    - Suggest: `Speech Dispatcher tidak akan terbuka`
    - All other strings in the file keep "Speech Dispatcher"; the header comment states the tool name shouldn't be localized.
- `blockedPotentiallyUnwanted` — `browser/chrome/browser/downloads/downloads.properties` — Misspelling of "mungkin".
    - Current: `Berkas ini meungkin dapat merusak komputer Anda.`
    - Source: `This file may harm your computer.`
    - Suggest: `Berkas ini mungkin dapat merusak komputer Anda.`
    - "meungkin" is not a word; the correct form "mungkin" is used throughout the rest of the file.
- `accessibility-keyboard-issue-action` — `devtools/client/accessibility.ftl` — Misspelling of "papan ketik".
    - Current: `menggunakan papam ketik`
    - Source: `Interactive elements must be able to be activated using a keyboard. <a>Learn more</a>`
    - Suggest: `menggunakan papan ketik`
    - Typo; the identical string in devtools/shared/accessibility.properties reads "papan ketik".
- `accessibility-keyboard-issue-focus-visible` — `devtools/client/accessibility.ftl` — Ungrammatical double verb marking on "focusable".
    - Current: `Elemen yang diberi difokus`
    - Source: `Focusable element may be missing focus styling. <a>Learn more</a>`
    - Suggest: `Elemen yang dapat difokus`
    - en-US is "Focusable element…"; the shared counterpart reads "Elemen yang dapat diberi fokus", so "diberi difokus" is a broken form.
- `accessibility-text-label-issue-toolbar` — `devtools/client/accessibility.ftl` — Stray capital letter inside the first word.
    - Current: `JIka ada lebih dari satu`
    - Source: `Toolbars must be labeled when there is more than one toolbar. <a>Learn more</a>`
    - Suggest: `Jika ada lebih dari satu`
    - Typo; the shared/accessibility.properties counterpart spells it "Jika".
- `serviceworker-empty-intro2` — `devtools/client/application.ftl` — Stray capital letter inside the first word.
    - Current: `TIdak ada service worker ditemukan`
    - Source: `No service workers found`
    - Suggest: `Tidak ada service worker ditemukan`
    - Typo in a top-level empty-state message.
- `boxmodel-properties-label` — `devtools/client/boxmodel.ftl` — Word order is reversed: "Kotak Model" means "model box" rather than "box model".
    - Current: `Properti Kotak Model`
    - Source: `Box Model Properties`
    - Suggest: `Properti Model Kotak`
    - In Indonesian the head noun comes first, so "box model" is "Model Kotak", as in boxmodel-title. "Kotak Model" means a box of models, and it doesn't match the section title.
- `pauseOnAnyXHR` — `devtools/client/debugger.properties` — Duplicated word makes the checkbox label ungrammatical.
    - Current: `Jeda di URL semua URL`
    - Source: `Pause on any URL`
    - Suggest: `Jeda pada semua URL`
    - en-US is "Pause on any URL"; the Indonesian repeats "URL" and leaves a dangling preposition.
- `markupView.scrollableBadge.tooltip` — `devtools/client/inspector.properties` — The scrollable-badge tooltip is garbled and reverses the head noun.
    - Current: `Elemen ini memiliki scrollable bernilai overflow.`
    - Source: `This element has scrollable overflow.`
    - Suggest: `Elemen ini memiliki overflow yang dapat digulir.`
    - en-US is "This element has scrollable overflow."; the translation says the element has a "scrollable" whose value is overflow, and the correct wording already exists in markupView.scrollableBadge.interactive.tooltip.
- `clear-snapshots.tooltip` — `devtools/client/memory.properties` — Misspelled verb in the delete-all-snapshots tooltip.
    - Current: `Hapuse semua snapshot`
    - Source: `Delete all snapshots`
    - Suggest: `Hapus semua snapshot`
    - "Hapuse" is not a word; the correct form "Hapus" is used in snapshot.io.delete.
- `options-stylesheet-autocompletion-label` — `devtools/client/toolbox-options.ftl` — Misspelling of "Otomatis".
    - Current: `CSS Lengkapi-Otomasis`
    - Source: `Autocomplete CSS`
    - Suggest: `Lengkapi CSS Otomatis`
    - "Otomasis" is a typo; the tooltip immediately below spells it "otomatis".
- `inactive-css-not-grid-or-flex-container-or-multicol-container` — `devtools/client/tooltips.ftl` — Misspelling of "multi-kolom".
    - Current: `kontainer muli-kolom`
    - Source: `<strong>{ $property }</strong> has no effect on this element since it’s not a flex container, a grid container, or a multi-column container.`
    - Suggest: `kontainer multi-kolom`
    - The adjacent string inactive-css-not-multicol-container spells it "multi-kolom".
- `inactive-css-not-inline-or-tablecell` — `devtools/client/tooltips.ftl` — Misspelling of "sebaris".
    - Current: `elemen sebarus atau table-cell`
    - Source: `<strong>{ $property }</strong> has no effect on this element since it’s not an inline or table-cell element.`
    - Suggest: `elemen sebaris atau table-cell`
    - "sebarus" is a typo; "sebaris" is used throughout the tree for "inline".
- `inactive-scroll-padding-when-not-scroll-container` — `devtools/client/tooltips.ftl` — Missing conjunction makes the sentence ungrammatical.
    - Current: `tidak berpengaruh pada elemen ini tidak menggulir`
    - Source: `<strong>{ $property }</strong> has no effect on this element since it doesn’t scroll.`
    - Suggest: `tidak berpengaruh pada elemen ini karena tidak menggulir`
    - en-US is "…has no effect on this element since it doesn’t scroll"; the causal "karena" present in every sibling string is missing here.
- `webconsole-css-warning-elements` — `devtools/shared/webconsole.ftl` — "Element" uses the English spelling instead of the standard Indonesian "Elemen".
    - Current: `Element yang cocok`
    - Source: `Elements matching selector: { $selector }`
    - Suggest: `Elemen yang cocok`
    - The standard Indonesian (KBBI) word for 'element' is "elemen". "Element" is the English spelling, so here it reads as a misspelling.
- `webconsole-selfxss-message` — `devtools/shared/webconsole.ftl` — Ungrammatical construction "membuat penyerang untuk mencuri".
    - Current: `dapat membuat penyerang untuk mencuri`
    - Source: `Scam Warning: Take care when pasting things you don’t understand. This could allow attackers to steal your identity or take control of your computer. Please type ‘{ $okString }’ below (no need to press enter) to allow p…`
    - Suggest: `dapat memungkinkan penyerang mencuri`
    - "membuat X untuk [verb]" is an anglicism and is ungrammatical in Indonesian. "memungkinkan" renders "allow" correctly.
- `webconsole-table-iteration-index` — `devtools/shared/webconsole.ftl` — Misspelling "iterarsi" instead of "iterasi".
    - Current: `iterarsi`
    - Source: `(iteration index)`
    - Suggest: `iterasi`
    - The Indonesian word for iteration is "iterasi"; "iterarsi" is a typo.
- `BadRedirectModeInterceptionWithURL` — `dom/chrome/dom/dom.properties` — "Response" and the RedirectMode value "follow" were translated despite the do-not-translate note.
    - Current: `mengirimkan Balasan pengalihan ke FetchEvent.respondWith() sementara RedirectMode tidak ‘mengikuti’`
    - Source: `Failed to load ‘%S’. A ServiceWorker passed a redirected Response to FetchEvent.respondWith() while RedirectMode is not ‘follow’.`
    - Suggest: `mengirimkan Response yang dialihkan ke FetchEvent.respondWith() sementara RedirectMode bukan ‘follow’`
    - The comment says do not translate "Response" ... or "follow"; both were localized, and ‘follow’ is a literal API value.
- `DrawWindowCanvasRenderingContext2DWarning` — `dom/chrome/dom/dom.properties` — Do-not-translate API name written as tab.captureTab.
    - Current: `API ekstensi tab.captureTab`
    - Source: `Use of drawWindow method from CanvasRenderingContext2D is deprecated. Use tabs.captureTab extensions API instead https://developer.mozilla.org/docs/Mozilla/Add-ons/WebExtensions/API/tabs/captureTab`
    - Suggest: `API ekstensi tabs.captureTab`
    - The comment lists tabs.captureTab as untranslatable; the localized form names a nonexistent API.
- `GTK2Conflict2` — `dom/chrome/dom/dom.properties` — The literal keys key=/modifiers= were localized despite the do-not-localize note.
    - Current: `kunci=“%S” modifier=“%S” id=“%S”`
    - Source: `Key event not available on GTK2: key=“%S” modifiers=“%S” id=“%S”`
    - Suggest: `key=“%S” modifiers=“%S” id=“%S”`
    - The comment reads "do not localize key=“%S” modifiers=“%S” id=“%S”"; the same defect occurs in WinConflict2.
- `MathML_DeprecatedMunderNonExplicitAccentunderWarning` — `dom/chrome/dom/dom.properties` — Attribute name "accentunder" translated as "aksen di bawah".
    - Current: `atribut aksen di bawah eksplisit`
    - Source: `Inferring the accentunder property from the core operator is deprecated. Consider adding an explicit accentunder attribute to “%S”.`
    - Suggest: `atribut accentunder eksplisit`
    - The comment says do not translate accentunder; the same string keeps it untranslated earlier, so the sentence is also self-inconsistent.
- `PushMessageBadEncodingHeader` — `dom/chrome/dom/dom.properties` — Encoding token written with a space: ‘aesgcm 128‘.
    - Current: `‘aesgcm 128‘ diijinkan`
    - Source: `The ServiceWorker for scope ‘%1$S’ failed to decrypt a push message. The ‘Content-Encoding‘ header must be ‘aesgcm‘. ‘aesgcm128‘ is allowed, but deprecated and will soon be removed. See https://tools.ietf.org/html/draft…`
    - Suggest: `‘aesgcm128‘ diizinkan`
    - The comment says do not translate "aesgcm128"; the inserted space makes it an invalid token (and "diijinkan" is a nonstandard spelling of "diizinkan").
- `SelectOptionsLengthAssignmentWarning` — `dom/chrome/dom/dom.properties` — Do-not-translate API name misspelled as HTMLOptionCollection.length.
    - Current: `HTMLOptionCollection.length`
    - Source: `Refused to expand <select> option list via assignment to HTMLOptionsCollection.length (value %1$S). The maximum supported size is %2$S.`
    - Suggest: `HTMLOptionsCollection.length`
    - The developer comment says do not translate "HTMLOptionsCollection.length"; the localized identifier is missing the "s" and does not exist.
- `UseOfReleaseEventsWarning` — `dom/chrome/dom/dom.properties` — The word "usang" is misspelled as "usangi".
    - Current: `sudah usangi`
    - Source: `Use of releaseEvents() is deprecated. To upgrade your code, use the DOM 2 removeEventListener() method. For more help https://developer.mozilla.org/docs/Web/API/EventTarget/removeEventListener`
    - Suggest: `sudah usang`
    - "Usangi" is not a word. The correct word for "deprecated" is "usang", which is how the matching captureEvents string spells it.
- `WebExtContentScriptModuleSourceNotAllowed` — `dom/chrome/dom/dom.properties` — URL scheme miscapitalized as moz-Extension.
    - Current: `URL moz-Extension`
    - Source: `WebExtension content scripts may only load modules with moz-extension URLs and not: “%S”.`
    - Suggest: `URL moz-extension`
    - moz-extension is a protocol scheme and is case-significant as written in en-US; it must not be altered.
- `PEAtNSUnexpected` — `dom/chrome/layout/css.properties` — CSS at-rule @namespace corrupted to "qnamespace".
    - Current: `Token tak diharapkan dalam qnamespace:`
    - Source: `Unexpected token within @namespace: ‘%1$S’.`
    - Suggest: `Token tak diharapkan dalam @namespace:`
    - en-US names the at-rule @namespace; "qnamespace" is not a CSS construct and misleads authors debugging the rule.
- `errNestedComment` — `dom/chrome/layout/htmlparser.properties` — Comment delimiter written with an em dash instead of two hyphens.
    - Current: `Ada “<!—” dalam sebuah komentar.`
    - Source: `Saw “<!--” within a comment. Probable cause: Nested comment (not allowed).`
    - Suggest: `Ada “<!--” dalam sebuah komentar.`
    - en-US quotes the literal markup “<!--”; the em dash makes the quoted token wrong for an author searching their source.
- `PrincipalWritingModePropagationWarning` — `dom/chrome/layout/layout_errors.properties` — Do-not-translate term truncated to "The Principal Writing Mod".
    - Current: `“The Principal Writing Mod”`
    - Source: `When rendering the <html> element, the used values of CSS properties “writing-mode”, “direction”, and “text-orientation” on the <html> element are taken from the computed values of the <body> element, not from the <html…`
    - Suggest: `“The Principal Writing Mode”`
    - The comment lists "The Principal Writing Mode" as a technical term that must be kept verbatim; the final "e" is missing.
- `CORSAllowHeaderFromPreflightDeprecation` — `dom/chrome/security/security.properties` — CORS header name corrupted to `Access-Control-Allow -Header`.
    - Current: `` `Access-Control-Allow -Header` ``
    - Source: ``Cross-Origin Request Warning: The Same Origin Policy will disallow reading the remote resource at %1$S soon. (Reason: When the `Access-Control-Allow-Headers` is `*`, the `Authorization` header is not covered. To include…``
    - Suggest: `` `Access-Control-Allow-Headers` ``
    - The comment lists Access-Control-Allow-Headers as do-not-translate; the localized form has a stray space and a singular "Header", so it names no real header.
- `SanitizerAllowElementIgnored2` — `dom/chrome/security/security.properties` — The API name "Sanitizer" was translated as "Pembersih".
    - Current: `Pembersih: Memanggil allowElement()`
    - Source: `Sanitizer: Calling allowElement() with “attributes” or non-empty “removeAttributes” was ignored because of the global “removeElements” list.`
    - Suggest: `Sanitizer: Memanggil allowElement()`
    - The developer comment explicitly says do not translate Sanitizer.
- `XFrameOptionsDeny` — `dom/chrome/security/security.properties` — Header name written as "X-Frame-Option" (missing s).
    - Current: `direktif  “X-Frame-Option“`
    - Source: `The loading of “%2$S” in a frame is denied by “X-Frame-Options“ directive set to “%1$S“.`
    - Suggest: `direktif “X-Frame-Options“`
    - The comment says do not translate "X-Frame-Options"; the sibling string XFrameOptionsInvalid spells it correctly.
- `dom-deprecated-release-events` — `dom/dom/deprecations.ftl` — Typo: "usangi" instead of "usang".
    - Current: `sudah usangi`
    - Source: `Use of releaseEvents() is deprecated. To upgrade your code, use the DOM 2 removeEventListener() method. For more help { $url }`
    - Suggest: `sudah usang`
    - "usangi" is not an Indonesian word; the parallel captureEvents string correctly uses "sudah usang".
- `about-glean-label-for-ping-names` — `toolkit/toolkit/about/aboutGlean.ftl` — Code identifier inside <code> tags translated: <code>metrik</code>.
    - Current: `ping <code>metrik</code>.`
    - Source: `Select from the preceding list the ping your instrumentation is in. If it’s in a <a data-l10n-name="custom-ping-link">custom ping</a>, choose that one. Otherwise, the default for <code>event</code> metrics is the <code>…`
    - Suggest: `ping <code>metrics</code>.`
    - The developer comment says "Do not translate strings between <code> </code> tags"; <code>metrics</code> is the literal ping name. The sibling <code>events</code> was correctly left untranslated.
- `about-logging-preset-webcodecs-label` — `toolkit/toolkit/about/aboutLogging.ftl` — API name written "WebCodec" instead of "WebCodecs".
    - Current: `about-logging-preset-webcodecs-label = WebCodec`
    - Source: `WebCodecs`
    - Suggest: `about-logging-preset-webcodecs-label = WebCodecs`
    - WebCodecs is the spec/API name and is kept correct in the accompanying description string in the same file.
- `about-webrtc-closed-peerconnection-disclosure-hide-msg` — `toolkit/toolkit/about/aboutWebrtc.ftl` — "PeerConnections" translated as "Koneksi Peer" while the paired show-message keeps it untranslated.
    - Current: `about-webrtc-closed-peerconnection-disclosure-hide-msg = Sembunyikan Koneksi Peer Tertutup`
    - Source: `Hide Closed PeerConnections`
    - Suggest: `about-webrtc-closed-peerconnection-disclosure-hide-msg = Sembunyikan PeerConnections Tertutup`
    - The file's developer comment states PeerConnection is a proper noun that should not normally be translated, and the matching show-message (…-show-msg) keeps "PeerConnections".
- `-mdn-brand-name` — `toolkit/toolkit/branding/brandings.ftl` — The MDN Web Docs brand name is translated despite the do-not-translate group comment.
    - Current: `Dokumen Web MDN`
    - Source: `MDN Web Docs`
    - Suggest: `MDN Web Docs`
    - The section comment states these feature names must be treated as a brand and cannot be transliterated or translated; every other entry in the block is left in English.
- `btp-warning-tracker-classified` — `toolkit/toolkit/global/antiTracking.ftl` — "bounce tracker" is translated even though the developer comment forbids it.
    - Current: `pelacak pentalan`
    - Source: `{$gracePeriodSeconds ->} [other] “{ $siteHost }” has been classified as a bounce tracker. If it does not receive user activation within the next { $gracePeriodSeconds } seconds it will have its state purged.`
    - Suggest: `bounce tracker`
    - The comment above the string says 'Do not translate "bounce tracker"'. The sibling string btp-warning-tracker-purged correctly keeps "bounce tracker" in English, so the two console messages are also inconsistent.

### D. Terminology, register & consistency

- `update-policy-disabled` — `browser/browser/aboutDialog.ftl` — Polite pronoun "Anda" written lowercase
    - Current: `Pembaruan dinonaktifkan oleh organisasi anda.`
    - Source: `Updates disabled by your organization`
    - Suggest: `Pembaruan dinonaktifkan oleh organisasi Anda`
    - Indonesian orthography requires the polite pronoun "Anda" to be capitalized; every other string in the file uses "Anda". (Same issue in settings-update-policy-disabled.)
- `about-private-browsing-focus-promo-text` — `browser/browser/aboutPrivateBrowsing.ftl` — Typo "Aplkasi" for "Aplikasi"
    - Current: `Aplkasi seluler penjelajahan pribadi`
    - Source: `Our dedicated private browsing mobile app clears your history and cookies every time.`
    - Suggest: `Aplikasi seluler penjelajahan pribadi`
    - Simple misspelling of "Aplikasi" at the start of a user-visible promo sentence.
- `about-unloads-intro` — `browser/browser/aboutUnloads.ftl` — Typo "dibongkat" for "dibongkar"
    - Current: `Anda dapat memicu tab dibongkat secara manual`
    - Source: `{ -brand-short-name } has a feature that automatically unloads tabs to prevent the application from crashing due to insufficient memory when the system’s available memory is low. The next tab to be unloaded is chosen ba…`
    - Suggest: `Anda dapat memicu tab dibongkar secara manual`
    - Misspelling of "dibongkar" (unloaded), the term used throughout the rest of the same paragraph.
- `aiwindow-ai-chat-grid-grid-view` — `browser/browser/aiWindow.ftl` — "Switch mode" rendered as "Beralih mode" here but "Ganti mode" in the sibling list-view string.
    - Current: `aria-label: Beralih mode: Tampilan Kisi`
    - Source: `aria-label: Switch mode: Grid View tooltiptext: Grid View`
    - Suggest: `aria-label: Ganti mode: Tampilan Kisi`
    - Same en-US term "Switch mode:" in the paired strings aiwindow-ai-chat-grid-list-view and -grid-view is translated inconsistently on the same surface.
- `aiwindow-input-model-select-button-label-allpurpose` — `browser/browser/aiWindow.ftl` — "Flexible" is rendered "Luwes" here but "Fleksibel" in the first-run strings for the same model category.
    - Current: `Luwes`
    - Source: `Flexible`
    - Suggest: `Fleksibel`
    - aiwindow-firstrun-model-allpurpose-label and aiwindow-firstrun-model-flexible-label translate the same en-US term "Flexible" as "Fleksibel"; using "Luwes" in the model selector breaks consistency for the same model label in the same surface.
- `appmenu-edit-pdf` — `browser/browser/appmenu.ftl` — Typo "Suntiing" for "Sunting"
    - Current: `Suntiing PDF …`
    - Source: `label: Edit PDF…`
    - Suggest: `Sunting PDF…`
    - Misspelling of "Sunting" (Edit) in a menu label; there is also a stray space before the ellipsis.
- `picture-in-picture-panel-body` — `browser/browser/browser.ftl` — Typo "dinginkan" for "diinginkan"
    - Current: `seperti yang dinginkan pengembang`
    - Source: `Videos might not display as the developer intended while Picture-in-Picture is enabled.`
    - Suggest: `seperti yang diinginkan pengembang`
    - en-US "as the developer intended". "dinginkan" means "cool it down"; the intended word is "diinginkan".
- `urlbar-placeholder-search-mode-other-actions` — `browser/browser/browser.ftl` — Typo "Masukan" for "Masukkan"
    - Current: `Masukan istilah pencarian`
    - Source: `aria-label: Search actions placeholder: Enter search terms`
    - Suggest: `Masukkan istilah pencarian`
    - Same misspelling as in the neighbouring placeholders, which correctly use "Masukkan".
- `urlbar-placeholder-search-mode-other-bookmarks` — `browser/browser/browser.ftl` — Typo "Masukan" for "Masukkan"
    - Current: `Masukan istilah pencarian`
    - Source: `aria-label: Search bookmarks placeholder: Enter search terms`
    - Suggest: `Masukkan istilah pencarian`
    - "Masukan" is the noun "input/feedback"; the imperative "Enter" is "Masukkan", as used in the sibling placeholders urlbar-placeholder-search-mode-other-engine and -other-tabs.
- `urlbar-placeholder-search-mode-other-history` — `browser/browser/browser.ftl` — Typo "Masukan" for "Masukkan"
    - Current: `Masukan istilah pencarian`
    - Source: `aria-label: Search history placeholder: Enter search terms`
    - Suggest: `Masukkan istilah pencarian`
    - Same misspelling as in the neighbouring placeholders, which correctly use "Masukkan".
- `urlbar-result-market-opt-in-description` — `browser/browser/browser.ftl` — Typo "kuiri" for "kueri"
    - Current: `data kuiri pencarian`
    - Source: `Show market updates and more from our partners when you share search query data with { -vendor-short-name }. <a data-l10n-name="learn-more-link">Learn more</a>`
    - Suggest: `data kueri pencarian`
    - "query" is spelled "kueri" in Indonesian and elsewhere in this tree (e.g. login-list.aria-label in aboutLogins.ftl); "kuiri" is not a word.
- `default-browser-guidance-notification-body-instruction-win10` — `browser/browser/defaultBrowserNotification.ftl` — `default-browser-guidance-notification-body-instruction-win10` quotes “Browser web” but the string it names, `desktop-entry-generic-name`, reads “Peramban Web”
    - Current: `Langkah ke-1: Buka Pengaturan > Aplikasi default Langkah ke-2: Gulir ke bawah ke “Browser web” Langkah ke-3: Pilih { -brand-short-name }`
    - Source: `Step 1: Go to Settings > Default apps Step 2: Scroll down to “Web browser” Step 3: Select and choose { -brand-short-name }`
    - Suggest: `Peramban Web`
    - In the source this string quotes “Web browser”, which is exactly the value of `desktop-entry-generic-name` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `genai-chatbot-summarize-footer-provider-subtitle` — `browser/browser/genai.ftl` — `genai-chatbot-summarize-footer-provider-subtitle` quotes “Ringkas halaman” but the string it names, `genai-chatbot-summarize-button`, reads “Ringkas laman”
    - Current: `Buka chatbot AI Anda di bilah samping dan pilih "Ringkas halaman" di bagian bawah.`
    - Source: `Open your AI chatbot in the sidebar and choose “Summarize page” at the bottom.`
    - Suggest: `Ringkas laman`
    - In the source this string quotes “Summarize page”, which is exactly the value of `genai-chatbot-summarize-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `genai-chatbot-summarize-sidebar-generic-subtitle` — `browser/browser/genai.ftl` — `genai-chatbot-summarize-sidebar-generic-subtitle` quotes “Ringkas Halaman” but the string it names, `genai-chatbot-summarize-button`, reads “Ringkas laman”
    - Current: `Klik kanan tombol kelip di bilah sisi dan pilih "Ringkas Halaman". Pertama kali dijalankan, Anda juga akan memilih suatu chatbot AI.`
    - Source: `Right-click the sparkles button in the sidebar and choose “Summarize Page”. The first time, you’ll also choose an AI chatbot.`
    - Suggest: `Ringkas laman`
    - In the source this string quotes “Summarize Page”, which is exactly the value of `genai-chatbot-summarize-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `genai-chatbot-summarize-sidebar-provider-subtitle` — `browser/browser/genai.ftl` — `genai-chatbot-summarize-sidebar-provider-subtitle` quotes “Ringkas Laman” but the string it names, `genai-chatbot-summarize-button`, reads “Ringkas laman”
    - Current: `Klik kanan pada chatbot AI Anda di bilah samping dan pilih “Ringkas Laman”.`
    - Source: `Right-click on your AI chatbot in the sidebar and choose “Summarize Page”.`
    - Suggest: `Ringkas laman`
    - In the source this string quotes “Summarize Page”, which is exactly the value of `genai-chatbot-summarize-button` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `menu-tools-edit-pdf` — `browser/browser/menubar.ftl` — Spelling error in the menu label.
    - Current: `Suntiing PDF …`
    - Source: `accesskey: P label: Edit PDF…`
    - Suggest: `Sunting PDF…`
    - "Suntiing" is not a word; the correct form is "Sunting" (also, the space before the ellipsis is spurious).
- `migration-choose-to-import-from-file-button-label` — `browser/browser/migrationWizard.ftl` — A button action label is rendered in the passive/past form ("Imported from file") instead of an imperative.
    - Current: `Diimpor dari Berkas`
    - Source: `Import from file`
    - Suggest: `Impor dari Berkas`
    - All neighbouring buttons use the imperative ("Impor", "Pilih Berkas"); "Diimpor" states a completed state rather than the action the button performs.
- `newtab-weather-menu-change-temperature-units-celsius` — `browser/browser/newtab/newtab.ftl` — The temperature unit is misspelled “Celcius”.
    - Current: `Beralih ke Celcius`
    - Source: `Switch to Celsius`
    - Suggest: `Beralih ke Celsius`
    - Same misspelling as newtab-weather-menu-temperature-option-celsius; the correct form is “Celsius”.
- `newtab-weather-menu-temperature-option-celsius` — `browser/browser/newtab/newtab.ftl` — The temperature unit is misspelled “Celcius”.
    - Current: `Celcius`
    - Source: `Celsius`
    - Suggest: `Celsius`
    - The Indonesian spelling of the unit, like the English source, is “Celsius”; “Celcius” is a common misspelling.
- `desktop-to-mobile-subtitle` — `browser/browser/newtab/onboarding.ftl` — `desktop-to-mobile-subtitle` quotes “Sinkronkan ke seluler” but the string it names, `sync-to-mobile-button-label`, reads “Sinkronkan ke ponsel”
    - Current: `Pindai kode QR untuk mengunduh { -brand-product-name } untuk seluler. Setelah dipasang, pilih “Sinkronkan ke seluler” untuk mengakses kata sandi, markah, dan lainnya saat bepergian.`
    - Source: `Scan the QR code to download { -brand-product-name } for mobile. Once installed, select “Sync to mobile” to access your passwords, bookmarks, and more on the go.`
    - Suggest: `Sinkronkan ke ponsel`
    - In the source this string quotes “Sync to mobile”, which is exactly the value of `sync-to-mobile-button-label` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `places-maintenance-button` — `browser/browser/places.ftl` — Stray single low-quotation character at the end of the tooltip.
    - Current: `Impor dan cadangkan markah Anda‚`
    - Source: `accesskey: I label: Import and Backup tooltiptext: Import and backup your bookmarks`
    - Suggest: `Impor dan cadangkan markah Anda`
    - The trailing "‚" (U+201A) is not punctuation in the source and appears verbatim in the tooltip; same defect in places-maintenance-button-mac.
- `policy-AutofillCreditCardEnabled` — `browser/browser/policies/policies-descriptions.ftl` — Transposed letters make the phrase nonsense: “osi ptomatis” instead of “isi otomatis”.
    - Current: `Aktifkan osi ptomatis untuk metode pembayaran.`
    - Source: `Enable autofill for payment methods.`
    - Suggest: `Aktifkan isi otomatis untuk metode pembayaran.`
    - policy-AutofillAddressEnabled correctly uses “isi otomatis” for “autofill”; here the initial letters of the two words were swapped.
- `policy-EnableTrackingProtection` — `browser/browser/policies/policies-descriptions.ftl` — Uses the free pronoun “ia” as a direct object, which is ungrammatical in Indonesian.
    - Current: `kunci ia secara opsional`
    - Source: `Enable or disable Content Blocking and optionally lock it.`
    - Suggest: `kuncilah secara opsional`
    - “ia” cannot function as an object; the enclitic “-nya” is required. Compare the parallel policy-EncryptedMediaExtensions, which has the same problem with “dia”.
- `policy-EncryptedMediaExtensions` — `browser/browser/policies/policies-descriptions.ftl` — Uses “dia” (a personal pronoun for people) to refer to a setting.
    - Current: `kunci dia secara opsional`
    - Source: `Enable or disable Encrypted Media Extensions and optionally lock it.`
    - Suggest: `kuncilah secara opsional`
    - “dia” refers to persons and cannot be used as an object pronoun for an inanimate setting; the enclitic “-nya” is required.
- `fonts-allow-own` — `browser/browser/preferences/fonts.ftl` — "daripada" written as two words
    - Current: `dari pada menggunakan pilihan Anda di atas`
    - Source: `accesskey: A label: Allow pages to choose their own fonts, instead of your selections above`
    - Suggest: `daripada menggunakan pilihan Anda di atas`
    - In standard Indonesian orthography the comparative conjunction is written as one word, "daripada".
- `autofill-creditcard-os-dialog-message` — `browser/browser/preferences/preferences.ftl` — macOS variant adds a period the OS also appends
    - Current: `[macos] mengubah setelan metode pembayaran.`
    - Source: `{$sel_1 ->} [macos] change the settings for payment methods [other] { -brand-short-name } is trying to change the settings for payment methods. Use your device sign in to allow this.`
    - Suggest: `[macos] mengubah setelan metode pembayaran`
    - The developer comment says the macOS string is preceded by "Firefox is trying to " and the OS supplies the sentence-final punctuation; en-US has no trailing period, so the added one duplicates it.
- `home-homepage-custom-url` — `browser/browser/preferences/preferences.ftl` — Three periods used instead of the ellipsis character
    - Current: `Tempel URL...`
    - Source: `placeholder: Paste a URL…`
    - Suggest: `Tempel URL…`
    - en-US is "Paste a URL…" with an ellipsis character, and the rest of the localized file uses … consistently.
- `startup-windows-launch-on-login-profile-disabled` — `browser/browser/preferences/preferences.ftl` — Closing curly quotes typed as opening quotes
    - Current: `“{ profile-manager-use-selected.label }“ di jendela “Pilih Profil Pengguna“`
    - Source: `message: Enable this preference by checking “{ profile-manager-use-selected.label }” in the “Choose User Profile” window.`
    - Suggest: `“{ profile-manager-use-selected.label }” di jendela “Pilih Profil Pengguna”`
    - Both quoted phrases close with the left double quotation mark “ instead of the right one ”; en-US and the rest of the file use properly paired “…”.
- `bar-tooltip-cryptominer` — `browser/browser/protections.ftl` — Missing spaces around the label in the screen-reader string.
    - Current: `{ $count }Penambang Kripto({ $percentage }%)`
    - Source: `aria-label: {$count ->} [one] { $count } cryptominer ({ $percentage }%) [other] { $count } cryptominers ({ $percentage }%) title: Cryptominers`
    - Suggest: `{ $count } Penambang Kripto ({ $percentage }%)`
    - All sibling aria-labels in the same section keep spaces around the count and the percentage.
- `cryptominer-tab-content` — `browser/browser/protections.ftl` — Capitalization errors: "Komputer" capitalized mid-sentence and the polite pronoun "Anda" written lowercase.
    - Current: `membuat Komputer anda lambat`
    - Source: `Cryptominers use your system’s computing power to mine digital money. Cryptomining scripts drain your battery, slow down your computer, and can increase your energy bill. <a data-l10n-name="learn-more-link">Learn more</…`
    - Suggest: `memperlambat komputer Anda`
    - Indonesian capitalizes the honorific "Anda" and not common nouns mid-sentence; the rest of the file consistently writes "komputer Anda".
- `sidebar-history-context-menu-bookmark-page` — `browser/browser/sidebar.ftl` — Spelling error in the context-menu label.
    - Current: `Markahl Laman…`
    - Source: `label: Bookmark Page…`
    - Suggest: `Markahi Laman…`
    - "Markahl" is a typo of "Markahi", the form used everywhere else (places.ftl, tabContextMenu.ftl).
- `webrtc-item-microphone` — `browser/browser/webrtcIndicator.ftl` — Spelling error: "mikrofone" instead of "mikrofon".
    - Current: `mikrofone`
    - Source: `microphone`
    - Suggest: `mikrofon`
    - Every other string in the same file spells it "mikrofon".
- `permission.midi-sysex.label` — `browser/chrome/browser/sitePermissions.properties` — "MIDI devices" rendered "Peranti MIDI" here but "Perangkat MIDI" in the adjacent permission.midi.label.
    - Current: `Mengakses Peranti MIDI dengan Dukungan SysEx`
    - Source: `Access MIDI devices with SysEx support`
    - Suggest: `Mengakses Perangkat MIDI dengan Dukungan SysEx`
    - The two labels sit next to each other in the same list; the file otherwise uses "Perangkat" (e.g. permission.xr.label).
- `boxmodel.propertiesLabel` — `devtools/client/boxmodel.properties` — "Box Model" rendered with reversed word order compared with the panel title.
    - Current: `Properti Kotak Model`
    - Source: `Box Model Properties`
    - Suggest: `Properti Model Kotak`
    - boxmodel.title in the same file uses "Model Kotak"; "Kotak Model" means "model box" and is inconsistent within the same panel.
- `changes-copy-rule-button-title` — `devtools/client/changes.ftl` — "rule" is left in English, while the same surface translates it as "Aturan".
    - Current: `isi rule CSS ini`
    - Source: `Copy contents of this CSS rule to clipboard.`
    - Suggest: `isi aturan CSS ini`
    - changes-copy-rule-button and changes-context-menu-copy-rule both translate "Rule" as "Aturan". Leaving the English word in this tooltip is inconsistent and mixes languages.
- `compatibility-issue-deprecated-prefixneeded` — `devtools/client/compatibility.ftl` — "deprecated" rendered two different ways in the same label group.
    - Current: `(tidak disarankan, prefiks dibutuhkan)`
    - Source: `(deprecated, prefix needed)`
    - Suggest: `(usang, diperlukan prefiks)`
    - compatibility-issue-deprecated and compatibility-issue-deprecated-experimental use "usang" for the same en-US term in the same badge set, so the combined labels look like a different issue type.
- `settings.toggleSourceMaps.label` — `devtools/client/debugger.properties` — "Source Maps" rendered with reversed word order, inconsistent with the rest of the file.
    - Current: `Sumber Peta`
    - Source: `Source Maps`
    - Suggest: `Peta Sumber`
    - "Sumber Peta" means "map source"; the same file uses the correct "Peta Sumber" in sourceFooter.sourceMapButton.* and in settings.enableSourceMapIgnoreList.tooltip.
- `layout.toggleGridHighlighter` — `devtools/client/layout.properties` — "Grid" translated as "Kisi" in one string while the rest of the panel keeps "Grid".
    - Current: `Jungkitkan Penyorot Kisi`
    - Source: `Toggle Grid Highlighter`
    - Suggest: `Aktifkan/Nonaktifkan Penyorot Grid`
    - layout.header, layout.overlayGrid, layout.gridDisplaySettings and layout.cannotShowGridOutline.title all keep "Grid"; the toggle wording also differs from flexbox.togglesFlexboxHighlighter2 ("Aktifkan/Nonaktifkan").
- `options-disable-http-cache-tooltip` — `devtools/client/toolbox-options.ftl` — "Service Workers" literally translated here but kept in English elsewhere in the same panel.
    - Current: `Layanan Pekerja tidak terpengaruh oleh opsi ini.`
    - Source: `title: Turning this option on will disable the HTTP cache for all tabs that have the toolbox open. Service Workers are not affected by this option.`
    - Suggest: `Service Worker tidak terpengaruh oleh opsi ini.`
    - options-enable-service-workers-http-label in the same file keeps "Service Worker"; "Layanan Pekerja" ("worker service") is not recognisable as the API name.
- `webconsole-max-timers-exceeded` — `devtools/shared/webconsole.ftl` — "timer" is left in English, but the surrounding console strings translate it as "pewaktu".
    - Current: `Jumlah maksimum timer`
    - Source: `The maximum allowed number of timers in this page was exceeded.`
    - Suggest: `Jumlah maksimum pewaktu`
    - webconsole-timer-already-exists, webconsole-timer-doesnt-exist and webconsole-timer-js-error all render "timer" as "pewaktu". Leaving the English word here is inconsistent within the same surface.
- `preventedConsoleClear` — `devtools/shared/webconsole.properties` — `preventedConsoleClear` quotes “Persist Logs” but the string it names, `webconsole.console.settings.menu.item.enablePersistentLogs.label`, reads “Simpan Log”
    - Current: `console.clear() tidak dijalankan karena “Persist Logs” aktif`
    - Source: `console.clear() was prevented due to “Persist Logs”`
    - Suggest: `Simpan Log`
    - In the source this string quotes “Persist Logs”, which is exactly the value of `webconsole.console.settings.menu.item.enablePersistentLogs.label` -- it is naming a piece of UI. The two have been translated differently, so the message points at a label the user cannot see. Fixing either string resolves this, and the check is re-derived every run.
- `mathmltable` — `dom/chrome/accessibility/AccessFu.properties` — "table" left in English/misspelled where the file uses "tabel".
    - Current: `mathmltable = table matematika`
    - Source: `math table`
    - Suggest: `mathmltable = tabel matematika`
    - Line 17 of the same file translates table as "tabel"; "table matematika" is a spelling error.
- `basicHttpAuthDisabled` — `dom/chrome/appstrings.properties` — Typo "tersebit".
    - Current: `situs tersebit`
    - Source: `Someone pretending to be the site could try to steal your info. Your connection settings could also be set up incorrectly.`
    - Suggest: `situs tersebut`
    - Misspelling of "tersebut" in a user-facing network error page.
- `ImageTitleWithDimensions2` — `dom/chrome/layout/MediaDocument.properties` — The word "Image" is both translated and left in English.
    - Current: `(Gambar %S Image, %S × %S piksel)`
    - Source: `(%S Image, %S × %S pixels)`
    - Suggest: `(Gambar %S, %S × %S piksel)`
    - Same duplication as ImageTitleWithDimensions2AndFile; the other two entries in the file correctly use only "Gambar %S".
- `ImageTitleWithDimensions2AndFile` — `dom/chrome/layout/MediaDocument.properties` — The word "Image" is both translated and left in English.
    - Current: `%S (Gambar %S Image, %S × %S piksel)`
    - Source: `%S (%S Image, %S × %S pixels)`
    - Suggest: `%S (Gambar %S, %S × %S piksel)`
    - en-US is "%S (%S Image, ...)"; the localized title duplicates the noun, producing e.g. "Gambar PNG Image".
- `PEMQNoMinMaxWithoutValue` — `dom/chrome/layout/css.properties` — Typo "wajin".
    - Current: `wajin memiliki sebuah nilai`
    - Source: `Media features with min- or max- must have a value.`
    - Suggest: `wajib memiliki sebuah nilai`
    - Misspelling of "wajib".
- `CompositorAnimationWarningHasCurrentColor` — `dom/chrome/layout/layout_errors.properties` — Typo "kompsitor".
    - Current: `tidak dapat dijalankan pada kompsitor`
    - Source: `Animations of ‘background-color’ cannot be run on the compositor with ‘current-color’ keyframe.`
    - Suggest: `tidak dapat dijalankan pada kompositor`
    - Misspelling of "kompositor".
- `CompositorAnimationWarningOpacityFrameInactive` — `dom/chrome/layout/layout_errors.properties` — Typo "baigan".
    - Current: `tidak ditandai aktif pada baigan animasi ‘opacity’`
    - Source: `Animation cannot be run on the compositor because the frame was not marked active for ‘opacity’ animation`
    - Suggest: `tidak ditandai aktif pada bagian animasi ‘opacity’`
    - Misspelling of "bagian"; the parallel string CompositorAnimationWarningTransformFrameInactive spells it correctly.
- `writeError` — `dom/chrome/nsWebBrowserPersist.properties` — Typo "lokasi lainn".
    - Current: `Coba menyimpan di lokasi lainn.`
    - Source: `%S could not be saved, because an unknown error occurred.  Try saving to a different location.`
    - Suggest: `Coba menyimpan di lokasi lain.`
    - Trailing extra "n" in a user-facing save error.
- `FeaturePolicyUnsupportedFeatureName` — `dom/chrome/security/security.properties` — Capitalization typo "FItur".
    - Current: `Kebijakan FItur:`
    - Source: `Feature Policy: Skipping unsupported feature name “%S”.`
    - Suggest: `Kebijakan Fitur:`
    - Stray capital I; the two adjacent FeaturePolicy strings spell it "Kebijakan Fitur".
- `SSL_ERROR_INAPPROPRIATE_FALLBACK_ALERT` — `security/manager/chrome/pipnss/nsserrors.properties` — Typo "menilah" for "menolak".
    - Current: `Server menilah handshake`
    - Source: `The server rejected the handshake because the client downgraded to a lower TLS version than the server supports.`
    - Suggest: `Server menolak handshake`
    - "menilah" is not a word; en-US is "The server rejected the handshake".
- `pageInfo_WeakCipher` — `security/manager/chrome/pippki/pippki.properties` — Typo "leman".
    - Current: `menggunakan enkripsi leman`
    - Source: `Your connection to this website uses weak encryption and is not private. Other people can view your information or modify the website’s behavior.`
    - Suggest: `menggunakan enkripsi lemah`
    - Misspelling of "lemah" in a user-facing security warning.
- `pippki-pw-empty-warning` — `security/manager/security/pippki/pippki.ftl` — Duplicated auxiliary: "akan tidak akan dilindungi".
    - Current: `Sandi dan kunci pribadi yang Anda simpan akan tidak akan dilindungi.`
    - Source: `Your stored passwords and private keys will not be protected.`
    - Suggest: `Sandi dan kunci pribadi yang Anda simpan tidak akan dilindungi.`
    - Ungrammatical duplication of "akan".
- `profileMissing` — `toolkit/chrome/mozapps/profile/profileSelection.properties` — The English word "Profile" is left in an otherwise Indonesian sentence.
    - Current: `Profile %S Anda tidak dapat dimuat.`
    - Source: `Your %S profile cannot be loaded. It may be missing or inaccessible.`
    - Suggest: `Profil %S Anda tidak dapat dimuat.`
    - Every other string in the file uses "Profil" (e.g. profileMissingTitle = Profil Hilang).
- `about-glean-about-data-list-item-dictionary` — `toolkit/toolkit/about/aboutGlean.ftl` — Link text renders as "DictionaryGlean" — no space and reversed order.
    - Current: `<a data-l10n-name="glean-dictionary-link">Dictionary{ -glean-brand-name }</a>`
    - Source: `To browse the list of data collected by { -glean-brand-name } per application, please consult the <a data-l10n-name="glean-dictionary-link">{ -glean-brand-name } Dictionary</a>.`
    - Suggest: `<a data-l10n-name="glean-dictionary-link">Kamus { -glean-brand-name }</a>`
    - The term reference expands immediately after "Dictionary" with no separator, producing the run-together string "DictionaryGlean"; the parallel string about-glean-about-data-explanation renders it as "{ -glean-brand-name } Kamus".
- `about-reader-custom-colors-background2` — `toolkit/toolkit/about/aboutReader.ftl` — Stray colon added to a color-picker label.
    - Current: `.label = Latar Belakang:`
    - Source: `label: Background title: Edit color`
    - Suggest: `.label = Latar Belakang`
    - None of the sibling labels in this group (Teks, Tautan yang dikunjungi, …) carry a colon, and the en-US source has none.
- `intl-title` — `toolkit/toolkit/about/aboutSupport.ftl` — "Internationalization" rendered with the adjective "Internasional".
    - Current: `intl-title = Pelokalan dan Internasional`
    - Source: `Internationalization & Localization`
    - Suggest: `intl-title = Internasionalisasi dan Pelokalan`
    - The heading pairs two process nouns; "Internasional" is an adjective and does not name the counterpart of "Pelokalan".
- `contentanalysis-slow-agent-dialog-body-file-and-more` — `toolkit/toolkit/contentanalysis/contentanalysis.ftl` — "meemrlukan" has transposed letters.
    - Current: `Proses ini mungkin meemrlukan waktu.`
    - Source: `{$count ->} [one] { $agent } is reviewing “{ $filename }” and { $count } additional item against your organization’s data policies. This may take a moment. [other] { $agent } is reviewing “{ $filename }” and { $count }…`
    - Suggest: `Proses ini mungkin memerlukan waktu.`
    - All the sibling contentanalysis-slow-agent-dialog-body-* strings spell it "memerlukan".
- `autofill-use-payment-method-os-prompt-macos` — `toolkit/toolkit/formautofill/formAutofill.ftl` — "mengunakan" is missing a g.
    - Current: `mengunakan informasi metode pembayaran yang tersimpan`
    - Source: `use stored payment method information`
    - Suggest: `menggunakan informasi metode pembayaran yang tersimpan`
    - The parallel strings autofill-use-payment-method-os-prompt-windows/-other in the same file correctly spell "menggunakan".
- `videocontrols-error-src-not-supported` — `toolkit/toolkit/global/videocontrols.ftl` — "dudukung" is a misspelling of "didukung".
    - Current: `Format atau jenis MIME video tidak dudukung.`
    - Source: `Video format or MIME type is not supported.`
    - Suggest: `Format atau jenis MIME video tidak didukung.`
    - The next string in the same file correctly uses "didukung".
- _…and 6 more; see `state/` for the full list._

### E. Typography, punctuation & spacing

- `aiwindow-feedback-disclaimer` — `browser/browser/aiWindow.ftl` — Double space between "Anda" and "tetap pribadi".
    - Current: `Obrolan lain Anda  tetap pribadi.`
    - Source: `Submitting shares your feedback and this chat to help { -brand-shorter-name } improve { -smart-window-brand-name }. Your other chats stay private. <a data-l10n-name="learn-more">Learn more</a>`
    - Suggest: `Obrolan lain Anda tetap pribadi.`
    - Extra space inside the user-visible sentence; en-US has single spacing.
- `smartwindow-disclaimer` — `browser/browser/aiWindow.ftl` — Final period from the source sentence is missing.
    - Current: `AI bisa membuat kesalahan`
    - Source: `AI can make mistakes.`
    - Suggest: `AI bisa membuat kesalahan.`
    - en-US "AI can make mistakes." ends with a period; the translation drops the sentence-final punctuation.
- `appmenu-clear-history` — `browser/browser/appmenu.ftl` — The ellipsis that shows a dialog will open is missing.
    - Current: `Bersihkan Riwayat Terakhir`
    - Source: `label: Clear Recent History…`
    - Suggest: `Bersihkan Riwayat Terakhir…`
    - The en-US label ends with "…" because the item opens a dialog, and the locale uses the ellipsis character elsewhere.
- `toolbar-button-history` — `browser/browser/browser.ftl` — There is no space before the parenthesised shortcut.
    - Current: `Anda({ $shortcut })`
    - Source: `label: History tooltiptext: Show your history ({ $shortcut })`
    - Suggest: `Anda ({ $shortcut })`
    - The source has a space before the parenthesis, and every other tooltip in the batch keeps it.
- `desktop-to-mobile-subtitle` — `browser/browser/newtab/onboarding.ftl` — The quoted button name does not match the actual translated button label.
    - Current: `pilih “Sinkronkan ke seluler”`
    - Source: `Scan the QR code to download { -brand-product-name } for mobile. Once installed, select “Sync to mobile” to access your passwords, bookmarks, and more on the go.`
    - Suggest: `pilih “Sinkronkan ke ponsel”`
    - The quoted string refers to sync-to-mobile-button-label, which is translated as “Sinkronkan ke ponsel”; users are told to look for a control that does not exist under that name.
- `permissions-exceptions-https-only-window2` — `browser/browser/preferences/permissions.ftl` — "HTTPS-Only Mode" left in English in the title while the dialog body translates it
    - Current: `Pengecualian - Mode HTTPS-Only`
    - Source: `style: { permissions-window2.style } title: Exceptions - HTTPS-Only Mode`
    - Suggest: `Pengecualian - Mode Hanya HTTPS`
    - The two description strings in the same dialog use "Mode HTTPS-Saja", and preferences.ftl consistently uses "Mode Hanya HTTPS" (httpsonly-header and all httpsonly-radio-* strings). Leaving "HTTPS-Only" untranslated in the window title of the same surface is inconsistent.
- `preonboarding-subtitle` — `browser/browser/preonboarding.ftl` — "Terms of Use" is rendered "Persyaratan Penggunaan" while the buttons on the very same screen say "Ketentuan Penggunaan".
    - Current: `Persyaratan Penggunaan`
    - Source: `By continuing, you agree to the { -brand-product-name } Terms of Use and our Privacy Notice. To help improve the browser, { -brand-product-name } sends diagnostic and interaction data to { -vendor-short-name }.`
    - Suggest: `Ketentuan Penggunaan`
    - termsofuse.ftl and the other preonboarding strings consistently use "Ketentuan Penggunaan" for the same legal document.
- `preonboarding-terms-of-use-header-button-title-b` — `browser/browser/preonboarding.ftl` — A third rendering of "Terms of Use" ("Syarat Penggunaan") on the same screen.
    - Current: `Syarat Penggunaan`
    - Source: `{ -brand-product-name } Terms of Use`
    - Suggest: `Ketentuan Penggunaan`
    - The B-variant button sits in the same surface as preonboarding-terms-of-use-header-button-title ("Ketentuan Penggunaan").
- `bar-tooltip-fingerprinter` — `browser/browser/protections.ftl` — The graph tooltip names the fingerprint ("Sidik Jari") rather than the fingerprinters, and differs from "Pelacak Sidik" used for the same category in the same dashboard.
    - Current: `Sidik Jari`
    - Source: `aria-label: {$count ->} [one] { $count } fingerprinter ({ $percentage }%) [other] { $count } fingerprinters ({ $percentage }%) title: Fingerprinters`
    - Suggest: `Pelacak Sidik Jari`
    - fingerprinter-tab-title in the same file uses "Pelacak Sidik"; "Sidik Jari" alone denotes the fingerprint, not the actor being counted.
- `protections-panel-content-blocking-tracking-protection` — `browser/browser/protectionsPanel.ftl` — "Tracking Content" is inverted to "content tracking", conflicting with the same term elsewhere in the protections UI.
    - Current: `Pelacakan Konten`
    - Source: `Tracking Content`
    - Suggest: `Konten Pelacakan`
    - protections.ftl tracker-tab-title and siteProtections.ftl use "Konten Pelacak(an)" for the same category; "Pelacakan Konten" reverses head and modifier.
- `sidebar-context-menu-customize-sidebar` — `browser/browser/sidebar.ftl` — "Sidebar" is "Bilah Sisi" here but "Bilah Samping" in the adjacent item of the same context menu.
    - Current: `Ubahsuai Bilah Sisi`
    - Source: `label: Customize Sidebar`
    - Suggest: `Ubahsuai Bilah Samping`
    - sidebar-context-menu-hide-sidebar, sidebarMenu.ftl and menubar.ftl all use "Bilah Samping"; the two terms alternate inside one menu.
- `sidebar-menu-open-ai-chatbot-tooltip-generic` — `browser/browser/sidebar.ftl` — "AI chatbot" is left as "chatbot AI" in the tooltips while the matching menu labels translate it as "Bot obrolan AI".
    - Current: `Buka chatbot AI`
    - Source: `Open AI chatbot ({ $shortcut })`
    - Suggest: `Buka bot obrolan AI`
    - sidebar-menu-genai-chat-label and menu-view-genai-chat in the same file use "Bot obrolan AI" for the identical item.
- `unpin-tab` — `browser/browser/tabContextMenu.ftl` — "Unpin Tab" uses a different metaphor ("Tab Permanen") than the neighbouring pin/unpin items.
    - Current: `Copot dari Tab Permanen`
    - Source: `accesskey: p label: Unpin Tab`
    - Suggest: `Lepas Sematan Tab`
    - pin-tab is "Sematkan Tab" and unpin-selected-tabs is "Lepas Sematan Tab" in the same menu.
- `tabbrowser-context-mute-selected-tabs` — `browser/browser/tabbrowser.ftl` — Mute/unmute use different verbs in the same context menu ("Senyapkan/Bunyikan" vs "Bisukan/Suarakan").
    - Current: `Senyapkan Tab`
    - Source: `accesskey: M label: Mute Tabs`
    - Suggest: `Bisukan Tab`
    - tabbrowser-context-mute-tab (shown in the same menu, and required by comment to share the access key) uses "Bisukan Tab".
- `history-panelmenu.tooltiptext2` — `browser/chrome/browser/customizableui/customizableWidgets.properties` — Missing space before the shortcut parenthesis.
    - Current: `Tampilkan riwayat Anda(%S)`
    - Source: `Show your history (%S)`
    - Suggest: `Tampilkan riwayat Anda (%S)`
    - Every other shortcut tooltip in this file and in browser.properties places a space before "(%S)".
- `dialogTitleEdit` — `browser/chrome/browser/places/bookmarkProperties.properties` — Straight ASCII quotes used where en-US and every other quoted string in this file use curly quotes.
    - Current: `Properti untuk "%S"`
    - Source: `Properties for “%S”`
    - Suggest: `Properti untuk “%S”`
    - dialogTitleEditBookmark in the same file uses “%S”; en-US uses curly quotes throughout.
- `webconsole-commands-blocked-url` — `devtools/shared/webconsole-commands.ftl` — Straight double quotes used around the URL instead of the locale's curly double quotes.
    - Current: `"{ $url }"`
    - Source: `Requests to URL containing “{ $url }” are now blocked`
    - Suggest: `“{ $url }”`
    - Locale convention is curly double quotes (and en-US uses them); the sibling unblocked-url string uses “ ”.
- `webconsole-selfxss-message` — `devtools/shared/webconsole.ftl` — Straight quotes are used around the text to type; the source and the locale convention use curly quotes.
    - Current: `'{ $okString }'`
    - Source: `Scam Warning: Take care when pasting things you don’t understand. This could allow attackers to steal your identity or take control of your computer. Please type ‘{ $okString }’ below (no need to press enter) to allow p…`
    - Suggest: `‘{ $okString }’`
    - The en-US uses ‘…’ and the locale's convention is typographic quotes.
- `dom-manifest-image-repeated-purposes` — `dom/dom/manifest.ftl` — The colon before the list of repeated purposes is missing.
    - Current: `tujuan yang berulang { $purposes }`
    - Source: `{ $memberName } item at index { $index } includes repeated purpose(s): { $purposes }.`
    - Suggest: `tujuan yang berulang: { $purposes }`
    - en-US has 'repeated purpose(s): { $purposes }'. Without the colon, the list runs straight into the sentence.
- `download-cert-trust-header` — `security/manager/security/pippki/pippki.ftl` — Straight double quotes are used where the house style uses curly quotes.
    - Current: `"{ $caName }"`
    - Source: `Do you want to trust “{ $caName }” for the following purposes?`
    - Suggest: `“{ $caName }”`
    - The source uses curly quotes, and the locale convention is curly-double.
- `about-networking-http-clear-cache-button` — `toolkit/toolkit/about/aboutNetworking.ftl` — "Cache" rendered "Singgahan" here but "Tembolok" in the adjacent DNS button.
    - Current: `about-networking-http-clear-cache-button = Bersihkan Singgahan HTTP`
    - Source: `Clear HTTP Cache`
    - Suggest: `about-networking-http-clear-cache-button = Bersihkan Tembolok HTTP`
    - "Singgahan" occurs exactly once in the whole locale tree, while "Tembolok" is the established term (used in the very next line, about-networking-dns-clear-cache-button, and throughout aboutSupport/url-classifier).
- `text-copied` — `toolkit/toolkit/about/aboutSupport.ftl` — "clipboard" left in English where the same page uses "papan klip".
    - Current: `text-copied = Teks telah disalin ke clipboard`
    - Source: `Text copied to clipboard`
    - Suggest: `text-copied = Teks telah disalin ke papan klip`
    - The adjacent raw-data-copied string and the copy buttons in the same file all use "papan klip".
- `webext-uninstall-confirmation-message` — `toolkit/toolkit/global/extensions.ftl` — Straight double quotes are used where the locale convention and the source use curly quotes.
    - Current: `"{ $extension }"`
    - Source: `The extension “{ $extension }” is requesting to be uninstalled. What would you like to do?`
    - Suggest: `“{ $extension }”`
    - The locale's inferred quote style is curly double quotes, and the en-US source uses “ ”.
- `findbar-entire-word` — `toolkit/toolkit/main-window/findbar.ftl` — "Whole Words" is labelled "Seluruh Teks" while its own status string says "seluruh kata".
    - Current: `Seluruh Teks`
    - Source: `accesskey: W label: Whole Words tooltiptext: Search whole words only`
    - Suggest: `Seluruh Kata`
    - findbar-entire-word-status in the same file reads "(Hanya seluruh kata)"; the label and the status text of the same toggle contradict each other, and the label version is the wrong one.

---

## 4. Appendix

### Dismissed by hand (0)

_Nothing dismissed._

_One line each in `locales/id/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (0)

_Nothing closed by the fixer._

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/id/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (2)

- `bookmarks-toolbar` — `browser/browser/browser.ftl` — raised by `accesskey`, withdrawn 2026-09-03
- `styleeditor-visibility-toggle` — `devtools/client/styleeditor.ftl` — raised by `accesskey`, withdrawn 2026-09-03

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (4)

- `policy-OverridePostUpdatePage` — `browser/browser/policies/policies-descriptions.ftl` — fixed 2026-11-23
- `UseOfReleaseEventsWarning` — `dom/chrome/dom/dom.properties` — fixed 2026-11-08
- `appmenu-search-history` — `browser/browser/appmenu.ftl` — fixed 2026-10-19
- `genai-settings-chat-gemini-links` — `browser/browser/genai.ftl` — fixed 2026-09-01
