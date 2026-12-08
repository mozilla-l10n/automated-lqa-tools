# Mozilla accounts l10n QA — fr

| | |
|---|---|
| **Generated** | 2026-12-08 |
| **Locale tree** | `https://github.com/mozilla/fxa-content-server-l10n` @ `654b5b5ba098` |
| **en-US reference** | `https://github.com/mozilla/fxa-content-server-l10n` @ `654b5b5ba098` |
| **Previous run** | _none — this is the baseline_ @ `—` |
| **Mode** | baseline |
| **Strings reviewed this run** | 2,301 of 2,341 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for fr: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (26)

- `subscriptionReactivation-content` — `auth.ftl` — Singular subject "Votre cycle de facturation et de paiement" takes a plural verb and adjective.
    - Current: `Votre cycle de facturation et de paiement resteront les mêmes`
    - Source: `Your billing cycle and payment will remain the same. Your next charge will be { $invoiceTotal } on { $nextInvoiceDateOnly }. Your subscription will automatically renew each billing period unless you choose to cancel.`
    - Suggest: `Votre cycle de facturation et votre paiement resteront les mêmes`
    - The en-US names two things (billing cycle and payment). As written, the French makes them one singular noun phrase ("cycle de facturation et de paiement"), which clashes with "resteront les mêmes". Repeating the possessive restores the two nouns and the agreement.
- `-brand-link` — `branding.ftl` — The Stripe payment brand name "Link" was translated as the common noun "Lien".
    - Current: `Lien`
    - Source: `Link`
    - Suggest: `Link`
    - The developer comment says this is the Link payment processor by Stripe, a brand name that must stay untranslated. "Lien" turns it into the generic word for a hyperlink.
- `subscriptionUpgrade-title` — `auth.ftl` — "Upgrading" was rendered as "mise à jour" (an update) instead of "mise à niveau", the term the sibling upgrade strings use.
    - Current: `Merci pour la mise à jour !`
    - Source: `Thank you for upgrading!`
    - Suggest: `Merci pour la mise à niveau !`
    - Here "upgrade" means moving to a higher subscription plan. The other subscriptionUpgrade strings render it as "mise à niveau", while "mise à jour" means a software update, which is a different concept.
- `passwordReset-subject-2` — `emails.ftl` — The preposition "à" is used where the auxiliary verb "a" is required.
    - Current: `mot de passe à été`
    - Source: `Your password has been reset`
    - Suggest: `mot de passe a été`
    - The passé composé of avoir needs "a" (3rd person singular), not the preposition "à".
- `passwordReset-title-2` — `emails.ftl` — The preposition "à" is used where the auxiliary verb "a" is required.
    - Current: `mot de passe à été`
    - Source: `Your password has been reset`
    - Suggest: `mot de passe a été`
    - The passé composé of avoir needs "a", not the preposition "à".
- `passwordResetAccountRecovery-title-3` — `emails.ftl` — The preposition "à" is used where the auxiliary verb "a" is required.
    - Current: `mot de passe à été`
    - Source: `Your password has been reset`
    - Suggest: `mot de passe a été`
    - The passé composé of avoir needs "a", not "à". The matching subject string has it right.
- `passwordResetWithRecoveryKeyPrompt-subject` — `emails.ftl` — The preposition "à" is used where the auxiliary verb "a" is required.
    - Current: `mot de passe à été`
    - Source: `Your password has been reset`
    - Suggest: `mot de passe a été`
    - The passé composé of avoir needs "a", not the preposition "à".
- `passwordResetWithRecoveryKeyPrompt-title` — `emails.ftl` — The preposition "à" is used where the auxiliary verb "a" is required.
    - Current: `mot de passe à été`
    - Source: `Your password has been reset`
    - Suggest: `mot de passe a été`
    - The passé composé of avoir needs "a", not the preposition "à".
- `postAddRecoveryPhone-enabled-device` — `emails.ftl` — In "You enabled it from:", "from" is translated with "le", which in French introduces a date, not the device the user enabled it from.
    - Current: `Vous l’avez activé le :`
    - Source: `You enabled it from:`
    - Suggest: `Vous l’avez activé depuis :`
    - The en-US "from:" is followed by a description of the device used. In French, "le :" makes the reader expect a date. The matching strings use "depuis :", for example "La demande a été effectuée depuis :".
- `postNewRecoveryCodes-description-2` — `emails.ftl` — The past participle does not agree with its masculine plural subject "Ils" (the codes).
    - Current: `Ils ont été créé sur :`
    - Source: `They were created on:`
    - Suggest: `Ils ont été créés sur :`
    - With the auxiliary "être", the participle agrees with the subject. "Ils" stands for "codes", which is masculine plural, so the participle must be "créés".
- `intent-card-error` — `payments-next.ftl` — "Veuillez" is followed by an infinitive, then by an imperative in the same coordinated phrase.
    - Current: `et réessayez`
    - Source: `Your transaction could not be processed. Please verify your credit card information and try again.`
    - Suggest: `et réessayer`
    - Both verbs depend on "Veuillez", so both must be infinitives: "Veuillez vérifier … et réessayer". The imperative "réessayez" is a grammar error.
- `manage-payment-method-intent-error-card-declined` — `payments-next.ftl` — The second verb after « Veuillez » is in the imperative instead of the infinitive.
    - Current: `et réessayez.`
    - Source: `Your transaction could not be processed. Please verify your credit card information and try again.`
    - Suggest: `et réessayer.`
    - « Veuillez vérifier … et réessayez » mixes two verb forms. Both verbs depend on « Veuillez », so both must be infinitives: « Veuillez vérifier … et réessayer ».
- `next-coupon-error-cannot-redeem` — `payments-next.ftl` — "Has a previous subscription" is rendered as "is already subscribed", which states a current subscription instead of a past one.
    - Current: `votre compte est déjà abonné à l’un de nos services`
    - Source: `The code you entered cannot be redeemed — your account has a previous subscription to one of our services.`
    - Suggest: `votre compte a déjà été abonné à l’un de nos services`
    - The en-US refers to a previous (possibly ended) subscription. The French says the account is currently subscribed, which would mislead users whose earlier subscription has ended.
- `next-coupon-success-repeating` — `payments-next.ftl` — "au bout de" takes a duration, but $couponDurationDate is a date, so the sentence is wrong and suggests a time span.
    - Current: `au bout de { $couponDurationDate }`
    - Source: `Your plan will automatically renew after { $couponDurationDate } at the list price.`
    - Suggest: `après le { $couponDurationDate }`
    - The developer comment says $couponDurationDate is the date the coupon stops being valid. "au bout de" + date is ungrammatical and reads as a length of time; "après le" + date matches "after <date>".
- `stay-subscribed-next-charge-with-tax` — `payments-next.ftl` — The date is introduced with "sur" (a word-for-word copy of the English "on") where French needs the article "le".
    - Current: `de taxes sur { $currentPeriodEnd }`
    - Source: `Your next charge will be { $nextInvoiceTotal } + { $taxDue } tax on { $currentPeriodEnd }.`
    - Suggest: `de taxes le { $currentPeriodEnd }`
    - In French a date is introduced with "le", not "sur", as the sibling string stay-subscribed-next-charge-no-tax does ("le { $currentPeriodEnd }"). "sur { date }" is ungrammatical and makes the sentence unclear.
- `checkmark-icon-aria-label` — `settings.ftl` — The aria-label for a checkmark icon is translated as the verb "Sélectionner" (select) instead of naming the checkmark.
    - Current: `Sélectionner`
    - Source: `aria-label: Check`
    - Suggest: `Coche`
    - The developer comment says this labels a general checkmark, 'as in something checked off in a list'. "Sélectionner" reads as an instruction, so a screen reader announces the icon as something to click rather than as a tick mark.
- `dc-synced-data-content` — `settings.ftl` — The link uses the infinitive "accéder à" where this instruction sentence needs the imperative "accédez à".
    - Current: `accéder à Compte et synchronisation`
    - Source: `Delete synced data stored on { -brand-mozilla }’s servers. This won’t automatically delete data on your devices or turn off syncing. To manage what syncs on this device, <accountSettingsLink>go to Account and sync</acco…`
    - Suggest: `accédez à Compte et synchronisation`
    - The sentence "Pour gérer ce qui est synchronisé sur cet appareil, … dans les paramètres" is an instruction addressed to the user, like the imperative "Supprimez" earlier in the same string and "ouvrez… accédez à" in dc-subheader-ff-content. The infinitive after "Pour …," is ungrammatical there.
- `delete-sync-data-unknown-device` — `settings.ftl` — “Device” is rendered as “Périphérique” (peripheral), while the same flow consistently uses “appareil”.
    - Current: `Périphérique inconnu`
    - Source: `Unknown device`
    - Suggest: `Appareil inconnu`
    - In this flow, the en-US “device” is translated as “appareil” (“cet appareil”, “vos appareils”, “certains appareils”). “Périphérique” suggests a hardware peripheral, not the user’s computer or phone.
- `flow-recovery-key-hint-char-limit-error` — `settings.ftl` — The character limit is given as 225 instead of 255.
    - Current: `moins de 225 caractères`
    - Source: `The hint must contain fewer than 255 characters.`
    - Suggest: `moins de 255 caractères`
    - The en-US says the hint must contain fewer than 255 characters, but the French says 225, so users are told the wrong limit.
- `locale-toggle-browser-default` — `settings.ftl` — "Navigateur par défaut" means "default browser" rather than "the browser's default (language)".
    - Current: `Navigateur par défaut`
    - Source: `Browser default`
    - Suggest: `Langue par défaut du navigateur`
    - In the language selector, en-US "Browser default" means "use the browser's default language". The French "Navigateur par défaut" reads as "default browser", which names a different thing.
- `passkey-registration-error-invalid-state` — `settings.ftl` — The infinitive "ajouter" makes adding a passkey something you do with the existing passkey, instead of a separate choice.
    - Current: `ou ajouter une autre clé d’accès`
    - Source: `This passkey is already registered. Use it to sign in or add a different passkey.`
    - Suggest: `ou ajoutez une autre clé d’accès`
    - The en-US gives two options: use this passkey to sign in, or add a different passkey. With the infinitive "ajouter", the French reads as "use it to sign in or to add another passkey". The imperative "ajoutez" brings back the two separate options.
- `password-reset-warning-signed-in-device-description` — `settings.ftl` — Redundant double modal "peuvent peut-être être" makes the sentence ungrammatical-sounding.
    - Current: `peuvent peut-être être récupérées`
    - Source: `Your browser data may be available. Reset your password, then sign in on that device to restore and sync your data.`
    - Suggest: `sont peut-être récupérables`
    - "pouvoir" and "peut-être" both express possibility; stacking them is a clear stylistic/grammatical error for en-US "may be available".
- `password-reset-warning-signed-in-device-description` — `settings.ftl` — "sur cet appareil" reads as "this device", while the source means the other, still-signed-in device.
    - Current: `connectez-vous sur cet appareil`
    - Source: `Your browser data may be available. Reset your password, then sign in on that device to restore and sync your data.`
    - Suggest: `connectez-vous sur cet autre appareil`
    - The source says "sign in on that device", meaning the other device where the user is still signed in. The same surface uses "cet appareil" for "this device" (password-reset-warning-new-device-description), so a user could sign in on the wrong device.
- `recent-activity-account-recovery-phone-reset-password-complete` — `settings.ftl` — The word "completed" is missing, so the entry no longer says the reset with the recovery phone succeeded.
    - Current: `Réinitialisation du mot de passe avec le numéro de téléphone de secours`
    - Source: `Password reset with recovery phone completed`
    - Suggest: `Réinitialisation du mot de passe avec le numéro de téléphone de secours effectuée`
    - The en-US "Password reset with recovery phone completed" records a successful outcome, and a separate failure entry exists for the same action. Without "effectuée" or "terminée", the French only says a reset happened and doesn't tell success from failure in the activity log. Nearby entries use "effectuée" or "terminée" for "completed".
- `reset-password-complete-banner-heading` — `settings.ftl` — The auxiliary verb "a" is misspelled as the preposition "à".
    - Current: `Votre mot de passe à été réinitialisé.`
    - Source: `Your password has been reset.`
    - Suggest: `Votre mot de passe a été réinitialisé.`
    - The passé composé needs the verb avoir ("a"), not the preposition "à". The neighbouring string reset-password-complete-header spells it correctly.
- `tfa-row-disable-modal-explain-1` — `settings.ftl` — The noun "code" does not agree with the plural possessive "vos"; it should be "codes".
    - Current: `vos code d’authentification de secours`
    - Source: `You won’t be able to undo this action. You also have the option of <linkExternal>replacing your backup authentication codes</linkExternal>.`
    - Suggest: `vos codes d’authentification de secours`
    - The en-US says "your backup authentication codes", which is plural. In French, "vos" also requires a plural noun, so "code" is a grammar error.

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
| quotes | `guillemet` 5 | **guillemet** |
| apostrophe | `typographic` 836 | **typographic** |
| ellipsis | `char` 15 | **char** |
| dash | `em` 5, `en` 1 | **em** |
| nbsp | `total` 377, `before-punctuation` 287 | _mixed_ |
| register | `formal` 1378 | **formal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (26)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 10 |
| 3 | Degraded language (grammar, spelling, terminology) | 16 |
| 4 | Cosmetic (typography, spacing) | 0 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

- `-brand-link` — `branding.ftl` — The Stripe payment brand name "Link" was translated as the common noun "Lien".
    - Current: `Lien`
    - Source: `Link`
    - Suggest: `Link`
    - The developer comment says this is the Link payment processor by Stripe, a brand name that must stay untranslated. "Lien" turns it into the generic word for a hyperlink.
- `postAddRecoveryPhone-enabled-device` — `emails.ftl` — In "You enabled it from:", "from" is translated with "le", which in French introduces a date, not the device the user enabled it from.
    - Current: `Vous l’avez activé le :`
    - Source: `You enabled it from:`
    - Suggest: `Vous l’avez activé depuis :`
    - The en-US "from:" is followed by a description of the device used. In French, "le :" makes the reader expect a date. The matching strings use "depuis :", for example "La demande a été effectuée depuis :".
- `next-coupon-error-cannot-redeem` — `payments-next.ftl` — "Has a previous subscription" is rendered as "is already subscribed", which states a current subscription instead of a past one.
    - Current: `votre compte est déjà abonné à l’un de nos services`
    - Source: `The code you entered cannot be redeemed — your account has a previous subscription to one of our services.`
    - Suggest: `votre compte a déjà été abonné à l’un de nos services`
    - The en-US refers to a previous (possibly ended) subscription. The French says the account is currently subscribed, which would mislead users whose earlier subscription has ended.
- `next-coupon-success-repeating` — `payments-next.ftl` — "au bout de" takes a duration, but $couponDurationDate is a date, so the sentence is wrong and suggests a time span.
    - Current: `au bout de { $couponDurationDate }`
    - Source: `Your plan will automatically renew after { $couponDurationDate } at the list price.`
    - Suggest: `après le { $couponDurationDate }`
    - The developer comment says $couponDurationDate is the date the coupon stops being valid. "au bout de" + date is ungrammatical and reads as a length of time; "après le" + date matches "after <date>".
- `checkmark-icon-aria-label` — `settings.ftl` — The aria-label for a checkmark icon is translated as the verb "Sélectionner" (select) instead of naming the checkmark.
    - Current: `Sélectionner`
    - Source: `aria-label: Check`
    - Suggest: `Coche`
    - The developer comment says this labels a general checkmark, 'as in something checked off in a list'. "Sélectionner" reads as an instruction, so a screen reader announces the icon as something to click rather than as a tick mark.
- `flow-recovery-key-hint-char-limit-error` — `settings.ftl` — The character limit is given as 225 instead of 255.
    - Current: `moins de 225 caractères`
    - Source: `The hint must contain fewer than 255 characters.`
    - Suggest: `moins de 255 caractères`
    - The en-US says the hint must contain fewer than 255 characters, but the French says 225, so users are told the wrong limit.
- `locale-toggle-browser-default` — `settings.ftl` — "Navigateur par défaut" means "default browser" rather than "the browser's default (language)".
    - Current: `Navigateur par défaut`
    - Source: `Browser default`
    - Suggest: `Langue par défaut du navigateur`
    - In the language selector, en-US "Browser default" means "use the browser's default language". The French "Navigateur par défaut" reads as "default browser", which names a different thing.
- `passkey-registration-error-invalid-state` — `settings.ftl` — The infinitive "ajouter" makes adding a passkey something you do with the existing passkey, instead of a separate choice.
    - Current: `ou ajouter une autre clé d’accès`
    - Source: `This passkey is already registered. Use it to sign in or add a different passkey.`
    - Suggest: `ou ajoutez une autre clé d’accès`
    - The en-US gives two options: use this passkey to sign in, or add a different passkey. With the infinitive "ajouter", the French reads as "use it to sign in or to add another passkey". The imperative "ajoutez" brings back the two separate options.
- `password-reset-warning-signed-in-device-description` — `settings.ftl` — "sur cet appareil" reads as "this device", while the source means the other, still-signed-in device.
    - Current: `connectez-vous sur cet appareil`
    - Source: `Your browser data may be available. Reset your password, then sign in on that device to restore and sync your data.`
    - Suggest: `connectez-vous sur cet autre appareil`
    - The source says "sign in on that device", meaning the other device where the user is still signed in. The same surface uses "cet appareil" for "this device" (password-reset-warning-new-device-description), so a user could sign in on the wrong device.
- `recent-activity-account-recovery-phone-reset-password-complete` — `settings.ftl` — The word "completed" is missing, so the entry no longer says the reset with the recovery phone succeeded.
    - Current: `Réinitialisation du mot de passe avec le numéro de téléphone de secours`
    - Source: `Password reset with recovery phone completed`
    - Suggest: `Réinitialisation du mot de passe avec le numéro de téléphone de secours effectuée`
    - The en-US "Password reset with recovery phone completed" records a successful outcome, and a separate failure entry exists for the same action. Without "effectuée" or "terminée", the French only says a reset happened and doesn't tell success from failure in the activity log. Nearby entries use "effectuée" or "terminée" for "completed".

### C. Grammar, agreement & spelling

- `subscriptionReactivation-content` — `auth.ftl` — Singular subject "Votre cycle de facturation et de paiement" takes a plural verb and adjective.
    - Current: `Votre cycle de facturation et de paiement resteront les mêmes`
    - Source: `Your billing cycle and payment will remain the same. Your next charge will be { $invoiceTotal } on { $nextInvoiceDateOnly }. Your subscription will automatically renew each billing period unless you choose to cancel.`
    - Suggest: `Votre cycle de facturation et votre paiement resteront les mêmes`
    - The en-US names two things (billing cycle and payment). As written, the French makes them one singular noun phrase ("cycle de facturation et de paiement"), which clashes with "resteront les mêmes". Repeating the possessive restores the two nouns and the agreement.
- `passwordReset-subject-2` — `emails.ftl` — The preposition "à" is used where the auxiliary verb "a" is required.
    - Current: `mot de passe à été`
    - Source: `Your password has been reset`
    - Suggest: `mot de passe a été`
    - The passé composé of avoir needs "a" (3rd person singular), not the preposition "à".
- `passwordReset-title-2` — `emails.ftl` — The preposition "à" is used where the auxiliary verb "a" is required.
    - Current: `mot de passe à été`
    - Source: `Your password has been reset`
    - Suggest: `mot de passe a été`
    - The passé composé of avoir needs "a", not the preposition "à".
- `passwordResetAccountRecovery-title-3` — `emails.ftl` — The preposition "à" is used where the auxiliary verb "a" is required.
    - Current: `mot de passe à été`
    - Source: `Your password has been reset`
    - Suggest: `mot de passe a été`
    - The passé composé of avoir needs "a", not "à". The matching subject string has it right.
- `passwordResetWithRecoveryKeyPrompt-subject` — `emails.ftl` — The preposition "à" is used where the auxiliary verb "a" is required.
    - Current: `mot de passe à été`
    - Source: `Your password has been reset`
    - Suggest: `mot de passe a été`
    - The passé composé of avoir needs "a", not the preposition "à".
- `passwordResetWithRecoveryKeyPrompt-title` — `emails.ftl` — The preposition "à" is used where the auxiliary verb "a" is required.
    - Current: `mot de passe à été`
    - Source: `Your password has been reset`
    - Suggest: `mot de passe a été`
    - The passé composé of avoir needs "a", not the preposition "à".
- `postNewRecoveryCodes-description-2` — `emails.ftl` — The past participle does not agree with its masculine plural subject "Ils" (the codes).
    - Current: `Ils ont été créé sur :`
    - Source: `They were created on:`
    - Suggest: `Ils ont été créés sur :`
    - With the auxiliary "être", the participle agrees with the subject. "Ils" stands for "codes", which is masculine plural, so the participle must be "créés".
- `intent-card-error` — `payments-next.ftl` — "Veuillez" is followed by an infinitive, then by an imperative in the same coordinated phrase.
    - Current: `et réessayez`
    - Source: `Your transaction could not be processed. Please verify your credit card information and try again.`
    - Suggest: `et réessayer`
    - Both verbs depend on "Veuillez", so both must be infinitives: "Veuillez vérifier … et réessayer". The imperative "réessayez" is a grammar error.
- `manage-payment-method-intent-error-card-declined` — `payments-next.ftl` — The second verb after « Veuillez » is in the imperative instead of the infinitive.
    - Current: `et réessayez.`
    - Source: `Your transaction could not be processed. Please verify your credit card information and try again.`
    - Suggest: `et réessayer.`
    - « Veuillez vérifier … et réessayez » mixes two verb forms. Both verbs depend on « Veuillez », so both must be infinitives: « Veuillez vérifier … et réessayer ».
- `stay-subscribed-next-charge-with-tax` — `payments-next.ftl` — The date is introduced with "sur" (a word-for-word copy of the English "on") where French needs the article "le".
    - Current: `de taxes sur { $currentPeriodEnd }`
    - Source: `Your next charge will be { $nextInvoiceTotal } + { $taxDue } tax on { $currentPeriodEnd }.`
    - Suggest: `de taxes le { $currentPeriodEnd }`
    - In French a date is introduced with "le", not "sur", as the sibling string stay-subscribed-next-charge-no-tax does ("le { $currentPeriodEnd }"). "sur { date }" is ungrammatical and makes the sentence unclear.
- `dc-synced-data-content` — `settings.ftl` — The link uses the infinitive "accéder à" where this instruction sentence needs the imperative "accédez à".
    - Current: `accéder à Compte et synchronisation`
    - Source: `Delete synced data stored on { -brand-mozilla }’s servers. This won’t automatically delete data on your devices or turn off syncing. To manage what syncs on this device, <accountSettingsLink>go to Account and sync</acco…`
    - Suggest: `accédez à Compte et synchronisation`
    - The sentence "Pour gérer ce qui est synchronisé sur cet appareil, … dans les paramètres" is an instruction addressed to the user, like the imperative "Supprimez" earlier in the same string and "ouvrez… accédez à" in dc-subheader-ff-content. The infinitive after "Pour …," is ungrammatical there.
- `password-reset-warning-signed-in-device-description` — `settings.ftl` — Redundant double modal "peuvent peut-être être" makes the sentence ungrammatical-sounding.
    - Current: `peuvent peut-être être récupérées`
    - Source: `Your browser data may be available. Reset your password, then sign in on that device to restore and sync your data.`
    - Suggest: `sont peut-être récupérables`
    - "pouvoir" and "peut-être" both express possibility; stacking them is a clear stylistic/grammatical error for en-US "may be available".
- `reset-password-complete-banner-heading` — `settings.ftl` — The auxiliary verb "a" is misspelled as the preposition "à".
    - Current: `Votre mot de passe à été réinitialisé.`
    - Source: `Your password has been reset.`
    - Suggest: `Votre mot de passe a été réinitialisé.`
    - The passé composé needs the verb avoir ("a"), not the preposition "à". The neighbouring string reset-password-complete-header spells it correctly.
- `tfa-row-disable-modal-explain-1` — `settings.ftl` — The noun "code" does not agree with the plural possessive "vos"; it should be "codes".
    - Current: `vos code d’authentification de secours`
    - Source: `You won’t be able to undo this action. You also have the option of <linkExternal>replacing your backup authentication codes</linkExternal>.`
    - Suggest: `vos codes d’authentification de secours`
    - The en-US says "your backup authentication codes", which is plural. In French, "vos" also requires a plural noun, so "code" is a grammar error.

### D. Terminology, register & consistency

- `subscriptionUpgrade-title` — `auth.ftl` — "Upgrading" was rendered as "mise à jour" (an update) instead of "mise à niveau", the term the sibling upgrade strings use.
    - Current: `Merci pour la mise à jour !`
    - Source: `Thank you for upgrading!`
    - Suggest: `Merci pour la mise à niveau !`
    - Here "upgrade" means moving to a higher subscription plan. The other subscriptionUpgrade strings render it as "mise à niveau", while "mise à jour" means a software update, which is a different concept.
- `delete-sync-data-unknown-device` — `settings.ftl` — “Device” is rendered as “Périphérique” (peripheral), while the same flow consistently uses “appareil”.
    - Current: `Périphérique inconnu`
    - Source: `Unknown device`
    - Suggest: `Appareil inconnu`
    - In this flow, the en-US “device” is translated as “appareil” (“cet appareil”, “vos appareils”, “certains appareils”). “Périphérique” suggests a hardware peripheral, not the user’s computer or phone.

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

### Fixed to date (0)

_Nothing fixed yet._
