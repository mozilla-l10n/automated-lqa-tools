# Mozilla accounts l10n QA — de

| | |
|---|---|
| **Generated** | 2026-12-08 |
| **Locale tree** | `https://github.com/mozilla/fxa-content-server-l10n` @ `654b5b5ba098` |
| **en-US reference** | `https://github.com/mozilla/fxa-content-server-l10n` @ `654b5b5ba098` |
| **Previous run** | _none — this is the baseline_ @ `—` |
| **Mode** | baseline |
| **Strings reviewed this run** | 2,341 of 2,341 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for de: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (88)

- `freeTrialEndingReminder-content-auto-charge` — `auth.ftl` — The date is introduced with the wrong preposition, "auf" instead of "am".
    - Current: `auf <strong>{ $serviceLastActiveDateOnly }</strong>`
    - Source: `Unless you cancel before then, your subscription will automatically begin and we’ll charge <strong>{ $invoiceTotal }</strong> to the payment method on your account on <strong>{ $serviceLastActiveDateOnly }</strong>.`
    - Suggest: `am <strong>{ $serviceLastActiveDateOnly }</strong>`
    - A charge on a specific date needs "am" + date in German. The plaintext variant of the same string correctly uses "am".
- `freeTrialEndingReminder-content-cancel-link-plaintext` — `auth.ftl` — The pronoun "Sie" is duplicated.
    - Current: `kündigen Sie Ihr Abonnement Sie vor dem`
    - Source: `To avoid being charged, cancel before { $serviceLastActiveDateOnly }:`
    - Suggest: `kündigen Sie Ihr Abonnement vor dem`
    - The second "Sie" is ungrammatical and looks like a leftover from editing. The HTML variant of the same string reads correctly.
- `subscription-charges-credit-applied-plaintext` — `auth.ftl` — The label starts with a lowercase noun phrase, unlike the other plaintext labels and German capitalization rules.
    - Current: `genutztes Guthaben:`
    - Source: `Credit applied: { $creditApplied }`
    - Suggest: `Genutztes Guthaben:`
    - This is the first word of the line and a label. In German it must be capitalized, consistent with 'Gezahlter Betrag:' and 'Listenpreis:'.
- `subscriptionAccountReminderFirst-content-info-3` — `auth.ftl` — 'We hope you'll finish setting up' was rendered as 'we hope you have finished', which contradicts the reminder's purpose.
    - Current: `Wir hoffen, dass Sie die Einrichtung Ihres Kontos abgeschlossen haben`
    - Source: `A few days ago you created a { -product-mozilla-account } but never confirmed it. We hope you’ll finish setting up your account, so you can use your new subscription.`
    - Suggest: `Wir hoffen, dass Sie die Einrichtung Ihres Kontos abschließen`
    - The en-US encourages the user to complete a setup they have not yet done. The German perfect tense says they have already completed it, which conflicts with the preceding sentence ('never confirmed it').
- `subscriptionAccountReminderSecond-content-info-3` — `auth.ftl` — The German says the user has already finished setting up the account, but the English says Mozilla hopes they will finish it.
    - Current: `Wir hoffen, dass Sie die Einrichtung Ihres Kontos abgeschlossen haben`
    - Source: `A few days ago you created a { -product-mozilla-account } but never confirmed it. We hope you’ll finish setting up your account, so you can use your new subscription.`
    - Suggest: `Wir hoffen, dass Sie die Einrichtung Ihres Kontos abschließen`
    - en-US says 'We hope you’ll finish setting up your account'. The German perfect tense says the setup is already done, which contradicts 'never confirmed' in the same sentence and hides the action the user still needs to take.
- `subscriptionEndingReminder-content-line2-plaintext-v2` — `auth.ftl` — 'Abonnement' is misspelled as 'Abonnenent'.
    - Current: `Abonnenent`
    - Source: `If you’d like to continue using { $productName }, you can stay subscribed in Subscription Management before { $serviceLastActiveDateOnly }. If you need assistance, contact our Support Team.`
    - Suggest: `Abonnement`
    - This is a spelling error; the correct word is 'Abonnement'.
- `subscriptionEndingReminder-content-line2-v2` — `auth.ftl` — There is a stray space before the period after 'verlängern'.
    - Current: `verlängern .`
    - Source: `If you’d like to continue using { $productName }, you can stay subscribed in <a data-l10n-name="subscriptionEndingReminder-subscription-management">Subscription Management</a> before <strong>{ $serviceLastActiveDateOnly…`
    - Suggest: `verlängern.`
    - German typography does not put a space before a period.
- `subscriptionReactivation-content` — `auth.ftl` — The polite pronoun is written in lowercase ("sie"), so it reads as "they" instead of the formal "you".
    - Current: `es sei denn, sie stornieren es vorher`
    - Source: `Your billing cycle and payment will remain the same. Your next charge will be { $invoiceTotal } on { $nextInvoiceDateOnly }. Your subscription will automatically renew each billing period unless you choose to cancel.`
    - Suggest: `es sei denn, Sie stornieren es vorher`
    - The rest of the string uses formal address (Ihr, Ihre). In lowercase, "sie" means "they", which garbles the sentence "unless you choose to cancel".
- `subscriptionUpgrade-content-old-price-default-tax` — `auth.ftl` — The article doesn't agree with the noun: "Der vorherige Gebühr" should be "Die vorherige Gebühr".
    - Current: `Der vorherige Gebühr`
    - Source: `The previous rate was { $paymentAmountOld } + { $paymentTaxOld } tax per billing interval.`
    - Suggest: `Die vorherige Gebühr`
    - "Gebühr" is feminine, so the nominative article is "die". The sibling strings correctly use "Die vorherige Gebühr".
- `subscriptionUpgrade-content-old-price-halfyear-tax` — `auth.ftl` — The article doesn't agree with the noun: "Der vorherige Gebühr" should be "Die vorherige Gebühr".
    - Current: `Der vorherige Gebühr`
    - Source: `The previous rate was { $paymentAmountOld } + { $paymentTaxOld } tax per six months.`
    - Suggest: `Die vorherige Gebühr`
    - "Gebühr" is feminine, so the nominative article is "die". The sibling strings correctly use "Die vorherige Gebühr".
- `subscriptionUpgrade-content-old-price-month-tax` — `auth.ftl` — Wrong article: "Gebühr" is feminine, so it needs "Die", not "Der".
    - Current: `Der vorherige Gebühr`
    - Source: `The previous rate was { $paymentAmountOld } + { $paymentTaxOld } tax per month.`
    - Suggest: `Die vorherige Gebühr`
    - "Gebühr" is feminine. The version of this message without tax correctly uses "Die vorherige Gebühr".
- `subscriptionUpgrade-content-old-price-week-tax` — `auth.ftl` — Wrong article: "Gebühr" is feminine, so it needs "Die", not "Der".
    - Current: `Der vorherige Gebühr`
    - Source: `The previous rate was { $paymentAmountOld } + { $paymentTaxOld } tax per week.`
    - Suggest: `Die vorherige Gebühr`
    - "Gebühr" is feminine. The version of this message without tax correctly uses "Die vorherige Gebühr".
- `subscriptionUpgrade-content-old-price-year-tax` — `auth.ftl` — Wrong article: "Gebühr" is feminine, so it needs "Die", not "Der".
    - Current: `Der vorherige Gebühr`
    - Source: `The previous rate was { $paymentAmountOld } + { $paymentTaxOld } tax per year.`
    - Suggest: `Die vorherige Gebühr`
    - "Gebühr" is feminine. The version of this message without tax correctly uses "Die vorherige Gebühr".
- `automated-email-reset-pwd-two-factor` — `emails.ftl` — "right away" is rendered literally as "richtig entfernt" ("properly removed"), which is nonsensical and drops the urgency.
    - Current: `<a data-l10n-name="resetLink">setzen Sie Ihr Passwort zurück</a> und <a data-l10n-name="twoFactorSettingsLink">setzen Sie die Zwei-Schritt-Authentifizierung zurück</a> richtig entfernt.`
    - Source: `If you didnʼt take this action, then <a data-l10n-name="resetLink">reset your password</a> and <a data-l10n-name="twoFactorSettingsLink">reset two-step authentication</a> right away. For more information, please visit <…`
    - Suggest: `<a data-l10n-name="resetLink">setzen Sie sofort Ihr Passwort zurück</a> und <a data-l10n-name="twoFactorSettingsLink">setzen Sie die Zwei-Schritt-Authentifizierung zurück</a>.`
    - en-US says to reset the password and two-step authentication "right away", meaning immediately. "richtig entfernt" is a word-for-word mistranslation (right + away) that means "properly removed" and makes the sentence ungrammatical. Sibling strings in this file use "sofort".
- `codes-reminder-title-one` — `emails.ftl` — "Backup authentication code" is rendered as "Sicherheits-Authentifizierungscode" instead of the "Sicherungs-Authentifizierungscode" used everywhere else.
    - Current: `Sicherheits-Authentifizierungscode`
    - Source: `You’re on your last backup authentication code`
    - Suggest: `Sicherungs-Authentifizierungscode`
    - The en-US says "backup authentication code". Every other string in this batch uses "Sicherungs-Authentifizierungscodes". "Sicherheits-" means "security", not "backup", so the name of the feature is inconsistent and wrong here.
- `lowRecoveryCodes-subject-2` — `emails.ftl` — In the zero version, "Keine" is followed by the singular noun when it needs the plural.
    - Current: `Keine Sicherungs-Authentifizierungscode vorhanden`
    - Source: `{$numberRemaining ->} [0] No backup authentication codes left [one] Only 1 backup authentication code left [other] Only { $numberRemaining } backup authentication codes left!`
    - Suggest: `Keine Sicherungs-Authentifizierungscodes übrig`
    - The English says "No backup authentication codes left", which is plural. In German, "keine" here needs the plural "Sicherungs-Authentifizierungscodes", and "übrig" matches "left" and the other versions.
- `lowRecoveryCodes-subject-2` — `emails.ftl` — In the one-code version, "ein" is followed by the plural noun when it needs the singular.
    - Current: `Nur noch ein Sicherungs-Authentifizierungscodes übrig`
    - Source: `{$numberRemaining ->} [0] No backup authentication codes left [one] Only 1 backup authentication code left [other] Only { $numberRemaining } backup authentication codes left!`
    - Suggest: `Nur noch ein Sicherungs-Authentifizierungscode übrig`
    - The English says "Only 1 backup authentication code left". After "ein" the noun must be singular, so it should be "Sicherungs-Authentifizierungscode".
- `lowRecoveryCodes-subject-2` — `emails.ftl` — In the "other" version, the compound is missing its linking "s": it should be "Authentifizierungscodes".
    - Current: `Sicherungs-Authentifizierungcodes`
    - Source: `{$numberRemaining ->} [0] No backup authentication codes left [one] Only 1 backup authentication code left [other] Only { $numberRemaining } backup authentication codes left!`
    - Suggest: `Sicherungs-Authentifizierungscodes`
    - "Authentifizierung" takes a linking "s" in compounds ("Authentifizierungscode"), as the other two versions of this string already spell it.
- `postAddPasskey-sync-note` — `emails.ftl` — The brand name is placed after the noun ("Sync-Daten Firefox"), which is ungrammatical in German.
    - Current: `Ihre Sync-Daten { -brand-firefox }`
    - Source: `Please note, your password will continue to be required to access your { -brand-firefox } sync data.`
    - Suggest: `Ihre { -brand-firefox }-Sync-Daten`
    - en-US "your Firefox sync data" needs a hyphenated compound with the brand first in German. Putting the brand name after the noun is not valid German word order.
- `postNewRecoveryCodes-title-2` — `emails.ftl` — Plural ending missing: 'Sicherungs-Authentifizierungscode' should be plural 'Sicherungs-Authentifizierungscodes'.
    - Current: `neue Sicherungs-Authentifizierungscode erzeugt`
    - Source: `You created new backup authentication codes`
    - Suggest: `neue Sicherungs-Authentifizierungscodes erzeugt`
    - The source says 'codes' (plural), and 'neue' also needs the plural noun. The subject line of the same email uses 'Sicherungs-Authentifizierungscodes'.
- `postChangeTwoStepAuthentication-use-new-account` — `emails.ftl` — Gender agreement error: 'Die ältere … sie' refers to the masculine noun 'Eintrag'.
    - Current: `Die ältere wird nicht mehr funktionieren und Sie können sie entfernen.`
    - Source: `You now need to use the new { -product-mozilla-account } entry in your authenticator app. The older one will no longer work and you can remove it.`
    - Suggest: `Der ältere wird nicht mehr funktionieren und Sie können ihn entfernen.`
    - 'The older one' refers to the entry, 'den neuen Eintrag' (masculine), so the article and pronoun must be 'Der ältere' and 'ihn'.
- `already-canceling-title` — `payments-next.ftl` — The title "Ihr Abonnement endet damit" means "your subscription ends with this", not "is set to end".
    - Current: `Ihr Abonnement endet damit`
    - Source: `Your subscription is set to end`
    - Suggest: `Ihr Abonnement läuft bald aus`
    - The en-US says the subscription is already scheduled to end. "endet damit" ("ends with this/thereby") is unidiomatic and misleading.
- `checkbox-confirm-free-trial-with-legal-links` — `payments-next.ftl` — "subscription" is translated as "Dauerauftrag" (a bank standing order) instead of "Abonnement".
    - Current: `bis ich meinen Dauerauftrag kündige`
    - Source: `I authorize { -brand-mozilla } to charge my payment method for the amount shown after the free trial ends on { $endDate }, according to the <termsOfServiceLink>Terms of Service</termsOfServiceLink> and <privacyNoticeLin…`
    - Suggest: `bis ich mein Abonnement kündige`
    - The source refers to the user's subscription. A Dauerauftrag is a standing order set up at a bank, which is a different thing. Everywhere else in this surface, subscription is rendered as "Abonnement".
- `cancel-subscription-button-cancel-subscription` — `payments-next.ftl` — The aria-label uses "Stornieren" while the button and the rest of the surface use "kündigen" for cancelling a subscription.
    - Current: `Stornieren Sie Ihr Abonnement für { $productName }`
    - Source: `(value): Cancel subscription aria-label: Cancel your subscription to { $productName }`
    - Suggest: `Kündigen Sie Ihr Abonnement für { $productName }`
    - "stornieren" means reversing an order or booking. Ending a subscription is "kündigen", which is the word the visible button and the heading use.
- `churn-cancel-flow-success-message` — `payments-next.ftl` — Percent sign attached directly to the number, unlike the sibling string which uses a space as German typography requires.
    - Current: `{ $discountPercent }% bei`
    - Source: `Your subscription will continue, and you’ll save { $discountPercent }% on your next bill.`
    - Suggest: `{ $discountPercent } % bei`
    - German typography puts a space between a number and the percent sign; churn-cancel-flow-button-stay-subscribed-and-save-discount in the same flow already writes '{ $discountPercent } %'.
- `churn-stay-subscribed-button-stay-subscribed-and-save` — `payments-next.ftl` — The verb "sparen" is wrongly capitalized as a noun.
    - Current: `und Sparen`
    - Source: `Stay subscribed and save`
    - Suggest: `und sparen`
    - Here "sparen" is a verb joined to "verlängern" ("stay subscribed and save"), so it must be lowercase. "Sparen" with a capital is a spelling error.
- `free-trial-content-charge-info-no-tax-halfyear` — `payments-next.ftl` — Wrong preposition before the date: 'auf { $date }' instead of 'am { $date }'.
    - Current: `auf { $date }`
    - Source: `You will be charged { $amount } every six months after the free trial ends on { $date }.`
    - Suggest: `am { $date }`
    - German uses 'am' with a date. 'auf' is a literal rendering of 'on'.
- `free-trial-content-charge-info-no-tax-month` — `payments-next.ftl` — Wrong preposition before the date: 'auf { $date }' instead of 'am { $date }'.
    - Current: `auf { $date }`
    - Source: `You will be charged { $amount } per month after the free trial ends on { $date }.`
    - Suggest: `am { $date }`
    - German uses 'am' with a date. 'auf' is a literal rendering of 'on'.
- `free-trial-content-charge-info-no-tax-year` — `payments-next.ftl` — Wrong preposition before the date: 'auf { $date }' instead of 'am { $date }'.
    - Current: `auf { $date }`
    - Source: `You will be charged { $amount } per year after the free trial ends on { $date }.`
    - Suggest: `am { $date }`
    - German uses 'am' with a date. 'auf' is a literal rendering of 'on'.
- `free-trial-start-message-monthly` — `payments-next.ftl` — Wrong preposition before the date: 'auf { $endDate }' instead of 'am { $endDate }'.
    - Current: `auf { $endDate }`
    - Source: `No payment required today. You will be charged { $firstPrice }/month after the free trial ends on { $endDate }.`
    - Suggest: `am { $endDate }`
    - German uses 'am' with a date. 'auf' is a literal rendering of 'on'.
- `free-trial-start-message-yearly` — `payments-next.ftl` — Wrong preposition before the date: 'auf { $endDate }' instead of 'am { $endDate }'.
    - Current: `auf { $endDate }`
    - Source: `No payment required today. You will be charged { $firstPrice }/year after the free trial ends on { $endDate }.`
    - Suggest: `am { $endDate }`
    - German uses 'am' with a date. 'auf' is a literal rendering of 'on'.
- `free-trial-start-message-halfyearly` — `payments-next.ftl` — Wrong preposition: 'Testversion von { $endDate }' should be 'Testversion am { $endDate }'.
    - Current: `Testversion von { $endDate }`
    - Source: `No payment required today. You will be charged { $firstPrice }/6 months after the free trial ends on { $endDate }.`
    - Suggest: `Testversion am { $endDate }`
    - The source says the trial ends on that date. 'von' makes it read as 'the trial of {date}'.
- `free-trial-content-charge-info-with-tax-year` — `payments-next.ftl` — 'per year' is missing, so a recurring yearly charge reads as a one-time charge.
    - Current: `{ $amount } + { $tax } Steuern in Rechnung gestellt`
    - Source: `You will be charged { $amount } + { $tax } tax per year after the free trial ends on { $date }.`
    - Suggest: `{ $amount } + { $tax } Steuern pro Jahr in Rechnung gestellt`
    - The source says the charge recurs every year. The German leaves out the billing period.
- `free-trial-content-charge-info-with-tax-day` — `payments-next.ftl` — The date is attached to the daily charge instead of to the end of the trial.
    - Current: `Nach dem Ende der kostenlosen Testversion werden Ihnen { $amount } + { $tax } Steuern pro Tag am { $date } in Rechnung gestellt.`
    - Source: `You will be charged { $amount } + { $tax } tax per day after the free trial ends on { $date }.`
    - Suggest: `Nach dem Ende der kostenlosen Testversion am { $date } werden Ihnen { $amount } + { $tax } Steuern pro Tag in Rechnung gestellt.`
    - In the source, { $date } is when the trial ends. The German says the daily charge happens on that date.
- `free-trial-first-charge-message-yearly` — `payments-next.ftl` — 'für { $endDate }' and 'und dann ein Jahr' misstate both the charge date and the yearly recurrence.
    - Current: `für { $endDate } berechnet, und dann ein Jahr, bis Sie stornieren`
    - Source: `You will be billed { $firstPrice } on { $endDate }, then yearly thereafter until you cancel.`
    - Suggest: `am { $endDate } berechnet, dann jährlich, bis Sie stornieren`
    - The source says 'billed on {date}, then yearly thereafter'. The German says 'billed for {date}, and then one year'.
- `free-trial-first-charge-message-weekly` — `payments-next.ftl` — 'Ihnen werden … belastet' is ungrammatical; 'belasten' does not take this construction.
    - Current: `Ihnen werden { $firstPrice } am { $endDate } belastet, und dann wöchentlich`
    - Source: `You will be billed { $firstPrice } on { $endDate }, then weekly thereafter until you cancel.`
    - Suggest: `Es werden Ihnen { $firstPrice } am { $endDate } berechnet, dann wöchentlich`
    - With a dative person, the German verb is 'berechnen'. 'belasten' needs an account as its object ('Ihr Konto wird mit … belastet').
- `free-trial-success-title` — `payments-next.ftl` — '-day' is missing, so the title reads as '{ $trialDayLength }-Testversion'.
    - Current: `Ihre kostenlose { $trialDayLength }-Testversion hat begonnen`
    - Source: `{$trialDayLength ->} [other] Your { $trialDayLength }-day free trial has started`
    - Suggest: `Ihre { $trialDayLength }-tägige kostenlose Testversion hat begonnen`
    - The source says '{n}-day free trial'. Without 'tägige', the number has no unit and the compound makes no sense. This applies to both variants.
- `interstitial-offer-button-keep-current-interval-weekly` — `payments-next.ftl` — The button for keeping a weekly subscription says "Monatliches" (monthly) instead of "Wöchentliches" (weekly).
    - Current: `Monatliches Abonnement behalten`
    - Source: `Keep weekly subscription`
    - Suggest: `Wöchentliches Abonnement behalten`
    - The en-US says "Keep weekly subscription". The German names the wrong billing interval and repeats the monthly variant, which misleads users about their plan.
- `metadata-description-checkout-error` — `payments-next.ftl` — "Subscription" is translated as "Dauerauftrag" (standing order), not "Abonnement".
    - Current: `Ihres Dauerauftrags`
    - Source: `There was an error processing your subscription. If this problem persists, please contact support.`
    - Suggest: `Ihres Abonnements`
    - A Dauerauftrag is a recurring bank transfer the user sets up. The source means a product subscription (Abonnement).
- `metadata-title-checkout-start` — `payments-next.ftl` — There is no space before the pipe separator.
    - Current: `Bezahlen\|`
    - Source: `Checkout \| { $productTitle }`
    - Suggest: `Bezahlen \|`
    - The source and the other titles use ' \| ' with a space on each side.
- `next-charge-next-charge-with-discount-and-tax` — `payments-next.ftl` — The date takes the wrong preposition, "von", so it reads as tax from the date.
    - Current: `Steuern von { $currentPeriodEnd }`
    - Source: `You will save { $discountPercent }% on your next charge of { $nextInvoiceTotal } + { $taxDue } tax on { $currentPeriodEnd }.`
    - Suggest: `Steuern am { $currentPeriodEnd }`
    - The source says the charge happens on the date. "von" turns this into tax from or of the date.
- `next-charge-with-discount-and-tax-card` — `payments-next.ftl` — The sentence is garbled: it says the card ends in the last four digits on the date.
    - Current: `auf die Karte, die auf { $last4 } auf { $currentPeriodEnd } endet.`
    - Source: `You will save { $discountPercent }% on your next charge of { $nextInvoiceTotal } + { $taxDue } tax to the card ending in { $last4 } on { $currentPeriodEnd }.`
    - Suggest: `auf die Karte, die auf { $last4 } endet, am { $currentPeriodEnd }.`
    - The source means the charge goes to the card ending in last4 and happens on the date. The German ties the date to the card number.
- `next-charge-with-discount-and-tax-payment-method` — `payments-next.ftl` — The date takes the wrong preposition, "mit".
    - Current: `mit { $currentPeriodEnd }`
    - Source: `You will save { $discountPercent }% on your next charge of { $nextInvoiceTotal } + { $taxDue } tax to your { $paymentMethod } payment method on { $currentPeriodEnd }.`
    - Suggest: `am { $currentPeriodEnd }`
    - The source says "on" the date, which is "am" in German. "mit" (with) is ungrammatical here.
- `next-charge-no-tax-card` — `payments-next.ftl` — There is a stray space before the final period.
    - Current: `am { $currentPeriodEnd } .`
    - Source: `Your next charge will be { $nextInvoiceTotal } to the card ending in { $last4 } on { $currentPeriodEnd }.`
    - Suggest: `am { $currentPeriodEnd }.`
    - German puts no space before a period.
- `next-charge-with-discount-no-tax` — `payments-next.ftl` — "Charge" is translated as "Entnahme", while the sibling strings use "Abbuchung".
    - Current: `nächsten Entnahme`
    - Source: `You will save { $discountPercent }% on your next charge of { $nextInvoiceTotal } on { $currentPeriodEnd }.`
    - Suggest: `nächsten Abbuchung`
    - "Entnahme" (withdrawal, removal) is the wrong word for a payment charge. Every other next-charge string uses "Abbuchung".
- `next-new-user-subscribe-product-assurance` — `payments-next.ftl` — Capitalized "Sie" refers to the user instead of the email address, so the sentence says "we will never sell you".
    - Current: `Wir verkaufen Sie nie an Dritte.`
    - Source: `We only use your email to create your account. We will never sell it to a third party.`
    - Suggest: `Wir verkaufen sie nie an Dritte.`
    - The en-US "sell it" refers to the email. The pronoun should be lowercase "sie" (die E-Mail-Adresse). The formal "Sie" means the reader.
- `next-coupon-error-cannot-redeem` — `payments-next.ftl` — "Previous subscription to one of our services" is rendered as "your account is already subscribed", which drops the meaning of a past subscription.
    - Current: `Ihr Konto ist bereits abonniert.`
    - Source: `The code you entered cannot be redeemed — your account has a previous subscription to one of our services.`
    - Suggest: `Ihr Konto hatte bereits ein Abonnement für einen unserer Dienste.`
    - The source covers accounts that had an earlier, possibly cancelled, subscription to any Mozilla service. The German says the account is currently subscribed.
- `next-payment-confirm-with-legal-links-static-3` — `payments-next.ftl` — "Subscription" is rendered as "Dauerauftrag" (bank standing order), while the other strings use "Abonnement".
    - Current: `bis ich meinen Dauerauftrag kündige`
    - Source: `I authorize { -brand-mozilla } to charge my payment method for the amount shown, according to <termsOfServiceLink>Terms of Service</termsOfServiceLink> and <privacyNoticeLink>Privacy Notice</privacyNoticeLink>, until I…`
    - Suggest: `bis ich mein Abonnement kündige`
    - A Dauerauftrag is a bank standing order set up by the payer, not the product subscription the user cancels. The term also conflicts with "Abonnement" in the rest of the payment strings.
- `next-payment-method-first-approve` — `payments-next.ftl` — "Subscription" is rendered as "Dauerauftrag" instead of the term "Abonnement" used in the rest of the surface.
    - Current: `Ihren Dauerauftrag genehmigen`
    - Source: `First you’ll need to approve your subscription`
    - Suggest: `Ihr Abonnement genehmigen`
    - Inconsistent with "Abonnement" elsewhere. A Dauerauftrag is a bank standing order, not a subscription.
- `resubscribe-success-dialog-title` — `payments-next.ftl` — The German adds a colloquial "Alles top!" and an exclamatory "Sie sind fertig!", so the formal title reads like two attempts at "You're all set" kept together.
    - Current: `Vielen Dank! Alles top! Sie sind fertig!`
    - Source: `Thanks! You’re all set.`
    - Suggest: `Vielen Dank! Alles ist bereit.`
    - en-US is "Thanks! You’re all set." The German inserts an extra casual phrase ("Alles top!") that the source doesn't have and that clashes with the formal Sie register used elsewhere, and renders "all set" stiffly as "Sie sind fertig!".
- `subscription-content-button-cancel-subscription` — `payments-next.ftl` — "Subscription" is rendered as "Dauerauftrag" (bank standing order) instead of "Abonnement".
    - Current: `Dauerauftrag stornieren`
    - Source: `(value): Cancel subscription aria-label: Cancel your subscription to { $productName }`
    - Suggest: `Abonnement kündigen`
    - "Dauerauftrag" is a bank standing order, not a product subscription. The rest of the surface uses "Abonnement", and the cancellation dialog says "gekündigt".
- `subscription-content-button-cancel-subscription` — `payments-next.ftl` — The aria-label renders "subscription" as "Dauerauftrag" instead of "Abonnement".
    - Current: `Ihren Dauerauftrag für { $productName } stornieren`
    - Source: `(value): Cancel subscription aria-label: Cancel your subscription to { $productName }`
    - Suggest: `Ihr Abonnement für { $productName } kündigen`
    - "Dauerauftrag" means a bank standing order. Everywhere else the surface uses "Abonnement".
- `subscription-content-button-resubscribe` — `payments-next.ftl` — "Resubscribe" is rendered as renewing a bank standing order.
    - Current: `Dauerauftrag erneuern`
    - Source: `(value): Resubscribe aria-label: Resubscribe to { $productName }`
    - Suggest: `Erneut abonnieren`
    - "Dauerauftrag" is a standing order, not a subscription. The rest of the surface uses "Abonnement"/"abonnieren".
- `subscription-content-button-resubscribe` — `payments-next.ftl` — The aria-label renders "Resubscribe" with "Dauerauftrag".
    - Current: `Dauerauftrag für { $productName } erneuern`
    - Source: `(value): Resubscribe aria-label: Resubscribe to { $productName }`
    - Suggest: `{ $productName } erneut abonnieren`
    - "Dauerauftrag" means a bank standing order. The surface's term for subscriptions is "Abonnement".
- `subscription-content-button-stay-subscribed` — `payments-next.ftl` — "Stay Subscribed" is rendered as keeping a bank standing order.
    - Current: `Dauerauftrag beibehalten`
    - Source: `(value): Stay Subscribed aria-label: Stay subscribed to { $productName }`
    - Suggest: `Abonnement beibehalten`
    - "Dauerauftrag" is a standing order. Its own aria-label and the rest of the surface use "abonnieren"/"Abonnement".
- `subscription-title-plan-change-heading` — `payments-next.ftl` — Possessive does not agree with the plural noun: "Ihr Änderungen".
    - Current: `Ihr Änderungen`
    - Source: `Review your change`
    - Suggest: `Ihre Änderungen`
    - "Änderungen" is plural, so the possessive needs the ending "Ihre". "Ihr" is ungrammatical here.
- `subscription-management-error-paypal-billing-agreement` — `payments-next.ftl` — Unidiomatic word order "Ihrem Konto PayPal" instead of the compound "Ihrem PayPal-Konto", which the sibling strings use.
    - Current: `Ihrem Konto { -brand-paypal }`
    - Source: `There is an issue with your { -brand-paypal } account. Please resolve the issue to maintain your active subscriptions.`
    - Suggest: `Ihrem { -brand-paypal }-Konto`
    - German puts the brand in front as a compound ("PayPal-Konto"), and the parallel Apple Pay, Google Pay and Link strings all do this. A brand name placed after "Konto" is not natural German.
- `confirm-signup-code-desktop-relay` — `settings.ftl` — "Sie … zurückzugeben" uses the wrong verb: it means "hand you back" like an object, not "send you back" to the original tab.
    - Current: `Sie nach der Anmeldung zurückzugeben`
    - Source: `{ -brand-firefox } will try sending you back to use an email mask after you sign in.`
    - Suggest: `Sie nach der Anmeldung zurückzuleiten`
    - The en-US says Firefox will try to send the user back to their original tab. In German, "jemanden zurückgeben" means returning a person like an item, so the sentence reads wrong. "zurückleiten" or "zurückbringen" carries the intended meaning.
- `dc-subheader-content-2` — `settings.ftl` — A stray "Firefox" is added before the Mozilla accounts product name.
    - Current: `Firefox { -product-mozilla-accounts } erlauben`
    - Source: `Allow { -product-mozilla-accounts } to send technical and interaction data to { -brand-mozilla }.`
    - Suggest: `{ -product-mozilla-accounts } erlauben`
    - The en-US has only the Mozilla accounts placeable. Putting "Firefox" in front produces a wrong product name ("Firefox Mozilla-Konten").
- `dc-synced-data-content` — `settings.ftl` — It is unclear whether the negation covers turning off sync, so the German can be read as saying syncing is turned off.
    - Current: `Dadurch werden nicht automatisch Daten auf Ihren Geräten gelöscht und die Synchronisation deaktiviert.`
    - Source: `Delete synced data stored on { -brand-mozilla }’s servers. This won’t automatically delete data on your devices or turn off syncing. To manage what syncs on this device, <accountSettingsLink>go to Account and sync</acco…`
    - Suggest: `Dadurch werden weder automatisch Daten auf Ihren Geräten gelöscht noch wird die Synchronisation deaktiviert.`
    - The source says the action deletes no device data AND does not turn off syncing. In "nicht ... gelöscht und die Synchronisation deaktiviert", the second part can be read as something that does happen.
- _…and 28 more._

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
| Files | 6 |
| Strings | 2,341 |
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
| register | `formal` 1619 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (88)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 29 |
| 3 | Degraded language (grammar, spelling, terminology) | 55 |
| 4 | Cosmetic (typography, spacing) | 4 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

- `subscriptionAccountReminderFirst-content-info-3` — `auth.ftl` — 'We hope you'll finish setting up' was rendered as 'we hope you have finished', which contradicts the reminder's purpose.
    - Current: `Wir hoffen, dass Sie die Einrichtung Ihres Kontos abgeschlossen haben`
    - Source: `A few days ago you created a { -product-mozilla-account } but never confirmed it. We hope you’ll finish setting up your account, so you can use your new subscription.`
    - Suggest: `Wir hoffen, dass Sie die Einrichtung Ihres Kontos abschließen`
    - The en-US encourages the user to complete a setup they have not yet done. The German perfect tense says they have already completed it, which conflicts with the preceding sentence ('never confirmed it').
- `subscriptionAccountReminderSecond-content-info-3` — `auth.ftl` — The German says the user has already finished setting up the account, but the English says Mozilla hopes they will finish it.
    - Current: `Wir hoffen, dass Sie die Einrichtung Ihres Kontos abgeschlossen haben`
    - Source: `A few days ago you created a { -product-mozilla-account } but never confirmed it. We hope you’ll finish setting up your account, so you can use your new subscription.`
    - Suggest: `Wir hoffen, dass Sie die Einrichtung Ihres Kontos abschließen`
    - en-US says 'We hope you’ll finish setting up your account'. The German perfect tense says the setup is already done, which contradicts 'never confirmed' in the same sentence and hides the action the user still needs to take.
- `automated-email-reset-pwd-two-factor` — `emails.ftl` — "right away" is rendered literally as "richtig entfernt" ("properly removed"), which is nonsensical and drops the urgency.
    - Current: `<a data-l10n-name="resetLink">setzen Sie Ihr Passwort zurück</a> und <a data-l10n-name="twoFactorSettingsLink">setzen Sie die Zwei-Schritt-Authentifizierung zurück</a> richtig entfernt.`
    - Source: `If you didnʼt take this action, then <a data-l10n-name="resetLink">reset your password</a> and <a data-l10n-name="twoFactorSettingsLink">reset two-step authentication</a> right away. For more information, please visit <…`
    - Suggest: `<a data-l10n-name="resetLink">setzen Sie sofort Ihr Passwort zurück</a> und <a data-l10n-name="twoFactorSettingsLink">setzen Sie die Zwei-Schritt-Authentifizierung zurück</a>.`
    - en-US says to reset the password and two-step authentication "right away", meaning immediately. "richtig entfernt" is a word-for-word mistranslation (right + away) that means "properly removed" and makes the sentence ungrammatical. Sibling strings in this file use "sofort".
- `already-canceling-title` — `payments-next.ftl` — The title "Ihr Abonnement endet damit" means "your subscription ends with this", not "is set to end".
    - Current: `Ihr Abonnement endet damit`
    - Source: `Your subscription is set to end`
    - Suggest: `Ihr Abonnement läuft bald aus`
    - The en-US says the subscription is already scheduled to end. "endet damit" ("ends with this/thereby") is unidiomatic and misleading.
- `checkbox-confirm-free-trial-with-legal-links` — `payments-next.ftl` — "subscription" is translated as "Dauerauftrag" (a bank standing order) instead of "Abonnement".
    - Current: `bis ich meinen Dauerauftrag kündige`
    - Source: `I authorize { -brand-mozilla } to charge my payment method for the amount shown after the free trial ends on { $endDate }, according to the <termsOfServiceLink>Terms of Service</termsOfServiceLink> and <privacyNoticeLin…`
    - Suggest: `bis ich mein Abonnement kündige`
    - The source refers to the user's subscription. A Dauerauftrag is a standing order set up at a bank, which is a different thing. Everywhere else in this surface, subscription is rendered as "Abonnement".
- `free-trial-content-charge-info-with-tax-day` — `payments-next.ftl` — The date is attached to the daily charge instead of to the end of the trial.
    - Current: `Nach dem Ende der kostenlosen Testversion werden Ihnen { $amount } + { $tax } Steuern pro Tag am { $date } in Rechnung gestellt.`
    - Source: `You will be charged { $amount } + { $tax } tax per day after the free trial ends on { $date }.`
    - Suggest: `Nach dem Ende der kostenlosen Testversion am { $date } werden Ihnen { $amount } + { $tax } Steuern pro Tag in Rechnung gestellt.`
    - In the source, { $date } is when the trial ends. The German says the daily charge happens on that date.
- `free-trial-content-charge-info-with-tax-year` — `payments-next.ftl` — 'per year' is missing, so a recurring yearly charge reads as a one-time charge.
    - Current: `{ $amount } + { $tax } Steuern in Rechnung gestellt`
    - Source: `You will be charged { $amount } + { $tax } tax per year after the free trial ends on { $date }.`
    - Suggest: `{ $amount } + { $tax } Steuern pro Jahr in Rechnung gestellt`
    - The source says the charge recurs every year. The German leaves out the billing period.
- `free-trial-first-charge-message-yearly` — `payments-next.ftl` — 'für { $endDate }' and 'und dann ein Jahr' misstate both the charge date and the yearly recurrence.
    - Current: `für { $endDate } berechnet, und dann ein Jahr, bis Sie stornieren`
    - Source: `You will be billed { $firstPrice } on { $endDate }, then yearly thereafter until you cancel.`
    - Suggest: `am { $endDate } berechnet, dann jährlich, bis Sie stornieren`
    - The source says 'billed on {date}, then yearly thereafter'. The German says 'billed for {date}, and then one year'.
- `free-trial-success-title` — `payments-next.ftl` — '-day' is missing, so the title reads as '{ $trialDayLength }-Testversion'.
    - Current: `Ihre kostenlose { $trialDayLength }-Testversion hat begonnen`
    - Source: `{$trialDayLength ->} [other] Your { $trialDayLength }-day free trial has started`
    - Suggest: `Ihre { $trialDayLength }-tägige kostenlose Testversion hat begonnen`
    - The source says '{n}-day free trial'. Without 'tägige', the number has no unit and the compound makes no sense. This applies to both variants.
- `interstitial-offer-button-keep-current-interval-weekly` — `payments-next.ftl` — The button for keeping a weekly subscription says "Monatliches" (monthly) instead of "Wöchentliches" (weekly).
    - Current: `Monatliches Abonnement behalten`
    - Source: `Keep weekly subscription`
    - Suggest: `Wöchentliches Abonnement behalten`
    - The en-US says "Keep weekly subscription". The German names the wrong billing interval and repeats the monthly variant, which misleads users about their plan.
- `metadata-description-checkout-error` — `payments-next.ftl` — "Subscription" is translated as "Dauerauftrag" (standing order), not "Abonnement".
    - Current: `Ihres Dauerauftrags`
    - Source: `There was an error processing your subscription. If this problem persists, please contact support.`
    - Suggest: `Ihres Abonnements`
    - A Dauerauftrag is a recurring bank transfer the user sets up. The source means a product subscription (Abonnement).
- `next-charge-with-discount-and-tax-card` — `payments-next.ftl` — The sentence is garbled: it says the card ends in the last four digits on the date.
    - Current: `auf die Karte, die auf { $last4 } auf { $currentPeriodEnd } endet.`
    - Source: `You will save { $discountPercent }% on your next charge of { $nextInvoiceTotal } + { $taxDue } tax to the card ending in { $last4 } on { $currentPeriodEnd }.`
    - Suggest: `auf die Karte, die auf { $last4 } endet, am { $currentPeriodEnd }.`
    - The source means the charge goes to the card ending in last4 and happens on the date. The German ties the date to the card number.
- `next-coupon-error-cannot-redeem` — `payments-next.ftl` — "Previous subscription to one of our services" is rendered as "your account is already subscribed", which drops the meaning of a past subscription.
    - Current: `Ihr Konto ist bereits abonniert.`
    - Source: `The code you entered cannot be redeemed — your account has a previous subscription to one of our services.`
    - Suggest: `Ihr Konto hatte bereits ein Abonnement für einen unserer Dienste.`
    - The source covers accounts that had an earlier, possibly cancelled, subscription to any Mozilla service. The German says the account is currently subscribed.
- `subscription-content-button-cancel-subscription` — `payments-next.ftl` — "Subscription" is rendered as "Dauerauftrag" (bank standing order) instead of "Abonnement".
    - Current: `Dauerauftrag stornieren`
    - Source: `(value): Cancel subscription aria-label: Cancel your subscription to { $productName }`
    - Suggest: `Abonnement kündigen`
    - "Dauerauftrag" is a bank standing order, not a product subscription. The rest of the surface uses "Abonnement", and the cancellation dialog says "gekündigt".
- `subscription-content-button-cancel-subscription` — `payments-next.ftl` — The aria-label renders "subscription" as "Dauerauftrag" instead of "Abonnement".
    - Current: `Ihren Dauerauftrag für { $productName } stornieren`
    - Source: `(value): Cancel subscription aria-label: Cancel your subscription to { $productName }`
    - Suggest: `Ihr Abonnement für { $productName } kündigen`
    - "Dauerauftrag" means a bank standing order. Everywhere else the surface uses "Abonnement".
- `subscription-content-button-resubscribe` — `payments-next.ftl` — "Resubscribe" is rendered as renewing a bank standing order.
    - Current: `Dauerauftrag erneuern`
    - Source: `(value): Resubscribe aria-label: Resubscribe to { $productName }`
    - Suggest: `Erneut abonnieren`
    - "Dauerauftrag" is a standing order, not a subscription. The rest of the surface uses "Abonnement"/"abonnieren".
- `subscription-content-button-resubscribe` — `payments-next.ftl` — The aria-label renders "Resubscribe" with "Dauerauftrag".
    - Current: `Dauerauftrag für { $productName } erneuern`
    - Source: `(value): Resubscribe aria-label: Resubscribe to { $productName }`
    - Suggest: `{ $productName } erneut abonnieren`
    - "Dauerauftrag" means a bank standing order. The surface's term for subscriptions is "Abonnement".
- `subscription-content-button-stay-subscribed` — `payments-next.ftl` — "Stay Subscribed" is rendered as keeping a bank standing order.
    - Current: `Dauerauftrag beibehalten`
    - Source: `(value): Stay Subscribed aria-label: Stay subscribed to { $productName }`
    - Suggest: `Abonnement beibehalten`
    - "Dauerauftrag" is a standing order. Its own aria-label and the rest of the surface use "abonnieren"/"Abonnement".
- `confirm-signup-code-desktop-relay` — `settings.ftl` — "Sie … zurückzugeben" uses the wrong verb: it means "hand you back" like an object, not "send you back" to the original tab.
    - Current: `Sie nach der Anmeldung zurückzugeben`
    - Source: `{ -brand-firefox } will try sending you back to use an email mask after you sign in.`
    - Suggest: `Sie nach der Anmeldung zurückzuleiten`
    - The en-US says Firefox will try to send the user back to their original tab. In German, "jemanden zurückgeben" means returning a person like an item, so the sentence reads wrong. "zurückleiten" or "zurückbringen" carries the intended meaning.
- `dc-subheader-content-2` — `settings.ftl` — A stray "Firefox" is added before the Mozilla accounts product name.
    - Current: `Firefox { -product-mozilla-accounts } erlauben`
    - Source: `Allow { -product-mozilla-accounts } to send technical and interaction data to { -brand-mozilla }.`
    - Suggest: `{ -product-mozilla-accounts } erlauben`
    - The en-US has only the Mozilla accounts placeable. Putting "Firefox" in front produces a wrong product name ("Firefox Mozilla-Konten").
- `dc-subheader-ff-content` — `settings.ftl` — The German says "technical settings and interaction data" instead of settings for technical and interaction data.
    - Current: `die technischen Einstellungen und Interaktionsdaten Ihres { -brand-firefox }-Browsers`
    - Source: `To review or update your { -brand-firefox } browser technical and interaction data settings, open { -brand-firefox } settings and navigate to Privacy and Security.`
    - Suggest: `die Einstellungen zu technischen und Interaktionsdaten Ihres { -brand-firefox }-Browsers`
    - In the source, "technical and interaction data" modifies "settings". The German turns it into two separate things: technical settings, and interaction data.
- `dc-synced-data-content` — `settings.ftl` — It is unclear whether the negation covers turning off sync, so the German can be read as saying syncing is turned off.
    - Current: `Dadurch werden nicht automatisch Daten auf Ihren Geräten gelöscht und die Synchronisation deaktiviert.`
    - Source: `Delete synced data stored on { -brand-mozilla }’s servers. This won’t automatically delete data on your devices or turn off syncing. To manage what syncs on this device, <accountSettingsLink>go to Account and sync</acco…`
    - Suggest: `Dadurch werden weder automatisch Daten auf Ihren Geräten gelöscht noch wird die Synchronisation deaktiviert.`
    - The source says the action deletes no device data AND does not turn off syncing. In "nicht ... gelöscht und die Synchronisation deaktiviert", the second part can be read as something that does happen.
- `locale-toggle-select-label` — `settings.ftl` — "Select language" is rendered in the plural ("Sprachen"), though the selector picks a single language.
    - Current: `Sprachen auswählen`
    - Source: `Select language`
    - Suggest: `Sprache auswählen`
    - The en-US label is singular "language" because the user chooses one display language. "Sprachen" (languages) is the wrong number.
- `passkey-registration-error-could-not-complete` — `settings.ftl` — 'different' is dropped for device, so the German suggests trying 'a device' rather than a different device.
    - Current: `oder ein Gerät aus`
    - Source: `Passkey setup couldn’t be completed. Try a different method or device.`
    - Suggest: `oder ein anderes Gerät aus`
    - en-US: 'Try a different method or device' — 'different' applies to both; German only applies it to the method.
- `passkey-rename-error-too-long` — `settings.ftl` — 'fewer than 256' rendered as 'at most 256', an off-by-one change in the stated limit.
    - Current: `darf maximal 256 Zeichen enthalten`
    - Source: `The name must contain fewer than 256 characters.`
    - Suggest: `muss weniger als 256 Zeichen enthalten`
    - en-US 'fewer than 256 characters' means max 255; 'maximal 256' permits 256.
- `recent-activity-account-recovery-phone-send-code` — `settings.ftl` — The translation leaves out the code: it says the recovery phone number was sent, not that a code was sent to it.
    - Current: `Telefonnummer zur Kontowiederherstellung gesendet`
    - Source: `Recovery phone code sent`
    - Suggest: `Code an die Telefonnummer zur Kontowiederherstellung gesendet`
    - The en-US 'Recovery phone code sent' means a code was sent to the recovery phone. The German reads 'recovery phone number sent', so the activity entry describes the wrong event.
- `remember-password-text` — `settings.ftl` — "Remember your password?" is rendered as "Save password?", which is the wrong meaning.
    - Current: `Passwort speichern?`
    - Source: `Remember your password?`
    - Suggest: `Kennen Sie Ihr Passwort noch?`
    - The en-US asks whether the user still knows their password, and the string is followed by a sign-in link. "Passwort speichern?" means "Save password?", a different prompt. The passkey variant of this string correctly uses "kennen Sie Ihr Passwort".
- `report-signin-link-damaged-page-title` — `settings.ftl` — The tab title says "report the link as damaged" when it should say the reporting link is damaged.
    - Current: `Link als beschädigt melden`
    - Source: `Report link damaged`
    - Suggest: `Meldelink beschädigt`
    - The developer comment says this is the title of the page shown when the link for reporting an unauthorized sign-in is damaged, so "Report link damaged" means "the report link is damaged". The German instead names an action: reporting a link as damaged.
- `security-set-password` — `settings.ftl` — The German says the security features get synced, but the source means syncing data and, separately, using certain security features.
    - Current: `um bestimmte Kontosicherheitsfunktionen zu synchronisieren und zu verwenden`
    - Source: `Set a password to sync and use certain account security features.`
    - Suggest: `um synchronisieren und bestimmte Kontosicherheitsfunktionen verwenden zu können`
    - In en-US, 'to sync' and 'use certain account security features' are two separate purposes. The German makes 'Kontosicherheitsfunktionen' the object of both verbs, which says the security features are synchronized. That is not what the source means.
- `signin-desktop-relay` — `settings.ftl` — "Sie … zurückzugeben" means handing the user back like an object, not sending them back to their original tab.
    - Current: `Sie nach der Anmeldung zurückzugeben, um eine E-Mail-Maske zu verwenden`
    - Source: `{ -brand-firefox } will try sending you back to use an email mask after you sign in.`
    - Suggest: `Sie nach der Anmeldung zurückzuleiten, damit Sie eine E-Mail-Maske verwenden können`
    - The en-US "sending you back" means redirecting the user to their original tab, as the developer comment explains. "jemanden zurückgeben" means returning a person or thing to someone, which is the wrong verb here. "zurückleiten" or "zurückschicken" is the right one.

### C. Grammar, agreement & spelling

- `freeTrialEndingReminder-content-auto-charge` — `auth.ftl` — The date is introduced with the wrong preposition, "auf" instead of "am".
    - Current: `auf <strong>{ $serviceLastActiveDateOnly }</strong>`
    - Source: `Unless you cancel before then, your subscription will automatically begin and we’ll charge <strong>{ $invoiceTotal }</strong> to the payment method on your account on <strong>{ $serviceLastActiveDateOnly }</strong>.`
    - Suggest: `am <strong>{ $serviceLastActiveDateOnly }</strong>`
    - A charge on a specific date needs "am" + date in German. The plaintext variant of the same string correctly uses "am".
- `freeTrialEndingReminder-content-cancel-link-plaintext` — `auth.ftl` — The pronoun "Sie" is duplicated.
    - Current: `kündigen Sie Ihr Abonnement Sie vor dem`
    - Source: `To avoid being charged, cancel before { $serviceLastActiveDateOnly }:`
    - Suggest: `kündigen Sie Ihr Abonnement vor dem`
    - The second "Sie" is ungrammatical and looks like a leftover from editing. The HTML variant of the same string reads correctly.
- `subscription-charges-credit-applied-plaintext` — `auth.ftl` — The label starts with a lowercase noun phrase, unlike the other plaintext labels and German capitalization rules.
    - Current: `genutztes Guthaben:`
    - Source: `Credit applied: { $creditApplied }`
    - Suggest: `Genutztes Guthaben:`
    - This is the first word of the line and a label. In German it must be capitalized, consistent with 'Gezahlter Betrag:' and 'Listenpreis:'.
- `subscriptionEndingReminder-content-line2-plaintext-v2` — `auth.ftl` — 'Abonnement' is misspelled as 'Abonnenent'.
    - Current: `Abonnenent`
    - Source: `If you’d like to continue using { $productName }, you can stay subscribed in Subscription Management before { $serviceLastActiveDateOnly }. If you need assistance, contact our Support Team.`
    - Suggest: `Abonnement`
    - This is a spelling error; the correct word is 'Abonnement'.
- `subscriptionReactivation-content` — `auth.ftl` — The polite pronoun is written in lowercase ("sie"), so it reads as "they" instead of the formal "you".
    - Current: `es sei denn, sie stornieren es vorher`
    - Source: `Your billing cycle and payment will remain the same. Your next charge will be { $invoiceTotal } on { $nextInvoiceDateOnly }. Your subscription will automatically renew each billing period unless you choose to cancel.`
    - Suggest: `es sei denn, Sie stornieren es vorher`
    - The rest of the string uses formal address (Ihr, Ihre). In lowercase, "sie" means "they", which garbles the sentence "unless you choose to cancel".
- `subscriptionUpgrade-content-old-price-default-tax` — `auth.ftl` — The article doesn't agree with the noun: "Der vorherige Gebühr" should be "Die vorherige Gebühr".
    - Current: `Der vorherige Gebühr`
    - Source: `The previous rate was { $paymentAmountOld } + { $paymentTaxOld } tax per billing interval.`
    - Suggest: `Die vorherige Gebühr`
    - "Gebühr" is feminine, so the nominative article is "die". The sibling strings correctly use "Die vorherige Gebühr".
- `subscriptionUpgrade-content-old-price-halfyear-tax` — `auth.ftl` — The article doesn't agree with the noun: "Der vorherige Gebühr" should be "Die vorherige Gebühr".
    - Current: `Der vorherige Gebühr`
    - Source: `The previous rate was { $paymentAmountOld } + { $paymentTaxOld } tax per six months.`
    - Suggest: `Die vorherige Gebühr`
    - "Gebühr" is feminine, so the nominative article is "die". The sibling strings correctly use "Die vorherige Gebühr".
- `subscriptionUpgrade-content-old-price-month-tax` — `auth.ftl` — Wrong article: "Gebühr" is feminine, so it needs "Die", not "Der".
    - Current: `Der vorherige Gebühr`
    - Source: `The previous rate was { $paymentAmountOld } + { $paymentTaxOld } tax per month.`
    - Suggest: `Die vorherige Gebühr`
    - "Gebühr" is feminine. The version of this message without tax correctly uses "Die vorherige Gebühr".
- `subscriptionUpgrade-content-old-price-week-tax` — `auth.ftl` — Wrong article: "Gebühr" is feminine, so it needs "Die", not "Der".
    - Current: `Der vorherige Gebühr`
    - Source: `The previous rate was { $paymentAmountOld } + { $paymentTaxOld } tax per week.`
    - Suggest: `Die vorherige Gebühr`
    - "Gebühr" is feminine. The version of this message without tax correctly uses "Die vorherige Gebühr".
- `subscriptionUpgrade-content-old-price-year-tax` — `auth.ftl` — Wrong article: "Gebühr" is feminine, so it needs "Die", not "Der".
    - Current: `Der vorherige Gebühr`
    - Source: `The previous rate was { $paymentAmountOld } + { $paymentTaxOld } tax per year.`
    - Suggest: `Die vorherige Gebühr`
    - "Gebühr" is feminine. The version of this message without tax correctly uses "Die vorherige Gebühr".
- `lowRecoveryCodes-subject-2` — `emails.ftl` — In the zero version, "Keine" is followed by the singular noun when it needs the plural.
    - Current: `Keine Sicherungs-Authentifizierungscode vorhanden`
    - Source: `{$numberRemaining ->} [0] No backup authentication codes left [one] Only 1 backup authentication code left [other] Only { $numberRemaining } backup authentication codes left!`
    - Suggest: `Keine Sicherungs-Authentifizierungscodes übrig`
    - The English says "No backup authentication codes left", which is plural. In German, "keine" here needs the plural "Sicherungs-Authentifizierungscodes", and "übrig" matches "left" and the other versions.
- `lowRecoveryCodes-subject-2` — `emails.ftl` — In the one-code version, "ein" is followed by the plural noun when it needs the singular.
    - Current: `Nur noch ein Sicherungs-Authentifizierungscodes übrig`
    - Source: `{$numberRemaining ->} [0] No backup authentication codes left [one] Only 1 backup authentication code left [other] Only { $numberRemaining } backup authentication codes left!`
    - Suggest: `Nur noch ein Sicherungs-Authentifizierungscode übrig`
    - The English says "Only 1 backup authentication code left". After "ein" the noun must be singular, so it should be "Sicherungs-Authentifizierungscode".
- `lowRecoveryCodes-subject-2` — `emails.ftl` — In the "other" version, the compound is missing its linking "s": it should be "Authentifizierungscodes".
    - Current: `Sicherungs-Authentifizierungcodes`
    - Source: `{$numberRemaining ->} [0] No backup authentication codes left [one] Only 1 backup authentication code left [other] Only { $numberRemaining } backup authentication codes left!`
    - Suggest: `Sicherungs-Authentifizierungscodes`
    - "Authentifizierung" takes a linking "s" in compounds ("Authentifizierungscode"), as the other two versions of this string already spell it.
- `postAddPasskey-sync-note` — `emails.ftl` — The brand name is placed after the noun ("Sync-Daten Firefox"), which is ungrammatical in German.
    - Current: `Ihre Sync-Daten { -brand-firefox }`
    - Source: `Please note, your password will continue to be required to access your { -brand-firefox } sync data.`
    - Suggest: `Ihre { -brand-firefox }-Sync-Daten`
    - en-US "your Firefox sync data" needs a hyphenated compound with the brand first in German. Putting the brand name after the noun is not valid German word order.
- `postChangeTwoStepAuthentication-use-new-account` — `emails.ftl` — Gender agreement error: 'Die ältere … sie' refers to the masculine noun 'Eintrag'.
    - Current: `Die ältere wird nicht mehr funktionieren und Sie können sie entfernen.`
    - Source: `You now need to use the new { -product-mozilla-account } entry in your authenticator app. The older one will no longer work and you can remove it.`
    - Suggest: `Der ältere wird nicht mehr funktionieren und Sie können ihn entfernen.`
    - 'The older one' refers to the entry, 'den neuen Eintrag' (masculine), so the article and pronoun must be 'Der ältere' and 'ihn'.
- `postNewRecoveryCodes-title-2` — `emails.ftl` — Plural ending missing: 'Sicherungs-Authentifizierungscode' should be plural 'Sicherungs-Authentifizierungscodes'.
    - Current: `neue Sicherungs-Authentifizierungscode erzeugt`
    - Source: `You created new backup authentication codes`
    - Suggest: `neue Sicherungs-Authentifizierungscodes erzeugt`
    - The source says 'codes' (plural), and 'neue' also needs the plural noun. The subject line of the same email uses 'Sicherungs-Authentifizierungscodes'.
- `churn-stay-subscribed-button-stay-subscribed-and-save` — `payments-next.ftl` — The verb "sparen" is wrongly capitalized as a noun.
    - Current: `und Sparen`
    - Source: `Stay subscribed and save`
    - Suggest: `und sparen`
    - Here "sparen" is a verb joined to "verlängern" ("stay subscribed and save"), so it must be lowercase. "Sparen" with a capital is a spelling error.
- `free-trial-content-charge-info-no-tax-halfyear` — `payments-next.ftl` — Wrong preposition before the date: 'auf { $date }' instead of 'am { $date }'.
    - Current: `auf { $date }`
    - Source: `You will be charged { $amount } every six months after the free trial ends on { $date }.`
    - Suggest: `am { $date }`
    - German uses 'am' with a date. 'auf' is a literal rendering of 'on'.
- `free-trial-content-charge-info-no-tax-month` — `payments-next.ftl` — Wrong preposition before the date: 'auf { $date }' instead of 'am { $date }'.
    - Current: `auf { $date }`
    - Source: `You will be charged { $amount } per month after the free trial ends on { $date }.`
    - Suggest: `am { $date }`
    - German uses 'am' with a date. 'auf' is a literal rendering of 'on'.
- `free-trial-content-charge-info-no-tax-year` — `payments-next.ftl` — Wrong preposition before the date: 'auf { $date }' instead of 'am { $date }'.
    - Current: `auf { $date }`
    - Source: `You will be charged { $amount } per year after the free trial ends on { $date }.`
    - Suggest: `am { $date }`
    - German uses 'am' with a date. 'auf' is a literal rendering of 'on'.
- `free-trial-first-charge-message-weekly` — `payments-next.ftl` — 'Ihnen werden … belastet' is ungrammatical; 'belasten' does not take this construction.
    - Current: `Ihnen werden { $firstPrice } am { $endDate } belastet, und dann wöchentlich`
    - Source: `You will be billed { $firstPrice } on { $endDate }, then weekly thereafter until you cancel.`
    - Suggest: `Es werden Ihnen { $firstPrice } am { $endDate } berechnet, dann wöchentlich`
    - With a dative person, the German verb is 'berechnen'. 'belasten' needs an account as its object ('Ihr Konto wird mit … belastet').
- `free-trial-start-message-halfyearly` — `payments-next.ftl` — Wrong preposition: 'Testversion von { $endDate }' should be 'Testversion am { $endDate }'.
    - Current: `Testversion von { $endDate }`
    - Source: `No payment required today. You will be charged { $firstPrice }/6 months after the free trial ends on { $endDate }.`
    - Suggest: `Testversion am { $endDate }`
    - The source says the trial ends on that date. 'von' makes it read as 'the trial of {date}'.
- `free-trial-start-message-monthly` — `payments-next.ftl` — Wrong preposition before the date: 'auf { $endDate }' instead of 'am { $endDate }'.
    - Current: `auf { $endDate }`
    - Source: `No payment required today. You will be charged { $firstPrice }/month after the free trial ends on { $endDate }.`
    - Suggest: `am { $endDate }`
    - German uses 'am' with a date. 'auf' is a literal rendering of 'on'.
- `free-trial-start-message-yearly` — `payments-next.ftl` — Wrong preposition before the date: 'auf { $endDate }' instead of 'am { $endDate }'.
    - Current: `auf { $endDate }`
    - Source: `No payment required today. You will be charged { $firstPrice }/year after the free trial ends on { $endDate }.`
    - Suggest: `am { $endDate }`
    - German uses 'am' with a date. 'auf' is a literal rendering of 'on'.
- `next-charge-next-charge-with-discount-and-tax` — `payments-next.ftl` — The date takes the wrong preposition, "von", so it reads as tax from the date.
    - Current: `Steuern von { $currentPeriodEnd }`
    - Source: `You will save { $discountPercent }% on your next charge of { $nextInvoiceTotal } + { $taxDue } tax on { $currentPeriodEnd }.`
    - Suggest: `Steuern am { $currentPeriodEnd }`
    - The source says the charge happens on the date. "von" turns this into tax from or of the date.
- `next-charge-with-discount-and-tax-payment-method` — `payments-next.ftl` — The date takes the wrong preposition, "mit".
    - Current: `mit { $currentPeriodEnd }`
    - Source: `You will save { $discountPercent }% on your next charge of { $nextInvoiceTotal } + { $taxDue } tax to your { $paymentMethod } payment method on { $currentPeriodEnd }.`
    - Suggest: `am { $currentPeriodEnd }`
    - The source says "on" the date, which is "am" in German. "mit" (with) is ungrammatical here.
- `next-new-user-subscribe-product-assurance` — `payments-next.ftl` — Capitalized "Sie" refers to the user instead of the email address, so the sentence says "we will never sell you".
    - Current: `Wir verkaufen Sie nie an Dritte.`
    - Source: `We only use your email to create your account. We will never sell it to a third party.`
    - Suggest: `Wir verkaufen sie nie an Dritte.`
    - The en-US "sell it" refers to the email. The pronoun should be lowercase "sie" (die E-Mail-Adresse). The formal "Sie" means the reader.
- `subscription-management-error-paypal-billing-agreement` — `payments-next.ftl` — Unidiomatic word order "Ihrem Konto PayPal" instead of the compound "Ihrem PayPal-Konto", which the sibling strings use.
    - Current: `Ihrem Konto { -brand-paypal }`
    - Source: `There is an issue with your { -brand-paypal } account. Please resolve the issue to maintain your active subscriptions.`
    - Suggest: `Ihrem { -brand-paypal }-Konto`
    - German puts the brand in front as a compound ("PayPal-Konto"), and the parallel Apple Pay, Google Pay and Link strings all do this. A brand name placed after "Konto" is not natural German.
- `subscription-title-plan-change-heading` — `payments-next.ftl` — Possessive does not agree with the plural noun: "Ihr Änderungen".
    - Current: `Ihr Änderungen`
    - Source: `Review your change`
    - Suggest: `Ihre Änderungen`
    - "Änderungen" is plural, so the possessive needs the ending "Ihre". "Ihr" is ungrammatical here.
- `dc-synced-data-content` — `settings.ftl` — "Gehen" is capitalized in the middle of a sentence, after the "Um zu …" clause.
    - Current: `<accountSettingsLink>Gehen Sie`
    - Source: `Delete synced data stored on { -brand-mozilla }’s servers. This won’t automatically delete data on your devices or turn off syncing. To manage what syncs on this device, <accountSettingsLink>go to Account and sync</acco…`
    - Suggest: `<accountSettingsLink>gehen Sie`
    - The main clause continues the sentence after the comma, so the verb takes a lowercase letter.
- `dc-synced-data-content` — `settings.ftl` — The hyphen in "Konto- und Synchronisierung" makes an incorrect compound.
    - Current: `zu Konto- und Synchronisierung`
    - Source: `Delete synced data stored on { -brand-mozilla }’s servers. This won’t automatically delete data on your devices or turn off syncing. To manage what syncs on this device, <accountSettingsLink>go to Account and sync</acco…`
    - Suggest: `zu Konto und Synchronisierung`
    - A hyphen like this only works when both nouns share the second part of the compound. Here it implies "Kontosynchronisierung", which is not the name of the settings section ("Account and sync").
- `flow-recovery-key-download-info-v2` — `settings.ftl` — The pronoun "sie" does not agree with the masculine noun "Schlüssel" it refers to; it should be "ihn".
    - Current: `speichern Sie sie an einem Ort`
    - Source: `This key allows you to recover your data if you forget your password. Download it now and store it somewhere you’ll remember — you won’t be able to return to this page later.`
    - Suggest: `speichern Sie ihn an einem Ort`
    - The object is the account recovery key (der Schlüssel, masculine). The same sentence already uses "ihn" correctly ("Laden Sie ihn jetzt herunter"), so "sie" is a grammatical agreement error.
- `force-password-change-data-info` — `settings.ftl` — The adjective ending is wrong: "Synchronisierter Chronik" should be "Synchronisierte Chronik".
    - Current: `Synchronisierter Chronik`
    - Source: `Synced history, bookmarks, logins, and other personal data will not be lost.`
    - Suggest: `Synchronisierte Chronik`
    - "Chronik" is feminine and is in the nominative here (the subject of "gehen nicht verloren"), so the adjective must end in -e, not -er.
- `pair2-supplicant-download-firefox-continue-button` — `settings.ftl` — Wrong preposition: continuing in an app is "in", not "auf".
    - Current: `Auf { -brand-firefox } fortfahren`
    - Source: `Continue in { -brand-firefox }`
    - Suggest: `In { -brand-firefox } fortfahren`
    - en-US "Continue in Firefox" refers to the Firefox app; German uses "in" for this, and "auf Firefox" is ungrammatical here.
- `ready-complete-set-up-instruction` — `settings.ftl` — Wrong adjective ending: "Ihr neuen Passwort" instead of "Ihr neues Passwort".
    - Current: `Ihr neuen Passwort`
    - Source: `Complete setup by entering your new password on your other { -brand-firefox } devices.`
    - Suggest: `Ihr neues Passwort`
    - Neuter accusative after "Ihr" takes the strong ending "-es"; "neuen" is ungrammatical here.
- `signin-token-code-instruction-desktop-relay` — `settings.ftl` — "Sie … zurückzugeben" uses the wrong verb; it means handing the user back like an object rather than sending them back.
    - Current: `Sie nach der Anmeldung zurückzugeben`
    - Source: `{ -brand-firefox } will try sending you back to use an email mask after you sign in.`
    - Suggest: `Sie nach der Anmeldung zurückzuleiten`
    - en-US "sending you back" means taking the user back to the original tab. "zurückgeben" means returning an object, so the sentence reads oddly. "zurückleiten" or "zurückschicken" fits.
- `signin-token-code-resend-error` — `settings.ftl` — "schief gelaufen" should be written as one word, "schiefgelaufen".
    - Current: `schief gelaufen`
    - Source: `Something went wrong. A new code could not be sent.`
    - Suggest: `schiefgelaufen`
    - In its figurative sense ("to go wrong"), the verb "schieflaufen" is written as one word in current German spelling.
- `signin-totp-code-desktop-relay` — `settings.ftl` — "Sie … zurückzugeben" uses the wrong verb; it means handing the user back like an object rather than sending them back.
    - Current: `Sie nach der Anmeldung zurückzugeben`
    - Source: `{ -brand-firefox } will try sending you back to use an email mask after you sign in.`
    - Suggest: `Sie nach der Anmeldung zurückzuleiten`
    - en-US "sending you back" means taking the user back to the original tab. "zurückgeben" means returning an object. "zurückleiten" or "zurückschicken" is correct.
- `signin-unblock-desktop-relay` — `settings.ftl` — The verb "zurückgeben" (to give back an object) is wrong for sending the user back to their original tab.
    - Current: `Sie nach der Anmeldung zurückzugeben`
    - Source: `{ -brand-firefox } will try sending you back to use an email mask after you sign in.`
    - Suggest: `Sie nach der Anmeldung zurückzuleiten`
    - The en-US says Firefox will try sending the user back to the original tab. "Jemanden zurückgeben" means handing a person back like an object, so it reads wrongly. "Zurückleiten" or "zurückbringen" is the correct verb for redirecting someone back.
- `terms-privacy-agreement-intro-3` — `settings.ftl` — Nominalized 'folgenden' must be capitalized.
    - Current: `dem folgenden zu`
    - Source: `By proceeding, you agree to the following:`
    - Suggest: `dem Folgenden zu`
    - Under current German orthography, 'das Folgende' used as a noun is capitalized: 'stimmen Sie dem Folgenden zu'.
- `update-firefox-heading` — `settings.ftl` — The compound noun with the brand name is written with a space instead of a hyphen.
    - Current: `{ -brand-firefox } Update erforderlich`
    - Source: `{ -brand-firefox } update required`
    - Suggest: `{ -brand-firefox }-Update erforderlich`
    - German joins a name and a noun in a compound with a hyphen ("Firefox-Update"). A space here is a spelling error. The same batch already writes "{ -brand-firefox }-Fenster" with a hyphen.

### D. Terminology, register & consistency

- `codes-reminder-title-one` — `emails.ftl` — "Backup authentication code" is rendered as "Sicherheits-Authentifizierungscode" instead of the "Sicherungs-Authentifizierungscode" used everywhere else.
    - Current: `Sicherheits-Authentifizierungscode`
    - Source: `You’re on your last backup authentication code`
    - Suggest: `Sicherungs-Authentifizierungscode`
    - The en-US says "backup authentication code". Every other string in this batch uses "Sicherungs-Authentifizierungscodes". "Sicherheits-" means "security", not "backup", so the name of the feature is inconsistent and wrong here.
- `cancel-subscription-button-cancel-subscription` — `payments-next.ftl` — The aria-label uses "Stornieren" while the button and the rest of the surface use "kündigen" for cancelling a subscription.
    - Current: `Stornieren Sie Ihr Abonnement für { $productName }`
    - Source: `(value): Cancel subscription aria-label: Cancel your subscription to { $productName }`
    - Suggest: `Kündigen Sie Ihr Abonnement für { $productName }`
    - "stornieren" means reversing an order or booking. Ending a subscription is "kündigen", which is the word the visible button and the heading use.
- `next-charge-with-discount-no-tax` — `payments-next.ftl` — "Charge" is translated as "Entnahme", while the sibling strings use "Abbuchung".
    - Current: `nächsten Entnahme`
    - Source: `You will save { $discountPercent }% on your next charge of { $nextInvoiceTotal } on { $currentPeriodEnd }.`
    - Suggest: `nächsten Abbuchung`
    - "Entnahme" (withdrawal, removal) is the wrong word for a payment charge. Every other next-charge string uses "Abbuchung".
- `next-payment-confirm-with-legal-links-static-3` — `payments-next.ftl` — "Subscription" is rendered as "Dauerauftrag" (bank standing order), while the other strings use "Abonnement".
    - Current: `bis ich meinen Dauerauftrag kündige`
    - Source: `I authorize { -brand-mozilla } to charge my payment method for the amount shown, according to <termsOfServiceLink>Terms of Service</termsOfServiceLink> and <privacyNoticeLink>Privacy Notice</privacyNoticeLink>, until I…`
    - Suggest: `bis ich mein Abonnement kündige`
    - A Dauerauftrag is a bank standing order set up by the payer, not the product subscription the user cancels. The term also conflicts with "Abonnement" in the rest of the payment strings.
- `next-payment-method-first-approve` — `payments-next.ftl` — "Subscription" is rendered as "Dauerauftrag" instead of the term "Abonnement" used in the rest of the surface.
    - Current: `Ihren Dauerauftrag genehmigen`
    - Source: `First you’ll need to approve your subscription`
    - Suggest: `Ihr Abonnement genehmigen`
    - Inconsistent with "Abonnement" elsewhere. A Dauerauftrag is a bank standing order, not a subscription.
- `resubscribe-success-dialog-title` — `payments-next.ftl` — The German adds a colloquial "Alles top!" and an exclamatory "Sie sind fertig!", so the formal title reads like two attempts at "You're all set" kept together.
    - Current: `Vielen Dank! Alles top! Sie sind fertig!`
    - Source: `Thanks! You’re all set.`
    - Suggest: `Vielen Dank! Alles ist bereit.`
    - en-US is "Thanks! You’re all set." The German inserts an extra casual phrase ("Alles top!") that the source doesn't have and that clashes with the formal Sie register used elsewhere, and renders "all set" stiffly as "Sie sind fertig!".
- `passkey-authentication-error-not-allowed-existing` — `settings.ftl` — "Passkey" is used here, while the surrounding passkey strings use "Zugangsschlüssel".
    - Current: `Die Passkey-Einrichtung`
    - Source: `Passkey setup isn’t available with this device. Please try again or choose another method.`
    - Suggest: `Die Einrichtung des Zugangsschlüssels`
    - Most strings in this batch translate "passkey" as "Zugangsschlüssel"; mixing the two terms in the same flow is inconsistent.
- `passkey-authentication-error-timeout-v2` — `settings.ftl` — "Passkey" is used here, while the surrounding passkey strings use "Zugangsschlüssel".
    - Current: `Zeitüberschreitung bei der Passkey-Anmeldung.`
    - Source: `Passkey sign-in timed out. Try again.`
    - Suggest: `Zeitüberschreitung bei der Anmeldung mit Zugangsschlüssel.`
    - Most strings in this batch translate "passkey" as "Zugangsschlüssel" (e.g. passkey-authentication-error-timeout); this string uses the English term instead.
- `passkey-registration-error-not-allowed-existing` — `settings.ftl` — Uses the English loan 'Passkey' where the rest of the surface consistently uses 'Zugangsschlüssel'.
    - Current: `Die Passkey-Einrichtung`
    - Source: `Passkey setup isn’t available with this device. Either the device has already been registered or the setup process was cancelled.`
    - Suggest: `Die Einrichtung des Zugangsschlüssels`
    - All other passkey strings render 'passkey' as 'Zugangsschlüssel'; this one mixes in 'Passkey', inconsistent terminology within the same feature.
- `recent-activity-account-passkey-wrap-invalidated` — `settings.ftl` — Passkey rendered as "Zugriffsschlüssel" while all other passkey strings in this surface use "Zugangsschlüssel".
    - Current: `Zugriffsschlüssel-Synchronisation`
    - Source: `Passkey sync access removed after password reset`
    - Suggest: `Zugangsschlüssel-Synchronisation`
    - The same en-US term "passkey" is consistently translated "Zugangsschlüssel" in the neighbouring recent-activity strings; the deviating term may make users think it's a different credential.
- `signin-recovery-code-page-title` — `settings.ftl` — Backup authentication code is rendered as "Wiederherstellungscode", the term this surface uses for the one-time SMS recovery code.
    - Current: `Mit Wiederherstellungscode anmelden`
    - Source: `Sign in with a backup code`
    - Suggest: `Mit Sicherungscode anmelden`
    - The comment says this page is for entering a backup authentication code. Every other string on this surface translates that as "Sicherungs-Authentifizierungscode". "Wiederherstellungscode" is the word used for the code sent to the recovery phone (signin-recovery-phone-heading), so the tab title points the user to the wrong kind of code.
- `tfa-replace-code-error-3` — `settings.ftl` — 'Backup authentication codes' is rendered as 'Sicherungs-Wiederherstellungscodes' instead of the term used everywhere else.
    - Current: `Sicherungs-Wiederherstellungscodes`
    - Source: `There was a problem replacing your backup authentication codes`
    - Suggest: `Sicherungs-Authentifizierungscodes`
    - Every other string in this surface renders 'backup authentication codes' as 'Sicherungs-Authentifizierungscodes'. 'Wiederherstellungscodes' suggests the account recovery key, so users may think these are different codes.
- `tfa-row-disable-modal-explain-1` — `settings.ftl` — 'Backup authentication codes' is rendered as 'Sicherungs-Wiederherstellungscodes' instead of the term used everywhere else.
    - Current: `Ihre Sicherungs-Wiederherstellungscodes ersetzen`
    - Source: `You won’t be able to undo this action. You also have the option of <linkExternal>replacing your backup authentication codes</linkExternal>.`
    - Suggest: `Ihre Sicherungs-Authentifizierungscodes ersetzen`
    - Every other string in this surface renders 'backup authentication codes' as 'Sicherungs-Authentifizierungscodes'. The different term in this link may make users think it refers to different codes.

### E. Typography, punctuation & spacing

- `subscriptionEndingReminder-content-line2-v2` — `auth.ftl` — There is a stray space before the period after 'verlängern'.
    - Current: `verlängern .`
    - Source: `If you’d like to continue using { $productName }, you can stay subscribed in <a data-l10n-name="subscriptionEndingReminder-subscription-management">Subscription Management</a> before <strong>{ $serviceLastActiveDateOnly…`
    - Suggest: `verlängern.`
    - German typography does not put a space before a period.
- `churn-cancel-flow-success-message` — `payments-next.ftl` — Percent sign attached directly to the number, unlike the sibling string which uses a space as German typography requires.
    - Current: `{ $discountPercent }% bei`
    - Source: `Your subscription will continue, and you’ll save { $discountPercent }% on your next bill.`
    - Suggest: `{ $discountPercent } % bei`
    - German typography puts a space between a number and the percent sign; churn-cancel-flow-button-stay-subscribed-and-save-discount in the same flow already writes '{ $discountPercent } %'.
- `metadata-title-checkout-start` — `payments-next.ftl` — There is no space before the pipe separator.
    - Current: `Bezahlen\|`
    - Source: `Checkout \| { $productTitle }`
    - Suggest: `Bezahlen \|`
    - The source and the other titles use ' \| ' with a space on each side.
- `next-charge-no-tax-card` — `payments-next.ftl` — There is a stray space before the final period.
    - Current: `am { $currentPeriodEnd } .`
    - Source: `Your next charge will be { $nextInvoiceTotal } to the card ending in { $last4 } on { $currentPeriodEnd }.`
    - Suggest: `am { $currentPeriodEnd }.`
    - German puts no space before a period.

---

## 4. Appendix

### Dismissed by hand (0)

_Nothing dismissed._

_One line each in `locales/de/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (0)

_Nothing closed by the fixer._

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/de/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (0)

_Nothing fixed yet._
