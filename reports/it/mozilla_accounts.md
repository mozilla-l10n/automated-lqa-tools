# Mozilla accounts l10n QA — it

| | |
|---|---|
| **Generated** | 2026-12-07 |
| **Locale tree** | `https://github.com/mozilla/fxa-content-server-l10n` @ `51f712ea863a` |
| **en-US reference** | `https://github.com/mozilla/fxa-content-server-l10n` @ `51f712ea863a` |
| **Previous run** | 2026-12-06 @ `e4042bb9303e` |
| **Mode** | incremental |
| **Strings reviewed this run** | 8 of 2,341 |

Findings are keyed by string id, never by line number. The locale is assessed against its source only.


Also for it: [Firefox for Android](android.md) · [Firefox](firefox.md) · [Firefox iOS](firefox_ios.md) · [Focus for Android](focus_android.md)

---

## Changes in this run

### 🆕 New findings (0)

_No new findings._

### ✅ Fixed since the last run (8)

- `codes-reminder-description-create-codes` — `emails.ftl` — The verb after "nel caso in cui" is indicative ("rimani") where standard Italian needs the subjunctive.
    - Current: `nel caso in cui rimani bloccato fuori`
    - Source: `Create new backup authentication codes to help you get back into your account if you’re locked out.`
    - Suggest: `nel caso in cui rimanga bloccato fuori`
    - "Nel caso in cui" sets up a hypothetical, so the verb after it must be subjunctive ("tu rimanga"). Using the indicative "rimani" is a grammar error in standard written Italian.
- `churn-cancel-flow-thanks-valued-subscriber` — `payments-next.ftl` — "Grazie per" is followed by a present infinitive, which is non-standard Italian.
    - Current: `Grazie per utilizzare`
    - Source: `Thanks for using { $productName }!`
    - Suggest: `Grazie per aver scelto`
    - In standard Italian, "grazie per" takes the past infinitive ("per aver utilizzato"/"per aver scelto"). Another option is "Grazie di utilizzare". "Grazie per utilizzare" reads as ungrammatical.
- `footer-nav-label` — `settings.ftl` — The name of the footer navigation landmark is translated as "footer image" instead of "footer", and "pié" has the wrong accent.
    - Current: `Immagine di pié di pagina`
    - Source: `Footer`
    - Suggest: `Piè di pagina`
    - The en-US is "Footer", the screen-reader name of the navigation landmark that holds the footer links. "Immagine" (image) is not in the source, so screen readers would announce an image instead of navigation. Also, "piè" takes a grave accent in Italian.
- `pair2-authority-timeout-and-cancel-sync-settings-button` — `settings.ftl` — "Sync" is rendered as an imperative verb ("Synchronize settings") instead of naming the Sync feature's settings.
    - Current: `Sincronizza impostazioni`
    - Source: `Sync settings`
    - Suggest: `Impostazioni di sincronizzazione`
    - The developer comment states that "Sync" names the Firefox feature here, not the action. The button opens the Sync settings, but the Italian reads as a command to synchronize settings.
- `permissions-page-title` — `settings.ftl` — "Review permissions" is translated as "Permessi di revisione" ("revision permissions") when it should tell the user to review the permissions.
    - Current: `Permessi di revisione`
    - Source: `Review permissions`
    - Suggest: `Controlla i permessi`
    - The comment says this tab title is for the page where the user looks over the profile information an app is asking for. In "Review permissions", "Review" is a verb, but the Italian reads it as a noun and so names a kind of permission, which is meaningless here.
- `recent-activity-show-more-button` — `settings.ftl` — “Show more” is translated as “Mostra dettagli” (“Show details”), but the button shows more activity entries, not details.
    - Current: `Mostra dettagli`
    - Source: `Show more`
    - Suggest: `Mostra altro`
    - The developer comment says the button reveals older account activity that is hidden at first. That means showing more entries in the list. “Mostra dettagli” tells the user they will see more detail about the entries already shown.
- `report-signin-link-damaged-page-title` — `settings.ftl` — The tab title reads as an instruction (“Report a non-working link”) instead of saying that the report link is damaged.
    - Current: `Segnala link non funzionante`
    - Source: `Report link damaged`
    - Suggest: `Link di segnalazione danneggiato`
    - The developer comment explains that this page appears when the link for reporting an unauthorized sign-in was damaged. The English means “the report link is damaged”. The Italian reads as a command to report a broken link.
- `signin-token-code-page-title` — `settings.ftl` — The apostrophe in the elided article is missing, so the tab title reads "laccesso" instead of "l’accesso".
    - Current: `laccesso`
    - Source: `Confirm sign-in with email code`
    - Suggest: `l’accesso`
    - The article "la" before "accesso" must be elided with an apostrophe. "laccesso" is a misspelling, and this locale uses typographic apostrophes.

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
| quotes | `curly-double` 5 | **curly-double** |
| apostrophe | `typographic` 515 | **typographic** |
| ellipsis | `char` 19 | **char** |
| dash | `en` 1 | **en** |
| register | `informal` 411 | **informal** |

---

## 2. Systemic items (decisions, not line items)

_Nothing reported._

---

## 3. Open findings (0)


| Impact | Meaning | Count |
|---|---|---|
| 1 | Broken output (blank value, broken markup, wrong variable) | 0 |
| 2 | Wrong content (says something other than the English) | 0 |
| 3 | Degraded language (grammar, spelling, terminology) | 0 |
| 4 | Cosmetic (typography, spacing) | 0 |

### A. Functional, markup, variables & plurals

_Nothing in this category._

### B. Mistranslation, reversed meaning, wrong names & brand

_Nothing in this category._

### C. Grammar, agreement & spelling

_Nothing in this category._

### D. Terminology, register & consistency

_Nothing in this category._

### E. Typography, punctuation & spacing

_Nothing in this category._

---

## 4. Appendix

### Dismissed by hand (1)

- `freeTrialEndingReminder-content-signature` — `auth.ftl` — pontoon-rejected (2026-12-06): rejected in Pontoon: mZuzEFP7EcmgBBTbvtgJP2LFFTY: <p>This is displayed after freeTrialEndingReminder-content-closing, which ends with a comma</p>

_One line each in `locales/it/dismissed.txt`. Delete the line and the finding returns._

### Closed by the fixer (1)

- `checkbox-payment-required-no-charge` — `payments-next.ftl` — auto-suggest (2026-12-06, string 3311ab34): unreliable finding: Whether the article is needed depends on the date format, which isn't visible here, and "fino a" plus a date is acceptable.

_The Pontoon suggestions workflow's model judged these wrong, or could not confirm them (`unreliable finding`); no person has decided. Each lapses when its string changes, and deleting its line in `locales/it/dismissed.txt` brings the finding back now._

### Suppressed as false positives (0)

_No suppression rules have matched._

### Withdrawn to date (0)

_Nothing withdrawn._

_A finding is withdrawn when a check stops raising it while the string itself never changed: the check was wrong, not the translation. Kept separate from fixes so the fixed count stays honest._

### Fixed to date (8)

- `codes-reminder-description-create-codes` — `emails.ftl` — fixed 2026-12-07
- `churn-cancel-flow-thanks-valued-subscriber` — `payments-next.ftl` — fixed 2026-12-07
- `footer-nav-label` — `settings.ftl` — fixed 2026-12-07
- `pair2-authority-timeout-and-cancel-sync-settings-button` — `settings.ftl` — fixed 2026-12-07
- `permissions-page-title` — `settings.ftl` — fixed 2026-12-07
- `recent-activity-show-more-button` — `settings.ftl` — fixed 2026-12-07
- `report-signin-link-damaged-page-title` — `settings.ftl` — fixed 2026-12-07
- `signin-token-code-page-title` — `settings.ftl` — fixed 2026-12-07
