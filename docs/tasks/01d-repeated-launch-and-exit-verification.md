# Task 01d — Repeated Launch and Exit Verification

> Status: not started
> Milestone: 01 · Application foundation
> Gate: adds application-level evidence to Windows–WSL boundary

## Overview

Milestone 01's acceptance is that repeated launches and exits leave no unmanaged backend processes, and that request/response works. 00c proved this with a probe. This task proves it with the real application, repeatably, across normal and abnormal exits.

## Goal

A repeatable verification that the real desktop app and backend start, exchange a request and stop cleanly many times in a row, including when either side dies abruptly.

## Scope

- A scripted procedure that launches the app, waits for "ready", confirms the handshake result and exits. It counts PX-owned processes on Windows and inside WSL after each cycle.
- Exit paths: normal window close; close during startup before the handshake completes; desktop process killed; backend killed; WSL cold start (distro stopped beforehand) once per run.
- A record of startup time per cycle, cold and warm.
- Every leak or hang found gets a reproducing test before its fix (AGENTS.md), in the backend or desktop suite as fits.

## Out of scope

- Shutdown with active agent runs or child agent processes. None exist until Milestone 03. Repeated in Milestone 06 under load.
- Installed or frozen builds (Milestone 07). This runs the development setup.

## Dependencies

- 01c (and through it 01a and 01b). 00c results for the expected cleanup behaviour.

## Deliverables

- The verification procedure, runnable by the developer, with its command added to `AGENTS.md`.
- Recorded results in this file: cycle counts per exit path, leftover process count, startup times, and the Windows and WSL versions.
- Fixes for any defects found, each with its reproducing test. An incident note for anything worth remembering.
- The Windows–WSL boundary gate entry extended with this evidence through `/validation-gate`.

## Acceptance criteria

- At least 50 consecutive normal cycles and at least 10 of each abnormal exit path complete with zero PX-owned processes left on either side. The counts are the ones actually run, recorded in this file.
- Every cycle that reached "ready" returned a valid `system.initialize` result.
- The distro itself was never terminated by PX during the run.

## Risks & decisions

- Identifying "PX-owned" processes must not match unrelated user processes. Use the ownership mechanism from 00c.
- Flaky leaks may appear only under cold start or a slow machine. Record any non-zero result as a failure, never as noise.
- **Developer approval:** the cycle counts above are proposals. Adjust them before running, not after.

## Progress

—
