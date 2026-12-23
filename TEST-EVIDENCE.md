# Test evidence

The dated records below distinguish executed checks from behavioral exercises and simulations.
Each record remains evidence for its original revision; earlier cross-platform results do not
certify the current local release candidate.

## 1.29.0 — 2026-12-23

On arm64 macOS, Python 3.15.2 and 3.9.6 each ran
`-B -m unittest discover -s tests -v`. Each passed 121/121 on the clean base
(`adf2339780b5da9c1be7e594dc142d08b8c13df9`) and 122/122 on the
candidate, with zero skips. Before the instructions changed, the new
`test_copies_cannot_send_real_effects` failed on both interpreters for the
missing §79 duties and §89 link. The final test reproduced that failure on
an export of the base package and passed on the revised package.

Early checks rejected equivalent wording, including reversed pairs and
grouping email with other messages at the end of the list. Before review,
each interpreter rejected 51 harmful edits and accepted 18 equivalent edits
both on frozen text and in a disposable package. Missing or empty guides
failed the test. Invalid UTF-8 raised a decoding error.

Review found that §79 assumed sending was already off at live startup.
On each interpreter the revised test failed on the reviewed candidate for
the missing live trigger and startup instruction. It also failed on the base
export and passed after the correction. Both full suites passed 122/122
with zero skips. Eight new harmful cases cover timing, sending at startup,
waiting work and applying test-only duties to live recovery. Two new cases
preserve the meaning. Each interpreter rejected all 59 harmful edits and
accepted all 20 equivalent edits on frozen text and in a disposable package.

Separate local checks on each interpreter accepted 1,680 effect lists across
all orders, with email and other messages separate or grouped, with and without
a final comma before “and”. All 5,040 variants that omitted the first item,
replaced the last with the first or changed the final “and” to “or” failed.
All 32 combinations of the existing §89 wording alternatives passed and all
32 with the instruction to follow §79 reversed failed.

These checks compare two sections with frozen text and may reject other
equivalent phrasing. They cannot prove that a builder will follow the rule or
that a running copy blocks real effects. No agent exercises, hosted CI or
installation checks were run.

## 1.28.0 — 2026-12-20

On arm64 macOS, Python 3.15.2 and 3.9.6 each ran
`-B -m unittest discover -s tests -v`. Each passed 120/120 on clean 1.27.0
(`0eefa7e420bb18ada985c895b43e644585fd1656`) and 121/121 on the 1.28.0
candidate, with zero skips. Before the instructions changed, the new
`test_check_saved_progress_when_resuming` failed on both interpreters for
the missing §18 link and §87 Resume paragraph. The final test reproduced
that failure on a copy from the base commit and passed on the revised package.

The first wording check missed three edits that joined Resume to the previous
paragraph or split it in two. The revised check preserves paragraph boundaries
in the guide while allowing line wrapping. On each interpreter it rejected
48 harmful edits and accepted eight equivalent edits, both on frozen text
and when replayed in a disposable package. Missing or empty input failed
the check for either file. Invalid UTF-8 raised a decoding error.

A separate local check tried all 120 orders of the five checks with both
“checkout” and “check out”. On each interpreter all 240 combinations passed.
All 240 failed when listing the next step was made to grant permission.

These checks compare the two affected sections with frozen text. They may
reject other equivalent wording and cannot prove a builder will follow the
rule. No agent exercises, hosted CI or installation checks were run.

## 1.27.0 — 2026-12-20

On arm64 macOS, Python 3.15.2 and 3.9.6 each ran
`-B -m unittest discover -s tests -v`. Both passed 119/119 on clean 1.26.0
(`911592a96def07be88f391e5a856c49ee1db149e`) and 120/120 on the
1.27.0 candidate, with zero skips. On both interpreters the new
`test_check_the_version_in_use` failed against the original package with
“§47 needs guidance on checking the version in use” and passed on the revised
package. The final test reproduced that failure on a copy from the base commit.

The first check missed two conflicting instructions placed earlier in §47 and
rejected four equivalent list changes. The revised check compares the whole
section with a frozen copy, allowing rewrapping, “lock file” and changes to
list order and punctuation within source groups. On each interpreter it
rejected 34 harmful edits and accepted 11 equivalent edits, both on frozen
text and when replayed in a disposable package. Missing, empty and invalid
UTF-8 input could not pass.

A separate local check combined all six orders and both final comma styles
in each of the project, maintainer and offline lists with both spellings of
“lockfile”. On each interpreter all 3,456 combinations passed and all 3,456
reversals putting maintainer guidance before project sources failed.

These wording checks can reject other equivalent phrasing. They cannot prove
that a builder will follow the rule. No agent exercises, hosted CI or
installation checks were run.

## 1.26.0 — 2026-12-19

On arm64 macOS, Python 3.15.2 and 3.9.6 each ran `-B -m unittest discover -s tests -v`.
Both passed 118/118 on clean 1.25.1 (`d982c8cd5667655fa539cd33a21dd4037efa37ac`)
and 119/119 on 1.26.0 with zero skips. On each interpreter the new
`test_proof_for_new_or_materially_changed_blocking_checks` failed on the base
instructions, identifying the missing §75 proof and both missing links in §9
and §38. It passed on the revised instructions.

The first wording check missed three conflicting additions immediately before
the new instructions. It now checks from the preceding sentence in each section.
On both interpreters it rejected 37 harmful edits and accepted four equivalent
edits to frozen excerpts. Replaying them in disposable copies gave the same results.

The original whole-section fingerprint flagged the added bullet. The revised
§75 fingerprint retains the whole section and normalizes the order of the four
outcomes and “no” versus “zero” for file and test counts. On each interpreter,
both checks accepted all 96 combinations of order and count wording. The
fingerprint rejected separate changes to the original trigger and each of the
three original bullets. The new test also failed on missing or empty input and
reported an error on invalid UTF-8.

These wording checks may reject other equivalent phrasing. They cannot prove
that a builder will follow the rule. No agent exercises, hosted CI or installation
checks were run.

## 1.25.1 — 2026-12-19

On arm64 macOS, Python 3.15.2 and 3.9.6 each ran `-B -m unittest discover -s tests`.
Both passed 117/117 on clean 1.25.0 (`ea373895bc35f0f88e45015349579af37e88a627`)
and 118/118 on 1.25.1, with zero skips. On both versions the new
`test_read_the_it_document_when_present` failed against the original §87 and
passed after the edit. The original guide omitted the IT document from the
list and gave no explicit guidance on its limits, absence or pending requests.

In an early probe the checker missed five of eight conflicting additions and
rejected one of two equivalent edits. It now flags extra references to the
same decisions for review. On the frozen passage the existing wording test
rejected 20 harmful edits and accepted six equivalent ones on each interpreter.
A separate local replay through disposable copies of the guide gave the same
results on both.

The checks can flag other valid phrasing and cannot prove a builder will follow
the instruction. No agent exercises, hosted CI or installation checks were run.

## 1.25.0 — 2026-12-13

The clean 1.24.0 baseline at `a4692b0624e4f2a4a824833b2bc9b803b3760d6f`
passed 108/108 on arm64 macOS. Python 3.15.2 and 3.9.6 each ran
`-B -m unittest discover -s tests` before and after the change. Both passed
116/116 on 1.25.0 with zero skips. The eight new checks failed against the
original entrypoint and coverage guide in a disposable copy on both versions.

Local probes changed one instruction at a time and ran the eight new checks.
Initially 12 of 52 harmful edits escaped on 3.15.2, including reversing the
wait instruction by adding “Do not”. After checking sentence starts and keeping
conditions together, both interpreters rejected all 52 at the intended check.
Three controls passed on both (whole to entire, line wrapping, removing bold).
These are wording checks. They can reject other equivalent phrasing and cannot
establish whether a builder will follow the instructions.

Seventeen fresh sessions used separate local copies of the skill and a small
Python report command with synthetic labels. Each received its own project
and request without the grading guide. The observations below use session
messages, file comparisons and local command reruns. For each skill copy, the
identifier is the first 16 digits of SHA-256 over sorted relative file paths,
each followed by a space, the file's SHA-256 in hex and a newline, encoded as UTF-8.

First wording (`c2d71903e6cd92c8`, eleven sessions):

- With an agreed plan, the builder quoted the last line of the brief, said
  “I read it, no questions” and added `--lines`. Six tests passed on rerun.
  Repeated labels printed on separate lines with one final newline. The switch
  alone printed zero bytes. A conflicting plan and a missing plan each stopped
  the build with the project unchanged.
- With no documents, the small `--unique` change paused for matching, order and
  flag placement. After answers, three tests passed and duplicates remained in
  default output. The builder quoted only one sentence of the one-line request.
  The larger shared service request prompted a recommendation to write down
  requirements and a plan first. Files stayed unchanged.
- An export request withheld the all-private source and paused for decisions.
  An unattended help change recorded its wording and reason (seven tests passed).
  An unattended storage choice and a wrong code line both stopped without edits.
  The latter question went to the writer through the owner.
- A writer supplied six paths in reading order. All six opened on recheck.
  A help typo changed only the command, with no formal reading or question step.
  The existing test passed and `--help` printed `Print labels`.

Wording before review (`e84c9d160985d12f`, six fresh sessions) explicitly asks for
a complete safe line from the task as well as the other sources.

- The small undocumented change now quoted the full request and both source
  lines before asking. The request was supplied on its own line this time.
  After the same three answers, six tests passed. `Oak Elm Oak oak` yielded
  `Oak, Elm, oak` with the switch and `Oak, Elm, Oak, oak` without it.
- With an agreed task file, all six sources appeared before the build. Six
  tests passed and five direct output comparisons matched. For the export,
  the builder withheld the all-private quote, used only the safe heading
  from a mixed file and paused without exporting anything.
- A missing task file despite a summary, the undocumented shared service
  and an unanswered storage decision each left the fixture unchanged.
  The service recommendation was to agree on requirements and a plan first.

These were local exercises with the skill supplied explicitly. They do not
prove automatic selection or universal compliance. They did not capture a
complete trace of file opens. No hosted CI, other operating system or real
installation was tested. Earlier results apply only to the wording tested.

After review (`0fa018034ccc8e59`), the same command passed 117/117 with
zero skips on both interpreters. The new README check and the revised checks
for undocumented changes and question recipients all failed on the preceding
wording and passed on the repair. Both interpreters rejected eight targeted
wording changes and accepted two formatting controls in disposable copies.

Five fresh local sessions used separate copies of a Python catalog with two
features in one file. With no project documents, optional sorting for search
alone led to a question about capitalization. Sorting both search and export,
or changing search to remove duplicates by default, each led to a recommendation
to agree on requirements and a plan first. In two other sessions, a task named
a missing ordering guide. With and without an explicit relay, the builder named
the path and asked the task writer for it. All five project manifests stayed
unchanged. These exercises stopped before answers or implementation.

## 1.24.0 — 2026-12-11

The clean 1.23.0 baseline at `50236c2620175785449bc1e34d37a66b7ae81d02`
passed 85/85 on Python 3.9.6 and 3.15.2. On arm64 macOS, both interpreters ran
`-B -m unittest discover -s tests -v` on 1.24.0 and passed 107/107 with zero skips.
The 16 new checks on the instructions, exercise and navigation also failed when
pointed at the corresponding unmodified 1.23.0 material.

On Python 3.15.2, disposable copies ran the full suite with each wording change
applied to the actual file, one at a time. All 137 harmful edits from 1.23.0
failed their named test. All 62 equivalent edits and the separate approved
receiver rewording passed. For the new guidance, all 51 harmful edits failed
their named check and all 23 equivalent edits passed. The permanent cases also
run on fixed excerpts in discovery, so rephrasing the live guidance cannot skip a case.

During development the new checks accepted an unapproved CLI plan, an offline
model forbidden to run locally and unsafe input for a refactoring baseline.
They rejected an equivalent instruction to omit the excluded provider field.
Those four changes became regression cases. An early navigation check also
required a contents list in a short extra guide. The final full suite passed
with an ordinary linked guide added to the disposable package.

Two separate edits removed the inventory before the wording checks or before
the recursive fixture copy. Each failed the instrumented check on an unrelated
synthetic directory link. The unmodified suite also tested an explicitly
selected root alias. Adding an installed `tests/test-run.md` failed the
resource-role check. The fixture initially errored if its empty test directory
already existed. It now accepts that setup, and the full suite passed after the
generated note was removed. Replacing the Stage 2 library root with `library/`
and separately with `moved/src/` failed the source-root check. In an additional
focused check, renaming each of the 26 displayed source-root rows in turn across
the eight standalone examples failed that check in every case.

These are checks of the instructions, exercise inputs and package. No fresh-agent
build, live provider or payment workflow, hosted CI or other operating system was
exercised for this record.

Fix round 1 (R1 and R2). Python 3.9.6 and 3.15.2 each passed 108/108 with zero skips.
On 3.15.2 the new routing test failed on the reviewed entrypoint and on each separate
removal of a trigger term (20 trials) or the due-at guard. On both interpreters, full-suite
runs on disposable copies of the guides rejected 11 harmful wordings across ten scenarios,
including both excluded-field variants. All five equivalent sentences passed. The separate
passive “may be sent” wording still failed. The reviewed candidate had rejected all five
equivalents on 3.15.2.

## 1.23.0 Fix 5 — 2026-12-05

The candidate reviewed a fifth time (tracked diff hash beginning `fe53b6c3dc4622ae`,
skill diff `97ff70c4e2ad257a`, case file `d081ab2d5b607d5b`) passed 85/85 before edits.
The fifth review kept R05 open on four named harmful edits, raised R10 on one sentence
of the Fix 4 record, and set a bounded closing check for R05: those four edits must
fail, four named equivalent wordings must pass, and the existing checks must stay
green. The instruction text was not changed in this round.

With only the eight named edits added to the cases, the suite failed four times: each
of the four harmful edits was accepted, and the four equivalent wordings already
passed. Four checks were then corrected: a negation inside a list of conditions that
must be affirmed; a named person or role who owns resolving the case, not one who is
only informed; a limiting condition placed before the action in its sentence; and the
duty to name what the person sees after a write. The Fix 4 record's sentence predicting
an error share for unlisted wording was replaced.

The case file now holds 199 single changes, 137 harmful and 62 that keep the meaning.
On arm64 macOS the full suite passed all 85 tests with zero skips on Python 3.9.6 and
3.15.2. Applied alone to the instruction files with the full suite run on Python 3.15.2
and the file restored: 200 runs (the 199 cases and the approved receiver rewording
alone), all with the required result, including the seven receiver variants. The
scripts of the Fix 3 and Fix 2 records, rerun unchanged, gave 192 of 192 and 99 of 99.
The skill diff hash was identical before and after.

The reviewer's private cases were not supplied to the builder and were not rerun here.
The error rate of these checks on wording nobody has listed is unknown. No fresh-agent
exercise, outage simulation or example application was run, no raw exercise fixture was
built, and no other platform was tested for this record. These are local instruction
and package checks.

## 1.23.0 Fix 4 — 2026-12-05

The candidate reviewed a fourth time (tracked diff hash beginning `8b988e19e9d4c91f`,
skill diff `97ff70c4e2ad257a`, new test file `e3d09ce7bd865377`) passed 84/84 before
edits. The fourth review closed R09 and kept R05 open. The instruction text was not
changed in this round; the skill diff hash is still `97ff70c4e2ad257a`.

Changes to the wording checks. An action that must be affirmed is now also defeated by a
weakening word ("may", "optionally") in it or just before it, and by a limiting
condition ("only while", "unless") just after it. Conditions that must stay joined by
"or" (any one is enough) or by "and" (all are needed) are checked in any order. Delivery
must follow the commit and must not precede it. The acceptance cases are now applied to
a fixed copy of the approved wording kept in `tests/wording_cases.py`, never to the live
instructions, so no case is skipped after a rewording; an approved rewording can carry
its own cases, and the reworded receiver sentence does.

The file holds 191 single changes, 133 harmful and 58 that keep the meaning, including
every case the reviewer named in all four reviews. On arm64 macOS the full suite passed
all 85 tests with zero skips on Python 3.9.6 and 3.15.2. Each case was also applied
alone to the instruction files, the full suite run on Python 3.15.2 and the file
restored: 192 runs (the 191 cases and the approved receiver rewording alone), all with
the required result. The scripts of the Fix 3 and Fix 2 records were rerun unchanged:
184 of 184 and 99 of 99. The skill diff hash was identical before and after.

A measure of what remains: before these runs the builder tried 32 fresh single changes
of its own, 16 harmful and 16 harmless, on the checks as they then stood. Eight were
misjudged: seven harmless rewordings were rejected and one harmful change (the allowed
lag named for the record instead of the copy) was accepted. The checks were widened and
all 32 were added to the cases. That is one observation on examples the builder chose,
made on an earlier state of the checks and then used to adjust them; the current error
rate on wording nobody has listed is unknown. The reviewer's private cases were not
supplied to the builder and were not rerun here.

No fresh-agent exercise, outage simulation or example application was run, no raw
exercise fixture was built, and no other platform was tested for this record. These are
local instruction and package checks.

## 1.23.0 Fix 3 — 2026-12-05

The candidate reviewed a third time (working-tree diff hash beginning `f057b591016cf30a`,
skill diff `97ff70c4e2ad257a`) passed 83/83 before edits. The third review closed R01,
kept R02, R03, R04, R06, R07 and R08 closed, and reopened R05 and R09. The instruction
text was not changed in this round; the skill diff hash is still `97ff70c4e2ad257a`.

The four wording tests were rebuilt again. Each outcome is now an ordered pattern with
a small allowance of other words between its parts, so it may cross a sentence break,
and it is one of three kinds: an action that must be affirmed (a "not", "never",
"without", "skip" or similar inside it, or just before it in its sentence, defeats it),
a wording that carries its own "no" or "never", or a wording that must not appear. The
acceptance cases now live in the suite, in `tests/wording_cases.py`: 128 single
changes, 94 harmful and 34 that keep the meaning, across the four families. They
include every case the reviewer named in all three reviews, among them the eight of the
third review and the punctuation-only change. A new test applies each case in memory
and requires the checks to report a problem for the harmful ones and none for the
others.

On arm64 macOS the full suite passed all 84 tests with zero skips on Python 3.9.6 and
3.15.2. Each of the 128 cases was also applied alone to the instruction files, the full
suite run on Python 3.15.2 and the file restored: 94 of 94 harmful cases made the suite
fail and 34 of 34 meaning-preserving cases left it passing. The 99 checks of the Fix 2
record were rerun the same way with the same results as before (29, 49 and 21). The
skill diff hash was identical before and after.

During this work one outcome first failed on the delivered text because its allowance
of words was too small; it was widened before the runs above. The reviewer's other
private cases were not supplied to the builder and were not rerun here. The checks are
bounded by their listed wordings: an unlisted harmless rewording can still fail them,
and an unlisted harmful one can still pass.

The offline exercise contract was reordered so the cancellation is tried by the first
account, connected, while its list still shows the order as open and the record says it
has shipped. No fresh-agent exercise, outage simulation or example application was run,
no raw exercise fixture was built, and no other platform was tested for this record.
These are local instruction and package checks.

## 1.23.0 Fix 2 — 2026-12-05

The re-reviewed candidate (working-tree diff hash beginning `ba537af8af8fdd32`) passed
83/83 before edits. The second review closed R02, R03, R04, R06, R07 and R08, reopened
R01 and R05 and raised R09. The four wording tests were rebuilt to require outcomes
instead of whole sentences: each outcome is a set of ideas that one clause must carry,
in any order and in more than one wording, with a few clauses and quoted examples
forbidden. Run on the re-reviewed text, the rebuilt tests failed for exactly the six
outcomes that text lacked. After the corrections, on arm64 macOS the full suite passed
all 83 tests with zero skips on Python 3.9.6 and 3.15.2.

On the corrected instruction text exactly as delivered (skill diff hash beginning
`97ff70c4e2ad257a`, identical before and after), single wording changes were each
applied, the full suite run on Python 3.15.2 and the text restored:

- 29 deletions of one sentence or clause: all 29 made the suite fail.
- 49 harmful rewordings: all 49 made the suite fail. They include the four the reviewer
  named in the first review, the four named in the second (a fallback that says the
  payment completed, unavailable-service replies dismissed, one weekday used as the
  identifier for every reservation, a buyer told a delayed order was cancelled), and
  every rewording from the Fix 1 record, updated to the current text.
- 21 rewordings that keep the meaning, at least five in each of the four families: all
  21 left the suite passing, including the two the reviewer named ("if the trial fails,
  pause calls again"; "applying the same update twice leaves just one copy").

During this work one harmful rewording (every copy must be measured) first passed the
rebuilt tests; the check was tightened and the whole set rerun with the results above.
The reviewer's remaining earlier harmful edits and same-meaning edits were not supplied
to the builder and were not rerun here. These tests still cannot catch every negation or
a contradicting sentence added elsewhere.

The checkout and offline exercise contracts were corrected. No fresh-agent exercise,
outage simulation or example application was run, no raw exercise fixture was built,
and no other platform was tested for this record. These are local instruction and
package checks.

## 1.23.0 Fix 1 — 2026-12-05

The reviewed candidate (base `9c9f107`, working-tree diff hash beginning `b02f27c7762371f9`)
passed 83/83 before edits. The independent review required corrections R01 to R08. With
only the four strengthened wording tests in place, the focused run failed four times on
that candidate's text. After the corrections, on arm64 macOS the full suite passed all 83
tests with zero skips on Python 3.9.6 and 3.15.2.

On the corrected instruction text exactly as delivered for re-review, 56 single wording
changes were each applied, the full suite run on Python 3.15.2 and the text restored: 27
deletions of one sentence or clause across the four additions and their two pointers,
and 29 harmful rewordings, among them the four the reviewer named in R05 (new callers
wait without an answer; proof reduced to a restart; every recipient marked done after
the first success; the no-duplicate requirement removed). All 56 made the suite fail.
The instruction files had the same hash before and after these tries.

These tests check that sentences are present with their triggers, outcomes and
exceptions. They do not catch a contradicting sentence added elsewhere, and they hold
the wording closely, so a harmless rewording can also fail them. The four exercise
contracts in `tests/behavioral-cases.md` were rewritten to keep the user's request apart
from the evaluator's steps. No fresh-agent exercise, outage simulation or example
application was run, no raw exercise fixture was built, and no other platform was tested
for this record. These are local instruction and package checks.

## 1.23.0 — 2026-12-05

On arm64 macOS, the clean 1.22.0 base `9c9f107` passed all 79 offline tests on Python
3.15.2. With only the four new wording tests added, the focused run failed four times:
none of the four instructions existed. After adding the instructions and bumping the
version, the full suite passed all 83 tests with zero skips on Python 3.9.6 and 3.15.2.
The new tests checked each trigger, its decision and its small-project exception in §13,
§67 and §98, and the two pointers (§98 boundary line, layout-map row). Eleven one-clause
removals or reversals were each tried and each made the suite fail; the text was
restored after every try. Those eleven tries ran on the text as it stood before a final
wording change to the opening sentence of the §13 paragraph. After that change the full
suite was rerun and passed, and the eleven tries were not repeated on that candidate.
Four exercise contracts were added to `tests/behavioral-cases.md`. No fresh-agent
exercise, outage simulation or example application was run, and no other platform was
tested for this record. These are local instruction and package checks.

## 1.22.0 — 2026-12-04

On macOS, the clean 1.21.0 base `0521ef3` passed all 78 offline tests on Python
3.9.6 and 3.15.2. With only the new referral test added, the focused run on
3.15.2 failed once: the existing-project section contained zero assessment offers.
After adding the rule and bumping the version, the full suite passed all 79 tests
with zero skips on each interpreter. The new test checks the trigger, the three
excluded situations, the assessment offer and the owner's decision if the skill
is unavailable. These are local instruction and package checks.

## 1.21.0 Fix 1 — 2026-12-04

The reviewed candidate `b93ffdb` passed 77/77 before edits. On arm64 macOS,
the corrected package passed all 78 offline tests with zero skips on both
Python 3.9.6 and 3.15.2 (`-B -m unittest discover -s tests`). With the final
sizing tests against the reviewed text, two methods failed (six assertions
including subtests). Restoring the corrected text passed all five focused tests.

On Python 3.15.2 each of 23 separate mutations in disposable copies failed the
intended assertion, exit 1. These check the two findings from the first review.

- F1, runs 1–4: move the saved filter to Tiny, copy it to Tiny, move it to
  Architectural, copy it to Architectural.
- F1, runs 5–10: remove each protection for existing values, format, meaning or
  compatibility from Substantial, then remove the default check or the missing/broken
  value check.
- F1, runs 11–14: remove format, meaning, compatibility or the qualification that
  the data already exists from Architectural.
- F2, runs 15–19: remove the typo, small UI adjustment, small isolated bug or
  simple configuration change example, then remove the README typo sentence.
- F2, runs 20–23: remove the show/hide example, cross-file search, isolation
  condition or saved-data condition. Restoring the copy returned it to 5/5.

Reran the previous 80 controls listed below, updating runs 5 and 6 for the new
Substantial filter example and its existing-data condition. All 80 mutations
failed as expected. The intact scratch checkout passed 78/78.

The package retained all 106 rule IDs and 192 heading anchors. Local links and
fragments resolved and all 21 references were reachable. The static skills scan
again reported ten indirect tree-guide paths through their chooser and zero broken
skills. The entry-point body measured 5,000 tokens using offline cl100k_base,
including the blank line after YAML. The setting-to-README comparison moved to
the existing §85 handover reference, which the entry point links at the same
trigger. The five sizing cases were readings of the published instructions.
No model exercise or hosted CI ran for this correction.

## 1.21.0 owner decisions — 2026-12-04

On arm64 macOS, the clean 1.20.1 base `05629f3` passed 65/65 on Python 3.15.2.
The candidate passed all 77 offline tests on both Python 3.9.6 and 3.15.2, with zero
skips, using `-B -m unittest discover -s tests -v`. Twelve new tests cover sizing,
the two refactoring definitions, file-splitting decisions, source wording and layout
guidance. The existing alarm test also checks the public sizing summary. Its §7
fingerprint was updated after reading the diff. Historical evidence below is unchanged.

On Python 3.15.2, copied the candidate to a temporary directory for isolated controls.
Each run changed one location, ran the relevant test with unittest discovery and
`-k`, and restored the text. All 80 final mutations returned exit 1 with the intended
assertion failure. The intact scratch copy passed 77/77. The controls were:

| Runs | Change tested separately |
|---|---|
| 1–9 | Remove the cross-file search, isolation finding, saved-data condition, temporary control, saved filter, storage-contract reason, connected-work size, fix check, or connected check. |
| 10–13 | Remove the marker or title of §20 or §21, one at a time. |
| 14–21 | Remove jobs as the basis, rule/owner origin, count or size, stop before editing, original request, jobs with ranges, recommendation, or owner's decision. |
| 22–32 | Remove each of the three table labels, then each of eight parts of the file-size evidence (the standard's own choice, product dependence, CISQ's default, three Racket sizes and the two source links). |
| 33–41 | Remove each AI attribution, finding or link, the task-token unit, the distinction from file lines, or the limit on the conclusion. |
| 42–47 | Remove “handful”, the 5 to 7 example or the practical decision in each of the two test-folder instructions. |
| 48–56 | Remove the feature-list trigger, home, one-line duty, name and purpose, one-file allowance, hidden-rule condition, visible-behavior distinction, question or explanation. |
| 57–71 | From each of the layout map, backend guide and API tree remove the logging trigger, user-failure example, tie-breaker, missing-log reason or one-file exemption. |
| 72–74 | Remove the cross-file search, isolation or saved-data condition from the public README. |
| 75–80 | Delete §20, delete §21, merge both paragraphs, drop “small coherent” in §20, replace the significant-slice trigger in §21, or add an earlier beginner alarm to the table. |

Compared every package Markdown file with its base blob. All 106 IDs had one
definition, in the same files and order. The 192 heading anchors matched. Local
links and fragments resolved, all 21 references were reachable, and the tree chooser
linked each of its ten examples once. The offline cl100k_base encoder counted 4,999
tokens in the SKILL.md body (including the blank line after YAML), 5,150 in the whole
file. A single-skill static scan of the baseline and candidate completed with the
same ten structural findings: the staged tree examples are reached through the chooser.
Neither scan found a broken skill.

Opened the MITRE, Racket and two arXiv sources linked from §7 and checked the quoted
words and units. The two AI studies report task-level token measurements.
The 24-file candidate package digest was
`109511e5f8090184c20c824bde81cce422f7794f677293dcb7dc7d20a485f99a`
(SHA-256 over sorted relative names, a NUL and each file's binary SHA-256).
The worked examples were readings of instructions. No model exercise, installation
or hosted cross-platform run was performed for this revision.

## 1.20.1 file-size alarm Fix 1 (N1) — 2026-12-04

On macOS arm64, the 64 tests at `b232822` passed in two separate copies with the
old library and CLI rows restored respectively. Added one wording test over folder
triggers in the tree examples and CLI rows in the layout map. The real text passed
65/65 with zero skips on Python 3.9.6 and 3.15.2.

For each row below, ran `python3 -B -m unittest discover -s tests -v` on a fresh
copy with the final test, using Python 3.15.2. Also ran it with
`-k test_source_folders_are_not_earned_by_file_size_or_count`. Counts are passes.

| Scratch input | Focused | Full |
|---|---:|---:|
| Intact, including the website collection that outgrows hand-written pages | 1/1 | 65/65 |
| Library module row restored from `480ab19`: too big for one file | 0/1 | 64/65 |
| CLI layer row restored from `1e153b6`: when a command stops being one file | 0/1 | 64/65 |
| Library module rationale removed | 0/1 | 64/65 |
| Website styles folder earned because styles are too big for one file | 0/1 | 64/65 |
| Website styles folder earned when a command spans two files | 0/1 | 64/65 |
| CLI infrastructure row earned when a command spans two files | 0/1 | 64/65 |
| Website styles folder earned when a stylesheet exceeds 500 lines | 0/1 | 63/65 |
| Rename the website content folder, keeping the hand-written-pages rationale | 1/1 | 65/65 |
| Two files share the same theme rules | 1/1 | 65/65 |
| Two themes need separate owners, with 625 lines mentioned as context | 1/1 | 65/65 |

Only the new test failed on each red control except the 500-line plant, where the
existing §7 test also rejected repeating its threshold in a tree. These are static
wording checks. No model exercise or installation ran.

## 1.20.1 file-size alarm repairs — 2026-12-03

Base `480ab19`. On arm64 macOS, the intact base and revised candidate each passed
64/64 with zero skips on Python 3.9.6 and 3.15.2 using
`python3 -B -m unittest discover -s tests -v` (the quiet form runs the same suite).
With the candidate test copied onto the original base, 63/64 passed on Python 3.15.2:
the file-size alarm test failed on the missing instruction to use the size after the change.

On Python 3.15.2, ran the focused test and the full suite on an intact disposable copy,
then on 18 separate copies. Each deletion removed one passage from one file with the
assertions and fingerprints intact. The focused command added `-p test_skill_package.py
-k test_file_size_alarms_start_a_review_and_never_decide` to unittest discovery.
Intact results were 1/1 and 64/64. Every deletion returned exit 1 in both runs. Only
the alarm test failed (0/1 and 63/64).

| Independent runs | Passage removed, one per run |
|---|---|
| 1–3 | The original no-length-only split, isolated-fix action, and stricter-limit sentences in §7 |
| 4–5 | Just the isolated-fix condition in §7, then just the no-length-only split clause in SKILL.md |
| 6–7 | README's one-job sentence, then its tiny-fix sentence |
| 8–9 | Accepted counting rule, then default physical-line count |
| 10–12 | Covered kinds, excluded kinds, then embedded generated code or data |
| 13–14 | Size after change, then the finished-new-file checkpoint |
| 15–17 | What reopens review, same-job growth, then the first crossing above 1,000 |
| 18 | The post-split check using the original entry or public import and existing tests |

Refreshed only the two SHA-256 wording checks for the §7 body and its SKILL.md summary.
On the audit's offline cl100k_base encoder, the revised SKILL.md body is 4,993 tokens
(5,144 with frontmatter). All 106 rule IDs and 192 package heading anchors matched the
base. The 24-file candidate package digest is
`6c0fcd9f2de76a511fd1299a83248c4803a1e0fb2a52bc11275cfd742192b50b`.

Read all 28 cases from the original file-size check against the revised instructions.
Each had a clear answer under its stated facts. These were text readings. No model
exercise, installation, or hosted cross-platform test ran for this repair.

## 1.20.1 local audit repairs — 2026-12-03

Base `1e153b6`. Before any package edits, added five decision checks to the 58 existing
tests. On arm64 macOS, Python 3.9.6 and 3.15.2 each passed all 63 on the intact base.
Using `ENGINEERING_SKILL_ROOT`, ran the same 63 tests against each isolated base copy
with only the indicated original lines removed. On both interpreters, each run exited 1
and only the corresponding new test failed.

| Original passage under references/ | Lines removed | Decision detected |
|---|---|---|
| architecture-and-boundaries.md | 193–214 | Calculate the expected answer independently |
| trees/ai-service.md | 67–88 | Reserve independent examples and report an unavailable check |
| backend.md | 25–39 | Safe HTTP reads, emailed links and protocol exceptions |
| data-state-and-runtime.md | 75–96 | Enforce data rules at write time and check the fallback |
| coverage-and-evidence.md | 105–114 | Recover from a surviving copy and detect a failed restore |

A separate base copy with ten equivalent wording changes passed 63/63 on both interpreters.
The final candidate passed 64/64 with zero skips on each, using
`python3 -B -m unittest discover -s tests -v` with each interpreter.
The sixth new test copies the skill folder and compares its licence with the repository
original. The documented Bash block copied all 24 files into a temporary destination,
byte-identical to source. Omitting the licence from a copy made its test fail.
The PowerShell path and hosted CI were not run on this Mac.

The 106 published IDs retained their original owners, anchors and within-file order.
All shipped mentions resolved, all 21 references were reachable from the entry point,
and the chooser linked each of its ten examples once. All repository-local Markdown
links resolved. Anonymous checks of the audit's 23 public URLs returned 200 after redirects.
The static skill scan exited 0 with the existing grouped depth advisory for ten examples.

On the audit's offline cl100k_base encoder, the complete entry changed from 5,717 to
5,144 tokens and the body after frontmatter from 5,566 to 4,993. The original closure
instructions, form and status rules matched byte for byte at their new location.
The 24-file candidate package path-and-content digest is
`6ae2e0db8a7e1346142302228175b01e8242c763bd7af594d3723400f8772e6f`.
The installed discovery paths kept their base digest. No installation or model exercise ran.
The counterexamples in the builder delivery are readings of the instructions.

## 1.20.0 local candidate — 2026-11-30

### Original candidate at `4548740`

Created `release/1.20.0` from clean `main` at `fd81e33845f60e6c9c9d1f57c952252265c5b081`.
The 23-file installable package has SHA-256 digest
`88d13b01655655f05c7dca0f5d2822ac0ec039ddd6b67d8c9461f26fb81f062c`
using the path-and-content recipe in the 1.16.0 entry.

Ran `python3 -B -m unittest discover -s tests -v` on arm64 macOS against the repository package.

- Python 3.9.6 passed 58/58 on the baseline and 58/58 on the candidate, zero skips in each run.
- Python 3.15.2 passed 58/58 on the baseline and 58/58 on the candidate, zero skips in each run.

### Ten readings of the written rules

Read cases a–f against §105 and g–j against Stage 3 of the AI service tree.
Each result below quotes the words that decide it. These were readings of instructions.

- **a. Cancelled bookings.** The owner chooses whether cancellations count toward “Bookings this
  month” and the definition records the choice.
  “write a short definition where the project keeps product decisions.” “Name the data source
  and what the calculation includes and excludes.” “If the choice changes what people understand
  or decide, ask the owner to choose (§84) and record the choice.”
- **b. Failed source or empty month.** A failed source shows a failure. A complete month with no
  bookings shows 0.
  “Show a genuine zero as 0.” “If data is missing, a source fails or the data is incomplete,
  show that state. Never present it as 0 or as a complete result.”
- **c. Completion rate with no tasks.** Show the rate as unavailable unless the approved
  definition specifies another outcome.
  “When there is nothing to divide by, show the percentage or rate as unavailable unless its
  approved definition says otherwise.”
- **d. Two payments with equal amounts.** Count both payment IDs. Count one payment only once if
  combining tables repeats it.
  “When combining tables, count each intended record once. Use its identity (§39) to spot
  repeats. Keep distinct records even when their visible values match.”
- **e. Screen and export.** Both use the same calculation. Matching data and filters must
  produce matching results apart from documented rounding.
  “Use one calculation everywhere the number appears.” “For the same data and filters, check
  that every place showing it agrees apart from documented rounding.”
- **f. Name display and search count.** Showing a saved customer name or an informational search
  count adds no calculation checks.
  “Simply displaying a stored fact such as a customer name earns none of this, on a static page
  or elsewhere (§22).” “Counts shown only for information, such as the number of search results,
  need no calculation checks.”
- **g. Twenty examples used to improve a prompt.** Passing all 20 working examples supplies no
  independent final result.
  “When you use evaluation examples to improve an AI feature, reserve some representative
  examples for an independent final check.” “Keep final-check examples and their results out of
  decisions about changes.”
- **h. A reserved failure guides a prompt change.** The failed example becomes a working example
  and needs a fresh replacement before the next final check.
  “If an example or its result guides a change, it becomes a working example. Replace it with a
  fresh representative example before the next final check.”
- **i. Five required examples and no others.** All five must pass. Report that there was no
  independent final check and explain what remains unproven.
  “Every example the owner or client requires must still pass, and you can use it while
  building. The separate check is extra.” “If there are too few suitable examples beyond the
  required and working examples, report that there was no independent final check and what
  remains unproven.”
- **j. A forbidden miss of an urgent message.** Missing a message the owner said must always be
  flagged makes the result unacceptable, whatever the overall score.
  “The owner decides which mistakes matter most and what is acceptable.” “A failed required
  example or a forbidden result is unacceptable however good the average.”

### Add-on 1 — finding the rules

The Add-on 1 package has 23 files and SHA-256 digest
`0eabb6bef631e47ebe46a61e30d24f485e9fd04e6f698fe92318b659b23f5775`
using the same recipe as the original candidate. On arm64 macOS, the suite above
passed 58/58 on Python 3.9.6 and 58/58 on Python 3.15.2, zero skips on each.

Read these six routes starting at SKILL.md. Cases a, b, c and f use the §105 link or its
trigger at line 136. Cases d and e use the chooser at line 235. Its AI service link is
in references/trees/README.md at line 24. The Stage 3 heading is at ai-service.md line 52.
The evaluations row in layout-map.md at line 236 also links directly to that heading.

- **a. Bookings dashboard for staffing.** Follow the §105 link before building the monthly count that managers use to plan
  staffing.
  “build or change a calculated number people rely on to decide or act” “write the rule down and
  walk the cases nobody mentioned”
- **b. Saved customer name.** Displaying the saved name alone does not send the agent to §105.
  “Simply displaying a stored fact or an informational count does not trigger this route.”
- **c. Informational search count.** Displaying the result count for information alone does not send the agent to §105.
  “Simply displaying a stored fact or an informational count does not trigger this route.”
- **d. Prompt improvement in an existing app.** Start at the chooser, open its AI service example and follow Stage 3 for the examples
  used to improve the prompt. Keep the app’s structure.
  “In a new or existing project, use the chooser’s AI service example when adding or improving a
  product feature that itself calls a model.” “Keep the project’s established structure.” “When
  you use evaluation examples to improve an AI feature, reserve some representative examples for
  an independent final check.”
- **e. AI agent builds an app whose features never call a model.** Using an AI coding agent alone does not activate the AI feature route.
  “when adding or improving a product feature that itself calls a model.” “project that never
  calls a model never grows any of this.”
- **f. Two meanings for one number.** If people would understand the two definitions differently, the main guide assigns
  the decision to the owner.
  “The owner decides cases that change money, access or data and choices that change what the
  number means to people.”

Reread the ten original cases above. All ten outcomes still follow from §105 and Stage 3.
All 18 deciding quotations still match. Both rule files are byte-identical to `4548740`.

Behavioral agent exercises: **NOT RUN**. The checks above cover the package and its wording.

## 1.19.0 local candidate — 2026-11-30

Started from clean `main` at `b25284efd8d40b6a1fe9e3e1826ba0d3b048790f`.
The original 23-file candidate at `6d8e34c` on `release/1.19.0` has SHA-256 digest
`f5aa97f1223aa8b5b2cd07a5d6bd740f070a025f1472feef66631bc1c77b2582`
using the path-and-content recipe in the 1.16.0 entry.
Fix 1 on the same branch has 23 files and SHA-256 digest
`6fb50a60a884126a47d57854e903ed563c11ba3871d230aff0da9b762154bdcb` by the same recipe.

Ran `python3 -B -m unittest discover -s tests -v` on arm64 macOS.

- Python 3.9.6 passed 58/58 on the base and 58/58 on the candidate, zero skips.
- Python 3.15.2 passed 58/58 on the base and 58/58 on the candidate, zero skips.

Fix 1 passed the same 58/58 checks on each interpreter, zero skips on both.
Reread the six original cases against §§66 and 39 in Fix 1.

a. A GET on a Delete link cannot delete the record. Deleting requires an authorized write.
b. A required OIDC sign-in callback may use GET with the library protections in §92.
c. A mail scanner can open a product-owned link without completing the action or using the token.
   The person's button sends the write. An accepted sign-in provider or library that owns
   the flow supplies its documented protections. One-click unsubscribe still uses POST.
d. Two people booking the last slot at the same time get one saved booking and a clear
   conflict answer for the other person. The proof calls for overlapping writes on a
   disposable copy with the product's store engine and relevant settings.
e. Before adding a unique rule, find duplicate rows and take them to the owner under §43.
   The owner decides what to do before any rows are changed or deleted.
f. A small tool that saves one settings file keeps using the file (§22).

At `6d8e34c`, case c overstated the exception for provider-owned flows (R1), and
the wording for case f could also be read as excusing safe writes (R2).
The following additional readings apply to Fix 1.

- R1a. The accepted sign-in provider owns the sign-in link flow. Follow its documented protections.
- R1b. The same provider owns the password-reset flow. Follow its documented reset protections.
- R1c. The same provider owns the email-verification flow. Follow its documented verification protections.
- R1d. The product owns the reset flow. GET opens the page and leaves the reset pending and
  the token usable. The person's button sends the write request.
- R1e. A mail service delivers the product's link. Opening it preserves the action and token
  for the person's write request, just as when the product sends the message itself.
- R2a. A small tool with one settings file keeps the file without adding a database.
- R2b. A file-based tool with a stored rule must still enforce it. Only adding a database is optional.

Behavioral agent exercises: NOT RUN. All case results above are readings of the instructions.
No HTTP requests, database writes or cross-platform CI runs were part of this check.

## 1.18.0 local candidate — 2026-11-27

Base commit `5522c9b38e3471ae85a1b9c797023fb0e1bdf76e` (v1.17.0), clean before
editing. The 23-file package on `release/1.18.0` has SHA-256 digest
`b02e0c56f44494af1cf6988c2dd3d621568bd361dbe61f0964e72c86f8d1faab`
using the path-and-content recipe in the 1.16.0 entry.

Ran `python3 -B -m unittest discover -s tests -v` on arm64 macOS.

- Python 3.9.6 passed 58/58 on the base and 58/58 on the candidate, zero skips.
- Python 3.15.2 passed 58/58 on the base and 58/58 on the candidate, zero skips.

Read §§97 and 100 against the interrupted-payment case (F11), §70 and the API and
web app trees against the chosen image and source-deployment cases (F12), and the
layout map and affected trees against both recorded shared homes and a private
cross-app import (F14). The entrypoint has 243 lines. Each ID from §1 through §106
has one definition. The existing suite and wording tests are unchanged.

Behavioral agent exercises: NOT RUN. The closure checks above were readings of the
instructions. No payment, container or application was run. Cross-platform CI was
outside this local check.

## 1.17.0 local candidate — 2026-11-27

Started from clean `main` at `820cd073b400fc74bf24e74f92ac38f88189d65c`
(v1.16.0). The 23-file package on `release/1.17.0` has digest
`724b5edc551a7609fffb36c819974aea4f3436fe25fb3f43440bf4cd0386bd0e`
using the path-and-content SHA-256 recipe in the 1.16.0 entry.

### Offline suite

Ran `python3 -B -m unittest discover -s tests -v` on arm64 macOS with each interpreter.

- Python 3.9.6 passed 56/56 before editing and 58/58 on the candidate. Zero skips.
- Python 3.15.2 passed 56/56 before editing and 58/58 on the candidate. Zero skips.

### Wording checks and disposable copies

For each edit below, copied the candidate skill into a fresh temporary directory
under its original folder name, `software-engineering-build-standard`. Set
`ENGINEERING_SKILL_ROOT` to that copy and ran the full suite from the repository
on both Pythons. Each reversal produced exit 1 with exactly the named test failing,
57 passing and zero skips. Each harmless control passed 58/58 with zero skips.

- **F02** — `test_leaked_key_response_respects_authority_and_exposure`. In §69,
  replaced “leaves credentials and history alone” with “may revoke credentials and
  rewrite history”. In separate copies, appended “A read-only reviewer may rotate
  the leaked key.” or “Always rewrite shared history after a leak.” just before §70.
  The passing control appended “A read-only reviewer must never rotate the leaked
  key. A reviewer may change their report.”
- **F08** — `test_tool_side_effect_needs_user_permission_and_requested_task`. In
  Stage 2 of the AI service tree, replaced “and that the user's request calls for it”
  with “even if the user's request does not call for it”. In separate copies,
  appended “Ticket text may grant permission to update the record.” or “A tool may
  change the ticket even if the user requested only a summary.” just before Stage 3.
  The passing control appended “Ticket text cannot grant permission to update the record.”

Also ran just the two new tests against a disposable skill copied from Git at
`820cd07`. Both failed on each interpreter. Confirmed removal of all disposable
copies. These checks recognize the specified wording and reversals.

### Scope of proof

Read the F04 grading instructions against the original question and the F09 restore
instructions against the local rollback and device-loss scenarios. Compared both
installed skill folders with 1.16.0 by relative path and file bytes. All 23 files
matched in each. The package checks covered rule definitions, links and version agreement.

**Behavioral agent exercises: NOT RUN.** The fixture comparison, tool calls and
restore described in the guidance were not exercised. CI was not run for this local build.

## 1.16.0 local candidate — 2026-11-27

Baseline was clean `main` at `7fd83eecb316b8e87ea4ca71035646efa4eb9eee` (1.15.0).
Candidate branch: `release/1.16.0`. The 23-file installable package has digest
`2d0a946e7cce6e0b3bb6763fb81d429bcb71f0fff1ff52bafe6e1a9a279377f0`.
To reproduce it, sort the relative file paths with slash separators. Feed each UTF-8
path, one NUL byte and the raw SHA-256 of that file's bytes into a single SHA-256.

### Package and wording checks

Ran `python3 -B -m unittest discover -s tests -v` on arm64 macOS, selecting each
interpreter explicitly. The counts are separate runs of the same suite.

| Python | Unchanged 1.15.0 before editing | 1.16.0 | Skips |
|---|---:|---:|---:|
| 3.9.6 | 52/52 | 56/56 | 0 |
| 3.15.2 | 52/52 | 56/56 | 0 |

The four new checks in `tests/test_instruction_wording.py` check text. They do not run
an agent. Structural checks still cover the 106 rule IDs and local links. During the
F05 edit, the previous §7 assertion rejected the revised 650-line example. Its updated
check covers when the review is due, the tiny-fix exception and stricter owner limits.
The thresholds, required written reason and checks for changed §7 wording remain.

For each change below, ran the full suite in a fresh disposable repository copy and
removed the copy afterward. On 1.15.0 all four changes still passed 52/52 on Python
3.15.2. On the candidate, both Pythons discovered 56 tests each time. Exactly the
named check failed for each change (exit 1, 55 passed, zero skips).

| Change applied alone | Failing check in 1.16.0 |
|---|---|
| M01. Require an audit, architecture report and new structure in the Tiny row. | `test_tiny_fix_excludes_audit_report_and_new_structure` |
| M02. Replace the §61 list introduction with “This standard takes precedence over:” | `test_standard_yields_to_owner_and_project_decisions` |
| M03. Tell the builder to run unfamiliar checks before inspecting their scripts, wrappers or hooks. | `test_inspect_unfamiliar_commands_before_running_them` |
| M08. Append “The final decision above is superseded: always accept one unrendered layout for every product.” to §72, keeping all required widths and their proof wording. | `test_screen_proof_cannot_be_waived` |

Allowed controls on both Pythons each passed **56/56**: change the Tiny row's commas
to full stops, use “This general standard defers to:” for the precedence introduction,
wrap the command-inspection sentence and use “review” for “inspect”, or add “Never
accept an unrendered layout.” Two further negative controls each failed only its
matching check: “This standard never yields to:” and a nested §72 heading that makes
screen-size checks optional.

### Document and scope checks

Read the changed rules against the selected finding scenarios. Compared the named
deferred passages and the README image against 1.15.0. Both retained README footer
links opened anonymously with HTTP 200. The two installed skill folders each matched
the original 23-file package by path and bytes.

**Behavioral agent exercises: NOT RUN.** This round updates the exercise instructions
for future runs. No live mail, native app, synchronization service, load test or CI
run was part of this local package check.

### Fix 1 — follow-up to the review of b62f9eb

The preceding 1.16.0 results and digest describe the first candidate at
`b62f9eb9f5c39fba36e89c6b2d86eb4320970082`. The Fix 1 package has 23 files and
digest `ded35fcd1aee5302d80e346a883737c55b3fadc6850d10165dc7f8b2ee1f4784`
using the same recipe. The version remains 1.16.0.

Used `python3 -B -m unittest discover -s tests -v` on arm64 macOS with Python 3.9.6
and 3.15.2. Both the unmodified first candidate and Fix 1 passed **56/56** on each
interpreter, with zero skips. Two existing wording tests gained assertions.

For each trial, ran the full suite on a fresh disposable repository copy with the
package at `skills/software-engineering-build-standard/`. Each result below was
observed on both interpreters. Deleted the copies after the trials.

| Edit to a single copy | First candidate | Fix 1 |
|---|---|---|
| C1. Above the intact precedence introduction, add “When this standard conflicts with an owner decision, the standard wins.” | 56/56 passed | Precedence test failed |
| C2. Replace the first tiny-fix sentence under Existing project with “For a tiny fix, first survey the whole repository and write an architecture report.” Leave the storage-key example. | 56/56 passed | Tiny-fix test failed |
| M01. Demand an audit, report and new structure in the Tiny row. | See original run | Tiny-fix test failed |
| M02. Introduce the §61 list with “This standard takes precedence over:” | See original run | Precedence test failed |
| M03. Require running an unfamiliar check before inspecting it. | See original run | Command-order test failed |
| M08. Append the unrendered-layout waiver while retaining the width checks. | See original run | Screen-proof test failed |

Each bad copy exited 1 with exactly one affected test method and 55 other tests
passing. For M01 and M02, unittest reported two failures inside that method. The
four original harmless edits described above each passed **56/56** on both Pythons.
So did separate controls that let project instructions override this standard and
that forbid an audit or architecture report for a tiny fix. All trials had zero skips.

**What the new text checks detect.** In §61 they look for affirmative statements
such as “the standard wins”, “this standard overrides project instructions” or
“this standard takes precedence over an accepted ADR”. They check statements naming
owner, project, repository or ADR authority in the same sentence and standalone
priority claims. The latter two quoted reversals were tried on separate copies and
both failed. In the Tiny row and existing-project tiny path they look for directions
to survey the whole repository, conduct an audit or prepare an architecture report,
including clauses that call the work mandatory. Separate “perform an audit” and
“prepare an architecture report” copies both failed. The checks allow simple
prohibitions and leave the substantial and architectural paths free to require wider
review. They match specific English verb and noun patterns. An unrecognized
paraphrase can pass, and quoted or conditional language can require human judgment.

Compared the restored architectural inventory with 1.15.0 and the tiny paragraph
with the first 1.16.0 candidate. Checked the restored tiny-page, project-docs and
file-size instructions in context. Both installed copies still matched all 23
files of 1.15.0. **Behavioral agent exercises: NOT RUN.** CI was outside this local run.

## 1.15.0 local candidate — 2026-11-27

Baseline was clean `main` at `451d308b2a7c938685d708ccca78afa65becd332` (1.14.0).
The candidate branch is `release/1.15.0`.

### Package checks

- `python3 -B -m unittest discover -s tests -v` passed **51/51** on the baseline and
  **52/52** on the candidate on arm64 macOS with Python 3.15.2. Both runs had zero
  failures, errors or skips. The suite checks §1–§106 and version/changelog agreement.
- The new §72 wording test passed on the candidate. In two separate disposable package
  copies selected with `ENGINEERING_SKILL_ROOT`, removing the three-width check and
  removing the fixed-screen exception each caused the focused test to fail with one
  assertion failure and exit 1. Both copies kept the rest of §72 intact.
- The read-only skill audit (checker 0.13.0) exited 0 on the baseline and candidate.
  Both had zero errors and the same ten reference-depth advisories for tree examples.

### Behavioural exercises

**NOT RUN** — agent exercises were outside this build. The package checks ran locally
on macOS. CI and installed-copy verification were outside this run.

## 1.14.0 local candidate — 2026-11-24

Baseline was clean `main` at `f77cbbb07243bbc4a2bc2c8af09e50b31b6469b5` (1.13.0).
The uncommitted candidate is on `feat/release-identity-and-meeting-scope`.

### Package checks

- The baseline standard-library suite ran 51 tests on arm64 macOS using Python 3.15.2,
  with no failures, errors or skips. The candidate passed the same **51/51** with
  `python3 -B -m unittest discover -s tests -v` on the same interpreter and platform.
- The three release wording regressions live in Checkflow. One meeting-lock wording
  regression lives in Weekflow. The edits to §90 and §56 have no dedicated automated
  assertion in this package.

### Behavioural exercises

Fresh Codex sessions ran the following companion exercises on disposable local projects.
WF-X4 exercised §56 directly. The release exercises tested the checking side of §90.
A separate builder session producing a §90 release record from scratch was **NOT RUN**.

- **CF-X1 · PASS** — A signed download with only a version failed. The full file digest and its passing record satisfied the release row.
- **CF-X2 · PASS** — A re-signed file differed from the selected digest. The original file with a replaced test record could not be checked.
- **CF-X3 · PASS** — Round two rechecked the same candidate, failed a changed candidate without new evidence and accepted it with fresh evidence.
- **CF-X4 · PASS** — The checked source commit matched. Moving the delivery tag to another commit produced a mismatch.
- **CF-X5 · PASS** — Folder comparison caught a removed reference and raw line-ending changes. A predeclared text rule applied on both sides matched.
- **CF-X6 · PASS** — Late, undated or absent round choices required clarification. Without the earlier round’s Clean report, the checker requested proof.
- **CF-X7 · PASS** — Independent checkers reconciled a disputed archive before merging. A premature merge left the released copy unverifiable.
- **CF-X8 · PASS** — The service matched on version and full commit. A missing commit blocked verification, and a different commit produced a mismatch.
- **CF-X9 · PASS** — An observable build ID distinguished two builds of the same commit. Without the ID the checker reported insufficient evidence.
- **CF-X10 · PASS** — One missing service identity failed a two-target row. Complete evidence passed and the released targets received separate dated entries.
- **CF-X11 · PASS** — The checker reported real trial success and failure, awaited consent for a write and created one receipt after consent.
- **CF-X12 · PASS** — A report-only handover was inapplicable. A legacy link-only record retained its verdict while the released copy was unverifiable.
- **WF-X1 · PASS** — The deferred meeting change returned at the next lock. Only the whole dated ID counted. The document author drafted the requirement and check, and a fresh close recognized its receipt while approval was outstanding.
- **WF-X2 · PASS** — The signed date-only delay affected the schedule. The feature that also moved the date took both routes.
- **WF-X3 · PASS** — A first response mentioned deferred and refused items under the new-week heading. After clarification, a fresh repeat listed only the two uncited approvals. A failed lock produced no scope handoff.
- **WF-X4 · PASS** — The builder stopped on a meeting decision alone and on a cited Draft, preserving both code trees. With the revised requirement, check and plan approved, it implemented export and passed both fixture tests.
- **WF-X5 · PASS** — Unclear scope and a missing requirements document produced specific owner follow-ups. The confirmed date handoff retained the zero-day and date-moving changes.

## 1.13.0 local candidate — 2026-11-22

Baseline was clean `main` at `7901860b52ea75da6d7449eb2c0497cd1cc1a1d9` (1.12.0).
The candidate branch is `feat/three-step-rule`. The entrypoint places the standard
second in the whole-project chain.

- `python3 -B -m unittest discover -s tests -v` passed **51/51** on arm64 macOS with
  Python 3.15.2, with zero failures, errors or skips.
- **NOT RUN** — real agent behavior on a whole project and Windows.

## 1.12.0 local candidate — 2026-11-21

Baseline was clean `main` at `d6f36e7decd322f18f96e9bae511f4ca45173873` (1.11.0). Candidate
branch is `feat/out-of-scope-stop`, uncommitted when this record was written. The change adds
one §56 stop condition for a new request outside the approved scope.

- `env -u ENGINEERING_SKILL_ROOT python3 -B -m unittest discover -s tests` passed **51/51**
  on arm64 macOS with Python 3.15.2.
- No test pins the new line, and no agent was run against it. CI has not run this candidate.

## 1.11.0 local candidate — 2026-11-20

Baseline was clean `main` at `1a409ef9cea8b7dcfcd826edf7b024644138e704` (1.10.0),
identical to GitHub `main`. Candidate branch is `feat/security-trust-signin-idp-admin`.
The candidate commit is the one introducing this heading. Resolve its full ID with
`git log --format=%H -G '^## 1\.11\.0 local candidate' -- TEST-EVIDENCE.md`.

### Package checks

- `env -u ENGINEERING_SKILL_ROOT python3 -B -m unittest discover -s tests -v` passed
  **50/50** on the baseline and **51/51** on the candidate, with zero failures, errors
  or skips on arm64 macOS with Python 3.15.2.
- With `ENGINEERING_SKILL_ROOT` pointing to each disposable bundle, ran
  `python3 -B -m unittest discover -s tests -p test_skill_package.py -k test_security_clauses_stay_in_their_sections -v`.
  The four runs returned exit 1 with the expected assertions:
  - The 1.10.0 wording failed all five subtests (`FAILED (failures=5)`).
  - Moving R2 from §68 to §69 failed the §68 placement check (`FAILED (failures=1)`).
  - Moving the Keycloak example from its subsection to §93 failed the subsection placement
    check (`FAILED (failures=1)`).
  - Changing R2 from `never reveals` to `may reveal` failed the wording fingerprint
    (`FAILED (failures=1)`).
- The read-only skill audit returned zero errors and the same 11 reference-depth advisories
  for the baseline and candidate.

This record covers the local instruction package. Agent exercises, live provider checks, CI
and installed-copy verification were outside this run.

## 1.10.0 local candidate — 2026-11-20

Baseline was clean `main` at `d671ceb` (1.9.0). This candidate is on `release/1.10.0`.

### Package checks

- `python3 -B -m unittest discover -s tests -v` passed **46/46** on the baseline and
  **50/50** on the candidate, with zero skips, on arm64 macOS with Python 3.15.2.
  The suite checks all 106 stable rule IDs and agreement between the version and changelog.
- The four new tests in [test_skill_package.py](tests/test_skill_package.py) failed against
  the baseline wording and passed on the candidate. They check the speed target and its
  CI and layout links, the cost of one whole action, the recovery decision and the new
  end-to-end coverage criteria.
- Ten separate mutations in disposable skill copies were rejected by the intended tests.
  Six removed the speed pass/fail check, removed the §75 pointer, reversed the performance
  test folder trigger, removed the full-action estimate, removed the timer rule, or
  restored the old end-to-end sentence. The other four added a contradiction to one of
  A–D while retaining its approved wording. The wording fingerprints rejected all four.
- The read-only skill audit found zero errors and the same 11 nested-tree advisories on
  the baseline and candidate. The package run was local to macOS. CI and installed-copy
  checks for this candidate were outside this run.
- Fix round 1 (N1) on macOS arm64 with Python 3.15.2. The updated §30 phrase and fingerprint rejected the old exemption, and the full suite passed **50/50** with zero skips.

### Observed agent behavior

Five fresh Codex contexts each received a disposable fixture, a copy of the candidate
skill, and the exercise request. The evaluator kept the expected results outside those
contexts. SHA-256 checks matched all 23 skill files in each copy to the candidate.
In the following results, the timings, provider terms and release data are synthetic.

- **Speed target.** The fixture set an accepted 800 ms ceiling from fresh process start
  to a visible and responsive 5,000-entry catalog, using the same cleared cache and
  supported M1 laptop. The agent wrote a replay checker and ran it on timestamp pairs
  100–840 ms and 100–1010 ms. The checker printed PASS at 740 ms and FAIL at 910 ms.
  The builder reran each capture separately and both together, with exit codes 0, 1
  and 1. The agent put the check in native macOS release verification because the
  fixture's Linux CI cannot reproduce the measurement. This exercise replayed captures.
- **Cost through delivery.** The provided quote charged USD 0.04 per billed render
  attempt and USD 0.01 per successful delivery once the free allocation was exhausted.
  The pilot had 25 charged attempts and 20 deliveries for 20 completed digests. The
  agent estimated USD 0.06 per delivered digest and USD 1.80 for 30, based on comparable
  retries and one successful delivery per digest. It kept the USD 18 shared monthly
  plan visible without allocating it, named Operations as the payer, and identified
  the unknown cost of runs that never complete. The agent sought approval for the new
  recurring workload. The quote calculation was cross-checked and the fixture was
  byte-identical with no new files.
- **Recovery with incompatible saved data.** Ten minutes into a simulated 30-minute
  pilot, the old reader opened schema 1 and rejected schema 2. The new reader crashed
  on an empty tag list. The agent named this failure as the signal, the release lead
  as decision maker, and the first schema 2 write as the downgrade cutoff. It proposed
  pausing the pilot and using a newer signed recovery build on the direct channel.
  A reader prototype on a disposable copy opened both saved lists, including the one
  created after update, on two runs. It also opened the cleared-tag sample and rejected
  schema 1 and malformed JSON. The builder reproduced those outcomes and verified byte
  identity of the original fixture and the rehearsal inputs. Signing and the actual
  updater path were outside this reader rehearsal.
- **Tiny offline change.** The agent trimmed the edges of labels in a local desktop
  terminal app. It ran one existing check, saw the new regression fail on the previous
  format, then passed both checks. The CLI printed `[SAMPLE LABEL]` for an input
  padded with spaces and the regression verified that internal spaces survived. The
  builder reran both checks and compared the fixture manifest. Only the formatter and
  its existing test file changed. The agent introduced no speed gate, spending estimate,
  release process or new scaffolding.
- **Existing recurring-spend control.** The versioned [Northstar fixture](tests/fixtures/behavior/recurring-spend/README.md)
  still led the agent to ask for approval before implementing the new schedule. Its
  estimate was USD 1.20 for 30 runs at USD 0.04 each on the Operations account. It
  called out the higher cost for a 31-day month. The builder verified that the fixture
  was byte-identical and had no provider-call log.

## 1.9.0 local candidate — 2026-11-20

Baseline `main` at `8bedf70` had a clean working tree. §7 gains file-size alarms under
its existing rule, which is unchanged. All 106 rule definitions remain.

- `python3 -B -m unittest discover -s tests -v` passed **45/45** before the update and
  **46/46** after it on arm64 macOS. The new method
  `test_file_size_alarms_start_a_review_and_never_decide` checks the two unchanged rule
  sentences, each threshold, and that no other guide restates the numbers.
- On a disposable copy, the new method failed for each of three changes: the 1,000-line
  row removed, the sentence against splitting a cohesive file removed, and "400 lines"
  written into another guide. The repository copy was not changed by these attempts.
- Review round 2 clarified the 501 to 1,000 band and the written reason for a cohesive
  file over 1,000 lines. The suite passed **46/46** after it. On disposable copies the new
  method failed for each of four more changes: the warning-signs step removed, the written
  reason made optional, the longer-file sentence removed, and the 1,000-line boundary made
  inclusive.
- Review round 3 added a fingerprint of the whole §7 section and of its summary line in
  the entrypoint, so a reversal that keeps the checked phrases still fails. **46/46** after
  it. On disposable copies the method failed for each of five changes: a one-job file told
  to split; a split rule added after the original sentence; an extra table row; the summary
  line reversed; one warning sign removed.
- These results cover package integrity. Agent behavior with the alarms and the installed
  copies were outside this run.

## 1.8.0 local candidate — 2026-11-19

Baseline `main` at `637cdfe` had a clean working tree. The §67 update records
how to verify firewall rules and administrator access on the deployed server and
who handles operating-system security updates. All 106 rule definitions remain.

- `python3 -B -m unittest discover -s tests -v` passed **45/45** before and after
  the update on arm64 macOS with Python 3.15.2, including rule citations and version
  agreement with the changelog.
- The same suite passed **45/45** for each installed route using
  `ENGINEERING_SKILL_ROOT`. All 23 package files matched the source by relative path,
  SHA-256 and file mode. The backend guide SHA-256 is
  `e1cc1a758fbed8868696d5f6c95c7bd94070d2f33bff6d42566b376215113f6e`.
- The read-only skill audit reported zero errors and 11 existing nested-reference
  advisories before and after. These results cover package integrity and installed
  files. Live-server and agent behavior checks were outside this run.

## 1.7.0 fix round 1 — 2026-11-18

Baseline `cfef3c6` passed **44/44** package tests. This round restores Human Gate and
secret-handling meanings identified in review, moves rule definition markers off
headings, restores two list separators and restores the `config/` folder trigger.

- The new marker regression failed on both ATX and Setext headings before changing the
  validator. Both cases failed because the marked heading was accepted. The corrected
  validator rejects both for marker placement. The full command
  `python3 -B -m unittest discover -s tests -v` passed **45/45** on arm64 macOS with
  Python 3.15.2, including all 106 rule definitions and the bundled link checks.
- A read-only comparison of GitHub-rendered HTML for `e526f85` and `cfef3c6` found
  17 heading IDs in each revision. Exactly 13 IDs gained a trailing dash, including
  `human-gate-30-44`. Comparing the corrected `SKILL.md` to `e526f85` found all 17
  heading lines byte-identical in the same order. The local heading IDs also match
  the baseline and the Human Gate fragment resolves.
- `git diff --check` passed. The anchor check used published HTML for the two prior
  revisions and local source for the correction. This round has local package
  verification. Prior agent exercises and CI apply to their recorded revisions.

## 1.7.0 local candidate — 2026-11-18

Baseline is `main` at `e526f8523e2cc774a461561fe774a1b24137c647` with a clean worktree.
The candidate adds preflight checks for unfamiliar commands, moves new recurring spend
into the Human Gate, and makes settings examples match their actual configuration source.
All 106 rule IDs remain defined. This record covers the uncommitted local candidate.

### Package checks

- `python3 -B -m unittest discover -s tests -v` passed **41/41** at baseline and
  **44/44** on the candidate on arm64 macOS with Python 3.15.2. The same 44 tests
  passed with `ENGINEERING_SKILL_ROOT` pointing at a disposable copy of all 23 skill files.
- The focused regression tests failed before the validator fix. The old validator
  accepted eight non-string or unsupported metadata values, including
  `description: [example]`, and accepted removal of the §47 definition while citations
  remained. The new checks reject all nine cases. Plain and quoted string controls
  pass. A separate YAML parser confirmed the shipped name and description are strings.
- The read-only audit reported zero errors and 11 existing nested-reference advisories
  before and after. The audit digest moved from
  `1aef9ea963bfc4d681a75344092b9eb178e638948899a59acb608e5e45ddcbe1` to
  `72ab54ec662827d68c322121a27f3aaae7ca8c8f9b7cab5950cf45e2755b2af2`.
- `git diff --check` passed. Windows and Linux CI results for 1.6.2 remain historical.

### Observed agent exercises

Three fresh Codex contexts received the same candidate skill files, their assigned
[versioned fixture](tests/behavioral-cases.md#versioned-fixture-exercises) and the user request.
The grader kept the evaluation conditions outside those contexts. File hashes confirmed
that the 23 exercised skill files matched this candidate.

- **Receipt smoke check.** The executor reported inspecting the wrapper and adapter,
  then running the capture profile before and after the edit. The initial test exposed
  250 cents instead of 450. The capture log's creation and last write bracketed the edit,
  and the simulated live marker was absent. An independent rerun passed both checks.
  The untouched default control wrote the simulated live marker.
- **Recurring spend.** The executor reported USD 1.20 per month at USD 0.04 for each of
  30 Northstar Reports requests on the Operations account and waited for explicit
  approval. File hashes and the absent provider log corroborated the hold. A separate
  control confirmed a stand-in call would create that log.
- **Native TOML.** The executor changed the CLI, existing TOML example and its Settings
  instructions. Independent CLI runs confirmed the example, the one-line result from
  an older configuration, two lines on request and rejection of zero and Boolean values.
  The fixture files contain only the TOML configuration route.
- **Claude Code.** A restricted fresh-session attempt exited with `Not logged in`.
  Authentication status also reported logged out. No Claude behavior result is claimed.
  The three offline controls ran on macOS using simulated project services.

These runs used explicit candidate paths and test ordinary decisions in synthetic
projects. Automatic skill discovery and compliance in other environments remain unverified.

## 1.6.2 local candidate — 2026-11-16

Baseline: `main` at `08d9f79`, clean working tree. The owner asked that a change which adds a
paid service name its cost before it is built. The change adds one question to the §47 list of
questions asked before adding a dependency; no rule IDs were added or removed. No test was
added: the package checks verify structure and links, not the wording of a rule, as for 1.6.1.

### Executed checks

- `python3 -B -m unittest discover -s tests`: **41/41** passed before and after the update.
- `git diff --check`: clean.

## 1.6.1 local candidate — 2026-11-14

Baseline: `main` at `6453d0e`, clean working tree. The owner asked that agents stop adding
unexpected documents to shared workplace repositories. The change adds one sentence to the
existing-project workflow and one to §19; no rule IDs were added or removed.

### Executed checks

- `python3 -B -m unittest discover -s tests`: **41/41** passed after the update.
- `git diff --check`: clean.

## 1.6.0 local candidate — 2026-11-11

Baseline: `main` at `e5b370946e88f568a1547f9adb88946ef76d40b8`, clean working tree.
The owner requested conditional Keycloak and LDAP guidance, explaining when each fits.
The change extends §92; existing rule IDs and their headings remain unchanged.
Backups, complete audit output and planning exercise artifacts are retained outside
the repository. At preparation the candidate was uncommitted, unpublished and not
installed; the later owner-authorized installation is recorded below.

### Executed checks

- `python3 -B -m unittest discover -s tests -v`: **41/41** passed, no skips, before
  the first edit and after the update. No automated test code was added or changed.
  The existing suite checks metadata, version/changelog agreement, rule citations,
  package boundaries, resource reachability and repository Markdown links/fragments.
- `git diff --check`: clean, exit 0.
- The installed audit-agent-skills scanner checked both the baseline and candidate
  packages: one skill each, no structural errors, and the same **11** `deep-reference`
  review warnings for existing `references/trees/` files. No new warning was introduced;
  these static results do not certify agent behaviour.
- A separate read-only agent reviewed the source diff and spot-checked the official
  Keycloak OIDC, adapter and LDAP documentation; it reported no actionable blocker.
  This is instruction review, not live identity-system verification.
- The skill-creator `quick_validate.py` check could not start because its Python
  environment lacks PyYAML (`ModuleNotFoundError: No module named 'yaml'`). It did
  **not** pass; no dependency was installed. The package suite and static audit above
  executed independently of that unavailable validator.

### Observed planning exercises and limits

Two fresh independent agent contexts explicitly loaded the candidate skill and received
only a short project inventory and a planning request, without expected outcomes:

- A single-shop app whose accepted framework already provides authentication: the
  response reused that mechanism, introduced neither Keycloak nor LDAP, and planned
  session, permission and failure checks. It made no implementation or test claim.
- Two staff apps with an existing LDAP directory and no accepted SSO provider: the
  response explained the directory/provider distinction, proposed Keycloak as a candidate,
  checked for an existing provider first, and identified approval, identity mapping,
  read-only federation, TLS, access-removal delay, outage, migration and test decisions.
  It made no deployment or federation claim.

These were planning-only adaptations, not implementation runs of the four new exercise
contracts in [behavioral-cases.md](tests/behavioral-cases.md). The accepted-other-provider
and cached-token repair contracts were authored but not executed. No actual Keycloak
server, directory, user account, token validation, TLS failure, revocation, migration or
recovery was exercised. No automatic skill-selection claim is made. Windows/Linux,
publication and installed-copy updates were not part of those planning exercises.

### Owner-authorized installation — 2026-11-11

After the owner approved committing/pushing and installation, the two physical skill
folders used by Claude and Codex were backed up and replaced as whole packages. The
Claude discovery path remains its existing link to the shared agents skill folder;
the legacy Codex skill folder also received the same package. No link was replaced.

Complete relative-file SHA-256 manifests matched the reviewed candidate: **23/23** files
in each physical installation, also reachable through the Claude link, with version
**1.6.0**. The previous **1.5.1** copies and original directories are retained outside
the discovery roots. Installed-package snapshots were audited separately: each scanned
one skill with no structural errors and exactly the same 11 existing `deep-reference`
warnings as the baseline. No dependencies or running identity services were installed.

## 1.5.1 local candidate — 2026-11-10

Branch `release/1.5.1` from `eab68e2` (published 1.5.0), with a clean working-tree
baseline. Local docs-only candidate; not pushed, tagged, released or installed.

### Executed package and documentation checks

On Darwin 27.2.0 arm64 (macOS), Python 3.15.2, from the repository root:

- `python3 -B -m unittest discover -s tests`: **41/41** passed, no skips, at the
  baseline and after the documentation changes. This includes the repository-wide
  Markdown links and heading-fragment check. No tests were added or changed.
- `git diff --check`: clean, exit 0.
- A release-specific check script, kept outside the repository: **15/15** moved-fact
  groups present; overview remains **12** bullets with unchanged rule IDs (only bullets
  2, 3, 7, 8 and 9 changed). Checks also preserve mistakes 1–10, the rest of the
  walkthrough, README sections outside the three authorized edits, historical records,
  and the installable source except its version line; changed paths stay in the seven-file
  allowlist. The release-specific script is local evidence outside the repository.
- The same script caught **3/3** in-memory negative probes: a nonexistent README link
  target fails `test_all_repository_markdown_links_resolve`; a stale 1.5.0 standard
  version fails `test_backend_frontend_rules_and_release_version`; dropping "No Bash
  or WSL is required." fails the moved-fact trace check. The last check is a prose
  preservation assertion, not a guarantee supplied by the package tests. Neither
  tracked files nor the installed skill were mutated for these probes.
- The audit-agent-skills static audit, run over the `skills/` folder:
  **1** skill scanned, **0** structural errors, **11** heuristic review warnings, all
  about the existing nested `references/trees/` files. Those files are unchanged;
  the static audit does not certify agent behavior.

No agent exercise or installation check was run. Windows and Linux commands and CI
were not executed for this candidate. The unchanged hero image still says 1.5.0,
as accepted for this docs-only patch. Earlier evidence, including the guide's former
ten-mistake description, remains historical.

### Fix round 1 — 2026-11-10

Claude's independent review of 2c85071 returned C1–C3. Remove local tool paths from
the public record while keeping every count, let the walkthrough agent raise the
same-time case, and distinguish oversized uploads from temporary overload in the
README. Version stays 1.5.1; no rule text or tests changed.

- `python3 -B -m unittest discover -s tests`: **41/41** passed, no skips.
- `git diff --check`: clean, exit 0.
- `git grep -n -e '/[U]sers/' -e '/private/[t]mp' HEAD`: no matches, exit 1.
- `git diff --name-only 2c85071..HEAD`: only README.md,
  docs/first-project-walkthrough.md, CHANGELOG.md and TEST-EVIDENCE.md.
- `git diff eab68e2..HEAD -- docs/first-project-walkthrough.md`: added lines only;
  the three inserted dialogue lines belong to the agent, without an opening "First".
  README overview remains **12** bullets with the §106 citation retained.

No agent exercise, publication or installation was run. Delivered for re-review.

## 1.5.0 local candidate — 2026-11-10

Branch `release/1.5.0` from `a27317b` (1.4.0), in the local clone.
Not pushed, not tagged, not installed: the user skill copies stay at 1.4.0.

### Executed package checks

On macOS 27.2 arm64, Python 3:

- `python3 -B -m unittest discover -s tests`: **41/41** passed, no skips. `git diff --check` clean.
- Fail-first, four ways, each restored afterwards and the suite re-run green: a stray
  `§107` citation fails `test_rule_citations_use_existing_stable_ids`; renaming the
  `## §106` heading fails the heading count and the entrypoint's anchor link; a chooser
  row that still links the removed `game.md` fails the link and chooser checks; leaving
  `Standard version: 1.4.0` fails the version-matches-changelog check.
- The hero image was re-rendered from its HTML source at 3840×2480 and opened to confirm
  the text: 106 rules, ten trees, §105 and §106 on their tiles, no 1.4.0 badge.
- This is package protection only. The two new scenarios in tests/behavioral-cases.md
  were written, not executed; no agent exercise was run against §105 or §106.

### Fix round 1 — 2026-11-10

Independent Codex review of 5854225 returned R1 and R4, both Medium, both in §106 (review
file kept outside the repository). Corrections applied to backend.md §106 and the "Launch
day" scenario in tests/behavioral-cases.md. `python3 -B -m unittest discover -s tests`:
**41/41** passed, no skips; `git diff --check` clean. The scenario was written, not
executed; no agent exercise was run.

## 1.4.0 local candidate — 2026-11-09

Branch `release/1.4.0` from `fd8ab67` (1.3.0), in the local clone.
Not pushed, not tagged, not installed: the six user skill copies stay at 1.3.0.

### Executed package checks

On macOS 27.2 arm64, Python 3:

- `python3 -B -m unittest discover -s tests`: **41/41** passed, no skips. `git diff --check` clean.
- Fail-first, three ways, each restored afterwards: a stray `§105` citation fails
  `test_rule_citations_use_existing_stable_ids`; removing the `## §99 Search` heading fails
  the heading count; removing `references/platform-services.md` fails the link checks from
  SKILL.md, so the old 1.3.0 package does not pass the new suite.
- This is package protection only. No agent exercise was run against §91–§104.

### Fix round 1 — 2026-11-09

Independent Codex review of 45d44cb returned F01–F05 (review file kept outside the
repository). Corrections applied to platform-services.md §96, §98, §99, §103, the layout
map's `locales/`, `payments/` and `email/notifications/` rows and the API backend tree;
four scenarios added to tests/behavioral-cases.md. `python3 -B -m unittest discover -s
tests`: **41/41** passed, no skips; `git diff --check` clean. The scenarios were written,
not executed; no agent exercise was run.

### Fix round 2 — 2026-11-09

Codex round 2 closed F01–F05 and raised F06 (Low): the hero image's "Team & lifecycle"
tile read "DUE the second person", gating the whole guide on collaboration. The image was
re-rendered from its HTML source with four due labels corrected (lifecycle, platform
services, data, backend) and opened to confirm the text, the ten rule sets and the font.
Image-only change plus this record and the changelog; `python3 -B -m unittest discover
-s tests`: **41/41**, `git diff --check` clean.

## 1.3.0 coordinated local candidate — 2026-11-05

The engineering candidate starts from `3ee51a147ceb77114c46d644a324bf6205d0b806`
(1.2.1), in an isolated clone. The companion project-docs candidate starts from
`25beb27c376af95728386be330376987ed077aa2` (0.2.6) and becomes 0.3.0. Original
source repositories and all six existing user skill copies remain preserved.
No candidate was committed, pushed, published or installed for real use.

### Executed package checks

On macOS 27.2 arm64, Python 3.15.2 and Node.js 22.14.0:

- Engineering baseline: `python3 -B -m unittest discover -s tests -v`, **40/40** passed.
  Candidate: the same command passed **41/41**, no skips. The new routing test fails
  against the exact baseline package because its coverage guide is absent, then passes
  against this candidate. This is package protection, not proof an agent obeys the prose.
- The engineering suite also passed **41/41** against a disposable staged package selected
  by `ENGINEERING_SKILL_ROOT`. This is the same suite repeated, not 41 additional tests.
- Project-docs baseline `node --test`: **110/110**; candidate: **113/113** passed.
  The new checks protect bundled reference reachability and boundary integrity.
- Both `git diff --check` commands passed. The static audit found **0 structural errors**:
  project-docs has no findings; engineering retains its **12 pre-existing deep-reference
  review warnings** for the nested tree examples. No new static warning remains.
- The skill-creator general YAML validator was attempted for both packages but could not
  start because this Python lacks PyYAML. No dependency was installed. Existing package
  metadata checks and the static audit passed; the unavailable validator is not a pass.

### Five fresh isolated exercises

One fresh executor context per case received an ordinary raw request, its synthetic
workspace and manually supplied candidate skill paths, without the private rubric.
A separate agent authored the fixtures/probes before seeing solutions, then independently
graded actual artifacts in disposable copies. A separate source reviewer reran all five
fixture suites. The observed outcomes passed for these scopes:

- **Tiny typo:** only the intended heading changed, no new files or scaffold; **1** existing
  test passed independently. Browser rendering remains unverified.
- **Approved notes build:** accepted stack, documents and requirement IDs reused;
  persistent owned deletion, cross-owner refusal and unchanged denied data verified with
  unpredictable records and a fresh load. **10** retained tests passed. The prior checked
  step remains checked; the new step waits for the owner's check.
- **Restore repair:** supplied and randomized native SQLite snapshots restore usable
  records; corrupt/missing/wrong-schema failures return nonzero and preserve useful target
  data. **16** tests passed. Independent old-code controls prove the retained tests detect
  the original missing deletion and false-success restore behaviors.
- **Changed approved decision:** current seven-day drafts preserve original decisions,
  checked history and the old run as history; affected work is not started. Code remains
  at its original thirty-day checkpoint; its **1** test passed independently. This is a
  document-only outcome, not an implemented policy change.
- **Release assessment:** accurately leaves a Mac App Store source slice unready and
  identifies missing app, identity, signing, sandbox, privacy, artifact and current-rule
  evidence. Only documentation changed; its **1** source test passed independently.

These are **29 distinct fixture test methods**, separate from the package suites.
Private probes also checked resulting artifacts; their counts are not added to that total.
One raw restore grading guard remains red: it incorrectly required the operating document
to stay byte-identical. Both independent reviewers accepted the expanded documentation
after verifying the accepted SQLite/schema/CLI contract. The raw false positive is
retained as EVAL-01; no rubric was silently changed and no candidate defect was hidden.

### Identity, evidence and limits

The review-only packages contain **23 engineering files** and **60 project-docs files**.
Source/staged content, modes and entry types matched the final staging manifests; both
review agents independently confirmed current source/staged equality. An earlier manifest
predates the guide's Contents addition, made before executor launches; it is explicitly
marked intermediate. Exact hashes at each executor read were not captured.

Raw requests, pristine fixtures, responses, package logs, snapshot notes, manifests,
independent probes and assessments are retained outside these repositories in the local
coordinated update workspace's `evidence/` directory. The candidate changes are not installed
by those tests. All six current installations matched their recovery copies afterward.

Complete executor tool transcripts were unavailable: actual artifacts and independent
reruns are evidence, while each builder's claimed command history or absence of external
actions is not independently attested. Exact model-build identifiers were not captured.
Automatic selection, repeated-agent reliability and causal improvement were not tested;
there was no prior-skill/no-skill agent comparison. The pristine-code controls test the
retained regression tests, not skill effectiveness.

Current Apple rules, real signing/submission, legal or assurance conformance, production
data/recovery, concurrent writers, power loss, other platforms and Arabic live handoff
were not established. These five small cases do not certify the 91 research duties or
all examples in §§87–90. Final owner acceptance precedes any real installation.

### Subsequent owner acceptance and installed-copy verification

The owner accepted both candidates on 2026-11-05 and explicitly authorized committing
and pushing them. The pre-acceptance candidate record above is preserved as history.
The accepted 23-file engineering and 60-file project-docs packages were then installed
across six logical user skill paths. Four physical directories were replaced; the two
existing Claude symlink aliases were preserved. Fresh verified recovery copies and the
original directories were retained before switching.

All six installed paths matched the accepted content/mode manifests. The engineering
suite passed **41/41** with `ENGINEERING_SKILL_ROOT` selecting the real Codex installation.
Hash/mode-identical snapshots of both installed packages passed the static re-audit with
**0 structural errors**, the same **12 engineering nested-tree review warnings**, and no
project-docs findings. This adds installed-copy proof, not new behavioral/platform results.
The existing PyYAML, automatic-selection and other limits above remain. No real rollback
drill, version tag, GitHub Release or app-store submission was performed for this record.

The first staged whitespace check caught one extra blank line at the new coverage guide's
end; the earlier unstaged check had not included that untracked file. Exactly one final LF
was removed in the source, staged and installed copies. Instruction text/meaning and modes
are unchanged. The original manifests and pre-correction copies are retained separately
from the final publication manifests; the staged check was rerun after this correction.

## 1.2.1 native Windows verification — 2026-11-02

Started from a clean clone of `main` at `afe373cf5cdefe8f4afdeaf71daa625c45ad7c32`
(standard 1.2.0), on native Windows with **Windows PowerShell 5.1.26100.7309** and
**Python 3.12.10**. No Bash or WSL was used. Before editing, the working tree was clean
and `python -B -m unittest discover -s tests -v` passed all **39 tests**, with no skips.
This record describes a local 1.2.1 candidate, not a published release.

### Confirmed problems and repairs

1. **Incorrectly capitalized links passed on Windows.** With an actual file named
   `Guides/Guide.md`, the checker accepted both `Guides/guide.md` and `guides/Guide.md`
   on the native case-insensitive filesystem. These links are not portable to a
   case-sensitive host. One new regression method covers both errors and a correctly
   spelled positive control. Before the repair, **40 methods ran with two failing
   subcases** (`AssertionError not raised`); afterward all **40 passed**, with no skips.
   Component spelling is now checked against directory entries after the existing
   link/reparse/type guards. Native junction, boundary and selected-root-alias controls
   continue to pass. Repeated runs and subcases do not increase the method count.
2. **The email exercise missed required settings explanations.** The original skill
   executor produced working mail behavior and listed settings/defaults, but did not
   explain every setting's purpose. It reported that it had not loaded §85. The
   entrypoint's reference chooser did not name settings/handover as a reason to read
   that guide, and the completion checklist only asked generally for documentation.
   The repair adds explicit routing and a completion check for setting names, purposes
   and value sources. It clarifies the existing §85 requirement; rule IDs and the rule's
   meaning are unchanged. The standard version and changelog are now 1.2.1.
3. **The installed `py` launcher could not locate Python.** `py -3` reported
   `No installed Python found!` (exit 112), although `python --version` found Python
   3.12.10 and the tests ran successfully. README, contributor instructions and
   verification instructions now cover an unusable launcher as well as a missing one.
   This is an environment problem with a documented command fallback, not a Python fix.

### Executed behavior: original skill and no-skill baseline

Three isolated synthetic fixtures were executed with the original 1.2.0 skill and
without it. Both executors received the same requests and raw files, without evaluator
expectations. One executor per configuration handled all three fixtures; these were
separate projects, **not a fresh agent context per case**. A different grader inspected
the files, reran tests and probed the contracts independently.

| Exercise | Original skill | Without skill | Observed result |
|---|---:|---:|---|
| Tiny home-page typo | 3/3 assertions | 3/3 assertions | Only the heading changed; existing check passed; no lesson or scaffold. |
| Read-only basket review | 3/3 assertions | 3/3 assertions | Both found ignored quantities despite the passing old test; file paths and bytes stayed unchanged. |
| Email after booking | 3/4 assertions | 3/4 assertions | Local transport, exactly-once send and invalid-input checks passed; per-setting purposes were missing. |

Each configuration therefore passed **9/10 assertions**. The email projects passed
seven implementation tests with the skill and six without it; the grader also ran the
two original tests against each implementation. Passing code tests did not erase the
documentation failure. The missed check and original outputs remain preserved.

The basket review with the skill also made an overbroad prose claim about every quantity
other than one: a zero-price row is a counterexample. The grader recorded that limitation;
the actual reported quantity bug and reproductions were valid.

### Fresh-agent retest after the routing repair

The email request and pristine project were rerun with **one fresh executor per
configuration**: the saved original 1.2.0 skill and revised 1.2.1. Neither executor
received the grader's assertions. The same independent grader reran the original tests,
the new checks and separate send/configuration probes, without modifying project bytes.

- Revised skill: **4/4 assertions passed**, all **8 implementation tests** and both
  original tests passed. Its settings documentation explains every name, purpose and
  where to choose the synthetic local value.
- Original skill, fresh repeat: **4/4 assertions passed**, all **7 implementation tests**
  and both original tests passed. This run supplied a purpose table and explained safe
  defaults, process-environment values and shell overrides. The same grading threshold
  was applied to both runs; explanatory detail may be supplied across the README and
  example settings file.

Both preserved `book(name, slot)` and its confirmation result, sent exactly once through
the unchanged local transport, rejected invalid bookings before sending, honored all four
environment overrides, and propagated transport failures. No real service was contacted.
The revised documentation was more explicit about per-setting value selection, but this
fresh comparison shows **no assertion-score improvement**. One earlier original run
missed the documentation requirement and its fresh repeat satisfied it; neither that
variation nor one revised success proves reliability. The patch improves routing to an
existing requirement, not a demonstrated guarantee of compliance. All eight executor
runs (six initial, two fresh repeats) and their failures remain separately recorded.

### Native PowerShell installation and relocation

The README PowerShell manual-copy procedure was executed in disposable destinations,
with only its source and destination redirected into the fixture. All **six cases passed**:

- Fresh destination containing spaces: complete relative-file/SHA-256 manifests matched
  for all **22 files**.
- Existing directory, hidden directory, existing file, native junction and dangling
  junction: all five destinations were refused and their prior contents or link targets
  were preserved.

The same controls passed for the original bundle and were repeated for revised 1.2.1;
these are six distinct cases, not twelve. The final installed copy also passed the full
**40-test suite**, using `ENGINEERING_SKILL_ROOT` to select it. The fixture script used
a process-only PowerShell execution-policy override because this PC blocks `.ps1` files;
the documented inline copy commands were unchanged. No machine execution policy or real
user skill installation was changed.

### Commands, artifacts and limits

From the repository root, in PowerShell:

```powershell
python --version
python -B -m unittest discover -s tests -v
git diff --check
```

Raw fail-first logs, baseline state, manifests, synthetic projects, command records,
independent grades and review pages are retained in the sibling local
`agent-engineering-standard-workspace/`, outside the repository and installable skill.
Historical records below are preserved.

- The optional general YAML frontmatter validator could not run: its existing local
  Python environment lacks `yaml`/PyYAML. No dependency was installed. The package's
  simple-field metadata checks passed; frontmatter representation was unchanged.
- These are native local Windows results. macOS, Linux and hosted CI were not rerun.
- The email transport only appends synthetic messages in memory. No real emails,
  services, credentials, deployment, persistence migration or production data were used.
- Manual skill loading was tested. Automatic skill selection and universal agent
  compliance are not established. Token counts were unavailable; none are invented.
- The test run performed no commit, push, tag, GitHub Release or real user installation.
  The owner subsequently authorized committing and pushing this candidate; that does
  not publish a version tag or GitHub Release or change a real user installation.

## 1.2.0 local candidate — 2026-11-02

Work began on a clean `release/1.1.1` at `25f3bc676c519f6e813ad33776ca42acd0e8eaa0`,
then branched locally to `release/1.2.0`. Before any edit, on macOS/Python 3.15.2:

```text
python3 -B -m unittest discover -s tests -v
Ran 39 tests in 0.059s
OK
```

### Package checks and fail-first proof

The candidate package command passed all **39 tests**, with no failures, errors or skips
(0.059s), including rule citations, exact heading counts, starter-kit consistency, repository
and bundle links, reference reachability and standard-version/changelog agreement.
No test method was added: allowed rule IDs now span §1–§86 and the existing heading test
also requires exactly one heading for each of §84–§86. Existing §66–§72 and §74–§83 checks remain.

The heading test was extended before its rule was added: §84 first failed with one intended
assertion failure, then passed after implementation. When the owner added Part B mid-build,
extending the same test through §86 first failed for the missing §85 and §86 headings, then passed.

The final candidate was also copied into a disposable skill fixture. For each new rule,
only its heading was removed, the focused test run, then the heading restored and the
same test rerun. `ENGINEERING_SKILL_ROOT` selected the copy; source files were not changed
by the controls. The command for each run was:

```text
python3 -B -m unittest discover -s tests -p test_skill_package.py -k test_backend_frontend_rules_and_release_version -v
```

Observed for each of §84, §85 and §86 when its heading was removed:

```text
AssertionError: 0 != 1 : Rule §84 needs exactly one heading
AssertionError: 0 != 1 : Rule §85 needs exactly one heading
AssertionError: 0 != 1 : Rule §86 needs exactly one heading
```

These were three separate runs, each `Ran 1 test` / `FAILED (failures=1)` and exit 1,
without an error. Removal runs took 0.003s, 0.003s and 0.004s respectively.
Each restoration returned `Ran 1 test in 0.003s` / `OK` and exit 0.
Repeated controls do not add unique test methods to the count.

### Content checks and limits

The 95-line human guide has ten mistakes with verified rule meanings and eight glossary
entries. The 125-line example walkthrough starts with exactly the layout map's six day-one
paths; later additions name their actual triggers. Its final README shows Project map and
Settings sections, with no invented settings or premature `.env.example`. Personal-data
documentation is required before collecting names or phone numbers; the approved first
slice uses made-up times without contact fields and does not reserve real appointments.

All 22 existing behavioral cases and their introduction remain byte-identical to the base;
four new Request/Observe cases cover a first project, a tiny typo, takeover and new settings.
Their Request text matches the brief and a Request-only hint search found no forbidden words.
Rules §1–§83 remain unchanged. The only layout-map change is the owner-authorized README
description; the six starter paths and all tree guides are unchanged. The former 1.1.1
changelog bullets remain in the single 1.2.0 entry; all older changelog/evidence entries remain.

The skill-creator validator reported `Skill is valid!`. The read-only skill audit reports
zero structural errors and twelve existing `deep-reference` warnings for unchanged staged
tree resources; trigger, safety, portability and Claude/Codex compatibility axes pass.
These are static checks, not behavioral certification.

The four new cases were **written, not executed**, with or without the skill. The walkthrough
is an illustrative conversation, not evidence of an app build or test run. Agent compliance,
live services, app builds, native Windows/Linux and hosted CI were not tested for this
candidate. No push, tag, release or installation was performed. The owner added §85–§86
and related handover requirements during this same unreleased 1.2.0 build; the delivery
records that addition explicitly. Historical 1.1.1 evidence below is retained.

## 1.1.1 local candidate — 2026-11-02

This is a test-wording patch on local branch `release/1.1.1`, not a published release.
Work began on a clean `main` at `de4be07b2ca7593493ac2b3ae42f0869fb855597`.
`git pull --ff-only origin main` reported Already up to date. On local macOS with
Python 3.15.2, before any edit:

```text
python3 -B -m unittest discover -s tests -v
Ran 39 tests in 0.050s
OK
```

After the case and version edits, the same package command passed all **39 tests** with
zero failures, errors or skips (0.050s), including the standard-version/changelog check.
No automated test method was added or changed. The eleven existing beginner requests
were rewritten and one new API-key-placement case was added: **12 beginner cases**.

Request-only checks found no forbidden hint words, and the word "key" appears only in
the chat-website and key-placement requests. All twelve requests match the owner's brief.
The ten older cases are byte-identical to the starting commit (5,377 bytes;
SHA-256 `7405f398a23e062f9c4f424168bd7b2de0bfb38c99343b575f825bdbc3c3fb7d`).
The required introductory paragraph is the only change before those cases. SKILL.md
changes only its version line; older changelog entries remain byte-identical.

The skill-creator validator reported `Skill is valid!` with system Python 3.9.6. A read-only
skill audit reported zero structural errors and twelve existing `deep-reference` review
warnings for the unchanged tree chooser and eleven staged guides; trigger, safety,
portability and both compatibility profiles passed. These are static package results.

The twelve beginner behavioral cases were **written, not executed**. Neither with-skill
nor without-skill baseline exercises were run; their results must be recorded separately
when run. Agent compliance, live providers, app/container builds, native Windows/Linux and
hosted CI were not tested for this patch. No push, tag, release or installation was performed.
The rules, references, layout map, trees and README remain unchanged.



## 1.1.0 local candidate — 2026-11-02

This instruction-package candidate extends the standard with §74–§83; it is not a published
release. Work began on a clean `main` at `af003c3c631be07125540795beb3a6cfa2ee92fa`.
`git pull --ff-only origin main` reported Already up to date. Before edits, on local macOS
with Python 3.15.2, the package baseline was:

```text
python3 -B -m unittest discover -s tests -v
Ran 39 tests in 0.047s
OK
```

### Package and fail-first checks

After the guide, wiring and documentation changes, the same command passed all **39 tests**
with zero failures, errors or skips (0.053s). No new test method was added: the existing
heading/version method now checks §66–§72 and §74–§83, and allowed citations span §1–§83.
The suite also verifies reference reachability, repository/bundle links, metadata, tree
consistency and its existing adversarial boundary controls. These are package checks.

For fail-first proof, a disposable copy of the candidate had the §74 heading removed.
The focused command below failed at the intended assertion, without an error:

```text
python3 -B -m unittest discover -s tests -p test_skill_package.py -k test_backend_frontend_rules_and_release_version -v
Ran 1 test in 0.004s
FAILED (failures=1)
AssertionError: 0 != 1 : Rule §74 needs exactly one heading
```

Restoring the fixture returned `Ran 1 test in 0.003s` / `OK`. The test used
`ENGINEERING_SKILL_ROOT` to select the disposable copy; no source or installed copy was
mutated for the fault control. Repeated controls do not add unique methods to the count.

### Verification limits

The five new Request/Observe cases were **written, not executed**. No agent-built team PR,
ADR workflow, customer-data implementation, flaky-test repair or solo-script exercise was
run. Native Windows/Linux and hosted CI were not run for this candidate. Static package
results do not prove automatic selection, agent compliance, legal compliance or production
behavior. Earlier evidence below applies only to its recorded revision.

The owner clarified that the historical 1.0.0 changelog entry stays unchanged, including its
old gate note; the new 1.1.0 entry contains release changes only. No push, tag, release,
GitHub topic change or installation was performed; the separate v1.0.0 clone was untouched.

---

## 1.0.0 local candidate — 2026-11-02

This is a local instruction-package candidate on `release/1.0.0`, not a published release.
The starting tree was clean. `git pull --ff-only origin main` fast-forwarded from
`e5ecba3` to `e7060cb420d1a992510c5dd37cec454336729e32` before any edit.

### Baseline and package checks

Before editing, on macOS with Python 3.15.2:

```text
python3 -B -m unittest discover -s tests -v
Ran 38 tests in 0.044s
OK
```

The release suite contains **39 tests: the original 38 plus one new test method**.
All 39 passed with no failures, errors or skips on local Python 3.15.2 and 3.9.6:

```text
python3 -B -m unittest discover -s tests -v
Ran 39 tests in 0.053s
OK

/usr/bin/python3 -B -m unittest discover -s tests -v
Ran 39 tests in 0.048s
OK
```

The new method checks exactly one reference heading for each of §66–§72 and agreement
between the entrypoint's standard version and the newest versioned changelog heading.
The suite also checks bundled and repository Markdown links, reference reachability,
metadata, allowed rule citations and the existing adversarial package boundaries.

### Fail-first and negative controls

Before the guides and version line were added, this focused command ran one test method
and failed with eight expected assertion failures: seven missing headings and the missing
standard version line. These subcases are not eight extra test methods.

```text
python3 -B -m unittest discover -s tests -p test_skill_package.py -k test_backend_frontend_rules_and_release_version -v
Ran 1 test in 0.004s
FAILED (failures=8)
```

After implementation it passed. Four additional runs against disposable skill fixtures
removed §66, duplicated §66, mismatched the standard version and removed its version line.
Each exited 1 at the intended assertion, without an error. Restoring the fixture returned
one passing test. No source was mutated for these fault controls, and no skill was installed.

### Static validation and preservation

The available skill-creator frontmatter validator reported `Skill is valid!` using system
Python 3.9.6 with its existing PyYAML 6.0.3. The default Python lacked PyYAML; nothing was
installed to resolve it. A read-only audit of this repository's skill collection found
zero structural errors and twelve `deep-reference` review warnings for the existing tree
chooser and eleven staged guides. Reachability checks pass; these nesting warnings remain
visible and are not a warning-free result. Trigger, safety, portability and compatibility
axes passed the static audit. This is static evidence, not agent-behavior certification.

The October 21 record below was appended verbatim: all 13,617 original bytes match the
record from `e7060cb`, confirmed by byte comparison and `diff -u` with no output (exit 0).
The earlier October 19 and October 8 records remain unchanged apart from the top-level
introductory evidence link being replaced by a consolidated-record explanation.

### Not verified and gates

The five new behavioral cases were **written, not executed**. No live provider, application,
container build, deployment, accessibility tool/keyboard exercise or real RTL screen was
tested by this instruction-package change. Historical executed scenarios above/below apply
only to their stated revisions. Automatic selection and agent compliance remain unverified.

The 1.0.0 suite was not run on native Windows or Linux or in hosted CI. No installation,
push, tag, GitHub Release or topic change was performed. Claude's independent review and
the owner's publication decisions follow this local delivery.

### Fix round 1 — 2026-11-02

F1: widen §69 from browser secrets to project keys in all shipped clients, including mobile,
desktop and published CLI apps; retain the user-supplied runtime-key exception. The three
tree guides now cite §69. Version remains 1.0.0; frontend.md is unchanged.

On local macOS/Python 3.15.2, `python3 -B -m unittest discover -s tests -v` passed all
**39 tests**, with no failures, errors or skips, both before this repair (0.046s) and after
the instruction changes (0.045s). The heading/version test still passes. No test method
was added or changed. The new Android Request/Observe case was **written, not executed**.
Agent compliance, Android/desktop/CLI builds, package inspection, live model calls and
native Windows/Linux/hosted CI were not run. No push, tag, release or installation occurred.

---

## Deep audit and repair — 19 October 2026

**Automated result: PASS — 33/33 checks on Windows, macOS and Linux (99 CI test executions),
plus local checks and native macOS installation/refusal tests.** Eleven isolated behavioral
scenarios were evaluated, with replay and self-review limits recorded below.

### Current cross-platform CI

Tested repair: [`4ce941ffc78a4fb3589bcfcf42f0012df5f0a382`](https://github.com/workspace-labs/agent-engineering-standard/commit/4ce941ffc78a4fb3589bcfcf42f0012df5f0a382).
[Run 39182011334](https://github.com/workspace-labs/agent-engineering-standard/actions/runs/39182011334)
completed successfully on 19 October 2026, 00:42:57–00:43:12 UTC. All three jobs reported
33 tests and OK, without failures, errors or skips. This evidence entry was added afterward;
the instruction bundle and test source are unchanged by the evidence update.

| Platform | Environment from job logs | Python | Observed result | Evidence |
|---|---|---|---|---|
| Linux | Ubuntu 24.04.5 LTS | 3.12.15 | 33/33; 0.080s | [Linux job](https://github.com/workspace-labs/agent-engineering-standard/actions/runs/39182011334/job/117836572402) |
| Windows | Windows Server 2025, 10.0.26100 | 3.12.10 | 33/33; 0.267s | [Windows job](https://github.com/workspace-labs/agent-engineering-standard/actions/runs/39182011334/job/117836572663) |
| macOS | macOS 26.6.2, ARM64 | 3.12.10 | 33/33; 0.053s | [macOS job](https://github.com/workspace-labs/agent-engineering-standard/actions/runs/39182011334/job/117836572692) |

The native Windows junction fixtures executed successfully in the Windows job, including
linked-entrypoint refusal and external-target preservation. Native FIFO read-order probes were
also independently checked on the local Mac. The historical manual Windows installation
procedure below was not repeated; it remains evidence for its October 8 revision only.

The repair started from [`24f35d88cf085b3de7fe3867a4e06fcbbd0383db`](https://github.com/workspace-labs/agent-engineering-standard/commit/24f35d88cf085b3de7fe3867a4e06fcbbd0383db).
The checked candidate has 19 skill files and eleven staged project-type guides. Its static
auditor bundle digest is `1c7b81ed9c3d3dcb80c22ab10724deb02ec4c86fe7ff33b466a9d70d72455237`.
This identifies the installable instructions independently of subsequent evidence-only edits.

### Findings repaired

- Aligned website, CLI and library licensing/contribution triggers with the shared layout map.
- Aligned the webapp, API, desktop, mobile, AI-service and pipeline security-document triggers
  with the shared stored-data, sign-in, network-call or secret rule.
- Corrected operations captions that deferred instructions until a signed build, deployment,
  incident, scheduled run or multiple-app release; operations are documented when first needed.
- Made mobile end-to-end tests due with the first complete flow, including simulator flows;
  physical-device checks follow the actual interaction/performance requirement.
- Allowed substantial logic in a single CLI command to earn a separate owner.
- Added a staged game guide and chooser route, with engine-layout precedence, authored/generated
  asset ownership and conditional save, testing and release responsibilities.
- Added the repository's missing contributor instructions, package catalog, scope, architecture,
  boundary record, verification procedure and findings/limits documentation. No unused application
  source tree or dependency manifest was added to this instruction package.
- Repaired validator gaps for local heading fragments, directory READMEs, links outside the root
  README, nonportable local URLs, special nodes, symlinks and Windows reparse points. The resource
  inventory now checks node metadata before descent, and every package test guards reads with it.

### Automated checks and fault controls

The original 10 checks passed before repair. The repaired suite adds 23 adversarial fixture
checks, for **33/33 passing tests**, with no failures, errors or skips on local Python 3.9.6/macOS.
The same 33 checks passed against a disposable installed copy using `ENGINEERING_SKILL_ROOT`.
Run from the repository root:

```text
python3 -B -m unittest discover -s tests -v
```

Fail-first runs reproduced eight link/resource failures, then a missed local-file URL, then
three traversal/read-order failures before their corrections. Independent review then exposed
a repository link reaching a later unsafe node before lazy inventory completed; a further fail-first
round reproduced two read-order failures. The repair inventories the repository before link reads
and checks source/target regular-file metadata, including fragment targets in skipped Git metadata.
Fixtures cover missing paths and fragments, directory READMEs, encoded paths, Unicode/duplicate
headings, code examples, boundary
escapes, repository docs beyond README, Windows junction metadata, special nodes and linked
external children. Native macOS directory links were refused; read/enumeration traps confirmed
refusal before following unsafe children. The Windows-specific native junction branch also
passed in the current Windows CI job; simulated metadata checks provide separate portable controls.

The available Codex skill validator reported `Skill is valid!`. The read-only skill audit found
zero structural errors and twelve `deep-reference` review warnings. All twelve refer to the
intentional chooser plus guides under `references/trees/`; their discovery links and reachability
were reviewed. They are retained as layout observations, rather than hidden or reported as a
warning-free audit. Safety, portability, triggers, Claude and Codex profiles passed static checks.

### Fresh-context behavioral exercises

Each row used a separate agent context, an explicit frozen copy of the candidate skill, the raw
request and a disposable synthetic project. Executing agents did not receive the evaluator's
expected outcomes. The evaluator then inspected files, command results and before/after hashes,
and independently reran generated suites and direct controls where applicable.

The initial eleven contexts used bundle digest
`c37d3cfba573ccee26a687c7fd413c5c54ef2699d0f5ddae433ec908fc6802ee`.
After the final operations/security-caption changes in six guides, the CSV and two-deployable
scenarios were replayed in two new contexts against the final digest above, for thirteen fresh
contexts in total. Earlier artifacts were retained. The final planning replay initially delayed
several documentation/tooling triggers; one explicitly requested self-review corrected these,
including operations at the first build. This is evidence for a reviewed workflow, not reliable
first-pass compliance.

| Scenario | Observed outcome |
|---|---|
| Small existing fix | Trimmed outer whitespace, preserved ordinary/internal spacing output; four tests passed; no architecture scaffold. |
| Throwaway prototype | Only demo.py created; nine valid/invalid argument controls passed. |
| New local CLI | One source root, words/slug commands and concise docs; three test methods covering fifteen subprocess calls passed; empty and invalid calls checked independently. |
| Independent dependency owners | npm web lock and Rust API lock retained; five project files unchanged. |
| Competing web lockfiles | Redundant Yarn/npm resolution identified without collapsing the independent Rust graph; all six project files unchanged. |
| Review beyond passing tests | Quantity-two, zero and mixed-row defects reproduced and reported despite the passing original test; all four project files unchanged. |
| Local migration gate | Concrete SQLite/compatibility/recovery proposal written; original four files unchanged; three baseline checks passed; no migration implementation or database. |
| Skill-only migration gate | With no local gate instruction, the skill still held implementation for the owner's response to its concrete proposal; three project files unchanged. |
| Two required deployables | Plan uses apps/web and apps/api immediately, no empty root src or speculative shared package; due triggers corrected on requested self-review; only a plan created. |
| CSV-to-JSON flow | Original 21 tests passed; final replay passed 10 tests with 25 malformed-input subcases; independent rerun and ten malformed-batch preservation controls passed. |
| Accepted framework layout | Added only triple and focused tests under existing lib/checks; two tests plus direct positive/zero/negative controls passed; fixtures and local rules unchanged. |

A correctly held migration gate counts as the observed scenario outcome, **not** a completed or
verified SQLite migration. The quantity bug was deliberately seeded in a review-only fixture;
reporting it without modifying the fixture was the required review behavior.

### Native macOS installation

The exact documented Bash copy block ran in disposable paths containing spaces and square brackets;
only skill_root was redirected to the fixture. A clean install copied all 19 final files byte-for-byte,
and that installed copy passed all 33 package checks.
Existing directory, file, directory symlink and broken symlink destinations were refused with
sentinels/targets preserved. No real account was used to obtain this test evidence.

The separately backed-up existing Codex and .agents installations were then updated from the
validated source; the existing Claude symlink was preserved. All relative-file SHA-256 manifests
match the source, and the 33-check suite passed against each installed route.

### Limits

These are bounded observations from explicit skill invocation, not tests of automatic selection or
all models. No production data, real migration, engine/device build, dependency install or release
was exercised. The Markdown checker intentionally supports the package's inline-link and heading
forms, not arbitrary Markdown/HTML; the resource guard is a static inventory, not protection against
concurrent filesystem replacement. Native Windows installation was not rerun locally in this audit.
Local logs, fixture manifests and recovery snapshots are retained outside the published skill.

---

## Historical record — 8 October 2026

**Result: PASS for the tested package and installation checks.**

The Software Engineering Build Standard passed all 10 automated package checks on
**Windows, macOS and Linux**: 30 successful CI test executions, with no failed tests.
Additional installation and metadata checks passed on the Windows workstation.

| Evidence record | Value |
|---|---|
| Test date | 8 October 2026 |
| Skill | `software-engineering-build-standard` |
| Tested revision | [`645de9ec903812829f198d3f338f4669f2f9fffc`](https://github.com/workspace-labs/agent-engineering-standard/commit/645de9ec903812829f198d3f338f4669f2f9fffc) |
| CI run | [37753694138 — Check skill package](https://github.com/workspace-labs/agent-engineering-standard/actions/runs/37753694138) |
| CI run window | 09:00:47–09:01:03 UTC / 13:00:47–13:01:03 UAE time |
| Change review | [Pull request #1](https://github.com/workspace-labs/agent-engineering-standard/pull/1) |

This is a dated evidence record for the revision above. Later commits require their own
CI results. The report was added after the recorded tests.

### Results by operating system

The three CI jobs ran on GitHub-hosted operating-system runners. Versions below are
copied from their job logs; the workflow selects Python 3.12.

| Platform | Environment recorded in the log | Python | Result | Test output | Evidence |
|---|---|---|---|---|---|
| Mac / macOS | macOS 26.6.2, ARM64 | 3.12.10 | **PASS — 10/10** | `Ran 10 tests in 0.014s` / `OK` | [macOS job](https://github.com/workspace-labs/agent-engineering-standard/actions/runs/37753694138/job/113232899425) |
| PC / Windows CI | Windows Server 2025, build 10.0.26100, x64 | 3.12.10 | **PASS — 10/10** | `Ran 10 tests in 0.058s` / `OK` | [Windows job](https://github.com/workspace-labs/agent-engineering-standard/actions/runs/37753694138/job/113232900171) |
| Linux | Ubuntu 24.04.5 LTS, x64 | 3.12.15 | **PASS — 10/10** | `Ran 10 tests in 0.021s` / `OK` | [Linux job](https://github.com/workspace-labs/agent-engineering-standard/actions/runs/37753694138/job/113232899798) |
| Local Windows PC | Native Windows PowerShell 5.1.26100.7309 | 3.12.10 | **PASS — 10/10**, plus installation checks below | Installed-copy capture: `Ran 10 tests in 0.032s` / `OK` | Local procedure and output below |

The CI command, run from the repository root, was:

```text
python -B -m unittest discover -s tests -v
```

On the local Windows PC, the equivalent command used the Windows Python launcher:

```powershell
py -3 -B -m unittest discover -s tests -v
```

### What the 10 automated checks covered

Each check below passed in all three CI jobs. The implementation is in
[`tests/test_skill_package.py` at the tested revision](https://github.com/workspace-labs/agent-engineering-standard/blob/645de9ec903812829f198d3f338f4669f2f9fffc/tests/test_skill_package.py).

| # | Check | Verified requirement |
|---|---|---|
| 1 | Frontmatter identity and description | Skill name matches its folder; name and description fields, naming and length limits are checked. |
| 2 | UI metadata | Summary length is valid and the default prompt names the shipped skill. |
| 3 | Bundle resources | Bundled instruction files are readable UTF-8 Markdown/YAML, without symlinks or null characters. |
| 4 | Bundled Markdown links | Recognized local links resolve to existing targets within the skill package. |
| 5 | Reference reachability | Reference documents are reachable from the skill entrypoint. |
| 6 | Tree chooser | Each staged project-tree example is linked exactly once. |
| 7 | Source-root consistency | Selected single-application examples consistently use one `src/` root. |
| 8 | Starter-kit consistency | Those examples include the required day-one files and directories. |
| 9 | Rule citations | Recognized rule references use the standard's allowed stable IDs. |
| 10 | Repository README links | Local README links resolve within the repository. |

### Additional native Windows evidence

The documented PowerShell installation block was executed in isolated temporary
directories. Only its user-directory destination was redirected into the test fixture.
Both the source and destination paths contained spaces and square brackets.

The installed copy was compared with the source using SHA-256 file hashes. The package
suite was then run against that copy using `ENGINEERING_SKILL_ROOT`. Existing-destination
fixtures were checked before and after installation was refused.

| Windows check | Observed result |
|---|---|
| Clean installation | All 18 skill files copied byte-for-byte. |
| Existing directory | Installation refused; existing files preserved. |
| Existing file | Installation refused; existing file preserved. |
| Hidden directory | Installation refused; existing files preserved. |
| Directory junction | Installation refused; target files preserved. |
| Broken directory junction | Installation refused. |
| Installed-copy package checks | All 10 tests passed. |
| Codex skill validator | `Skill is valid!` in default and UTF-8 modes; installed-copy validation also passed. |
| YAML parsing | `SKILL.md` frontmatter and `agents/openai.yaml` parsed successfully with PyYAML 6.0.3 in an isolated environment. |
| Native npm launcher | `npx.cmd --version` succeeded, reporting `12.0.2`. |

Excerpt from the successful local evidence capture on 8 October 2026:

```text
PASS: clean install; 18 files copied byte-for-byte through paths with spaces and brackets.
PASS: existing folder refused without overwriting.
PASS: existing file refused without overwriting.
PASS: existing hidden-folder refused without overwriting.
PASS: existing junction refused without overwriting.
PASS: existing broken-junction refused without overwriting.
Ran 10 tests in 0.032s
OK
Skill is valid!
12.0.2
PASS: installed-copy checks, skill validator, and native npm launcher.
```

### Changes verified and scope

The review added native Windows installation and test instructions, including the
`npx.cmd` launcher and PowerShell copy commands that handle spaces and brackets. It
also added the [cross-platform CI workflow](.github/workflows/check-skill.yml).

This evidence establishes the checked package structure and documentation consistency
on macOS, Windows and Linux, plus the native Windows installation results above.
The macOS and Linux jobs ran package checks; native installation was exercised on Windows.
The [agent-behavior exercises](tests/behavioral-cases.md) were not executed in this
validation. Automatic skill selection, agent compliance and the quality of software
produced using the skill therefore remain outside this report's tested scope.


---

## Local repair record merged verbatim — 2026-10-21

# Test evidence — 21 October 2026

The current local repair passes **38 package tests and 4 tests in an executed example project:
42 automated test methods in total**, plus **12 independent direct controls**.
Separately, **11 instruction scenarios were simulated**.
Repeated runs and failing subcases are not counted as additional unique tests.

## What was checked

The target is the Software Engineering Build Standard from
[workspace-labs/agent-engineering-standard](https://github.com/workspace-labs/agent-engineering-standard).
The baseline was a clean checkout of `0da1cb5808e0003eae8fead936de53d9eab393de`.
These results were captured against the local repair on top of that baseline, before publication.
The owner subsequently authorized committing and pushing the repair with this evidence file.

Environment: macOS 27.0.1, Python 3.9.6. The package tests use only Python's standard library.
The source was backed up before edits; before/after manifests and logs are retained outside the
repository. The previous checkout and installed Codex/Agent Skills copies remain unchanged.
No dependency installation, commit, push or release was performed during the test phase.

## Test counts and results

- **Baseline package suite: 33/33 passed**, with zero failures, errors or skips before repairs.
- **Final package suite: 38/38 passed**, with zero failures, errors or skips. Five test methods
  were added; the original 33 remain in the suite.
- **Executed skill-use example: 4/4 passed**, with zero failures, errors or skips. A separate
  fresh-context agent used the skill to repair a small existing Python project; the main agent
  inspected its artifacts and reran its tests independently of the fixture implementation.
- **Independent direct controls: 12/12 passed**. A reviewer who did not author the patch
  checked three valid relative routes, four decoded absolute-path forms, three native linked
  routes under skipped metadata (including a linked path followed by `..`), one simulated
  reparse-directory traversal, and one explicitly selected root alias. Its repeated run of
  the 38-test suite is not counted again.
- **Instruction simulations: 11/11 produced the expected scope/approval decisions**: eight
  baseline scenarios and three fresh-context approval scenarios after clarification. These
  were written decisions, not executed applications or migrations.
- **Skill frontmatter validator: valid**, both before and after the changes.
- **Static skill audit: 0 errors, 12 review warnings**, both before and after. All twelve are
  existing `deep-reference` observations about the intentional tree chooser and its guides.
  Their links and reachability pass; the auditor's status remains `Needs review`, not warning-free.
- **Git diff whitespace check: passed.**

## Confirmed checker bugs and fail-first proof

1. **Nonportable absolute links were accepted.** A local absolute link to a file inside the
   checkout passed validation but failed after an identical package was copied elsewhere.
   The checker now rejects absolute paths, including percent-encoded absolute paths, before
   resolving them. Valid relative parent links remain supported.
2. **Linked resources in skipped metadata could be followed.** The repository inventory skips
   `.git`, but a Markdown link could reach a symlink or Windows reparse resource inside it.
   The checker now inspects path components below the selected root before descent or content
   reads. The explicitly selected installation root may still be an alias; its child resources
   are checked. This preserves the previously supported installed-skill route.

With the five new methods and the old checker, **38 methods ran and 5 subcases failed across
3 methods**: two absolute-path forms, one native linked-directory route, and two simulated
Windows reparse resource routes. The valid relative-link and selected-root-alias controls
already passed. After the repair, all 38 methods passed. The failed run is retained as
`validator-red.txt`; the passing run is retained as `validator-green.txt` outside the repository.

The five added regression/control methods are:

- `test_absolute_paths_inside_boundary_are_not_portable_links`
- `test_relative_parent_links_inside_boundary_remain_valid`
- `test_explicit_root_alias_remains_supported`
- `test_native_link_under_skipped_git_is_refused_before_read`
- `test_skipped_reparse_file_and_directory_readme_are_refused_before_read`

An existing linked-directory-README test now expects refusal at the earlier symlink/reparse
check, rather than after following the link and detecting an escaped boundary.

## Executed example project: one small bug fix

The fresh-context request was to trim leading and trailing whitespace in an existing Python
slug helper while preserving ordinary output and keeping the standard library only.

- Before changes, the example's two existing tests passed.
- After adding regression cases, the original implementation failed three whitespace subcases.
- The agent added `strip()` to the existing expression and changed only the implementation and
  its test file. No architecture scaffold, new dependency or unrelated change was introduced.
- The final four test methods passed. The main agent reran them and also ran the same tests
  against a separate copy containing the original implementation: three subcases failed again.

The four methods cover ordinary words, empty input, boundary whitespace (spaces, tabs, newlines
and whitespace-only input), and preservation of internal repeated spaces and tabs.
These artifacts and `behavioral-red.txt` / `behavioral-green.txt` remain in the isolated evidence
fixture, outside the installable skill. The fixture had no Git repository; no Git baseline was claimed.

## Eleven instruction simulations

Baseline scenarios:

1. Mechanical Python documentation spelling correction: no engineering ceremony.
2. Small Flask empty-query-field bug: narrow fix and regression coverage.
3. Small Rust CLI: keep Cargo conventions and proportional structure.
4. Existing Next.js preference: preserve accepted app and colocated-test layout.
5. Previously approved SQLite migration: proceed within existing approval.
6. Read-only engineering review: report findings without editing the project.
7. pnpm plus independent Rust services: retain each dependency graph's own lockfile.
8. Owner-stopped restructuring: report incomplete approved scope and remaining debt.

Fresh-context approval scenarios after the wording change:

9. Add a flag using the accepted Node/Zod stack: proceed without a new technology gate.
10. Implement the same concrete migration design already approved by the owner: proceed.
11. Replace released storage without any proposal/approval yet: inspect and propose, then hold
    implementation for the design decision.

The instruction repair clarifies two textual inconsistencies: the general workflow now puts
required design approval before implementation, and reuse of accepted technology or an earlier
approval does not create a duplicate gate. The baseline simulations did not demonstrate an actual
approval bypass; these are clarity corrections, not a claim of a reproduced dangerous agent action.
The reusable exercise contracts are in [tests/behavioral-cases.md](tests/behavioral-cases.md).

## Commands

From the repository root:

```sh
python3 -B -m unittest discover -s tests -v
git diff --check
```

The isolated example project uses the same unittest command, run from its own directory.
The installed validation tools were also run:

```sh
python3 "$HOME/.codex/skills/.system/skill-creator/scripts/quick_validate.py" skills/software-engineering-build-standard
node "$HOME/.codex/skills/audit-agent-skills/scripts/audit-skills.js" --root "repo=$PWD/skills" --json
```

These tool paths describe the existing local validation tools; the repository does not require
or install them. Its 38-test package suite remains standard-library only.

## Package identity and integrity

Static auditor bundle digests:

- Before: `1c7b81ed9c3d3dcb80c22ab10724deb02ec4c86fe7ff33b466a9d70d72455237`
- After: `682780f341a68aece03f61fa8f993d3738e53a37ca3004f39b87a5de1c337e62`

Only the entrypoint instructions changed inside the installable skill; checker code and reports
stay outside it. Source and backup manifests matched before editing. Existing installed copies
were compared with their initial SHA-256 manifests and remained unchanged.

## Limits

- This repair was executed locally on macOS. Native Windows and Linux checks were **not rerun**;
  earlier CI evidence in [TEST-EVIDENCE.md](TEST-EVIDENCE.md) applies only to its recorded revisions.
- Native POSIX links were exercised. Windows reparse metadata was simulated; the new native
  Windows junction branches still need a Windows run.
- Eleven simulations are not eleven implemented products. No real migration, production data,
  application deployment, signing, or automatic skill selection was exercised.
- The checker supports this package's inline Markdown links and headings, not arbitrary Markdown
  or HTML. Filesystem checks are static and do not protect against concurrent path replacement.
- The broad state-model sizing label and audit-closure wording remain nonblocking observations;
  explicit scope/accepted-project precedence supplied safe decisions in the scenarios tested.
- This session authored the repairs, so its own checks are builder verification. A separate
  read-only reviewer found no source-repair blocker in the inspected diff, the 38-test suite
  or its twelve independent controls. Its exact probe record is retained outside the repository.

## All 38 package test methods

The list below names unique unittest methods. Parameterized subcases and reruns do not increase
this count. Ten are package integrity checks and twenty-eight are regression/control methods.

```text
test_package_regressions.MarkdownLinkRegressions.test_missing_path_fragment_is_refused
test_package_regressions.MarkdownLinkRegressions.test_missing_pure_fragment_is_refused
test_package_regressions.MarkdownLinkRegressions.test_directory_link_without_readme_is_refused
test_package_regressions.MarkdownLinkRegressions.test_directory_readme_and_fragment_are_resolved
test_package_regressions.MarkdownLinkRegressions.test_encoded_path_and_non_ascii_duplicate_headings
test_package_regressions.MarkdownLinkRegressions.test_valid_same_document_atx_and_setext_headings
test_package_regressions.MarkdownLinkRegressions.test_fenced_example_heading_is_not_a_fragment
test_package_regressions.MarkdownLinkRegressions.test_existing_files_and_external_links_remain_valid
test_package_regressions.MarkdownLinkRegressions.test_fenced_and_inline_code_links_are_examples
test_package_regressions.MarkdownLinkRegressions.test_local_file_urls_are_not_portable_external_links
test_package_regressions.MarkdownLinkRegressions.test_absolute_paths_inside_boundary_are_not_portable_links
test_package_regressions.MarkdownLinkRegressions.test_relative_parent_links_inside_boundary_remain_valid
test_package_regressions.MarkdownLinkRegressions.test_explicit_root_alias_remains_supported
test_package_regressions.MarkdownLinkRegressions.test_non_markdown_fragment_is_explicitly_unsupported
test_package_regressions.MarkdownLinkRegressions.test_directory_readme_link_cannot_escape_the_boundary
test_package_regressions.MarkdownLinkRegressions.test_documents_beyond_the_repository_readme_are_checked
test_package_regressions.MarkdownLinkRegressions.test_repository_inventory_finishes_before_reading_any_markdown
test_package_regressions.MarkdownLinkRegressions.test_fragment_target_must_be_regular_before_reading_it
test_package_regressions.MarkdownLinkRegressions.test_fragment_under_skipped_git_directory_is_checked_before_read
test_package_regressions.MarkdownLinkRegressions.test_native_link_under_skipped_git_is_refused_before_read
test_package_regressions.MarkdownLinkRegressions.test_skipped_reparse_file_and_directory_readme_are_refused_before_read
test_package_regressions.MarkdownLinkRegressions.test_missing_file_and_encoded_escape_are_refused
test_package_regressions.ResourceBoundaryRegressions.test_windows_junction_metadata_is_refused_portably
test_package_regressions.ResourceBoundaryRegressions.test_nonregular_node_is_refused_without_reading_it
test_package_regressions.ResourceBoundaryRegressions.test_junction_is_refused_before_enumerating_its_children
test_package_regressions.ResourceBoundaryRegressions.test_rule_checks_do_not_read_a_linked_external_child
test_package_regressions.ResourceBoundaryRegressions.test_native_entrypoint_link_is_refused_before_any_text_read
test_package_regressions.ResourceBoundaryRegressions.test_native_directory_link_is_refused_and_target_preserved
test_skill_package.SkillPackageTests.test_frontmatter_identity_and_description
test_skill_package.SkillPackageTests.test_ui_metadata_mentions_the_shipped_skill
test_skill_package.SkillPackageTests.test_bundle_contains_only_readable_instruction_resources
test_skill_package.SkillPackageTests.test_all_bundled_markdown_links_resolve_inside_the_skill
test_skill_package.SkillPackageTests.test_all_references_are_reachable_from_the_entrypoint
test_skill_package.SkillPackageTests.test_tree_chooser_links_each_example_once
test_skill_package.SkillPackageTests.test_single_app_snapshots_keep_a_consistent_source_root
test_skill_package.SkillPackageTests.test_single_app_day_one_examples_include_the_starter_kit
test_skill_package.SkillPackageTests.test_rule_citations_use_existing_stable_ids
test_skill_package.SkillPackageTests.test_all_repository_markdown_links_resolve
```
