# Task 06e — Personal-Use Build Checkpoint

> Status: not started
> Milestone: 06 · Reliability, security and recovery
> Gate: Security (final verdict). Decision checkpoint "After 06 · Personal-use build"

## Overview

Run the whole failure and security suite end to end on the real Windows–WSL setup against real repositories, then make the roadmap's decision: can PX be used regularly without unacceptable security or recovery risk?

## Goal

A recorded, evidence-based go/no-go for daily personal use, made by the developer, with every known limitation written down rather than implied.

## Scope

- Run the automated suites from tasks 06a–06d in one pass, and the manual real-SDK checks they list.
- A scripted acceptance session on at least one real repository: register, explore, fork, cancel mid-run, kill the backend mid-run, restart, reconcile, edit the repository, reopen and check the stale evidence, then log out of the provider and check the error.
- After the session, check: database integrity and invariants, no duplicate runs or provider turns for any request key, no unexpected Git changes in any repository, no secrets in the captured logs or the database, and no answer showing *verified at runtime*.
- Record the results in the Security gate and in this file. Write deferred items to `docs/deferred/`.
- The developer makes the decision: **go**, **go with listed restrictions**, or **no-go** with the blocking issues.

## Out of scope

- Packaging and installation (Milestone 07).
- Learning-value evaluation against ordinary chat (Milestones 04 and 08).
- Fixing newly found defects inside this task. Each one becomes a reproducing test plus a fix in the owning task, or a deferred item.

## Dependencies

- Tasks 06a, 06b, 06c and 06d complete.
- The Windows–WSL boundary and Real SDK and history gates are PASS (or have an accepted fallback ADR).
- ADR 007, ADR 006, ADR 009.

## Deliverables

- A filled-in acceptance checklist with dates, environment (Windows build, distro, SDK version) and per-item verdicts.
- An updated Security gate entry in `docs/validation-gates.md`.
- The checkpoint decision, recorded as an ADR the developer approves (same convention as the 04e and 08d checkpoints), summarised in this file.
- An incident note for any failure worth remembering.

## Acceptance criteria

- Every check in the scope has a recorded result from an actual run. Items not run are marked *not run*, never *pass*.
- The milestone criteria hold on the recorded evidence: expected failures did not corrupt data, duplicate uncertain turns, invent verified work or silently modify repositories.
- The decision and its reasoning are written down and attributed to the developer.

## Risks & decisions

- **Needs the developer:** the decision itself, and what counts as an "unacceptable" risk. Agree a short list of blocking criteria before running the suite, so the result is not rationalised afterwards.
- A no-go sends work back to the owning 06 task. It does not start Milestone 07.
- Real-SDK checks cost tokens and depend on provider behaviour on the day. Record the SDK version so the result is reproducible.

## Progress

—
