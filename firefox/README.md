# Firefox l10n QA

Localization quality review for **Firefox desktop**, plus the shared
`toolkit` and `dom` strings other Mozilla projects consume.

| | |
|---|---|
| Localized strings | [`mozilla-l10n/firefox-l10n`](https://github.com/mozilla-l10n/firefox-l10n) — one directory per locale |
| en-US reference | [`mozilla-l10n/firefox-l10n-source`](https://github.com/mozilla-l10n/firefox-l10n-source) — same relative paths |
| Locales checked | 30 — ar, cs, de, el, en-CA, en-GB, es-AR, es-ES, es-MX, fi, fr, fy-NL, hu, id, it, ja, ko, nl, pl, pt-BR, pt-PT, ru, sk, sl, sv-SE, tr, uk, vi, zh-CN, zh-TW (from [`config.yaml`](config.yaml)) |
| Formats | `.ftl`, `.properties`, `.ini` (no `.dtd` — that migration is done) |
| Workflow | **Actions → Firefox l10n QA** |

```
config.yaml          which repositories, which locales, which model
RUNBOOK.md           the manual review method this automates
docs/                how to add a locale, how to flag a false positive
prompts/             the review prompts and the finding schema
tools/               Firefox-specific checks and their self-test
locales/<code>/      conventions.md + suppressions.yaml  (you edit these)
state/<code>/        snapshot, findings, metadata          (the pipeline owns these)
(reports live at ../reports/<locale>/firefox.md)
```

## Reading the output

Start at [`../reports/firefox.md`](../reports/firefox.md), then the
per-locale report at `../reports/<locale>/firefox.md`. Each locale
directory also holds that locale's report for the other projects, and the
reports link to each other. Each one opens with what changed in this run — new,
fixed, needs re-read, retired — before the full open backlog.

Findings carry two axes. **Category** A–E says what kind of defect it is;
**impact** 1–4 says what the user experiences. Impact 1–2 — broken output
and wrong content — is the queue worth working through first.

## Running it

It runs itself every Monday morning, 04:05 UTC — 06:05 in Rome in summer,
05:05 in winter, because GitHub cron has no timezone. A scheduled run passes
no inputs, so it is `all` locales in `auto` mode.

To run it out of turn: **Actions → Firefox l10n QA → Run workflow**. Pick
locales (or `all`), and use `dry_run` to see what it would do without
writing.

Results arrive as a pull request on the branch `l10n-qa/firefox`. The branch
is reused, so successive runs add commits to the same open PR rather than
piling up one per run; merge it whenever you have read the diffs. If a run
finds nothing new, it pushes nothing.

Locally, from the repository root:

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt

# deterministic checks only, writes nothing
.venv/bin/python lib/run.py --project firefox --locale it --no-llm --dry-run \
    --l10n-dir ~/mozilla-source/git/firefox-l10n \
    --source-dir ~/mozilla-source/git/firefox-quarantine

# the real thing, against clones you already have
# keys in secrets.env (copy secrets.env-dist), or export them
.venv/bin/python lib/run.py --project firefox --locale it \
    --l10n-dir ~/mozilla-source/git/firefox-l10n \
    --source-dir ~/mozilla-source/git/firefox-quarantine
```

`--l10n-dir` and `--source-dir` point at checkouts you already have, which
is the usual way to run this locally. They are used **exactly as they are on
disk** — nothing is fetched or checked out for you, so pull them first:

```bash
git -C ~/mozilla-source/git/firefox-l10n       pull --ff-only
git -C ~/mozilla-source/git/firefox-quarantine pull --ff-only
```

The run prints the sha, branch and commit date of both trees before it
starts, so a stale or off-branch checkout is visible rather than silently
producing an empty delta. Getting this wrong is not destructive: the delta
is computed from content hashes, so anything missed by a stale run simply
shows up as changed on the next one.

Omit both flags and the run makes its own clones under `work/` instead:
blobless, depth 1, and sparse to the locales being checked, which is 16 MB
rather than the repository's full 2.1 GB.

Useful flags: `--limit N` caps how many changed strings go to the model,
`--mode baseline` forces a from-scratch pass, `--partitions devtools`
re-runs one slice of a baseline, `--no-llm` skips the API entirely.

## The checks

Deterministic, and involving no model at all, so they run over the whole
tree every time: completeness, Fluent and `.properties` syntax, variable and placeholder
mismatches, plural and select selector mismatches, term-parameter
mismatches, plural variants, access keys against their labels, markup and
`data-l10n-name` parity, and typography measured against the locale's own
conventions.

Two subtleties are worth knowing, because getting them wrong is what makes
most l10n checkers noisy.

**Fluent arguments are scoped to the message, not the attribute.**
`l10n.setAttributes(el, id, { count })` makes `count` available to every
attribute of that id, so a locale using it in `.message` where en-US used it
in `.heading` is perfectly fine. Comparing attribute-to-attribute reports
that as an undefined variable.

**A variant of the source language inverts the core assumption.** `en-GB`
and `en-CA` are 93% and 97% identical to en-US and correct, so an identical
string is the normal case rather than an untranslated one, and the defect
worth finding is a string that should have diverged and did not. Declaring
them under `variants:` in `config.yaml` switches the reviewer to a
variant-specific prompt, stops "identical to en-US" being reported, and
enables a spelling check whose substitution map is learned from the locale's
own divergences. See [`docs/adding-a-locale.md`](docs/adding-a-locale.md).

**Plural completeness is not a CLDR question.** CLDR is used only to decide
whether a variant is *reachable* — Japanese has no `one` category, so a
`[one]` variant there is dead text. It is deliberately not used to decide a
variant is missing: CLDR gives Mexican Spanish a `many` category that no
Firefox Spanish string uses, so requiring the full set would flag every
plural in the locale. Expected forms are measured from what the locale does
across its own tree, and only where en-US selects on a *category*
(`[one]`) rather than an exact number (`[1] Remove / [other] Remove All`,
which is a one-versus-many choice that locales are right to mirror). A
locale adding forms en-US lacks is never flagged — that is what localizing a
plural means.

Several of those exist because the hand-written reviews found defects
nothing was checking for: a selector switching on a variable the code never
passes (the number renders blank), a term called with a parameter its
definition does not select on, and malformed closing tags like `</a >`. The
plural check found one they missed — Polish
`pdfjs-editor-comments-sidebar-title` has only `one`/`other`, so five
comments render the *few* form.

Nothing here assumes what is correct for a language. Conventions — quote
family, apostrophe, ellipsis, dash, no-break space, register — are counted
over the whole tree first, and only deviations from the locale's *own* clear
majority are flagged. Where the tree is genuinely split the report says
`_mixed_` and nothing is raised. That is what keeps Japanese ASCII ellipsis,
Dutch en dashes, and Polish case-parameterized brand terms out of the
results.

## Two things you will want to do

**Add a locale** — put its code in [`config.yaml`](config.yaml). Its first
run has no state, so it reviews the whole tree from scratch, which is much
heavier than a normal run; every run after that is incremental. See
[`docs/adding-a-locale.md`](docs/adding-a-locale.md).

**Say a finding is fine** — one line in `locales/<code>/dismissed.txt` for
a single string you have read. For something that will recur, add a sentence to
`locales/<code>/conventions.md` so the model stops raising it, or a rule to
`locales/<code>/suppressions.yaml` to filter it after the fact. Both are
re-applied to the whole backlog on the next run, so a rule written today
retires findings raised months ago, and deleting a rule brings them back.
See [`docs/suppressions.md`](docs/suppressions.md).

## Where the state came from

Fourteen locales were reviewed by hand between July and August 2026, driven
by [`RUNBOOK.md`](RUNBOOK.md). Those reviews were imported rather than
redone: `tools/import_legacy.py` read the reports into `state/`, classified
each finding against the current tree as open or already fixed, and turned
the maintainer decisions they recorded into the seeded conventions and
suppressions. It ran once and has since been removed; what it produced is
in `state/` and is maintained by the pipeline like anything else.

`tools/selftest.py` pins the result as 35 assertions — the defects those
reviews found must still be caught, and the conventions they established
must stay silent. Run it after touching `tools/checks.py`:

```bash
.venv/bin/python firefox/tools/selftest.py \
    --l10n-dir ~/mozilla-source/git/firefox-l10n \
    --source-dir ~/mozilla-source/git/firefox-quarantine
```
