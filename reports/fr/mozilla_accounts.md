# Mozilla accounts l10n QA — fr

| | |
|---|---|
| **Generated** | 2026-12-28 |
| **Locale tree** | `https://github.com/mozilla/fxa-content-server-l10n` @ `5623319ed391` |
| **en-US reference** | `https://github.com/mozilla/fxa-content-server-l10n` @ `5623319ed391` |
| **Previous run** | 2026-12-22 @ `5fec1622fdf1` |
| **Mode** | incremental |
| **Strings reviewed this run** | 1 of 2,351 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for fr: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (0)

_No new findings._

### ✅ Fixed since the last run (1)

- `subscription-management-explore-relay-description` — `payments-next.ftl` — The verb after "pour" should be the infinitive "garder", not "garde".
    - Current: `pour garde le contrôle`
    - Source: `Protect your real email address to help control your inbox.`
    - Suggest: `pour garder le contrôle`
    - After the preposition "pour" French requires an infinitive; "garde" is a misspelling of "garder".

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
| Files | 6 |
| Strings | 2,351 |
| Missing strings | 0 |
| Obsolete strings | 0 |
| Files absent from the locale | 0 |
| Files with no en-US counterpart | 0 |
| Fluent / properties syntax errors | 0 |
| Reference files that did not parse | 0 |
| Variable & placeholder mismatches | 0 |
| Term parameter mismatches | 0 |
| Plural variants (dead or missing forms) | 0 |
| Text quoting a UI label that no longer matches | 0 |
| Markup & `data-l10n-name` defects | 0 |
| Typography deviations from this locale's own norm | 0 |

### Completeness

The locale is complete against the en-US source.

### Conventions detected in this locale

Counted over the whole tree. Checks flag deviations from the locale's **own** majority, so a convention that reads _mixed_ produces no findings at all.

| Convention | Counts | Inferred |
|---|---|---|
| quotes | `guillemet` 5 | **guillemet** |
| apostrophe | `typographic` 821 | **typographic** |
| ellipsis | `char` 15 | **char** |
| dash | `em` 5, `en` 1 | **em** |
| nbsp | `total` 378, `before-punctuation` 288 | _mixed_ |
| register | `formal` 1385 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

### Proposed conventions — not applied (1)

Recurring reasons in this locale's tool-written dismissals. Nothing here reaches the reviewer until a person adds it to `mozilla_accounts/locales/fr/conventions.md`; an inferred reason is a model's guess at why a Pontoon reviewer said no.

- Accesskey strings (IDs or attributes holding only the access-key letter, e.g. main-context-menu-bookmark-link-3 = "M", markup-context-menu-paste-inner-html = "i", text-action-copy-clean-link-to-highlight-2 = "C") contain no label text. Do not raise findings about the wording of the related label (e.g. "this page", "inner HTML") on such a string. A suggestion that only repeats the same letter fixes nothing. Raise wording issues on the label string itself. On the accesskey string, flag only a problem with the letter itself.
    _Behind it: 4 dismissals, 4 of them rejected in Pontoon._

    - `main-context-menu-bookmark-link-3` (firefox) — _rejected, reason inferred_: The suggestion is identical to the original accesskey “M”, so it fixes nothing, and the finding is about the label’s wording (“this page”), which this accesskey-only string doesn’t contain.
    - `markup-context-menu-paste-inner-html` (firefox) — _rejected, reason inferred_: The suggestion is the same as the original accesskey "i", so it changed nothing; the finding is about the label wording, which isn't in this string.
    - `markup-context-menu-paste-outer-html` (firefox) — _rejected, reason inferred_: The suggestion is the same as the original accesskey "e", so it changed nothing; the finding is about the label wording, which isn't in this string.
    - `text-action-copy-clean-link-to-highlight-2` (firefox) — _rejected, reason inferred_: The suggestion was the same as the original ("C"), so it changed nothing; the finding is about the wording of the label, not this accesskey value.

---

## 3. Open findings (3)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 1 |
| 3 | Degraded language (grammar, spelling, terminology) | 2 |
| 4 | Cosmetic (typography, spacing) | 0 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

- `password-reset-warning-signed-in-device-description` — `settings.ftl` — "sur cet appareil" reads as "this device", while the source means the other, still-signed-in device.
    - Current: `connectez-vous sur cet appareil`
    - Source: `Your browser data may be available. Reset your password, then sign in on that device to restore and sync your data.`
    - Suggest: `connectez-vous sur cet autre appareil`
    - The source says "sign in on that device", meaning the other device where the user is still signed in. The same surface uses "cet appareil" for "this device" (password-reset-warning-new-device-description), so a user could sign in on the wrong device.

### C. Grammar, agreement & spelling

- `auth-error-226-2` — `settings.ftl` — The pronouns "un" and "un autre" should be feminine to agree with "clé d'accès".
    - Current: `Supprimez-en un pour en créer un autre`
    - Source: `Passkey limit reached. Delete one to create another.`
    - Suggest: `Supprimez-en une pour en créer une autre`
    - "Clé d'accès" is feminine, and the developer comment confirms that "one" refers to one of the user's passkeys, so the pronouns must be "une" / "une autre".
- `password-reset-warning-signed-in-device-description` — `settings.ftl` — Redundant double modal "peuvent peut-être être" makes the sentence ungrammatical-sounding.
    - Current: `peuvent peut-être être récupérées`
    - Source: `Your browser data may be available. Reset your password, then sign in on that device to restore and sync your data.`
    - Suggest: `sont peut-être récupérables`
    - "pouvoir" and "peut-être" both express possibility; stacking them is a clear stylistic/grammatical error for en-US "may be available".

### D. Terminology, register & consistency

_Nothing in this category._

### E. Typography, punctuation & spacing

_Nothing in this category._

---

## 4. Appendix

### Dismissed by hand (0)

_Nothing dismissed._

_One line each in `locales/fr/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (0)

_Nothing closed by the fixer._

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/fr/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (25)

- `subscription-management-explore-relay-description` — `payments-next.ftl` — fixed 2026-12-28
- `subscriptionReactivation-content` — `auth.ftl` — fixed 2026-12-14
- `subscriptionUpgrade-title` — `auth.ftl` — fixed 2026-12-14
- `-brand-link` — `branding.ftl` — fixed 2026-12-14
- `passwordReset-subject-2` — `emails.ftl` — fixed 2026-12-14
- `passwordReset-title-2` — `emails.ftl` — fixed 2026-12-14
- `passwordResetAccountRecovery-title-3` — `emails.ftl` — fixed 2026-12-14
- `passwordResetWithRecoveryKeyPrompt-subject` — `emails.ftl` — fixed 2026-12-14
- `passwordResetWithRecoveryKeyPrompt-title` — `emails.ftl` — fixed 2026-12-14
- `postAddRecoveryPhone-enabled-device` — `emails.ftl` — fixed 2026-12-14
- `postNewRecoveryCodes-description-2` — `emails.ftl` — fixed 2026-12-14
- `intent-card-error` — `payments-next.ftl` — fixed 2026-12-14
- `manage-payment-method-intent-error-card-declined` — `payments-next.ftl` — fixed 2026-12-14
- `next-coupon-error-cannot-redeem` — `payments-next.ftl` — fixed 2026-12-14
- `next-coupon-success-repeating` — `payments-next.ftl` — fixed 2026-12-14
- `stay-subscribed-next-charge-with-tax` — `payments-next.ftl` — fixed 2026-12-14
- `checkmark-icon-aria-label` — `settings.ftl` — fixed 2026-12-14
- `dc-synced-data-content` — `settings.ftl` — fixed 2026-12-14
- `delete-sync-data-unknown-device` — `settings.ftl` — fixed 2026-12-14
- `flow-recovery-key-hint-char-limit-error` — `settings.ftl` — fixed 2026-12-14
- `locale-toggle-browser-default` — `settings.ftl` — fixed 2026-12-14
- `passkey-registration-error-invalid-state` — `settings.ftl` — fixed 2026-12-14
- `recent-activity-account-recovery-phone-reset-password-complete` — `settings.ftl` — fixed 2026-12-14
- `reset-password-complete-banner-heading` — `settings.ftl` — fixed 2026-12-14
- `tfa-row-disable-modal-explain-1` — `settings.ftl` — fixed 2026-12-14
