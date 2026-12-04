# Task 08c — Usability Refinements and Documented Limitations

> Status: not started
> Milestone: 08 · Product validation and V1 release
> Gate: Product value and Distribution and UI (`docs/validation-gates.md`)

## Overview

Act on the friction and defects found in task 08b. Fix what is necessary for release, defer the rest explicitly, and write the V1 limitations down honestly.

## Goal

The release candidate has no known blocking friction. Everything it does not do well is documented instead of hidden.

## Scope

- **Triage** each 08b item as one of: release-blocking defect, necessary usability refinement, or deferred.
  - Release-blocking defects include safety, data integrity and false verification claims.
  - Necessary usability refinements fix friction that stopped a session from reaching its goal.
  - Deferred items are nice to have, or belong to concept scope outside V1.
  The developer approves the triage.
- Fix the blocking defects and necessary refinements. Every bug gets a reproducing test before its fix (`docs/guidelines/good_tests.md`).
- Typical refinement areas, only where the sessions showed a need:
  - candidate wording and relevance labels;
  - breadcrumb and parent/sibling navigation;
  - uncertainty and stale-evidence display;
  - diagnostics messages;
  - streaming responsiveness.
- Re-run the affected 08b steps after each fix, and rerun task 07e's journey on the final build.
- **Limitations record:** supported setup, known failure modes, cost and latency characteristics, isolation guarantees and their tested limits, history recovery limits (missing transcripts, compaction), and what V1 deliberately does not do.

## Out of scope

- New features, especially deferred concept scope: correction promotion workflows beyond V1's explicit linked follow-up, knowledge graphs, lifecycle reporting, multiple providers, analytics.
- Visual polish that no session identified as friction.

## Dependencies

- Task 08b (triaged list); Milestones 06–07 (fixes must keep the security tests and the install/upgrade path passing).
- AGENTS.md coding guidelines (KISS, YAGNI).

## Deliverables

- The fixes, each linked to the 08b item that motivated it.
- Deferred items recorded in `docs/deferred/` with a reason and context.
- A V1 limitations document, written for the user, that cites the evidence for each statement.

## Acceptance criteria

- Every 08b item has a recorded triage outcome.
- Every fix has a test that failed before the fix and passes after. Show this from the actual test runs.
- The Milestone 06 security suite and the task 07e journey pass on the final release candidate. Record the runs.
- The limitations document contains no capability claim that the sessions or tests did not exercise.

## Risks & decisions

- **Scope creep** is the main risk. A refinement that needs a new architectural decision goes back to the developer and an ADR; it is not slipped into a fix.
- If a blocking problem cannot be fixed within V1's architecture, escalate it to the task 08d decision instead of working around it.

## Progress

—
