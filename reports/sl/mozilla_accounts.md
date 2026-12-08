# Mozilla accounts l10n QA — sl

| | |
|---|---|
| **Generated** | 2026-12-08 |
| **Locale tree** | `https://github.com/mozilla/fxa-content-server-l10n` @ `654b5b5ba098` |
| **en-US reference** | `https://github.com/mozilla/fxa-content-server-l10n` @ `654b5b5ba098` |
| **Previous run** | _none — this is the baseline_ @ `—` |
| **Mode** | baseline |
| **Strings reviewed this run** | 2,341 of 2,341 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for sl: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (98)

- `terms-privacy-agreement-mozilla-2` — `settings.ftl` — `terms-privacy-agreement-mozilla-2` calls `-product-mozilla-accounts` with ['capitalization'], but that term selects on ['sklon', 'zacetnica']
    - Current: `{ -product-mozilla-accounts }: <mozillaAccountsTos>pogoji uporabe</mozillaAccountsTos> in <mozillaAccountsPrivacy>obvestilo o zasebnosti</mozillaAccountsPrivacy>`
    - Source: `{ -product-mozilla-accounts }: <mozillaAccountsTos>Terms of Service</mozillaAccountsTos> and <mozillaAccountsPrivacy>Privacy Notice</mozillaAccountsPrivacy>`
    - The term falls back to its catch-all variant, so the intended form is never selected.
- `freeTrialEndingReminder-content-trial-ending` — `auth.ftl` — Sentence starts with a lowercase letter and drops 'Your'.
    - Current: `brezplačno preskusno obdobje se bo končalo`
    - Source: `Your free trial is scheduled to end on <strong>{ $serviceLastActiveDateOnly }</strong>.`
    - Suggest: `Vaše brezplačno preskusno obdobje se bo končalo`
    - This is a standalone sentence in the email. A Slovenian sentence must start with a capital letter, and the source's 'Your' is missing.
- `freeTrialEndingReminder-content-trial-ending-plaintext` — `auth.ftl` — Sentence starts with a lowercase letter and drops 'Your'.
    - Current: `brezplačno preskusno obdobje se bo končalo`
    - Source: `Your free trial is scheduled to end on { $serviceLastActiveDateOnly }.`
    - Suggest: `Vaše brezplačno preskusno obdobje se bo končalo`
    - This is a standalone sentence. A Slovenian sentence must start with a capital letter.
- `freeTrialEndingReminder-content-signature` — `auth.ftl` — Signature line starts with a lowercase letter.
    - Current: `ekipa { $productName }`
    - Source: `The { $productName } team`
    - Suggest: `Ekipa { $productName }`
    - The signature is on its own line after 'Lep pozdrav,', so it needs a capital letter.
- `freeTrialEndingReminder-content-charge-total` — `auth.ftl` — 'Skupaj zapadlosti' is ungrammatical and does not mean 'Total due on'.
    - Current: `Skupaj zapadlosti { $serviceLastActiveDateOnly }`
    - Source: `Total due on { $serviceLastActiveDateOnly }: { $invoiceTotal }`
    - Suggest: `Skupaj za plačilo dne { $serviceLastActiveDateOnly }`
    - 'zapadlosti' is a genitive noud ('of maturity') that has no grammatical link to 'Skupaj' or to the date. The source means 'total amount due on <date>'.
- `freeTrialEndingReminder-content-charge-total-2` — `auth.ftl` — 'Skupaj zapadlosti' is ungrammatical and does not mean 'Total due on'.
    - Current: `Skupaj zapadlosti { $serviceLastActiveDateOnly }`
    - Source: `Total due on { $serviceLastActiveDateOnly }`
    - Suggest: `Skupaj za plačilo dne { $serviceLastActiveDateOnly }`
    - Same broken phrase as the -charge-total string. The source means 'total amount due on <date>'.
- `fraudulentAccountDeletion-content-part2-v2` — `auth.ftl` — 'nakazali' (transferred money) is the wrong verb for 'authorized'.
    - Current: `ali ste to naročnino resnično nakazali vi`
    - Source: `At present, we see that the account was never confirmed. Since this step was not completed, we are not sure if this was an authorized subscription. As a result, the { -product-mozilla-account } registered to this email…`
    - Suggest: `ali ste to naročnino resnično odobrili vi`
    - The source says Mozilla is unsure whether the subscription was authorized. 'nakazati' means to make a money transfer, which does not express authorization.
- `subscriptionCancellation-freeTrial-content` — `auth.ftl` — "v višini" (in the amount of) wrongly turns the product name into an amount.
    - Current: `brezplačen preskus v višini { $productName }`
    - Source: `Your free trial of { $productName } has been canceled. Your access will end on { $trialEndDateOnly }. You will not be charged.`
    - Suggest: `brezplačen preskus { $productName }`
    - The source says "free trial of {product}", but "v višini" means "in the amount of". The subject line correctly uses "brezplačen preskus { $productName }".
- `subscriptionCancellation-freeTrial-content` — `auth.ftl` — Wrong case with "zaračunati": the person charged takes the dative, not the accusative.
    - Current: `Vas ne bomo zaračunali.`
    - Source: `Your free trial of { $productName } has been canceled. Your access will end on { $trialEndDateOnly }. You will not be charged.`
    - Suggest: `Ne bomo vam zaračunali.`
    - In standard Slovenian you say "zaračunati komu" (to charge someone), which needs the dative "vam". "Vas" is accusative and is wrong here.
- `subscriptionEndingReminder-content-line2-v2` — `auth.ftl` — "ostanite prijavljeni" says "stay signed in" (and uses the imperative) instead of "you can stay subscribed".
    - Current: `lahko ostanite prijavljeni v`
    - Source: `If you’d like to continue using { $productName }, you can stay subscribed in <a data-l10n-name="subscriptionEndingReminder-subscription-management">Subscription Management</a> before <strong>{ $serviceLastActiveDateOnly…`
    - Suggest: `lahko ostanete naročeni v`
    - The source says "you can stay subscribed". "prijavljeni" means signed in, and "lahko" needs the present-tense "ostanete", not the imperative "ostanite". The plaintext version correctly reads "lahko ostanete naročeni".
- `subscriptionEndingReminder-content-line2-v2` — `auth.ftl` — Wrong case after "v": accusative "Upravljanje" where the locative is needed.
    - Current: `Upravljanje naročnin</a>`
    - Source: `If you’d like to continue using { $productName }, you can stay subscribed in <a data-l10n-name="subscriptionEndingReminder-subscription-management">Subscription Management</a> before <strong>{ $serviceLastActiveDateOnly…`
    - Suggest: `Upravljanju naročnin</a>`
    - When "v" means location ("in"), it takes the locative case. The plaintext version correctly uses "v Upravljanju naročnin".
- `subscriptionEndingReminder-content-line2-v2` — `auth.ftl` — Stray space before the full stop after the date.
    - Current: `</strong> .`
    - Source: `If you’d like to continue using { $productName }, you can stay subscribed in <a data-l10n-name="subscriptionEndingReminder-subscription-management">Subscription Management</a> before <strong>{ $serviceLastActiveDateOnly…`
    - Suggest: `</strong>.`
    - Slovenian puts no space before a full stop. The source has none either.
- `subscriptionRenewalReminder-content-charge-with-tax-day` — `auth.ftl` — The second clause is broken: it makes 'način plačila' (payment method) the amount, and the verb 'bo pripisal' has no proper subject.
    - Current: `in način plačila v višini { $invoiceTotalExcludingTax } + { $invoiceTax } davek bo pripisal plačilu v vašem računu`
    - Source: `At that time, { -brand-mozilla } will renew your daily subscription and a charge of { $invoiceTotalExcludingTax } + { $invoiceTax } tax will be applied to the payment method on your account.`
    - Suggest: `in plačilnemu sredstvu v vašem računu bo zaračunal { $invoiceTotalExcludingTax } + { $invoiceTax } davka`
    - The en-US says a charge of amount + tax will be applied to the payment method. The Slovenian doesn't parse and doesn't say that the payment method will be charged.
- `subscriptionRenewalReminder-content-charge-with-tax-default` — `auth.ftl` — The clause says the tax 'will be transferred to your account' instead of saying the payment method will be charged.
    - Current: `in način plačila v višini { $invoiceTotalExcludingTax } + { $invoiceTax } davek bo priveden na vaš račun`
    - Source: `At that time, { -brand-mozilla } will renew your subscription and a charge of { $invoiceTotalExcludingTax } + { $invoiceTax } tax will be applied to the payment method on your account.`
    - Suggest: `in plačilnemu sredstvu v vašem računu bo zaračunal { $invoiceTotalExcludingTax } + { $invoiceTax } davka`
    - The en-US means the user's payment method will be charged. 'Bo priveden na vaš račun' reads as money arriving in the account. The sentence is also ungrammatical.
- `subscriptionRenewalReminder-content-charge-with-tax-week` — `auth.ftl` — 'Plačilo … bo pripisalo plačilnemu sredstvu' (the payment will assign to the payment method) is ungrammatical, and 'davek' has the wrong case.
    - Current: `plačilo { $invoiceTotalExcludingTax } + { $invoiceTax } davek bo pripisalo plačilnemu sredstvu v vašem računu`
    - Source: `At that time, { -brand-mozilla } will renew your weekly subscription and a charge of { $invoiceTotalExcludingTax } + { $invoiceTax } tax will be applied to the payment method on your account.`
    - Suggest: `plačilnemu sredstvu v vašem računu bo zaračunal { $invoiceTotalExcludingTax } + { $invoiceTax } davka`
    - The en-US says a charge will be applied to the payment method. In the Slovenian the active verb has no object, which leaves the sentence broken.
- `subscriptionReplaced-content-replaced` — `auth.ftl` — The masculine noun 'sveženj' is given a non-existent form 'svežnjo', and the adjectives around it are wrongly feminine.
    - Current: `vašo novo svežnjo`
    - Source: `Your individual { $productName } subscription has been replaced and is now included in your new bundle.`
    - Suggest: `vaš novi sveženj`
    - 'Bundle' is translated as 'sveženj', which is masculine. After 'v' (into) it needs the accusative 'vaš novi sveženj'. 'Svežnjo' is not a form of the word, and 'vašo novo' has the wrong gender.
- `subscriptionUpgrade-content-subscription-next-bill-change` — `auth.ftl` — The imperfective "spreminjala" says the price will keep changing, not that it will change once.
    - Current: `se bo cena naročnine spreminjala`
    - Source: `Starting with your next bill, the price of your subscription will change.`
    - Suggest: `se bo cena naročnine spremenila`
    - en-US means one change starting with the next bill. The imperfective aspect means 'will be changing', which suggests repeated or ongoing changes.
- `subscriptionUpgrade-content-old-price-month-tax` — `auth.ftl` — "Rate" is rendered as "stopnja" (a percentage-type rate) instead of a price, unlike the sibling strings, which use "cena".
    - Current: `Prejšnja stopnja je bila`
    - Source: `The previous rate was { $paymentAmountOld } + { $paymentTaxOld } tax per month.`
    - Suggest: `Prejšnja cena je bila`
    - Here "rate" means the price of the subscription. "Stopnja" means a level or percentage rate (e.g. davčna stopnja). The non-tax variants correctly use "cena".
- `subscriptionUpgrade-content-old-price-year-tax` — `auth.ftl` — "Rate" is rendered as "stopnja" (a percentage-type rate) instead of a price, unlike the sibling strings, which use "cena".
    - Current: `Prejšnja stopnja je bila`
    - Source: `The previous rate was { $paymentAmountOld } + { $paymentTaxOld } tax per year.`
    - Suggest: `Prejšnja cena je bila`
    - Here "rate" means the price of the subscription. "Stopnja" means a level or percentage rate. The non-tax variants correctly use "cena".
- `cadReminderSecond-description-sync` — `emails.ftl` — The Slovenian drops "open tabs" from the list of things that sync.
    - Current: `Sinhronizirajte svoje zaznamke, gesla in ostale podatke`
    - Source: `Sync your bookmarks, passwords, open tabs and more — everywhere you use { -brand-firefox }.`
    - Suggest: `Sinhronizirajte svoje zaznamke, gesla, odprte zavihke in drugo`
    - The en-US lists bookmarks, passwords, open tabs and more. The translation lists only bookmarks, passwords and other data, so open tabs, one of the named features, is missing.
- `inactiveAccountFirstWarning-impact` — `emails.ftl` — The verb "bo" is singular, but its subject "vaš račun in osebni podatki" is plural.
    - Current: `Zaradi nedejavnosti bo vaš račun`
    - Source: `Your account and your personal data will be permanently deleted on <strong>{ $deletionDate }</strong> because you haven’t been active.`
    - Suggest: `Zaradi nedejavnosti bodo vaš račun`
    - The subject joins two nouns, and "podatki" is plural, so the auxiliary must be "bodo" to match the plural participle "izbrisani". The matching string inactiveAccountSecondWarning-impact already uses "bodo".
- `postChangePrimary-description-2` — `emails.ftl` — The translation is cut off after "ter", so "sign-in confirmations" is missing.
    - Current: `varnostnih obvestil ter`
    - Source: `You have successfully changed your primary email to { $email }. This address is now your username for signing in to your { -product-mozilla-account }, as well as receiving security notifications and sign-in confirmation…`
    - Suggest: `varnostnih obvestil ter potrditev prijave.`
    - The en-US says the address is also used for receiving security notifications and sign-in confirmations. The Slovenian stops after "ter" ("and"), leaving an unfinished sentence that drops the sign-in confirmations.
- `postAddRecoveryPhone-preview` — `emails.ftl` — Wrong form of the preposition: it should be "z", not "s", before a vowel.
    - Current: `s overjanjem`
    - Source: `Account protected by two-step authentication`
    - Suggest: `z overjanjem`
    - In Slovenian, "s" is used only before voiceless consonants. "overjanjem" starts with a vowel, so it needs "z".
- `postChangeRecoveryPhone-preview` — `emails.ftl` — Wrong preposition form: "s" before a vowel-initial word must be "z".
    - Current: `s overjanjem`
    - Source: `Account protected by two-step authentication`
    - Suggest: `z overjanjem`
    - In Slovenian "s" is used only before voiceless consonants. "overjanjem" starts with a vowel, so the correct form is "z".
- `postRemoveRecoveryPhone-preview` — `emails.ftl` — Wrong preposition form: "s" before a vowel-initial word must be "z".
    - Current: `s overjanjem`
    - Source: `Account protected by two-step authentication`
    - Suggest: `z overjanjem`
    - In Slovenian "s" is used only before voiceless consonants. "overjanjem" starts with a vowel, so the correct form is "z".
- `postRemovePasskey-title` — `emails.ftl` — Common noun "Ključ" is wrongly capitalised in the middle of a sentence.
    - Current: `svoj Ključ za dostop`
    - Source: `You deleted your passkey`
    - Suggest: `svoj ključ za dostop`
    - "ključ za dostop" is a common noun and is lowercase in the other strings. A capital letter mid-sentence is a spelling error.
- `recovery-subject` — `emails.ftl` — The non-reflexive possessive "vaše" is used where the subject is the addressee, and standard Slovenian requires reflexive "svoje" there.
    - Current: `Ponastavite vaše geslo`
    - Source: `Reset your password`
    - Suggest: `Ponastavite svoje geslo`
    - In Slovenian, when the owner is the grammatical subject (here the implied "vi" of the imperative), the possessive should be the reflexive "svoj". "vaše" is a normative error, and other strings in this file correctly use "svojega".
- `already-canceling-title` — `payments-next.ftl` — The title says the subscription has already ended, but it is only set to end.
    - Current: `Vaša naročnina se je končala`
    - Source: `Your subscription is set to end`
    - Suggest: `Vaša naročnina se bo iztekla`
    - en-US 'is set to end' is about a future end. The translation says it has already ended, which contradicts the message beside it saying access continues until a date.
- `checkbox-confirm-free-trial-with-legal-links` — `payments-next.ftl` — The closing clause 'until I cancel my subscription' was replaced by the button label 'Prekliči naročnino'.
    - Current: `do Prekliči naročnino.`
    - Source: `I authorize { -brand-mozilla } to charge my payment method for the amount shown after the free trial ends on { $endDate }, according to the <termsOfServiceLink>Terms of Service</termsOfServiceLink> and <privacyNoticeLin…`
    - Suggest: `dokler ne prekličem naročnine.`
    - The source says the authorization lasts until the user cancels. The target pastes in the imperative/button text 'Cancel subscription', so the consent sentence no longer makes sense.
- `checkbox-confirm-free-trial-with-legal-links` — `payments-next.ftl` — Gender agreement error: 'moje' with the masculine noun 'način'.
    - Current: `moje način plačila`
    - Source: `I authorize { -brand-mozilla } to charge my payment method for the amount shown after the free trial ends on { $endDate }, according to the <termsOfServiceLink>Terms of Service</termsOfServiceLink> and <privacyNoticeLin…`
    - Suggest: `moj način plačila`
    - 'način' is masculine singular accusative, so the possessive must be 'moj'.
- `free-trial-content-trial-ends` — `payments-next.ftl` — The reflexive "se poteče" is ungrammatical; the verb "poteči" (expire) is not reflexive here.
    - Current: `se poteče`
    - Source: `Your free trial ends on { $date }. Update your payment method to keep access after your free trial.`
    - Suggest: `poteče`
    - In Slovenian, "preskus poteče" is correct. The sibling string free-trial-content-trial-expires uses "poteče" without "se".
- `interstitial-offer-turn-back-on` — `payments-next.ftl` — "še preden se konča" ("even before it ends") drops the condition that the subscription can only be turned back on before it ends, and "back" is missing.
    - Current: `Naročnino lahko kadarkoli vklopite, še preden se konča.`
    - Source: `You can turn your subscription back on anytime before it ends.`
    - Suggest: `Naročnino lahko kadarkoli znova vklopite, dokler se ne konča.`
    - The en-US says the subscription can be turned back on any time before it ends. "še preden" means "even/already before", which suggests it can also be done after it ends, so the time limit is lost. The translation also leaves out "back" (znova).
- `next-charge-with-discount-and-tax-payment-method` — `payments-next.ftl` — The word before the date is "dan" ("day", nominative) where "dne" ("on", the adverbial form used with dates) is needed.
    - Current: `dan { $currentPeriodEnd }`
    - Source: `You will save { $discountPercent }% on your next charge of { $nextInvoiceTotal } + { $taxDue } tax to your { $paymentMethod } payment method on { $currentPeriodEnd }.`
    - Suggest: `dne { $currentPeriodEnd }`
    - The source says "on { $currentPeriodEnd }". In Slovenian, "on <date>" is written "dne <date>", as the sibling strings in this batch do. "dan" followed by the date doesn't work in the sentence.
- `next-plan-details-list-price` — `payments-next.ftl` — "List Price" is translated as "Cenik", which means "price list", not the regular price of the plan.
    - Current: `Cenik`
    - Source: `List Price`
    - Suggest: `Redna cena`
    - The en-US label means the standard (non-discounted) price of the plan. "Cenik" in Slovenian means a price list or tariff document, so the label names the wrong thing.
- `paypal-payment-management-page-invalid-description` — `payments-next.ftl` — "po potrebi ukrepajte" (act if needed) makes the required corrective action sound optional.
    - Current: `Za razrešitev težave s plačilom po potrebi ukrepajte.`
    - Source: `There seems to be an error with your { -brand-paypal } account. We need you to take the necessary steps to resolve this payment issue.`
    - Suggest: `Za razrešitev težave s plačilom sprejmite potrebne ukrepe.`
    - The en-US says "We need you to take the necessary steps to resolve this payment issue", which is a request to act. "po potrebi" means "if necessary" and turns it into a conditional suggestion.
- `purchase-details-total-due-label` — `payments-next.ftl` — "Skupaj zapadli" uses a masculine plural adjective with no noun, which doesn't work as a label for the amount owed.
    - Current: `Skupaj zapadli`
    - Source: `Total due`
    - Suggest: `Skupaj za plačilo`
    - "Total due" is the amount the customer owes. The masculine plural "zapadli" doesn't agree with anything in the label. "Skupaj za plačilo" or "Skupaj zapadlo" would be grammatical.
- `subscription-management-your-free-trials-aria` — `payments-next.ftl` — This heading label uses the accusative form ("Vaše brezplačne preskuse") where it needs the nominative.
    - Current: `Vaše brezplačne preskuse`
    - Source: `Your free trials`
    - Suggest: `Vaši brezplačni preskusi`
    - The label is a standalone noun phrase, so it should be in the nominative plural. The matching label "Brezplačni preskusi" in this batch already uses the nominative.
- `upgrade-page-acknowledgment-from-trial` — `payments-next.ftl` — The verb "poteči" is wrongly used with "se".
    - Current: `se bo vaš aktivni brezplačni preskus takoj potekel`
    - Source: `By upgrading, your active free trial will end immediately and you will be charged for your new plan today.`
    - Suggest: `bo vaš aktivni brezplačni preskus takoj potekel`
    - In Slovenian, "poteči" (to expire) does not take "se", so "se bo … potekel" is ungrammatical. Dropping "se" gives correct Slovenian with the same meaning as the en-US "your active free trial will end immediately".
- `auth-error-233` — `settings.ftl` — "Passkey" is translated as "geslo" (password) instead of "ključ za dostop".
    - Current: `Če želite ustvariti geslo`
    - Source: `To create a passkey, set up a screen lock, PIN, fingerprint, or face recognition on your device or security key. Then try again.`
    - Suggest: `Če želite ustvariti ključ za dostop`
    - The en-US says "To create a passkey". "Geslo" means password, and the other passkey strings use "ključ za dostop". As written, users are told the steps are for creating a password.
- `auth-error-233` — `settings.ftl` — "Security key" is in the accusative, so it reads as something to set up instead of the place where the lock is set up.
    - Current: `v napravi ali varnostni ključ`
    - Source: `To create a passkey, set up a screen lock, PIN, fingerprint, or face recognition on your device or security key. Then try again.`
    - Suggest: `v napravi ali varnostnem ključu`
    - The en-US says "on your device or security key". Both nouns should be in the locative after "v".
- `auth-error-238` — `settings.ftl` — "Passkey" is translated as "gesla" (password).
    - Current: `Izziv gesla je spodletel`
    - Source: `Passkey challenge failed`
    - Suggest: `Izziv ključa za dostop je spodletel`
    - The en-US says "Passkey challenge failed". The other passkey strings use "ključ za dostop", and "geslo" means password, so the error names the wrong credential.
- `confirm-totp-reset-password-instruction-v2` — `settings.ftl` — The translation says to reset the password in the authenticator app, not to check the app for a code.
    - Current: `V <strong>aplikaciji za overjanje</strong> ponastavite geslo.`
    - Source: `Check your <strong>authenticator app</strong> to reset your password.`
    - Suggest: `Za ponastavitev gesla preverite <strong>aplikacijo za overjanje</strong>.`
    - The en-US asks the user to check their authenticator app (for the code) in order to reset their password. The Slovenian reads 'In the authenticator app, reset your password', which is an action that can't be done there.
- `delete-sync-data-delete-and-sign-out` — `settings.ftl` — Button uses the polite plural imperative while the sibling buttons on the same screen use the singular command form.
    - Current: `Izbrišite in se odjavite`
    - Source: `Delete and sign out`
    - Suggest: `Izbriši in se odjavi`
    - The other action buttons in this flow are rendered in the singular command form ("Izbriši", "Prekliči", "Nadaljuj"). This button switches to "Izbrišite in se odjavite", which is inconsistent with the button convention on the same surface.
- `firefox-promo-banner-switch-description` — `settings.ftl` — "bring" is translated with "prihranite" (save up/spare) instead of "prinesete".
    - Current: `lahko s seboj prihranite zaznamke`
    - Source: `When you switch to { -brand-firefox }, you can bring your bookmarks, passwords, history and more so you can get to browsing without missing a beat.`
    - Suggest: `lahko s seboj prinesete zaznamke`
    - The en-US says users can bring their bookmarks and passwords with them. "Prihraniti" means to save up or spare, so the sentence becomes nonsensical or misleading.
- `flow-recovery-key-hint-message-v3` — `settings.ftl` — The reflexive clitic "si" is in the wrong place, so the sentence is ungrammatical.
    - Current: `Ta namig si vam bo pomagal zapomniti`
    - Source: `This hint should help you remember where you stored your account recovery key. We can show it to you during the password reset to recover your data.`
    - Suggest: `Ta namig vam bo pomagal, da si boste zapomnili`
    - "si" belongs to the user's remembering ("zapomniti si"), not to the hint. Placing it after "namig" is an error.
- `flow-recovery-key-download-storage-ideas-cloud` — `settings.ftl` — This list item starts lowercase, while the sibling items are capitalized.
    - Current: `zaupanja vredna shramba v oblaku`
    - Source: `Trusted cloud storage`
    - Suggest: `Zaupanja vredna shramba v oblaku`
    - Other items in the same storage-ideas list ("Mapa v varni napravi", "Natisnjena fizična kopija") start with a capital letter.
- `flow-recovery-key-download-storage-ideas-pwd-manager` — `settings.ftl` — This list item starts lowercase, while the sibling items are capitalized.
    - Current: `upravitelj gesel`
    - Source: `Password manager`
    - Suggest: `Upravitelj gesel`
    - Other items in the same storage-ideas list start with a capital letter.
- `flow-setup-2fa-backup-code-dl-save-these-codes` — `settings.ftl` — Relative pronoun does not agree with its singular noun "mestu".
    - Current: `ki si jih boste zapomnili`
    - Source: `Keep these in a place you’ll remember. If you don’t have access to your authenticator app you’ll need to enter one to sign in.`
    - Suggest: `ki si ga boste zapomnili`
    - "mesto" is neuter singular, so the relative clause needs "ga", not the plural "jih".
- `flow-setup-2fa-backup-code-dl-save-these-codes` — `settings.ftl` — The translation says to enter "it" (feminine, pointing to the app) instead of one of the codes.
    - Current: `jo boste morali za prijavo vnesti`
    - Source: `Keep these in a place you’ll remember. If you don’t have access to your authenticator app you’ll need to enter one to sign in.`
    - Suggest: `boste morali za prijavo vnesti eno od njih`
    - The en-US says "you'll need to enter one [of the codes] to sign in". The feminine singular "jo" can only refer to "aplikacija", which turns the instruction into nonsense.
- `flow-setup-2fa-inline-complete-backup-code-info` — `settings.ftl` — The dual and few plural variants reuse the genitive-plural "other" form.
    - Current: `Ostaja še { $count } kod`
    - Source: `{$count ->} [one] { $count } code remaining [other] { $count } codes remaining`
    - Suggest: `[two] Ostajata še { $count } kodi [few] Ostajajo še { $count } kode`
    - Slovenian uses the dual for 2 ("ostajata … kodi") and the nominative plural for 3–4 ("ostajajo … kode"). "Ostaja še 2 kod" is ungrammatical.
- `flow-setup-2fa-prompt-passkey-description` — `settings.ftl` — "passkey" is translated as "geslo" (password), so the string says 2FA won't be needed when signing in with a password.
    - Current: `ob prijavi z geslom`
    - Source: `{ $serviceName } also requires two-step authentication for your { -product-mozilla-account }. After setup, you’ll no longer need it when you sign in with a passkey.`
    - Suggest: `ob prijavi s ključem za dostop`
    - The en-US and the comment refer to signing in with a passkey. The banner string renders passkey as "ključ za dostop". Saying "z geslom" (with a password) misstates when two-step authentication is skipped.
- `force-password-change-info` — `settings.ftl` — "on your account" is translated as "on your device" (Na vaši napravi).
    - Current: `Na vaši napravi { -product-mozilla-account }`
    - Source: `We detected suspicious behavior on your { -product-mozilla-account }. To protect your account, please create a new password. You’ll use this password to sign back in to all of your { -product-mozilla-account } services.`
    - Suggest: `V vašem { -product-mozilla-account }`
    - The source says suspicious behavior was detected on the user's account, not on a device. "napravi" means device.
- `get-data-trio-title-firefox-recovery-key` — `settings.ftl` — The common noun "Računa" is wrongly capitalized in the middle of the phrase.
    - Current: `{ -brand-firefox } Računa`
    - Source: `{ -brand-firefox } account recovery key`
    - Suggest: `{ -brand-firefox } računa`
    - Only the brand name is a proper noun. "Račun" (account) is a common noun, so Slovenian writes it in lower case. Elsewhere this locale writes "račun" in lower case, for example "Ustvari račun".
- `inline-passwordless-sync-setup-description` — `settings.ftl` — "Passkey" is translated as "geslo" (password).
    - Current: `Uporabite to geslo za hitrejšo prijavo.`
    - Source: `Use this passkey to sign in faster.`
    - Suggest: `Uporabite ta ključ za dostop za hitrejšo prijavo.`
    - A passkey is not a password, and the whole flow is about skipping the password. Calling the passkey "geslo" makes the screen contradict itself. The locale uses "ključ" for passkey in inline-passwordless-sync-setup-error-cancelled-description.
- `inline-passwordless-sync-setup-enable-button` — `settings.ftl` — The button says "Enable password" instead of "Enable passkey".
    - Current: `Omogoči geslo`
    - Source: `Enable passkey`
    - Suggest: `Omogoči ključ za dostop`
    - The source says passkey, but "geslo" means password.
- `inline-passwordless-sync-setup-error-cancelled` — `settings.ftl` — "Passkey confirmation" is rendered as "password confirmation".
    - Current: `Potrjevanje gesla se ni končalo`
    - Source: `Passkey confirmation didn’t finish`
    - Suggest: `Potrjevanje s ključem za dostop se ni končalo`
    - The comment says this is the passkey confirmation prompt, but "gesla" means password.
- `inline-passwordless-sync-setup-error-generic-v2` — `settings.ftl` — "Passkey" is rendered as "password", and "sync" is dropped, so the message says sign-in itself failed.
    - Current: `Tega gesla za prijavo nismo mogli omogočiti.`
    - Source: `We couldn’t enable this passkey for sync sign-in. You’ll need your password next time.`
    - Suggest: `Tega ključa za dostop nismo mogli omogočiti za prijavo s sinhronizacijo.`
    - The comment says the user can still sign in with the passkey; only password-free sync failed. The translation says the "password" could not be enabled for sign-in at all.
- `inline-passwordless-sync-setup-success-alert-v2` — `settings.ftl` — "Passkey" is rendered as "password", and "sync sign-in" becomes "synchronization of sign-in".
    - Current: `To geslo je omogočeno za sinhronizacijo prijave`
    - Source: `This passkey is enabled for sync sign-in`
    - Suggest: `Ta ključ za dostop je omogočen za prijavo s sinhronizacijo`
    - Per the comment, "sync sign-in" means signing in with the ability to sync data without a password. The translation says the sign-in itself gets synchronized, and it calls the passkey a password.
- `inline-passwordless-sync-setup-success-banner-v2` — `settings.ftl` — The clitic "je" is in the wrong position after the conjunction "in".
    - Current: `in je sinhronizacija vklopljena`
    - Source: `You’re signed in, and sync is on`
    - Suggest: `in sinhronizacija je vklopljena`
    - In Slovenian the auxiliary clitic cannot come right after "in" at the start of a clause; the word order is ungrammatical.
- `inline-totp-setup-ready-button` — `settings.ftl` — Button label 'Ready' is translated as 'in standby state' instead of a confirmation that the user is ready.
    - Current: `V stanju pripravljenosti.`
    - Source: `Ready`
    - Suggest: `Pripravljen`
    - The en-US 'Ready' is a button the user clicks once they are ready to proceed. 'V stanju pripravljenosti' means 'in standby mode', which describes a device state.
- _…and 38 more._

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
| Term parameter mismatches | 1 |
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
| quotes | `straight-double` 6 | **straight-double** |
| ellipsis | `char` 15 | **char** |
| dash | `em` 1, `en` 17 | **en** |
| nbsp | `total` 2, `space-before-punctuation` 3 | _mixed_ |
| register | `formal` 310 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (98)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 1 |
| 2 | Wrong content (says something other than the English) | 51 |
| 3 | Degraded language (grammar, spelling, terminology) | 43 |
| 4 | Cosmetic (typography, spacing) | 3 |

### A. Functional, markup, variables & plurals

- `terms-privacy-agreement-mozilla-2` — `settings.ftl` — `terms-privacy-agreement-mozilla-2` calls `-product-mozilla-accounts` with ['capitalization'], but that term selects on ['sklon', 'zacetnica']
    - Current: `{ -product-mozilla-accounts }: <mozillaAccountsTos>pogoji uporabe</mozillaAccountsTos> in <mozillaAccountsPrivacy>obvestilo o zasebnosti</mozillaAccountsPrivacy>`
    - Source: `{ -product-mozilla-accounts }: <mozillaAccountsTos>Terms of Service</mozillaAccountsTos> and <mozillaAccountsPrivacy>Privacy Notice</mozillaAccountsPrivacy>`
    - The term falls back to its catch-all variant, so the intended form is never selected.

### B. Mistranslation, reversed meaning, wrong names & brand

- `fraudulentAccountDeletion-content-part2-v2` — `auth.ftl` — 'nakazali' (transferred money) is the wrong verb for 'authorized'.
    - Current: `ali ste to naročnino resnično nakazali vi`
    - Source: `At present, we see that the account was never confirmed. Since this step was not completed, we are not sure if this was an authorized subscription. As a result, the { -product-mozilla-account } registered to this email…`
    - Suggest: `ali ste to naročnino resnično odobrili vi`
    - The source says Mozilla is unsure whether the subscription was authorized. 'nakazati' means to make a money transfer, which does not express authorization.
- `subscriptionCancellation-freeTrial-content` — `auth.ftl` — "v višini" (in the amount of) wrongly turns the product name into an amount.
    - Current: `brezplačen preskus v višini { $productName }`
    - Source: `Your free trial of { $productName } has been canceled. Your access will end on { $trialEndDateOnly }. You will not be charged.`
    - Suggest: `brezplačen preskus { $productName }`
    - The source says "free trial of {product}", but "v višini" means "in the amount of". The subject line correctly uses "brezplačen preskus { $productName }".
- `subscriptionEndingReminder-content-line2-v2` — `auth.ftl` — "ostanite prijavljeni" says "stay signed in" (and uses the imperative) instead of "you can stay subscribed".
    - Current: `lahko ostanite prijavljeni v`
    - Source: `If you’d like to continue using { $productName }, you can stay subscribed in <a data-l10n-name="subscriptionEndingReminder-subscription-management">Subscription Management</a> before <strong>{ $serviceLastActiveDateOnly…`
    - Suggest: `lahko ostanete naročeni v`
    - The source says "you can stay subscribed". "prijavljeni" means signed in, and "lahko" needs the present-tense "ostanete", not the imperative "ostanite". The plaintext version correctly reads "lahko ostanete naročeni".
- `subscriptionRenewalReminder-content-charge-with-tax-default` — `auth.ftl` — The clause says the tax 'will be transferred to your account' instead of saying the payment method will be charged.
    - Current: `in način plačila v višini { $invoiceTotalExcludingTax } + { $invoiceTax } davek bo priveden na vaš račun`
    - Source: `At that time, { -brand-mozilla } will renew your subscription and a charge of { $invoiceTotalExcludingTax } + { $invoiceTax } tax will be applied to the payment method on your account.`
    - Suggest: `in plačilnemu sredstvu v vašem računu bo zaračunal { $invoiceTotalExcludingTax } + { $invoiceTax } davka`
    - The en-US means the user's payment method will be charged. 'Bo priveden na vaš račun' reads as money arriving in the account. The sentence is also ungrammatical.
- `subscriptionUpgrade-content-subscription-next-bill-change` — `auth.ftl` — The imperfective "spreminjala" says the price will keep changing, not that it will change once.
    - Current: `se bo cena naročnine spreminjala`
    - Source: `Starting with your next bill, the price of your subscription will change.`
    - Suggest: `se bo cena naročnine spremenila`
    - en-US means one change starting with the next bill. The imperfective aspect means 'will be changing', which suggests repeated or ongoing changes.
- `cadReminderSecond-description-sync` — `emails.ftl` — The Slovenian drops "open tabs" from the list of things that sync.
    - Current: `Sinhronizirajte svoje zaznamke, gesla in ostale podatke`
    - Source: `Sync your bookmarks, passwords, open tabs and more — everywhere you use { -brand-firefox }.`
    - Suggest: `Sinhronizirajte svoje zaznamke, gesla, odprte zavihke in drugo`
    - The en-US lists bookmarks, passwords, open tabs and more. The translation lists only bookmarks, passwords and other data, so open tabs, one of the named features, is missing.
- `postChangePrimary-description-2` — `emails.ftl` — The translation is cut off after "ter", so "sign-in confirmations" is missing.
    - Current: `varnostnih obvestil ter`
    - Source: `You have successfully changed your primary email to { $email }. This address is now your username for signing in to your { -product-mozilla-account }, as well as receiving security notifications and sign-in confirmation…`
    - Suggest: `varnostnih obvestil ter potrditev prijave.`
    - The en-US says the address is also used for receiving security notifications and sign-in confirmations. The Slovenian stops after "ter" ("and"), leaving an unfinished sentence that drops the sign-in confirmations.
- `already-canceling-title` — `payments-next.ftl` — The title says the subscription has already ended, but it is only set to end.
    - Current: `Vaša naročnina se je končala`
    - Source: `Your subscription is set to end`
    - Suggest: `Vaša naročnina se bo iztekla`
    - en-US 'is set to end' is about a future end. The translation says it has already ended, which contradicts the message beside it saying access continues until a date.
- `checkbox-confirm-free-trial-with-legal-links` — `payments-next.ftl` — The closing clause 'until I cancel my subscription' was replaced by the button label 'Prekliči naročnino'.
    - Current: `do Prekliči naročnino.`
    - Source: `I authorize { -brand-mozilla } to charge my payment method for the amount shown after the free trial ends on { $endDate }, according to the <termsOfServiceLink>Terms of Service</termsOfServiceLink> and <privacyNoticeLin…`
    - Suggest: `dokler ne prekličem naročnine.`
    - The source says the authorization lasts until the user cancels. The target pastes in the imperative/button text 'Cancel subscription', so the consent sentence no longer makes sense.
- `interstitial-offer-turn-back-on` — `payments-next.ftl` — "še preden se konča" ("even before it ends") drops the condition that the subscription can only be turned back on before it ends, and "back" is missing.
    - Current: `Naročnino lahko kadarkoli vklopite, še preden se konča.`
    - Source: `You can turn your subscription back on anytime before it ends.`
    - Suggest: `Naročnino lahko kadarkoli znova vklopite, dokler se ne konča.`
    - The en-US says the subscription can be turned back on any time before it ends. "še preden" means "even/already before", which suggests it can also be done after it ends, so the time limit is lost. The translation also leaves out "back" (znova).
- `next-plan-details-list-price` — `payments-next.ftl` — "List Price" is translated as "Cenik", which means "price list", not the regular price of the plan.
    - Current: `Cenik`
    - Source: `List Price`
    - Suggest: `Redna cena`
    - The en-US label means the standard (non-discounted) price of the plan. "Cenik" in Slovenian means a price list or tariff document, so the label names the wrong thing.
- `paypal-payment-management-page-invalid-description` — `payments-next.ftl` — "po potrebi ukrepajte" (act if needed) makes the required corrective action sound optional.
    - Current: `Za razrešitev težave s plačilom po potrebi ukrepajte.`
    - Source: `There seems to be an error with your { -brand-paypal } account. We need you to take the necessary steps to resolve this payment issue.`
    - Suggest: `Za razrešitev težave s plačilom sprejmite potrebne ukrepe.`
    - The en-US says "We need you to take the necessary steps to resolve this payment issue", which is a request to act. "po potrebi" means "if necessary" and turns it into a conditional suggestion.
- `auth-error-233` — `settings.ftl` — "Passkey" is translated as "geslo" (password) instead of "ključ za dostop".
    - Current: `Če želite ustvariti geslo`
    - Source: `To create a passkey, set up a screen lock, PIN, fingerprint, or face recognition on your device or security key. Then try again.`
    - Suggest: `Če želite ustvariti ključ za dostop`
    - The en-US says "To create a passkey". "Geslo" means password, and the other passkey strings use "ključ za dostop". As written, users are told the steps are for creating a password.
- `auth-error-238` — `settings.ftl` — "Passkey" is translated as "gesla" (password).
    - Current: `Izziv gesla je spodletel`
    - Source: `Passkey challenge failed`
    - Suggest: `Izziv ključa za dostop je spodletel`
    - The en-US says "Passkey challenge failed". The other passkey strings use "ključ za dostop", and "geslo" means password, so the error names the wrong credential.
- `confirm-totp-reset-password-instruction-v2` — `settings.ftl` — The translation says to reset the password in the authenticator app, not to check the app for a code.
    - Current: `V <strong>aplikaciji za overjanje</strong> ponastavite geslo.`
    - Source: `Check your <strong>authenticator app</strong> to reset your password.`
    - Suggest: `Za ponastavitev gesla preverite <strong>aplikacijo za overjanje</strong>.`
    - The en-US asks the user to check their authenticator app (for the code) in order to reset their password. The Slovenian reads 'In the authenticator app, reset your password', which is an action that can't be done there.
- `firefox-promo-banner-switch-description` — `settings.ftl` — "bring" is translated with "prihranite" (save up/spare) instead of "prinesete".
    - Current: `lahko s seboj prihranite zaznamke`
    - Source: `When you switch to { -brand-firefox }, you can bring your bookmarks, passwords, history and more so you can get to browsing without missing a beat.`
    - Suggest: `lahko s seboj prinesete zaznamke`
    - The en-US says users can bring their bookmarks and passwords with them. "Prihraniti" means to save up or spare, so the sentence becomes nonsensical or misleading.
- `flow-setup-2fa-backup-code-dl-save-these-codes` — `settings.ftl` — The translation says to enter "it" (feminine, pointing to the app) instead of one of the codes.
    - Current: `jo boste morali za prijavo vnesti`
    - Source: `Keep these in a place you’ll remember. If you don’t have access to your authenticator app you’ll need to enter one to sign in.`
    - Suggest: `boste morali za prijavo vnesti eno od njih`
    - The en-US says "you'll need to enter one [of the codes] to sign in". The feminine singular "jo" can only refer to "aplikacija", which turns the instruction into nonsense.
- `flow-setup-2fa-prompt-passkey-description` — `settings.ftl` — "passkey" is translated as "geslo" (password), so the string says 2FA won't be needed when signing in with a password.
    - Current: `ob prijavi z geslom`
    - Source: `{ $serviceName } also requires two-step authentication for your { -product-mozilla-account }. After setup, you’ll no longer need it when you sign in with a passkey.`
    - Suggest: `ob prijavi s ključem za dostop`
    - The en-US and the comment refer to signing in with a passkey. The banner string renders passkey as "ključ za dostop". Saying "z geslom" (with a password) misstates when two-step authentication is skipped.
- `force-password-change-info` — `settings.ftl` — "on your account" is translated as "on your device" (Na vaši napravi).
    - Current: `Na vaši napravi { -product-mozilla-account }`
    - Source: `We detected suspicious behavior on your { -product-mozilla-account }. To protect your account, please create a new password. You’ll use this password to sign back in to all of your { -product-mozilla-account } services.`
    - Suggest: `V vašem { -product-mozilla-account }`
    - The source says suspicious behavior was detected on the user's account, not on a device. "napravi" means device.
- `inline-passwordless-sync-setup-description` — `settings.ftl` — "Passkey" is translated as "geslo" (password).
    - Current: `Uporabite to geslo za hitrejšo prijavo.`
    - Source: `Use this passkey to sign in faster.`
    - Suggest: `Uporabite ta ključ za dostop za hitrejšo prijavo.`
    - A passkey is not a password, and the whole flow is about skipping the password. Calling the passkey "geslo" makes the screen contradict itself. The locale uses "ključ" for passkey in inline-passwordless-sync-setup-error-cancelled-description.
- `inline-passwordless-sync-setup-enable-button` — `settings.ftl` — The button says "Enable password" instead of "Enable passkey".
    - Current: `Omogoči geslo`
    - Source: `Enable passkey`
    - Suggest: `Omogoči ključ za dostop`
    - The source says passkey, but "geslo" means password.
- `inline-passwordless-sync-setup-error-cancelled` — `settings.ftl` — "Passkey confirmation" is rendered as "password confirmation".
    - Current: `Potrjevanje gesla se ni končalo`
    - Source: `Passkey confirmation didn’t finish`
    - Suggest: `Potrjevanje s ključem za dostop se ni končalo`
    - The comment says this is the passkey confirmation prompt, but "gesla" means password.
- `inline-passwordless-sync-setup-error-generic-v2` — `settings.ftl` — "Passkey" is rendered as "password", and "sync" is dropped, so the message says sign-in itself failed.
    - Current: `Tega gesla za prijavo nismo mogli omogočiti.`
    - Source: `We couldn’t enable this passkey for sync sign-in. You’ll need your password next time.`
    - Suggest: `Tega ključa za dostop nismo mogli omogočiti za prijavo s sinhronizacijo.`
    - The comment says the user can still sign in with the passkey; only password-free sync failed. The translation says the "password" could not be enabled for sign-in at all.
- `inline-passwordless-sync-setup-success-alert-v2` — `settings.ftl` — "Passkey" is rendered as "password", and "sync sign-in" becomes "synchronization of sign-in".
    - Current: `To geslo je omogočeno za sinhronizacijo prijave`
    - Source: `This passkey is enabled for sync sign-in`
    - Suggest: `Ta ključ za dostop je omogočen za prijavo s sinhronizacijo`
    - Per the comment, "sync sign-in" means signing in with the ability to sync data without a password. The translation says the sign-in itself gets synchronized, and it calls the passkey a password.
- `inline-totp-setup-ready-button` — `settings.ftl` — Button label 'Ready' is translated as 'in standby state' instead of a confirmation that the user is ready.
    - Current: `V stanju pripravljenosti.`
    - Source: `Ready`
    - Suggest: `Pripravljen`
    - The en-US 'Ready' is a button the user clicks once they are ready to proceed. 'V stanju pripravljenosti' means 'in standby mode', which describes a device state.
- `pair-unsupported-hint-step-app-menu` — `settings.ftl` — "meni aplikacij" (genitive plural) means "menu of applications" rather than the app menu of the Firefox app.
    - Current: `meni aplikacij`
    - Source: `Tap the <b>app menu</b>`
    - Suggest: `meni aplikacije`
    - The source refers to Firefox's app menu, the menu of the single app. "aplikacij" is genitive plural and reads as "applications menu"; the singular "aplikacije" is needed.
- `passkey-authentication-error-not-allowed` — `settings.ftl` — Passkey is translated as "geslo" (password).
    - Current: `Prijava z geslom je spodletela`
    - Source: `Sign-in with passkey failed or is unavailable. Try again or choose another method.`
    - Suggest: `Prijava s ključem za dostop je spodletela`
    - The source says passkey, not password. Other strings translate passkey as "ključ za dostop". Calling it a password misleads the user about which sign-in method failed.
- `passkey-authentication-error-not-allowed-existing` — `settings.ftl` — Passkey setup is translated as password setup.
    - Current: `Nastavitev gesla`
    - Source: `Passkey setup isn’t available with this device. Please try again or choose another method.`
    - Suggest: `Nastavitev ključa za dostop`
    - "Passkey setup" is not setting up a password. The locale uses "ključ za dostop" for passkey elsewhere.
- `passkey-authentication-error-security` — `settings.ftl` — Passkeys is translated as "Gesli" (passwords), and the case form is also wrong.
    - Current: `Gesli na tej strani ni mogoče uporabiti`
    - Source: `Passkeys can’t be used on this page. Check you’re on the correct secure site and try again.`
    - Suggest: `Ključev za dostop na tej strani ni mogoče uporabiti`
    - The source says passkeys, not passwords. "Gesli" is also not the genitive this negated construction needs. The locale uses "ključ za dostop" elsewhere.
- `passkey-authentication-error-timeout` — `settings.ftl` — Passkey request is translated as a password request.
    - Current: `zahtevanje gesla`
    - Source: `Passkey request timed out. Please try again.`
    - Suggest: `zahtevo za ključ za dostop`
    - The source refers to a passkey request. "Geslo" means password, which is a different credential.
- `passkey-authentication-error-timeout-v2` — `settings.ftl` — Passkey sign-in is translated as password sign-in.
    - Current: `prijavo z geslom`
    - Source: `Passkey sign-in timed out. Try again.`
    - Suggest: `prijavo s ključem za dostop`
    - The source says passkey sign-in. Signing in with a password is a different method.
- `passkey-authentication-trouble-heading` — `settings.ftl` — Passkey is translated as "geslo" (password), so the heading reads "Couldn't sign in with a password".
    - Current: `Prijava z geslom ni mogoča`
    - Source: `Couldn’t sign in with a passkey`
    - Suggest: `Prijava s ključem za dostop ni mogoča`
    - en-US says sign-in with a passkey failed. "Geslo" means password, which is a different credential, and other strings in the batch use "ključ za dostop".
- `passkey-authentication-trouble-link` — `settings.ftl` — "How to use passkeys" is rendered as "How to use passwords".
    - Current: `Kako uporabljati gesla`
    - Source: `How to use passkeys`
    - Suggest: `Kako uporabljati ključe za dostop`
    - "Gesla" means passwords. The link opens a SUMO article about passkeys.
- `passkey-delete-modal-content-v3` — `settings.ftl` — The passkey being deleted is called "geslo" (password), so the dialog contradicts itself by then suggesting sign-in with a password.
    - Current: `To geslo bo odstranjeno iz vašega računa. Prijaviti se boste morali z geslom, drugim ključem ali povezanim računom.`
    - Source: `This passkey will be removed from your account. You’ll need to sign in using a password, another passkey, or linked account.`
    - Suggest: `Ta ključ za dostop bo odstranjen iz vašega računa. Prijaviti se boste morali z geslom, drugim ključem za dostop ali povezanim računom.`
    - en-US says the passkey will be removed. The Slovenian says a password will be removed, which misleads the user about what is being deleted.
- `passkey-registration-canceled-v2` — `settings.ftl` — "Passkey setup" is rendered as "password setup".
    - Current: `Nastavitev gesla`
    - Source: `Passkey setup timed out or was cancelled.`
    - Suggest: `Nastavitev ključa za dostop`
    - "Geslo" means password. The rest of the batch uses "ključ za dostop" for passkey.
- `passkey-registration-error-constraint` — `settings.ftl` — "Passkey setup" is rendered as "password setup".
    - Current: `Nastavitev gesla ni na voljo`
    - Source: `Passkey setup isn’t available with this device. Try another method or device.`
    - Suggest: `Nastavitev ključa za dostop ni na voljo`
    - "Geslo" means password, not passkey.
- `passkey-registration-error-could-not-complete` — `settings.ftl` — "Passkey setup" is rendered as "password setup".
    - Current: `Nastavitev gesla ni bila končana`
    - Source: `Passkey setup couldn’t be completed. Try a different method or device.`
    - Suggest: `Nastavitev ključa za dostop ni bila končana`
    - "Geslo" means password, not passkey.
- `passkey-registration-error-invalid-state` — `settings.ftl` — Passkey is rendered as "geslo" (password), and the two alternative actions are merged into "use it for signing in or for adding another".
    - Current: `To geslo je že registrirano. Uporabite ga za prijavo ali dodajanje drugega gesla.`
    - Source: `This passkey is already registered. Use it to sign in or add a different passkey.`
    - Suggest: `Ta ključ za dostop je že registriran. Uporabite ga za prijavo ali dodajte drug ključ za dostop.`
    - en-US offers two options: use this passkey to sign in, or add a different passkey. The Slovenian talks about passwords and wrongly suggests using the existing one to add another.
- `passkey-registration-error-not-allowed-existing` — `settings.ftl` — "Passkey setup" is rendered as "password setup".
    - Current: `Nastavitev gesla ni na voljo`
    - Source: `Passkey setup isn’t available with this device. Either the device has already been registered or the setup process was cancelled.`
    - Suggest: `Nastavitev ključa za dostop ni na voljo`
    - "Geslo" means password, not passkey.
- `passkey-registration-error-security` — `settings.ftl` — "Passkeys can't be set up" is rendered as "passwords can't be set up".
    - Current: `ni mogoče nastaviti gesel`
    - Source: `Passkeys can’t be set up on this page. Use the secure site and try again.`
    - Suggest: `ni mogoče nastaviti ključev za dostop`
    - "Gesel" means passwords, not passkeys.
- `passkey-registration-error-unexpected` — `settings.ftl` — "Passkey setup" is rendered as "password setup".
    - Current: `Nastavitev gesla ni uspela`
    - Source: `Passkey setup failed. Try again or choose another method.`
    - Suggest: `Nastavitev ključa za dostop ni uspela`
    - "Geslo" means password, not passkey.
- `passkey-row-action-create-label` — `settings.ftl` — The screen reader label "Create passkey" is rendered as "Create password".
    - Current: `Ustvari geslo`
    - Source: `Create passkey`
    - Suggest: `Ustvari ključ za dostop`
    - "Geslo" means password. Screen reader users would be told the button creates a password.
- `password-reset-alternatives-body` — `settings.ftl` — "a passkey" is translated as "geslom" (password) instead of passkey.
    - Current: `ali geslom`
    - Source: `<signInLink>Try signing in with { -brand-google }, { -brand-apple }, or a passkey instead.</signInLink> Or enter your email and we’ll send you a code to reset your password.`
    - Suggest: `ali ključem za dostop`
    - The en-US offers a passkey as an alternative to the password being reset. "Geslo" means password, which makes no sense here, since the user has forgotten it. Elsewhere in the batch passkey is rendered "ključ za dostop".
- `password-reset-warning-signed-in-device-description` — `settings.ftl` — "on that device" is rendered as "v tej napravi" (on this device), which points the user to the wrong device.
    - Current: `se prijavite v tej napravi`
    - Source: `Your browser data may be available. Reset your password, then sign in on that device to restore and sync your data.`
    - Suggest: `se prijavite v tisti napravi`
    - The source tells the user to sign in on the other device that is still signed in. "Tej" means the current device, which reverses the instruction.
- `recent-activity-account-passkey-wrap-deleted` — `settings.ftl` — "Passkey" is rendered as "gesel" (passwords), so the entry says password sync access was removed.
    - Current: `Dostop za sinhronizacijo gesel je odstranjen`
    - Source: `Passkey sync access removed`
    - Suggest: `Dostop ključa za dostop do sinhronizacije je odstranjen`
    - The source and the developer comment are about a passkey losing its access to synced data. "sinhronizacijo gesel" means "syncing of passwords". Elsewhere in this batch "passkey" is translated as "ključ za dostop".
- `recent-activity-account-passkey-wrap-deletion-failure` — `settings.ftl` — "Passkey" is rendered as "gesel" (passwords) instead of the passkey term.
    - Current: `Odstranjevanje dostopa za sinhronizacijo gesel ni uspelo`
    - Source: `Passkey sync access removal failed`
    - Suggest: `Odstranjevanje dostopa ključa za dostop do sinhronizacije ni uspelo`
    - The source says the passkey's sync access could not be removed. The translation instead talks about password sync, and does not use the term "ključ za dostop" that the rest of the batch uses.
- `recent-activity-account-passkey-wrap-invalidated` — `settings.ftl` — "Passkey" is rendered as "gesel" (passwords), so the entry says password sync access was removed after the reset.
    - Current: `Dostop za sinhronizacijo gesel je bil po ponastavitvi gesla odstranjen`
    - Source: `Passkey sync access removed after password reset`
    - Suggest: `Dostop ključa za dostop do sinhronizacije je bil po ponastavitvi gesla odstranjen`
    - Per the developer comment, after a password reset the passkeys lose their sync access and have to be set up again. "sinhronizacijo gesel" means "password sync", which is the wrong subject.
- `recent-activity-unknown` — `settings.ftl` — "Drugačna" means "different/dissimilar", not "other" in the sense of remaining/unspecified activity.
    - Current: `Drugačna dejavnost v računu`
    - Source: `Other account activity`
    - Suggest: `Druga dejavnost v računu`
    - The source "Other account activity" is a label for any activity whose details are unknown (per the comment). Slovenian "druga" means "other". "Drugačna" means "of a different kind", which suggests the activity is unusual.
- `se-delete-email-error-2` — `settings.ftl` — "Email" here means the secondary email address, but it was translated as "sporočila" (email message).
    - Current: `pri brisanju tega sporočila je prišlo do težave`
    - Source: `Sorry, there was a problem deleting this email`
    - Suggest: `pri brisanju tega e-poštnega naslova je prišlo do težave`
    - In the secondary-email settings (se-*), "this email" means the email address being removed, which the neighbouring se-cannot-refresh-email renders as "e-poštnega naslova". "Sporočilo" means a message, so the error describes deleting a message instead of an address.
- `signin-passkey-fallback-body` — `settings.ftl` — "Passkey" is translated as "geslo" (password), so the sentence asks for a password when using a password.
    - Current: `pri uporabi tega gesla vnesti svoje geslo`
    - Source: `To keep your data safe, you need to enter your password when you use this passkey.`
    - Suggest: `pri uporabi tega ključa za dostop vnesti svoje geslo`
    - The en-US contrasts a passkey with the password. Translating both as "geslo" makes the guidance confusing and wrong.
- `signin-passkey-fallback-no-prf-description` — `settings.ftl` — "Passkey" is translated as "gesla" (password).
    - Current: `ne moreta uporabiti gesla za prijavo`
    - Source: `This browser or device can’t use your passkey to sign in to sync on its own.`
    - Suggest: `ne moreta uporabiti vašega ključa za dostop za prijavo`
    - The source and the developer comment are about a passkey, not a password. This is the same screen that then asks for the password.
- `signin-passkey-fallback-unwrap-failed-heading` — `settings.ftl` — "Passkey" is rendered as "gesla" and the sentence is ungrammatical ("of your password it was not possible to unlock sync").
    - Current: `Vašega gesla ni bilo mogoče odkleniti sinhronizacije`
    - Source: `Your passkey couldn’t unlock sync`
    - Suggest: `Vaš ključ za dostop ni mogel odkleniti sinhronizacije`
    - The en-US says "Your passkey couldn’t unlock sync". The translation names the wrong credential, and the genitive construction makes the passkey the object rather than the subject.
- `signup-passwordless-code-page-title` — `settings.ftl` — The tab title for the email-code sign-up page says "sign in" ("Prijavite se") instead of "sign up".
    - Current: `Prijavite se z e-poštno kodo`
    - Source: `Sign up with email code`
    - Suggest: `Registrirajte se z e-poštno kodo`
    - The developer comment says this page is where the user signs up for an account using an emailed code. "Prijavite se" is how this surface renders sign-in, so users could mistake account creation for signing in.

### C. Grammar, agreement & spelling

- `freeTrialEndingReminder-content-charge-total` — `auth.ftl` — 'Skupaj zapadlosti' is ungrammatical and does not mean 'Total due on'.
    - Current: `Skupaj zapadlosti { $serviceLastActiveDateOnly }`
    - Source: `Total due on { $serviceLastActiveDateOnly }: { $invoiceTotal }`
    - Suggest: `Skupaj za plačilo dne { $serviceLastActiveDateOnly }`
    - 'zapadlosti' is a genitive noud ('of maturity') that has no grammatical link to 'Skupaj' or to the date. The source means 'total amount due on <date>'.
- `freeTrialEndingReminder-content-charge-total-2` — `auth.ftl` — 'Skupaj zapadlosti' is ungrammatical and does not mean 'Total due on'.
    - Current: `Skupaj zapadlosti { $serviceLastActiveDateOnly }`
    - Source: `Total due on { $serviceLastActiveDateOnly }`
    - Suggest: `Skupaj za plačilo dne { $serviceLastActiveDateOnly }`
    - Same broken phrase as the -charge-total string. The source means 'total amount due on <date>'.
- `freeTrialEndingReminder-content-signature` — `auth.ftl` — Signature line starts with a lowercase letter.
    - Current: `ekipa { $productName }`
    - Source: `The { $productName } team`
    - Suggest: `Ekipa { $productName }`
    - The signature is on its own line after 'Lep pozdrav,', so it needs a capital letter.
- `freeTrialEndingReminder-content-trial-ending` — `auth.ftl` — Sentence starts with a lowercase letter and drops 'Your'.
    - Current: `brezplačno preskusno obdobje se bo končalo`
    - Source: `Your free trial is scheduled to end on <strong>{ $serviceLastActiveDateOnly }</strong>.`
    - Suggest: `Vaše brezplačno preskusno obdobje se bo končalo`
    - This is a standalone sentence in the email. A Slovenian sentence must start with a capital letter, and the source's 'Your' is missing.
- `freeTrialEndingReminder-content-trial-ending-plaintext` — `auth.ftl` — Sentence starts with a lowercase letter and drops 'Your'.
    - Current: `brezplačno preskusno obdobje se bo končalo`
    - Source: `Your free trial is scheduled to end on { $serviceLastActiveDateOnly }.`
    - Suggest: `Vaše brezplačno preskusno obdobje se bo končalo`
    - This is a standalone sentence. A Slovenian sentence must start with a capital letter.
- `subscriptionCancellation-freeTrial-content` — `auth.ftl` — Wrong case with "zaračunati": the person charged takes the dative, not the accusative.
    - Current: `Vas ne bomo zaračunali.`
    - Source: `Your free trial of { $productName } has been canceled. Your access will end on { $trialEndDateOnly }. You will not be charged.`
    - Suggest: `Ne bomo vam zaračunali.`
    - In standard Slovenian you say "zaračunati komu" (to charge someone), which needs the dative "vam". "Vas" is accusative and is wrong here.
- `subscriptionEndingReminder-content-line2-v2` — `auth.ftl` — Wrong case after "v": accusative "Upravljanje" where the locative is needed.
    - Current: `Upravljanje naročnin</a>`
    - Source: `If you’d like to continue using { $productName }, you can stay subscribed in <a data-l10n-name="subscriptionEndingReminder-subscription-management">Subscription Management</a> before <strong>{ $serviceLastActiveDateOnly…`
    - Suggest: `Upravljanju naročnin</a>`
    - When "v" means location ("in"), it takes the locative case. The plaintext version correctly uses "v Upravljanju naročnin".
- `subscriptionRenewalReminder-content-charge-with-tax-day` — `auth.ftl` — The second clause is broken: it makes 'način plačila' (payment method) the amount, and the verb 'bo pripisal' has no proper subject.
    - Current: `in način plačila v višini { $invoiceTotalExcludingTax } + { $invoiceTax } davek bo pripisal plačilu v vašem računu`
    - Source: `At that time, { -brand-mozilla } will renew your daily subscription and a charge of { $invoiceTotalExcludingTax } + { $invoiceTax } tax will be applied to the payment method on your account.`
    - Suggest: `in plačilnemu sredstvu v vašem računu bo zaračunal { $invoiceTotalExcludingTax } + { $invoiceTax } davka`
    - The en-US says a charge of amount + tax will be applied to the payment method. The Slovenian doesn't parse and doesn't say that the payment method will be charged.
- `subscriptionRenewalReminder-content-charge-with-tax-week` — `auth.ftl` — 'Plačilo … bo pripisalo plačilnemu sredstvu' (the payment will assign to the payment method) is ungrammatical, and 'davek' has the wrong case.
    - Current: `plačilo { $invoiceTotalExcludingTax } + { $invoiceTax } davek bo pripisalo plačilnemu sredstvu v vašem računu`
    - Source: `At that time, { -brand-mozilla } will renew your weekly subscription and a charge of { $invoiceTotalExcludingTax } + { $invoiceTax } tax will be applied to the payment method on your account.`
    - Suggest: `plačilnemu sredstvu v vašem računu bo zaračunal { $invoiceTotalExcludingTax } + { $invoiceTax } davka`
    - The en-US says a charge will be applied to the payment method. In the Slovenian the active verb has no object, which leaves the sentence broken.
- `subscriptionReplaced-content-replaced` — `auth.ftl` — The masculine noun 'sveženj' is given a non-existent form 'svežnjo', and the adjectives around it are wrongly feminine.
    - Current: `vašo novo svežnjo`
    - Source: `Your individual { $productName } subscription has been replaced and is now included in your new bundle.`
    - Suggest: `vaš novi sveženj`
    - 'Bundle' is translated as 'sveženj', which is masculine. After 'v' (into) it needs the accusative 'vaš novi sveženj'. 'Svežnjo' is not a form of the word, and 'vašo novo' has the wrong gender.
- `inactiveAccountFirstWarning-impact` — `emails.ftl` — The verb "bo" is singular, but its subject "vaš račun in osebni podatki" is plural.
    - Current: `Zaradi nedejavnosti bo vaš račun`
    - Source: `Your account and your personal data will be permanently deleted on <strong>{ $deletionDate }</strong> because you haven’t been active.`
    - Suggest: `Zaradi nedejavnosti bodo vaš račun`
    - The subject joins two nouns, and "podatki" is plural, so the auxiliary must be "bodo" to match the plural participle "izbrisani". The matching string inactiveAccountSecondWarning-impact already uses "bodo".
- `postAddRecoveryPhone-preview` — `emails.ftl` — Wrong form of the preposition: it should be "z", not "s", before a vowel.
    - Current: `s overjanjem`
    - Source: `Account protected by two-step authentication`
    - Suggest: `z overjanjem`
    - In Slovenian, "s" is used only before voiceless consonants. "overjanjem" starts with a vowel, so it needs "z".
- `postChangeRecoveryPhone-preview` — `emails.ftl` — Wrong preposition form: "s" before a vowel-initial word must be "z".
    - Current: `s overjanjem`
    - Source: `Account protected by two-step authentication`
    - Suggest: `z overjanjem`
    - In Slovenian "s" is used only before voiceless consonants. "overjanjem" starts with a vowel, so the correct form is "z".
- `postRemovePasskey-title` — `emails.ftl` — Common noun "Ključ" is wrongly capitalised in the middle of a sentence.
    - Current: `svoj Ključ za dostop`
    - Source: `You deleted your passkey`
    - Suggest: `svoj ključ za dostop`
    - "ključ za dostop" is a common noun and is lowercase in the other strings. A capital letter mid-sentence is a spelling error.
- `postRemoveRecoveryPhone-preview` — `emails.ftl` — Wrong preposition form: "s" before a vowel-initial word must be "z".
    - Current: `s overjanjem`
    - Source: `Account protected by two-step authentication`
    - Suggest: `z overjanjem`
    - In Slovenian "s" is used only before voiceless consonants. "overjanjem" starts with a vowel, so the correct form is "z".
- `recovery-subject` — `emails.ftl` — The non-reflexive possessive "vaše" is used where the subject is the addressee, and standard Slovenian requires reflexive "svoje" there.
    - Current: `Ponastavite vaše geslo`
    - Source: `Reset your password`
    - Suggest: `Ponastavite svoje geslo`
    - In Slovenian, when the owner is the grammatical subject (here the implied "vi" of the imperative), the possessive should be the reflexive "svoj". "vaše" is a normative error, and other strings in this file correctly use "svojega".
- `checkbox-confirm-free-trial-with-legal-links` — `payments-next.ftl` — Gender agreement error: 'moje' with the masculine noun 'način'.
    - Current: `moje način plačila`
    - Source: `I authorize { -brand-mozilla } to charge my payment method for the amount shown after the free trial ends on { $endDate }, according to the <termsOfServiceLink>Terms of Service</termsOfServiceLink> and <privacyNoticeLin…`
    - Suggest: `moj način plačila`
    - 'način' is masculine singular accusative, so the possessive must be 'moj'.
- `free-trial-content-trial-ends` — `payments-next.ftl` — The reflexive "se poteče" is ungrammatical; the verb "poteči" (expire) is not reflexive here.
    - Current: `se poteče`
    - Source: `Your free trial ends on { $date }. Update your payment method to keep access after your free trial.`
    - Suggest: `poteče`
    - In Slovenian, "preskus poteče" is correct. The sibling string free-trial-content-trial-expires uses "poteče" without "se".
- `next-charge-with-discount-and-tax-payment-method` — `payments-next.ftl` — The word before the date is "dan" ("day", nominative) where "dne" ("on", the adverbial form used with dates) is needed.
    - Current: `dan { $currentPeriodEnd }`
    - Source: `You will save { $discountPercent }% on your next charge of { $nextInvoiceTotal } + { $taxDue } tax to your { $paymentMethod } payment method on { $currentPeriodEnd }.`
    - Suggest: `dne { $currentPeriodEnd }`
    - The source says "on { $currentPeriodEnd }". In Slovenian, "on <date>" is written "dne <date>", as the sibling strings in this batch do. "dan" followed by the date doesn't work in the sentence.
- `purchase-details-total-due-label` — `payments-next.ftl` — "Skupaj zapadli" uses a masculine plural adjective with no noun, which doesn't work as a label for the amount owed.
    - Current: `Skupaj zapadli`
    - Source: `Total due`
    - Suggest: `Skupaj za plačilo`
    - "Total due" is the amount the customer owes. The masculine plural "zapadli" doesn't agree with anything in the label. "Skupaj za plačilo" or "Skupaj zapadlo" would be grammatical.
- `subscription-management-your-free-trials-aria` — `payments-next.ftl` — This heading label uses the accusative form ("Vaše brezplačne preskuse") where it needs the nominative.
    - Current: `Vaše brezplačne preskuse`
    - Source: `Your free trials`
    - Suggest: `Vaši brezplačni preskusi`
    - The label is a standalone noun phrase, so it should be in the nominative plural. The matching label "Brezplačni preskusi" in this batch already uses the nominative.
- `upgrade-page-acknowledgment-from-trial` — `payments-next.ftl` — The verb "poteči" is wrongly used with "se".
    - Current: `se bo vaš aktivni brezplačni preskus takoj potekel`
    - Source: `By upgrading, your active free trial will end immediately and you will be charged for your new plan today.`
    - Suggest: `bo vaš aktivni brezplačni preskus takoj potekel`
    - In Slovenian, "poteči" (to expire) does not take "se", so "se bo … potekel" is ungrammatical. Dropping "se" gives correct Slovenian with the same meaning as the en-US "your active free trial will end immediately".
- `auth-error-233` — `settings.ftl` — "Security key" is in the accusative, so it reads as something to set up instead of the place where the lock is set up.
    - Current: `v napravi ali varnostni ključ`
    - Source: `To create a passkey, set up a screen lock, PIN, fingerprint, or face recognition on your device or security key. Then try again.`
    - Suggest: `v napravi ali varnostnem ključu`
    - The en-US says "on your device or security key". Both nouns should be in the locative after "v".
- `flow-recovery-key-hint-message-v3` — `settings.ftl` — The reflexive clitic "si" is in the wrong place, so the sentence is ungrammatical.
    - Current: `Ta namig si vam bo pomagal zapomniti`
    - Source: `This hint should help you remember where you stored your account recovery key. We can show it to you during the password reset to recover your data.`
    - Suggest: `Ta namig vam bo pomagal, da si boste zapomnili`
    - "si" belongs to the user's remembering ("zapomniti si"), not to the hint. Placing it after "namig" is an error.
- `flow-setup-2fa-backup-code-dl-save-these-codes` — `settings.ftl` — Relative pronoun does not agree with its singular noun "mestu".
    - Current: `ki si jih boste zapomnili`
    - Source: `Keep these in a place you’ll remember. If you don’t have access to your authenticator app you’ll need to enter one to sign in.`
    - Suggest: `ki si ga boste zapomnili`
    - "mesto" is neuter singular, so the relative clause needs "ga", not the plural "jih".
- `flow-setup-2fa-inline-complete-backup-code-info` — `settings.ftl` — The dual and few plural variants reuse the genitive-plural "other" form.
    - Current: `Ostaja še { $count } kod`
    - Source: `{$count ->} [one] { $count } code remaining [other] { $count } codes remaining`
    - Suggest: `[two] Ostajata še { $count } kodi [few] Ostajajo še { $count } kode`
    - Slovenian uses the dual for 2 ("ostajata … kodi") and the nominative plural for 3–4 ("ostajajo … kode"). "Ostaja še 2 kod" is ungrammatical.
- `get-data-trio-title-firefox-recovery-key` — `settings.ftl` — The common noun "Računa" is wrongly capitalized in the middle of the phrase.
    - Current: `{ -brand-firefox } Računa`
    - Source: `{ -brand-firefox } account recovery key`
    - Suggest: `{ -brand-firefox } računa`
    - Only the brand name is a proper noun. "Račun" (account) is a common noun, so Slovenian writes it in lower case. Elsewhere this locale writes "račun" in lower case, for example "Ustvari račun".
- `inline-passwordless-sync-setup-success-banner-v2` — `settings.ftl` — The clitic "je" is in the wrong position after the conjunction "in".
    - Current: `in je sinhronizacija vklopljena`
    - Source: `You’re signed in, and sync is on`
    - Suggest: `in sinhronizacija je vklopljena`
    - In Slovenian the auxiliary clitic cannot come right after "in" at the start of a clause; the word order is ungrammatical.
- `inline-totp-setup-enable-two-step-authentication-default-header-2` — `settings.ftl` — Wrong preposition: 'nadaljevanje na nastavitve' should be 'nadaljevanje v nastavitve'.
    - Current: `za nadaljevanje na nastavitve računa`
    - Source: `Enable two-step authentication <span>to continue to account settings</span>`
    - Suggest: `za nadaljevanje v nastavitve računa`
    - Going into account settings takes 'v' in Slovenian. The matching headers in this batch (no-qr-default, show-qr-default) correctly use 'v nastavitve računa'.
- `page-2fa-change-qr-instruction` — `settings.ftl` — Universal quantifier with negation ("vse ... ne bodo") reads as 'not all old connections will work' instead of 'no old connection will work'.
    - Current: `vse stare povezave ne bodo več delovale`
    - Source: `<strong>Step 1:</strong> Scan this QR code using any authenticator app, like Duo or Google Authenticator. This creates a new connection, any old connections won’t work anymore.`
    - Suggest: `nobena stara povezava ne bo več delovala`
    - en-US says any old connections won't work anymore (none work). In Slovenian, 'vse ... ne' strictly means 'not all', leaving room to believe some old connections still work, which matters for a security instruction.
- `pair2-authority-sync-success-description-v2` — `settings.ftl` — The sentence puts "lahko" with an imperative verb, which is ungrammatical in Slovenian.
    - Current: `Lahko nadaljujte z brskanjem.`
    - Source: `Syncing is underway. It may take a while for your synced data to appear. Feel free to keep browsing.`
    - Suggest: `Lahko nadaljujete z brskanjem.`
    - "Lahko" takes the indicative ("lahko nadaljujete"), not the imperative ("nadaljujte"). The en-US "Feel free to keep browsing" can be rendered either as "Lahko nadaljujete z brskanjem" or as the plain imperative "Nadaljujte z brskanjem", but not as a mix of the two.
- `pair2-supplicant-sync-success-description-v2` — `settings.ftl` — "Lahko" is combined with an imperative, which is ungrammatical.
    - Current: `Lahko nadaljujte z brskanjem.`
    - Source: `Syncing is underway. It may take a while for your synced data to appear. Feel free to keep browsing.`
    - Suggest: `Lahko nadaljujete z brskanjem.`
    - "Lahko" needs the indicative "nadaljujete". The imperative "nadaljujte" cannot follow it.
- `passkey-row-max-limit-banner` — `settings.ftl` — The [other] variant uses the wrong case: after "vseh { $count }" the noun must be genitive plural.
    - Current: `vseh { $count } ključe za dostop`
    - Source: `{$count ->} [other] You’ve used all { $count } passkeys. Delete a passkey to create a new one.`
    - Suggest: `vseh { $count } ključev za dostop`
    - Slovenian numerals of 5 and above take the genitive plural (ključev), not the accusative plural (ključe).
- `promo-qr-mobile-heading-treatment-h` — `settings.ftl` — Non-reflexive pronoun "z vami" used where Slovenian requires the reflexive "s seboj".
    - Current: `z vami`
    - Source: `Take a calmer way to browse with you`
    - Suggest: `s seboj`
    - "Take ... with you" refers back to the subject of the imperative, so Slovenian requires the reflexive pronoun "s seboj"; "z vami" is ungrammatical here.
- `service-welcome-vpn-description` — `settings.ftl` — "Še koraki več" is ungrammatical: "step" is singular in the source, but the Slovenian uses the plural "koraki".
    - Current: `Še koraki več`
    - Source: `One more step to boost your browser’s privacy. Go to the open panel and turn it on.`
    - Suggest: `Še korak več`
    - The en-US says "One more step". The correct Slovenian idiom is "Še korak več". "Koraki" is plural and doesn't fit "še ... več" here.
- `set-password-passwordless-info` — `settings.ftl` — "jih zagotavlja varno" is ungrammatical: "zagotavljati" can't take an object plus a predicate adjective.
    - Current: `jih zagotavlja varno`
    - Source: `This password encrypts your synced data and keeps it secure.`
    - Suggest: `jih ohranja varne`
    - The en-US means "keeps it secure". The verb "zagotavljati" means to ensure or guarantee something, so "zagotavlja jih varno" is broken syntax. A natural rendering is "jih ohranja varne" or "skrbi za njihovo varnost".
- `signin-totp-code-page-title` — `settings.ftl` — Wrong preposition form: 's' used before a vowel instead of 'z'.
    - Current: `Prijava s overjanjem`
    - Source: `Sign in with two-step authentication`
    - Suggest: `Prijava z overjanjem`
    - In Slovenian the preposition 's' is used only before voiceless consonants; before a vowel ('overjanjem') it must be 'z'.

### D. Terminology, register & consistency

- `subscriptionUpgrade-content-old-price-month-tax` — `auth.ftl` — "Rate" is rendered as "stopnja" (a percentage-type rate) instead of a price, unlike the sibling strings, which use "cena".
    - Current: `Prejšnja stopnja je bila`
    - Source: `The previous rate was { $paymentAmountOld } + { $paymentTaxOld } tax per month.`
    - Suggest: `Prejšnja cena je bila`
    - Here "rate" means the price of the subscription. "Stopnja" means a level or percentage rate (e.g. davčna stopnja). The non-tax variants correctly use "cena".
- `subscriptionUpgrade-content-old-price-year-tax` — `auth.ftl` — "Rate" is rendered as "stopnja" (a percentage-type rate) instead of a price, unlike the sibling strings, which use "cena".
    - Current: `Prejšnja stopnja je bila`
    - Source: `The previous rate was { $paymentAmountOld } + { $paymentTaxOld } tax per year.`
    - Suggest: `Prejšnja cena je bila`
    - Here "rate" means the price of the subscription. "Stopnja" means a level or percentage rate. The non-tax variants correctly use "cena".
- `delete-sync-data-delete-and-sign-out` — `settings.ftl` — Button uses the polite plural imperative while the sibling buttons on the same screen use the singular command form.
    - Current: `Izbrišite in se odjavite`
    - Source: `Delete and sign out`
    - Suggest: `Izbriši in se odjavi`
    - The other action buttons in this flow are rendered in the singular command form ("Izbriši", "Prekliči", "Nadaljuj"). This button switches to "Izbrišite in se odjavite", which is inconsistent with the button convention on the same surface.
- `pair-unsupported-hint-step-close-page` — `settings.ftl` — Informal imperative "Zapri" breaks the formal address used in the other steps of the same list.
    - Current: `Zapri to stran`
    - Source: `Close this page`
    - Suggest: `Zaprite to stran`
    - This is one instruction step in a list that otherwise uses formal plural imperatives ("Tapnite", "Prijavite se"). The informal "Zapri" is inconsistent with them.

### E. Typography, punctuation & spacing

- `subscriptionEndingReminder-content-line2-v2` — `auth.ftl` — Stray space before the full stop after the date.
    - Current: `</strong> .`
    - Source: `If you’d like to continue using { $productName }, you can stay subscribed in <a data-l10n-name="subscriptionEndingReminder-subscription-management">Subscription Management</a> before <strong>{ $serviceLastActiveDateOnly…`
    - Suggest: `</strong>.`
    - Slovenian puts no space before a full stop. The source has none either.
- `flow-recovery-key-download-storage-ideas-cloud` — `settings.ftl` — This list item starts lowercase, while the sibling items are capitalized.
    - Current: `zaupanja vredna shramba v oblaku`
    - Source: `Trusted cloud storage`
    - Suggest: `Zaupanja vredna shramba v oblaku`
    - Other items in the same storage-ideas list ("Mapa v varni napravi", "Natisnjena fizična kopija") start with a capital letter.
- `flow-recovery-key-download-storage-ideas-pwd-manager` — `settings.ftl` — This list item starts lowercase, while the sibling items are capitalized.
    - Current: `upravitelj gesel`
    - Source: `Password manager`
    - Suggest: `Upravitelj gesel`
    - Other items in the same storage-ideas list start with a capital letter.

---

## 4. Appendix

### Dismissed by hand (0)

_Nothing dismissed._

_One line each in `locales/sl/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (0)

_Nothing closed by the fixer._

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/sl/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (0)

_Nothing fixed yet._
