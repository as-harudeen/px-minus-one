# Task 07a — Frozen Backend Build and WSL Provisioning

> Status: not started
> Milestone: 07 · Desktop distribution
> Gate: Distribution and UI (`docs/validation-gates.md`). Requires Frozen build and Windows–WSL boundary to be PASS first.

## Overview

Turn the Milestone 00 frozen-build proof (task 00d) into a repeatable, versioned Linux backend build, and a provisioning step that installs it into the selected WSL distro for the selected Linux user (ADR 009).

## Goal

One command builds a versioned backend artifact from a locked environment. Provisioning installs it into a per-version location inside the distro without touching the user's shell startup files, system packages or other distros.

## Scope

- A reproducible build of the backend from the `uv` lock, frozen with the packager chosen in task 00d (PyInstaller one-directory is the candidate). It includes the SDK's bundled CLI, Alembic migration scripts and the versioned agent instruction files.
- The build records its backend version, protocol version and supported schema revision inside the artifact. The handshake in task 07c reads them.
- Provisioning into an explicit distro and user: copy the artifact into a versioned directory under the user's PX home, verify its checksum, and mark it as the active version only after verification passes.
- The active version is a single explicit pointer that the WSL launcher resolves to an absolute executable path. No `PATH` lookup and no login shell.
- Keep the previous version on disk so task 07d can roll back.
- Idempotent re-provisioning: running it twice with the same version changes nothing.

## Out of scope

- Installing WSL, a distro or Claude Code for the user. Detection and guidance belong to task 07c.
- Any non-WSL target, container image or cloud deployment (ADR 009, V1 scope boundary).
- An auto-update service.

## Dependencies

- Task 00d (Frozen build gate PASS) and task 00c (Windows–WSL boundary gate PASS).
- Milestone 06 complete: the hardened backend is what gets frozen.
- ADR 009 (launcher, versioned backend), ADR 006 (DB lives in the environment), ADR 007 (the frozen build must keep the read-only configuration intact).

## Deliverables

- A documented build command that produces a versioned, checksummed backend artifact.
- A provisioning routine the desktop installer or first run (task 07b) can call, with a dry-run mode that reports what it would change.
- The commands section of `AGENTS.md` updated with the build command.

## Acceptance criteria

- Building twice from the same lock gives artifacts that report the same version metadata. Check this by running both and comparing.
- On a distro with no prior PX install, provisioning followed by a launch through the WSL launcher answers `system.initialize` and runs the Alembic migrations against a fresh database. Record the run in the task.
- The frozen build denies the same tool set as the development build. Rerun the Milestone 06 read-only enforcement tests against the frozen artifact. This must not be inferred from the development run.
- A corrupted or partial artifact is rejected and the active version is not changed. Test it by truncating the artifact.

## Risks & decisions

- **Launch path (needs developer approval):** ADR 009 shows a `.venv` Python launch, but a frozen build launches an executable. Decide whether the distributed launch changes. If it does, amend ADR 009 with a new ADR rather than editing it silently.
- **PX home location and layout** inside the distro: pick it before release, because task 07d has to preserve it across upgrades.
- The SDK's bundled CLI version is pinned by the build. A CLI upgrade may change transcript storage. Task 07d covers it.
- If the frozen build cannot carry the SDK CLI reliably, the task 00d fallback applies (for example, a provisioned `uv` environment). Record it in an ADR.

## Progress

—
