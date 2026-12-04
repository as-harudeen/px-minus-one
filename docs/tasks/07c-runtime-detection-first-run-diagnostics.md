# Task 07c — Runtime Detection, First-Run Diagnostics and Version Handshake

> Status: not started
> Milestone: 07 · Desktop distribution
> Gate: Distribution and UI (`docs/validation-gates.md`). Detection behaviour depends on the Windows–WSL boundary and Real SDK and history gates.

## Overview

A first-run and on-demand diagnostic flow. It detects the runtime PX requires, guides the user through environment and Claude authentication setup without PX ever handling credentials, and refuses to run a mismatched desktop/backend pair.

## Goal

Every missing prerequisite produces a specific, actionable message instead of a generic backend failure. PX never asks for, stores or transmits an API key.

## Scope

- Ordered checks, each reporting pass, fail or unknown with a remedy:
  - WSL available, with a usable version.
  - The selected distro exists and starts non-interactively.
  - The selected Linux user exists.
  - The backend is provisioned and its active version is resolvable (task 07a).
  - The backend launches and the handshake succeeds.
  - The SQLite database is reachable and its schema revision is supported.
  - The Claude runtime is present and authenticated in that environment.
- **Distro and user selection** at first run, persisted on the desktop side. A distro that is missing later produces a clear error, not a silent fallback to the default distro.
- **Authentication guidance:** detect the status through the adapter's supported mechanism. On failure, tell the user which command to run *inside* the selected WSL environment. PX does not proxy login, read credential files or accept keys in its UI. A key never travels over IPC, into prompts, logs or SQLite (ADR 007).
- **Version compatibility handshake:** `system.initialize` exchanges the desktop version, backend version, protocol version and schema revision. A mismatch outside the supported range stops before any project or exploration call and points to reinstalling or upgrading.
- The diagnostics stay reachable after first run, so the user can re-check after fixing something.

## Out of scope

- Installing WSL, distros or Claude Code automatically.
- A permission dashboard or monitoring UI (Milestone 06 out of scope).
- Network diagnostics of the provider service beyond reporting the error the adapter surfaces.

## Dependencies

- Tasks 07a and 07b; Milestone 01 (handshake skeleton, configuration, diagnostics foundation); Milestone 06 (clear authentication, runtime and missing-session errors).
- Task 00b findings on how authentication status can be observed.
- ADR 002 (handshake and protocol version), ADR 003, ADR 007, ADR 009.

## Deliverables

- A first-run screen and a re-runnable diagnostics view, both fed by backend-normalized results. Exception: checks that must run before a backend exists (WSL, distro, provisioning) run on the desktop side through the launcher.
- A documented compatibility rule: which desktop/backend/protocol/schema combinations are accepted.

## Acceptance criteria

Each item is verified by actually reproducing the condition, with the observed message recorded:

- No WSL, a missing distro, a missing user, no provisioned backend and an unauthenticated Claude runtime each produce their own distinct message.
- A desktop paired with an incompatible backend version refuses to proceed after the handshake, and no project data is read or written. Check it with a deliberately mismatched build.
- A search of logs, the SQLite file and a captured IPC stream during an authentication failure finds no credential material.

## Risks & decisions

- **Authentication detection without a model call** may not be possible. If it is not, a minimal probe call costs tokens and needs network access. The developer approves the method once task 00b shows what the SDK exposes.
- **Compatibility policy (needs developer approval):** an exact version match (simplest, and the proposed default since the two ship together) or a supported range.
- An "unknown" result must not be presented as a pass. When a check cannot run, fail closed and say so.

## Progress

—
