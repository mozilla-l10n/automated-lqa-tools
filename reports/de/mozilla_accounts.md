# Mozilla accounts l10n QA — de

| | |
|---|---|
| **Generated** | 2026-12-21 |
| **Locale tree** | `https://github.com/mozilla/fxa-content-server-l10n` @ `27d4dfb55b9f` |
| **en-US reference** | `https://github.com/mozilla/fxa-content-server-l10n` @ `27d4dfb55b9f` |
| **Previous run** | 2026-12-14 @ `cd1b21b12f74` |
| **Mode** | incremental |
| **Strings reviewed this run** | 97 of 2,351 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for de: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (1)

- `passkey-row-max-limit-banner` — `settings.ftl` — The [other] variant says "einen Passkeys", where the singular accusative "einen Passkey" is required.
    - Current: `Löschen Sie einen Passkeys, um einen neuen zu erstellen.`
    - Source: `{$count ->} [other] You’ve used all { $count } passkeys. Delete a passkey to create a new one.`
    - Suggest: `Löschen Sie einen Passkey, um einen neuen zu erstellen.`
    - The en-US says "Delete a passkey", which is singular. In German, the article "einen" has to go with the singular noun "Passkey", and the [one] variant already has it right. The [other] variant is the one users actually see, since the default limit is 10, and it is ungrammatical.

### ✅ Fixed since the last run (4)

- `free-trial-start-message-halfyearly` — `payments-next.ftl` — `free-trial-start-message-halfyearly` drops ['firstPrice'], which en-US passes
    - Current: `Heute ist keine Zahlung erforderlich. Nach dem Ende der kostenlosen Testversion am { $endDate } werden Ihnen { $amount } pro 6 Monate berechnet.`
    - Source: `No payment required today. You will be charged { $firstPrice }/6 months after the free trial ends on { $endDate }.`
    - The string renders, but the value en-US shows the user -- a count, a name, a size -- never appears.
- `free-trial-start-message-halfyearly` — `payments-next.ftl` — `free-trial-start-message-halfyearly` references ['amount'], which en-US does not pass
    - Current: `Heute ist keine Zahlung erforderlich. Nach dem Ende der kostenlosen Testversion am { $endDate } werden Ihnen { $amount } pro 6 Monate berechnet.`
    - Source: `No payment required today. You will be charged { $firstPrice }/6 months after the free trial ends on { $endDate }.`
    - A variable the code does not pass renders as an empty string, so the sentence loses the value it was built around.
- `free-trial-start-message-yearly` — `payments-next.ftl` — `free-trial-start-message-yearly` references ['amount'], which en-US does not pass
    - Current: `Heute ist keine Zahlung erforderlich. Nach dem Ende der kostenlosen Testversion am { $endDate } werden Ihnen { $amount } pro Jahr berechnet.`
    - Source: `No payment required today. You will be charged { $firstPrice }/year after the free trial ends on { $endDate }.`
    - A variable the code does not pass renders as an empty string, so the sentence loses the value it was built around.
- `free-trial-start-message-yearly` — `payments-next.ftl` — `free-trial-start-message-yearly` drops ['firstPrice'], which en-US passes
    - Current: `Heute ist keine Zahlung erforderlich. Nach dem Ende der kostenlosen Testversion am { $endDate } werden Ihnen { $amount } pro Jahr berechnet.`
    - Source: `No payment required today. You will be charged { $firstPrice }/year after the free trial ends on { $endDate }.`
    - The string renders, but the value en-US shows the user -- a count, a name, a size -- never appears.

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
| quotes | `german-double` 6 | **german-double** |
| apostrophe | `typographic` 1, `straight` 1 | _mixed_ |
| ellipsis | `char` 16 | **char** |
| dash | `en` 16 | **en** |
| register | `formal` 1608 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (3)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 2 |
| 3 | Degraded language (grammar, spelling, terminology) | 1 |
| 4 | Cosmetic (typography, spacing) | 0 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

- `free-trial-content-charge-info-with-tax-day` — `payments-next.ftl` — The date is attached to the daily charge instead of to the end of the trial.
    - Current: `Nach dem Ende der kostenlosen Testversion werden Ihnen { $amount } + { $tax } Steuern pro Tag am { $date } in Rechnung gestellt.`
    - Source: `You will be charged { $amount } + { $tax } tax per day after the free trial ends on { $date }.`
    - Suggest: `Nach dem Ende der kostenlosen Testversion am { $date } werden Ihnen { $amount } + { $tax } Steuern pro Tag in Rechnung gestellt.`
    - In the source, { $date } is when the trial ends. The German says the daily charge happens on that date.
- `next-charge-with-discount-and-tax-card` — `payments-next.ftl` — The sentence is garbled: it says the card ends in the last four digits on the date.
    - Current: `auf die Karte, die auf { $last4 } auf { $currentPeriodEnd } endet.`
    - Source: `You will save { $discountPercent }% on your next charge of { $nextInvoiceTotal } + { $taxDue } tax to the card ending in { $last4 } on { $currentPeriodEnd }.`
    - Suggest: `auf die Karte, die auf { $last4 } endet, am { $currentPeriodEnd }.`
    - The source means the charge goes to the card ending in last4 and happens on the date. The German ties the date to the card number.

### C. Grammar, agreement & spelling

- `passkey-row-max-limit-banner` — `settings.ftl` — The [other] variant says "einen Passkeys", where the singular accusative "einen Passkey" is required.
    - Current: `Löschen Sie einen Passkeys, um einen neuen zu erstellen.`
    - Source: `{$count ->} [other] You’ve used all { $count } passkeys. Delete a passkey to create a new one.`
    - Suggest: `Löschen Sie einen Passkey, um einen neuen zu erstellen.`
    - The en-US says "Delete a passkey", which is singular. In German, the article "einen" has to go with the singular noun "Passkey", and the [one] variant already has it right. The [other] variant is the one users actually see, since the default limit is 10, and it is ungrammatical.

### D. Terminology, register & consistency

_Nothing in this category._

### E. Typography, punctuation & spacing

_Nothing in this category._

---

## 4. Appendix

### Dismissed by hand (1)

- `churn-cancel-flow-success-message` — `payments-next.ftl` — pontoon-rejected (2026-12-08): rejected in Pontoon without comment; reason unclear

_One line each in `locales/de/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (0)

_Nothing closed by the fixer._

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/de/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (89)

- `free-trial-start-message-halfyearly` — `payments-next.ftl` — fixed 2026-12-21
- `free-trial-start-message-halfyearly` — `payments-next.ftl` — fixed 2026-12-21
- `free-trial-start-message-yearly` — `payments-next.ftl` — fixed 2026-12-21
- `free-trial-start-message-yearly` — `payments-next.ftl` — fixed 2026-12-21
- `freeTrialEndingReminder-content-auto-charge` — `auth.ftl` — fixed 2026-12-14
- `freeTrialEndingReminder-content-cancel-link-plaintext` — `auth.ftl` — fixed 2026-12-14
- `subscription-charges-credit-applied-plaintext` — `auth.ftl` — fixed 2026-12-14
- `subscriptionAccountReminderFirst-content-info-3` — `auth.ftl` — fixed 2026-12-14
- `subscriptionAccountReminderSecond-content-info-3` — `auth.ftl` — fixed 2026-12-14
- `subscriptionEndingReminder-content-line2-plaintext-v2` — `auth.ftl` — fixed 2026-12-14
- `subscriptionEndingReminder-content-line2-v2` — `auth.ftl` — fixed 2026-12-14
- `subscriptionReactivation-content` — `auth.ftl` — fixed 2026-12-14
- `subscriptionUpgrade-content-old-price-default-tax` — `auth.ftl` — fixed 2026-12-14
- `subscriptionUpgrade-content-old-price-halfyear-tax` — `auth.ftl` — fixed 2026-12-14
- `subscriptionUpgrade-content-old-price-month-tax` — `auth.ftl` — fixed 2026-12-14
- `subscriptionUpgrade-content-old-price-week-tax` — `auth.ftl` — fixed 2026-12-14
- `subscriptionUpgrade-content-old-price-year-tax` — `auth.ftl` — fixed 2026-12-14
- `automated-email-reset-pwd-two-factor` — `emails.ftl` — fixed 2026-12-14
- `codes-reminder-title-one` — `emails.ftl` — fixed 2026-12-14
- `lowRecoveryCodes-subject-2` — `emails.ftl` — fixed 2026-12-14
- `lowRecoveryCodes-subject-2` — `emails.ftl` — fixed 2026-12-14
- `lowRecoveryCodes-subject-2` — `emails.ftl` — fixed 2026-12-14
- `postAddPasskey-sync-note` — `emails.ftl` — fixed 2026-12-14
- `postChangeTwoStepAuthentication-use-new-account` — `emails.ftl` — fixed 2026-12-14
- `postNewRecoveryCodes-title-2` — `emails.ftl` — fixed 2026-12-14
- `already-canceling-title` — `payments-next.ftl` — fixed 2026-12-14
- `cancel-subscription-button-cancel-subscription` — `payments-next.ftl` — fixed 2026-12-14
- `checkbox-confirm-free-trial-with-legal-links` — `payments-next.ftl` — fixed 2026-12-14
- `churn-stay-subscribed-button-stay-subscribed-and-save` — `payments-next.ftl` — fixed 2026-12-14
- `free-trial-content-charge-info-no-tax-halfyear` — `payments-next.ftl` — fixed 2026-12-14
- `free-trial-content-charge-info-no-tax-month` — `payments-next.ftl` — fixed 2026-12-14
- `free-trial-content-charge-info-no-tax-year` — `payments-next.ftl` — fixed 2026-12-14
- `free-trial-content-charge-info-with-tax-year` — `payments-next.ftl` — fixed 2026-12-14
- `free-trial-first-charge-message-weekly` — `payments-next.ftl` — fixed 2026-12-14
- `free-trial-first-charge-message-yearly` — `payments-next.ftl` — fixed 2026-12-14
- `free-trial-start-message-halfyearly` — `payments-next.ftl` — fixed 2026-12-14
- `free-trial-start-message-monthly` — `payments-next.ftl` — fixed 2026-12-14
- `free-trial-start-message-yearly` — `payments-next.ftl` — fixed 2026-12-14
- `free-trial-success-title` — `payments-next.ftl` — fixed 2026-12-14
- `interstitial-offer-button-keep-current-interval-weekly` — `payments-next.ftl` — fixed 2026-12-14
