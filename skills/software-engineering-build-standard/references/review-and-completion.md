# Review and completion

Where a project prescribes its own finding format, severity scale or delivery note, fill that format with the substance below.

## Contents

- [§29 Engineering findings](#29-engineering-findings)
- [§52 Review standard](#52-review-standard)
- [§54 Zero-behavior-change refactor rule](#54-zero-behavior-change-refactor-rule)
- [§57 Engineering debt policy](#57-engineering-debt-policy)
- [§31 Definition of done](#31-definition-of-done)
- [§32 Engineering self-check](#32-engineering-self-check)
- [§60 Handoff quality](#60-handoff-quality)
- [Audit and restructuring closure (§73)](#audit-and-restructuring-closure-73)

## §29 Engineering findings

Every engineering finding explains:

- the evidence;
- the affected area;
- the consequence;
- why it matters;
- the recommended correction;
- the risk of that correction.

Classify each finding as exactly one of:

| Class | Use for |
|---|---|
| BUG | incorrect behavior, or a real correctness or safety risk |
| ARCHITECTURAL DEBT | a wrong or missing boundary, ownership or dependency direction |
| MAINTAINABILITY ISSUE | code that works but is harder to understand or change than it should be |
| CLEANUP | dead, duplicated or untidy material with no structural consequence |
| OPTIONAL IMPROVEMENT | worthwhile, but not needed now |

Do not call every imperfection a defect, and do not inflate severity to justify restructuring.

## §52 Review standard

Builders and independent reviewers use these criteria at their respective checks. An independent reviewer examines the change and the evidence for themselves.

- Does the behavior satisfy the contract, and do tests at the appropriate level demonstrate it?
- Does each responsibility belong where it was placed? Are state owners clear?
- Do dependencies still point the right way? Check for unnecessary coupling, duplicated logic or rules, domain logic hidden in the UI, and storage or platform details leaking across boundaries.
- What hidden debt did the change introduce, including shortcuts taken to finish faster?
- Did the change expand the approved scope without permission?

## §54 Zero-behavior-change refactor rule

When a task is explicitly structural, the expected product behavior change is NONE.

- **Before refactoring:** establish a baseline, capture tests, identify the protected behavior.
- When the affected behavior has no tests, use the original entrypoint before the first
  move. Run it with safe representative input and record a meaningful result, such as
  the rows a report returns. A small tool can use one repeatable command. After the move,
  repeat the check with the same input and compare the result with the original.
  If you cannot capture that baseline, name the move that lacks proof and pause it.
- **After refactoring:** run the same verification, compare outputs where practical, and review independently.

Never hide feature changes inside structural commits.

## §57 Engineering debt policy

Technical debt may be accepted intentionally. Accepted debt is named, its consequence explained, its severity classified, and the point at which it should be revisited recorded. Never pretend accepted debt is solved.

Do not block every feature on low-value cleanup. Prioritize debt that affects correctness, safety, future architecture, maintainability or upcoming roadmap pressure.

## §31 Definition of done

For substantial work, reconcile the [project coverage record (§87)](coverage-and-evidence.md#87-project-coverage-and-approved-documents) with the actual artifacts and results. Unresolved duties remain visible. Preserve the approved Plan’s human-only checked status.

Working code alone is not done. For substantial work, done means the relevant combination of:

- the work meets the applicable criteria in the [builder’s self-check (§32)](#32-engineering-self-check);
- documentation is updated where necessary;
- settings added or changed in code have names, purposes and value sources in README Settings and applicable examples in their actual configuration format, following [§85](team-and-lifecycle.md#85-the-ten-year-handover);
- the build and release path remains valid;
- review is complete;
- the Human Gate is satisfied where required.

The exact checklist is proportional to the task.

## §32 Engineering self-check

Before finishing substantial work, the builder applies the [shared review criteria (§52)](#52-review-standard) to the implementation and its tests. Then check:

- Can another engineer understand the repository and find the feature and its tests?
- Does Git truthfully represent the intended product?
- Has a simple change been over-engineered? Would this structure still be reasonable to maintain a year from now?

If a significant answer is concerning, do not silently ignore it: report it and propose the smallest appropriate engineering correction.

## §60 Handoff quality

At the end of substantial work, leave enough evidence for another engineer or reviewer to verify it. A good handoff states:

- the objective;
- the files changed;
- the architectural impact;
- the behavior impact;
- the tests run;
- the results;
- known limitations;
- unresolved risks;
- the exact next gate.

Do not hide uncertainty.

## Audit and restructuring closure (§73)

When work that began from an engineering audit (§28), or any substantial or architectural restructuring (§33–§35) — whatever it is called, however it began and however many slices it has — finishes or is stopped, including by the owner partway, reconcile it against the ORIGINAL audit, or the problems the restructuring set out to fix, not only the approved slices, and record the result where the project keeps its plan or debt register (§59):

    ENGINEERING CLOSURE
    Approved scope:      <slices> — complete / not complete
    Original findings:   <n> resolved · <n> partly resolved · <n> deferred · <n> accepted as debt · <n> rejected · <n> still open
    Target architecture: approved / partly decided / not decided
    Remaining debt:      each item that blocks or affects planned work — why it remains, impact, the
                         work it blocks, what reopens it (§57); the rest counted, with a pointer to the register
    Status:              STOPPED — APPROVED SCOPE INCOMPLETE — <what is unfinished>, or
                         APPROVED SCOPE COMPLETE — <what is not complete>, or a broad status (below)

- `APPROVED SCOPE COMPLETE` is allowed only when the approved scope's own completion criteria are met. When they are not — for example when the owner stops the work partway through what was approved — the status is `STOPPED — APPROVED SCOPE INCOMPLETE`, naming what is unfinished.
- A status that names the work's goal — foundation, restructuring, reorganization or engineering "complete" or "healthy" — or says "no findings remain" is allowed only when nothing is partly resolved, deferred, accepted as debt or still open and the target architecture is approved. Narrowing or renaming the phase to match the approved slices does not change this.
- A count of findings names its set: "no open findings in the approved slices" is not "no open findings in the audit".
- Rejected means the finding itself was wrong or does not apply, with the reason. A real problem the owner accepts permanently is accepted as debt: it stays in the remaining debt and is never presented as solved (§57), and declining a proposed fix never rejects the problem it was meant to fix. Every later copy of the closure — handoff, plan, README, changelog or notes — carries the same status.
