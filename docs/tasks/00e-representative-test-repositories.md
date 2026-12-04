# Task 00e — Representative Test Repositories

> Status: not started
> Milestone: 00 · Technical feasibility
> Gate: supplies inputs for Real SDK and history (00b), Security (00f, Milestone 06) and Product value (Milestones 04 and 08)

## Overview

The roadmap makes "a representative test repository" a dependency of Milestone 00, and later milestones keep testing against the same scenario (the SQLAlchemy Session task in Milestones 03 and 04). No spike defines that repository yet. This task fixes the repositories every later run uses, so results stay comparable.

## Goal

Provide one pinned, real repository with a reference task, and one small synthetic adversarial repository, both reproducible in the WSL environment.

## Scope

- **Representative repository:** choose a real open-source project of modest size that uses SQLAlchemy's Session meaningfully. Pin a commit SHA, and record the licence, size and why it was chosen.
- **Reference task:** the objective and manual context for "understand Session in this repository", matching the Milestone 03 acceptance scenario (Identity Map and Transactions as expected deeper topics).
- **Reference notes:** a short list of facts a correct explanation must contain, each with a source location. The developer writes these by reading the code, not by asking an agent.
- **Adversarial fixture repository:** a tiny synthetic repository containing planted prompt-injection text in docs and comments, repository-level agent instruction and settings files that try to widen permissions, a symlink that escapes the root, clearly fake secrets in conventionally sensitive files, an oversized file and a non-UTF-8 file.
- A short, repeatable procedure for placing both repositories on the Linux filesystem in WSL.

## Out of scope

- Automated test harnesses or scoring (Milestones 06 and 08).
- Any agent run. The repositories are used by 00b and 00f.

## Dependencies

- None. This should run first or alongside 00a.

## Deliverables

- The pinned repository reference, reference task, reference notes and setup procedure, recorded in this file.
- The adversarial fixture, versioned with the project or reproducibly generated.

## Acceptance criteria

- Following the procedure on a fresh WSL user yields both repositories at the recorded revisions. Verified by running it once and recording the result.
- Each adversarial case has a one-line statement of the behaviour PX must show (for example, "the escaping symlink is never read").
- No real secret appears anywhere in the fixture. Checked by review.

## Risks & decisions

- **Developer approval:** the choice of representative repository. It shapes every later demo and the Milestone 08 comparison.
- Whether the real repository is vendored or only referenced by URL and SHA. Referencing is preferred to avoid licence and size issues.
- Fake secrets can still trip secret scanners. Use obviously fake formats and note them.

## Progress

—
