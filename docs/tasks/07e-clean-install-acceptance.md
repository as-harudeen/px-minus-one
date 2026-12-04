# Task 07e — Clean-Install Acceptance Run

> Status: not started
> Milestone: 07 · Desktop distribution
> Gate: Distribution and UI (`docs/validation-gates.md`). Record the result with the `/validation-gate` skill.

## Overview

The Milestone 07 acceptance: prove that the installable V1 build works end to end on a clean supported Windows/WSL setup, not on the developer's machine.

## Goal

Produce recorded evidence that a fresh install can register a repository, complete an exploration and reopen its history after a restart.

## Scope

- Define the **supported setup** and write it down: Windows version, WSL version, distro and the Claude runtime/authentication method. Only this setup is claimed as supported.
- Prepare a clean environment (a fresh VM or a newly created WSL distro and Windows user) with no development toolchain and no earlier PX state.
- Run the scripted journey:
  1. Install.
  2. First-run diagnostics, resolving each reported prerequisite through the guided path.
  3. Register a real repository and create a task.
  4. Open the root exploration.
  5. Fork one candidate and complete its run.
  6. Quit PX, restart Windows or shut down WSL, and relaunch.
  7. Reopen both nodes without any model call, and resume one of them.
- Recheck the packaged UI rendering: Markdown and code display, incremental streaming and responsiveness. The Distribution and UI gate lists these for the packaged build.
- Run one upgrade and one rollback from task 07d in the same clean environment.

## Out of scope

- Additional platforms, multi-user machines or remote backends.
- Learning-value evaluation (Milestone 08).

## Dependencies

- Tasks 07a–07d; Milestones 01–06.
- Gates: Frozen build, Windows–WSL boundary, Native UI rendering and Real SDK and history all PASS. If any is still PENDING, this task cannot pass.

## Deliverables

- A short checklist for the scripted journey, reusable for later releases.
- A Distribution and UI gate update with: date, environment, steps run and the result of each.
- Incident notes for anything that broke in a way worth remembering.

## Acceptance criteria

- Each journey step has an observed result. A history reopen with no model call is confirmed from the run ledger (no new run) or from the provider usage, not assumed.
- After the restart, no orphaned backend or agent processes remain from the previous session.
- Any step that needed a manual workaround is recorded as a PARTIAL gate result, not a PASS.

## Risks & decisions

- A truly clean environment is easy to get wrong: a cached Claude login or a leftover `~/.px` invalidates the run. Record how cleanliness was established.
- If the run fails on the supported setup, fix it and rerun. Do not narrow the "supported setup" definition after the fact just to pass.

## Progress

—
