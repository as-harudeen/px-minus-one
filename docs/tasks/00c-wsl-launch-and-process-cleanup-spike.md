# Task 00c — WSL Launch and Process Cleanup Spike

> Status: not started
> Milestone: 00 · Technical feasibility
> Phase: 0 · Integration spike
> Gate: Windows–WSL boundary (`docs/validation-gates.md`)

## Overview

ADR 002 (stdio JSON-RPC) and ADR 009 (WSL backend behind a `BackendLauncher`) are accepted only on condition that the Windows ↔ WSL crossing works. The Linux-only IPC mock passed. This spike repeats the hard parts across the real boundary with a probe backend and a minimal Windows host process.

## Goal

Prove that a Windows process can launch, talk to and clean up a Python backend in WSL over stdio JSON-RPC (ADR 002, ADR 009). The local IPC mock already passed on Linux. This spike tests the Windows ↔ WSL crossing.

## Scope

- Launch with `wsl.exe -d <distro> --exec <absolute python> -u -m <probe>`, non-interactive and with no shell startup files.
- Measure **cold start** (WSL stopped) and warm start.
- **Distro selection:** explicit distro and user, plus a clear error when missing.
- **Encoding:** Unicode, large frames and CRLF safety across the boundary.
- **Pipe traffic:** concurrent streams, ordering, stderr drained separately.
- **Cancellation** of an in-flight run.
- **Parent crash:** kill the Windows process and confirm the backend sees EOF and exits.
- **Orphan cleanup:** a child agent process (simulate the Claude CLI) is cleaned up without terminating the distro.

## Out of scope

- The production launcher, IPC client or desktop UI (Milestone 01).
- Any HTTP or socket transport. It is only reassessed if this gate fails.
- The frozen build (00d). The probe runs from a plain virtual environment.

## Dependencies

- ADRs 002 and 009. The Local IPC mock gate (PASS) as the baseline.
- A Windows host with WSL Ubuntu. The host program should use the .NET runtime both UI candidates share (00a), so findings transfer.

## Deliverables

- A probe backend and a minimal Windows host program that drives the scenarios above.
- Measurements and verdicts per scope item in this file, including the Windows and WSL versions used.
- The gate updated through `/validation-gate`. On failure, a fallback ADR.
- A note for Milestone 01 on the exact launch command and cleanup mechanism that worked.

## Acceptance criteria

- Each item has a recorded result. On failure, apply the fallback from ADR 002 via a new ADR. Do not pre-build an HTTP transport.
- Process checks are made on both sides (Windows process list and the distro's process list) after every crash and cleanup scenario.

## Risks & decisions

- Killing `wsl.exe` may not terminate the Linux process. The backend must treat stdin EOF as shutdown, and the owned process tree must be identifiable inside WSL (for example by process group). Record which mechanism works.
- Never terminate the whole distro to clean up (ADR 009). If owned-tree cleanup cannot be made reliable, that is a gate failure.
- Cold-start latency may be long enough to need a startup indicator in Milestone 01. Record the numbers.
- The Linux IPC probe (README and check.py) is not in this repository. Decide whether to bring it in as the starting point or rewrite it.
- **Fallback:** an authenticated local HTTP/socket transport, decided by ADR, only if this gate fails.

## Progress

—
