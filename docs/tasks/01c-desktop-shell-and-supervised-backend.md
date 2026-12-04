# Task 01c — Desktop Shell and Supervised Backend

> Status: not started
> Milestone: 01 · Application foundation
> Gate: depends on Native UI rendering (00a framework choice) and Windows–WSL boundary (00c)

## Overview

The native Windows application, built in the framework 00a chose. It opens the product's window layout, launches the backend in WSL through a `BackendLauncher` (ADR 009), performs the handshake and supervises the process for the window's lifetime. This is the first time the two halves run together.

## Goal

A runnable desktop app that starts its backend, shows a real handshake result, reports startup failures clearly and leaves nothing running after it closes.

## Scope

- **Shell and navigation skeleton:** a left pane (project selector and task list with empty states) and a right pane (breadcrumb and an empty conversation area), with no data yet.
- **Launcher:** a `BackendLauncher` interface with one WSL implementation using the launch shape and cleanup mechanism 00c proved. Explicit distro, user and absolute interpreter path, arguments passed separately, no shell.
- **Desktop configuration:** distro, user and backend location stored on the Windows side, with development defaults. No secrets.
- **IPC client:** pipe reading off the UI thread, one serialized writer, request-id correlation, per-request timeouts, the same frame cap as the backend, and the 01a error codes mapped to readable messages.
- **stderr:** drained concurrently into a bounded desktop log file. Never parsed as protocol.
- **Status:** starting, ready, version mismatch or failed with a reason (distro missing, interpreter missing, handshake timeout, migration error).
- **Minimal end-to-end interaction:** a backend information view showing the `system.initialize` result from 01b.
- **Shutdown on close:** `system.shutdown`, close stdin, wait with a timeout, then escalate only against the owned process. Unexpected backend exit is shown, with a manual restart.

## Out of scope

- Project and task data (Milestone 02), conversation rendering (Milestone 03).
- Installer and first-run provisioning (Milestone 07). Styling polish.
- Automatic restart loops.

## Dependencies

- 00a framework ADR, 00c results. 01a and 01b.
- ADRs 001, 002 and 009.

## Deliverables

- The desktop application project and the commands to build and run it, added to `AGENTS.md`.
- Desktop-side tests for the IPC client against a scripted fake process (framing, correlation, timeout, malformed frame).

## Acceptance criteria

- Demo on Windows: launch shows "ready" and the backend information. Closing the window leaves no backend process on either side, checked in both process lists.
- A wrong distro name and a wrong interpreter path each show a readable error instead of hanging. Shown in the demo.
- Killing the backend from inside WSL is detected and shown, and the manual restart reaches "ready" again. Shown in the demo.

## Risks & decisions

- Cold start may take seconds (00c numbers). The UI must stay responsive and show progress.
- **Developer approval:** where the desktop log and settings live, and the default handshake timeout.
- A UI framework rendering problem found here goes back to the 00a fallback, not a workaround.

## Progress

—
