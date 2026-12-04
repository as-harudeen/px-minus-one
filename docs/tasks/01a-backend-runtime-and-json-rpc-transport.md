# Task 01a — Backend Runtime and JSON-RPC Transport

> Status: not started
> Milestone: 01 · Application foundation
> Gate: depends on Windows–WSL boundary (00c). Builds on Local IPC mock (PASS).

## Overview

The first production code: the `px_backend` package, started with `-m px_backend`, speaking JSON-RPC 2.0 over stdio as ADR 002 defines. It is headless and testable on Linux or WSL before any desktop exists.

## Goal

A backend process that performs the version handshake, answers requests and malformed input predictably, keeps stdout clean and shuts down on request, on stdin EOF or on termination.

## Scope

- A `uv` project for Python 3.13 with the `px_backend` package. Create only the `transport` module and a minimal system service now. Other ADR 008 modules arrive with the milestone that needs them.
- An enforced dependency direction (transport → application services → ports), checked automatically so a wrong import fails the build.
- Logging configured to stderr before anything else runs. stdout is owned only by one serialized writer.
- NDJSON framing: LF-terminated UTF-8 frames, a 4 MiB cap, and stable error replies for oversized frames, malformed JSON, invalid envelopes, unknown methods and invalid params (Pydantic, naming the offending field).
- A dispatcher in which handlers validate params, call one service and map the result or error. Concurrent requests do not block the reader, and queues are bounded.
- `system.initialize` (protocol version check, backend version and capabilities) and `system.shutdown` (reply, then orderly exit).
- stdin EOF and SIGTERM are treated as shutdown. Exit codes are documented.

## Out of scope

- Storage, configuration and diagnostics (01b). The desktop and launcher (01c).
- Product methods (Milestone 02), `run.event` notifications, runs and cancellation (Milestone 03).
- Any HTTP or socket transport.

## Dependencies

- 00c PASS, or an accepted fallback ADR. If the fallback triggers, rescope this task to the new transport first.
- ADRs 002 and 008. `docs/guidelines/writing_backend.md`, `docs/guidelines/good_tests.md` (protocol hygiene).

## Deliverables

- The backend package with its entry point.
- Subprocess-level tests that start the real backend and drive it through pipes.
- An ADR for the linter, type checker and test runner. The Commands and Repository layout sections of `AGENTS.md` updated.

## Acceptance criteria

- In WSL, piping `system.initialize` then `system.shutdown` into the backend yields two valid replies and exit code 0. Shown by a test and once by hand.
- Tests show: every stdout line is a valid JSON-RPC frame; oversized and malformed frames get error replies and the process keeps serving; a Unicode payload round-trips; closing stdin ends the process within a named timeout.
- A deliberately wrong-direction import fails the dependency check.

## Risks & decisions

- **Developer approval:** the toolchain ADR and any new dependency for the import-direction check.
- The error-code allocation (standard JSON-RPC codes plus a PX range) becomes a contract the desktop depends on. Agree it here.
- Whether requests before `system.initialize` are rejected. Rejecting them is simpler to reason about.
- Reuse of the 00c probe code is fine if it meets these tests. Probe shortcuts must not carry over.

## Progress

—
