# Working in this repository

LLM-assisted localization QA. `lib/` is the pipeline; each project directory
(`firefox/`, `android/`, `focus_android/`, `firefox_ios/`,
`mozilla_accounts/`) holds only what differs. Read `README.md` first for
the shape of a run, then the project's own README.

## Commands

```bash
# setup
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt

# deterministic checks only, writes nothing — always safe, always start here
.venv/bin/python lib/run.py --project firefox --locale it --no-llm --dry-run \
    --l10n-dir ~/mozilla-source/git/firefox-l10n --source-dir ~/mozilla-source/git/firefox-quarantine

# a real run
# keys in secrets.env (copy secrets.env-dist), or export them
.venv/bin/python lib/run.py --project android --locale it \
    --l10n-dir ~/github/android-l10n --source-dir ~/github/android-l10n

# the tests — run all five after touching anything in lib/
.venv/bin/python firefox/tools/selftest.py
.venv/bin/python android/tools/selftest.py
.venv/bin/python focus_android/tools/selftest.py
.venv/bin/python firefox_ios/tools/selftest.py
.venv/bin/python mozilla_accounts/tools/selftest.py
```

Local clones are used exactly as they are on disk; nothing is fetched. Pull
them yourself. Android, Focus, iOS and Mozilla accounts pass the same
path twice: the repository is its own reference.

## The rule that matters most

**A false positive costs more than a missed defect.** This output is a
backlog a localization team works through by hand. Every check here was
tightened at least once after producing noise, and several were deleted or
disabled outright when they turned out to be redundant.

Concretely, when adding or changing a check:

1. **Count, never assume.** No check may encode an opinion about what a
   language *should* do. `conventions.py` measures what the tree actually
   does and checks flag deviations from its own majority; where usage is
   genuinely split, nothing is reported. This is what keeps Japanese ASCII
   ellipsis, Dutch en dashes and Polish case-parameterized brands out.
2. **Run it across every locale before believing it.** The first version of
   `ui_references` produced 123–264 false positives per Firefox locale; the
   first plural check flagged most of Polish and Russian. Both looked fine
   on one locale.
3. **Never blame a locale for its source.** If en-US has the same straight
   quote, the same typo, the same odd wording, it is not the locale's
   defect. And never review a string whose source you have not got. Telling
   the reviewer "no source string" does not stop it: it reconstructs the
   English from the id and reports the translation against its own guess.
   Eleven German findings were raised that way in the ten `enterprise/`
   files, which are synced from another repository and have no en-US side in
   this one — including a demand that "Guten Morgen" be an update title. So
   `snapshot.build` leaves a string with no counterpart out of the corpus
   entirely, `llm_baseline.comparable_files` keeps its file out of every
   partition, and `resolve` withdraws the model findings already raised on
   one. The report names the files and says outright that nothing was looked
   for in them — the deterministic checks that need no reference still run,
   and their findings stand.
4. **Add the case to `selftest.py`.** Each suite pins real defects that
   exist in the repositories today and real conventions that must stay
   silent. A defect fixed upstream moves to `FIXED_UPSTREAM` rather than
   being deleted — "the check broke" and "the defect is gone" must stay
   distinguishable.

## Reporting honestly

The finding lifecycle is the fiddliest part of the system and every rule in
it was written after getting it wrong:

- **fixed** — the string changed *and* the defect went with it.
- **withdrawn** — a check stopped firing while the string never moved. The
  check changed its mind; do not call that fixed and credit the team with
  work they did not do.
- **needs-recheck** — the string moved but text matching cannot tell whether
  the defect survived. Say so; do not guess. A quoted fragment stays a
  substring when the fix was to add words around it.

  `string_hash` is what makes "moved" answerable, so it has to record the
  content **when the finding was raised** — for an imported finding, the
  review changeset, not the import date. Anchored to the wrong revision, a
  finding on a string edited between the two reads as untouched and can
  never be re-examined. Never backfill the missing `current` with the whole
  value instead: any later edit would then read as a fix, which is the
  optimistic heuristic this system exists to avoid.

  That applies to parking a finding too, and `_park` exists to enforce it.
  Writing `string_hash = msg.hash()` on the way into the bucket erases the
  very movement that put it there, and both routes back out — `--recheck`'s
  re-queue and the `trusted` set behind `close_reviewed` — test exactly that
  comparison. 589 imported Firefox findings sat parked for a month, 583 of
  them already fixed, because of one such assignment.

  Because the bucket means "matching cannot answer this; a reader must", an
  incremental run re-queues every string carrying one. That is not the
  scheduled hygiene `--recheck` is barred from being: it is bounded by the
  backlog, it drains as the reviewer answers, and without it a finding that
  quoted nothing checkable — 456 of those 589 — has no route out at all.
- **dismissed / suppressed** — a person said it is fine. Kept with the
  reason, never deleted.
- **reads_as_deliberate** — a reviewer-only flag, not a severity. It marks a
  finding where the localized text makes the product assert something the
  en-US never said, so a user cannot tell a slip from an intentional edit.
  It is honoured only on category `B` at impact 1–2 and is outside
  `identity()`, so setting it on an existing finding must not fork it. The
  pull request body leads with these and with impact 1; everything else
  stays in the queue.

A run's delta buckets are reconciled against each finding's *final* status
before rendering: a defect resolved early in a run and raised again by the
reviewer ends up open, and must not also be counted as fixed. `run.py`
refreshes the project's cross-locale page at the end of every write, so the
counts on `reports/<project>.md` are never behind the state.

Two invariants that were violated once each and must not be again:

- Comparison for fix detection is **literal**. It must not fold case or
  strip punctuation — `INDIRIZZO` → `Indirizzo` and `</a >` → `</a>` are
  real fixes. It does have to compare like with like, though: a reviewer
  quotes the file, `state/` holds `parse.flatten` output, and `as_parsed`
  reconciles the three ways they differ — an echoed `id = value` or
  `.attr = value` line, a `*[variant]` marker the parser drops, and
  placeable arguments it strips (`{ NUMBER($n, …) }` → `{ $n }`). Stripping
  is keyed to the message's own id so a value containing `=` survives.
- **An absent fragment only means "fixed" if the string moved.** If the
  string is byte-identical to when the finding was raised, a fragment that
  is not in it was never in it — the quote is unusable and the honest answer
  is `needs-recheck`. 122 findings whose `current` echoed the whole source
  line were one unrelated edit from closing themselves as fixed.
- **Rewording a check is not the check changing its mind.** `fid` folds in
  the summary, so renaming a message gives the same defect a new one. If
  `resolve` matched on `fid` alone, the stored finding would read as
  un-re-raised and be withdrawn, and `merge` would then refresh that
  withdrawn record in place rather than reopening it — the defect leaves
  the backlog with nobody deciding it should. `still_raised_loose` and
  `Finding.rekey` exist for this; keep them fed.
- **Silence from the reviewer closes nothing about an unchanged string.**
  The model is not deterministic; not spotting a defect twice is not
  evidence it is gone. No flag may relax this.

## The published site

`site/` builds `_site/` from `reports/` and is deployed to GitHub Pages by
`.github/workflows/pages.yml` on push to `main`. Two things there are
deliberate and easy to undo by accident:

- Markdown is rendered **at build time**, and the source is HTML-escaped
  **before** rendering. Reports quote the strings they criticise, and those
  quotes contain real markup (`<span data-l10n-name=…>`, `<img>`, `<br>`),
  some outside code spans. Passthrough would let a translation inject markup
  into a public page; a stripping sanitiser would delete the text the
  finding is about. Escaping shows it as text, which is what a reviewer
  needs.
- The artifact is built from `reports/`, plus counts read from
  `*/pontoon_suggestions/` and `*/state/` for the landing page
  (`site/bot.py`, `site/progress.py`) and each locale's overview
  (`site/locale_page.py`, at `#/<locale>`). Only counts leave `state/`:
  `firefox/state` is 24 MB and must not be published.

`node site/selftest.mjs` covers the dropdown logic, which is where the real
complexity is: coverage is ragged, so the project list depends on the locale
and must fall back rather than request a report that does not exist.

## Cost and scope

Do not write dollar figures or token estimates anywhere in the repository —
that was a deliberate decision. Describe paths by what they do: a baseline
reads the whole tree, an incremental reads a delta, deterministic checks
involve no model.

`--recheck` is for repairing state after the *checking logic* changes. It
is not scheduled hygiene and must stay out of the workflows.

## Saying a finding is fine

Three mechanisms, narrowest first — see `<project>/docs/suppressions.md`:

| Scope | Where |
|---|---|
| one string you have read | `locales/<code>/dismissed.txt`, one line |
| a class that will recur | `locales/<code>/suppressions.yaml` |
| never raise it at all | `locales/<code>/conventions.md` (prose, injected into the prompt) |

All three are re-applied to the whole backlog every run, so they are
retroactive and reversible. Prefer `conventions.md` when it fits: nothing is
raised and no review work is spent.

## What the automation may touch

A run writes its project's `state/`, its own files under `reports/`, and on
first sight of a locale a draft under `locales/`. It never edits the content
it reviews and never edits itself. The incremental reviewer is a plain API
request with no tools; the from-scratch reviewer runs with `Read,Grep,Glob`
and an explicit deny-list. Keep it that way — changing the checks is a human
commit that `selftest.py` re-pins.

The exception is `pontoon-suggestions.yml` (`lib/autosuggest.py`), which
publishes model-made fixes to Pontoon under the `PONTOON_TOKEN` owner's name
and writes `<project>/pontoon_suggestions/<locale>.json` and `dismissed.txt`
lines tagged `auto-suggest`, through its own pull request per project,
which it squash-merges itself once every check on it has passed
(`digest.py --wait-merge`). It skips locales listed in a project's
`pontoon.readonly_locales` before the model is asked anything: Pontoon's API
does not report read-only locales, an upload is just refused, and a run that
could only dismiss would hide findings nobody can fix there. It is manual
only; never schedule it. Its fixer is a plain API request too, and
every edit goes through `suggest.changes` before anything is sent.

Asking the model and sending are separate jobs, and must stay so. `fix` runs
once per locale, in parallel, without a Pontoon token, and saves a plan
(`run --save`); `send` is a single job that takes the plans one by one.
All uploads share one account's quota, and a single job is simpler to re-run.
(Until Pontoon v2026.12.22, two uploads to a project at once could also
deadlock.) Uploads are sent again after a 5xx or a 409, Pontoon's answer to a
conflict or a deadlock, because the import is a single transaction
and a repeated text comes back `unchanged`; comments never are, since a second
one would be posted.

A pretranslated string has no approved translation to suggest against, so its
fix replaces the pretranslation (`upload/pretranslations`), which needs the
account to be in Pontoon's `pretranslators` group. Pontoon's API returns
approved translations only: a string counts as pretranslated when it has none
and the locale has pretranslations in that project (`suggest.pretranslated_in`).
Pontoon itself never replaces an approved translation this way. The new text
reaches the repository unreviewed, as the old one did, and rejecting it
dismisses nothing: nobody chose the old text either.

Each suggestion carries a comment telling the reviewer why it was made
(`lib/pontoon_comment.py`), written for that by the fixer along with its edit
and stored as `reviewer_note`. The finding's summary is never posted in its
place: it can name several strings, and it describes the defect rather than
the change. The comment goes on the translation ID the upload returned
(`pontoon_pk`), restored translations included, from the account that
submitted. `pontoon_review` must keep leaving that account's comments out: on
a rejected suggestion ours would otherwise become the reviewer's reason, in
`dismissed.txt` and in the convention proposals. A comment that fails never
fails the upload; `pontoon_comment.py --submit` posts what is missing, asking
Pontoon first so none is posted twice.

The fixer closes a string's findings when it judges them `false_positive`
or `unreliable` (it cannot confirm a defect). `skip` is reserved for a
real defect too large for a small edit, and stays open: a skip used to
cover doubt as well, and since a skipped finding is offered again only
when its group next runs, doubted findings sat open with nothing recorded.
Its dismissals are not a person's decision, so reports count them as
*Closed by the fixer*, never under "closed by a person". Each line carries
the hash of the string it judged, and the QA run withdraws it
(`dismiss.withdraw_moved`) once that string changes: keyed by string id
alone, it would hide every finding raised on any later text.

The QA runs read those suggestions back (`lib/pontoon_review.py`, before the
review) and so also write `pontoon_suggestions/` and `dismissed.txt` lines
tagged `pontoon-rejected`. That is a Pontoon reviewer's decision being
recorded, not the tool's: a dismissal is written only when the suggestion
was rejected, the translation is byte-identical to when it was sent, and
every open finding on the string is one the suggestion addressed. A
rejected string that has moved stays open for the review to re-read. An
approval closes nothing — the finding is fixed when the repository has the
text. A suggestion with no answer in the window stays `pending`. The
reviewer's comment is the reason. Without one, the model infers a reason
and the line says it is inferred. The tool removes only its own tagged
lines.

A dismissal covers one string, so a reviewer mistake that recurs (fy-NL's
accent on a capitalised initial) comes back on every new string.
`lib/proposals.py` runs after the rejections are recorded and asks, in one
plain request made only when its input changed, which reasons recur across
the locale's `pontoon-rejected` and `auto-suggest` lines in every project.
It writes the answer to `state/<locale>/convention_proposals.json`, and the
report and PR body show it as *not applied*. It never writes
`conventions.md`: an inferred reason promoted to a convention would hide a
class of real defects with nobody having decided it. The code, not the
prompt, requires three strings and a Pontoon rejection among them.

`qa-digest.yml` (`lib/digest.py`) merges the QA pull requests. On Monday at
08:00 UTC it squash-merges each `l10n-qa/<project>` pull request and emails
`digest.RECIPIENTS` what changed, over SMTP, the way `mozl10n-linter` sends
its failure emails. It leaves a pull request open, and puts it at the top of
the email with the reason, when any check on its head has not passed, its
QA workflow is still running, or it touches `<project>/locales/` with
anything but `pontoon-rejected` dismissal lines and the removal of
`auto-suggest` ones. The checks
are tested in the script because `main`'s ruleset requires `checks` but lets
admins bypass it, and the merging token is an admin's. The email is
generated by code from `summary.delta`, never by a model, and its HTML part
goes through `site/build.py`'s escaping renderer.

## Adding a project

Sibling directory with `config.yaml`, `prompts/`, `tools/checks.py`,
`docs/`. Things that vary in config: `layout` (how localized files map to
source files — `mirrored`, `android`, `xliff`; add a loader in
`lib/layout.py` for a new shape), `checks` (ordered; an unknown name fails
loudly), `baseline` (`agent` hands whole files to a subagent, `batched`
sends strings through the API — use `batched` when one file is too large for
an agent to read), `display_name` where the directory name would render
badly in a heading, and `context` where a sibling project shares the
repository and the team.

**Read a sibling, never check it.** Focus was split from `android/` and
both read android-l10n. Each lists the other under `context:` so a locale's
conventions are counted over both trees: measured on its few hundred
strings alone, 25 Focus locales inferred a convention from one or two
characters, and en-GB and en-CA learned no spelling rules at all. Focus
also offers Android Components, which it is built on (Fenix is not), to
`ui_references`. Context strings are never checked, reviewed or reported.

**Delete a check that cannot fire.** Android's `translatable`, Focus's
`plurals`/`selectors` and iOS's `plurals`/`markup` were dropped after
checking the repository, not assumed away. A check that never fires reads as coverage and is only noise waiting
to happen — record the absence and the evidence in the project's
`tools/checks.py` docstring.

Add it to the digest too: `lib/digest.py` finds projects by their
`config.yaml`, but expects the workflow at `<project>-qa.yml` and the branch
at `l10n-qa/<project>`.

Give it its own workflow and its own PR branch: different projects have
different reviewers, and neither team should have to read the other's
findings.
