# Task 07b — Windows Desktop Installer

> Status: not started
> Milestone: 07 · Desktop distribution
> Gate: Distribution and UI (`docs/validation-gates.md`). Depends on the Native UI rendering gate (framework chosen in task 00a).

## Overview

Package the native desktop application as a Windows installer that ships the versioned backend artifact from task 07a and hands it to provisioning.

## Goal

A user on a supported Windows machine can install, launch and uninstall PX without a development toolchain. The installed app finds and supervises its backend in WSL.

## Scope

- Package the desktop application with the tooling native to the framework chosen in task 00a (WinUI 3 or Avalonia), as a per-user install.
- Bundle exactly one backend artifact version. The desktop and backend versions are released together.
- Provisioning runs as the current Windows user against the selected distro: at first run, or after an install that carries a new backend version. It is never run by an elevated installer process on behalf of another user.
- Store desktop-side settings (selected distro, Linux user, window state) on the Windows side. PX data stays in WSL (ADR 009).
- An uninstaller that removes the desktop application and leaves the WSL backend, the SQLite metadata and the provider transcripts in place. If removing those is offered at all, it is a separate, explicit, confirmed action.

## Out of scope

- Auto-update channels, telemetry, crash upload or license activation.
- Store distribution, other operating systems or ARM builds unless the chosen framework gives them for free *and* they are tested. Untested platforms are not claimed.
- Runtime and authentication checks (task 07c) and upgrades (task 07d).

## Dependencies

- Task 07a (versioned artifact and provisioning routine).
- Task 00a (framework decision) and Milestone 01 (desktop shell and BackendLauncher).
- ADR 001 (native UI, supervised subprocess), ADR 009.

## Deliverables

- A reproducible installer build with a documented command, recorded in `AGENTS.md`.
- An installed application that launches its backend through the WSL launcher only. No shell, no hard-coded developer paths.
- A short install/uninstall note for users. It states what is installed where and what uninstall keeps.

## Acceptance criteria

- On a Windows machine that never had a development build, the installer runs without admin rights, and the app starts and completes the `system.initialize` handshake. Record the Windows build, WSL version and distro used.
- Uninstalling removes the desktop application. A listing taken before and after uninstall shows the PX database and transcript directories inside WSL unchanged.
- Repeated launch and exit of the installed app leaves no unmanaged backend processes, the same check as the Milestone 01 acceptance but run against the installed build.

## Risks & decisions

- **Code signing (needs developer approval):** an unsigned installer triggers SmartScreen warnings. Signing has cost and key-management implications. Decide whether V1 ships signed.
- **Installer technology** follows from the framework choice (for example MSIX vs a classic installer). MSIX packaging sandboxes can interfere with launching `wsl.exe`. Verify this before committing.
- **Who provisions:** this task proposes first-run provisioning by the desktop app, not by the installer, so that the distro and user are chosen interactively. Confirm this with the developer.

## Progress

—
