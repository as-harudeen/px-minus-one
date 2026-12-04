# Task 02a — Register and List Projects

> Status: not started
> Milestone: 02 · Workspace management
> Gate: none produced. Relies on Windows–WSL boundary (00c) for how a repository path reaches the backend.

## Overview

The first organizational anchor: a project is a name plus one local repository in the backend's execution environment. This task adds registration, canonical path validation and the project list, end to end from the UI's project selector to SQLite.

## Goal

A developer can register a real repository as a project, see it in the project selector, and find it again after restarting PX. An invalid path is rejected with a message that names the path and the reason.

## Scope

- `workspace` service for project creation and listing, with the `projects` table added through an Alembic migration (ADR 006 fields; UUID id; `execution_env_id` set to the single V1 WSL environment).
- Canonical repository path: resolve symlinks and normalize before storing, then reject paths that do not exist, are not directories, are not readable, or are already registered under their canonical form (unique constraint).
- Repository validation rule agreed with the developer (see Risks): at minimum a readable directory; Git working tree if approved.
- `projects.list` and `projects.create` RPC methods with Pydantic params/results and stable, human-readable error codes for each rejection reason.
- Desktop: project selector on the left, a "register repository" form, inline validation errors, and an empty state that explains what a project is and offers registration.
- On listing, flag (do not remove) projects whose repository is no longer reachable, so a moved or deleted folder is visible rather than silently broken.

## Out of scope

- Editing and removing projects (02b), tasks (02c).
- Reading repository contents beyond the validation checks. No Git state, no file reads (Milestone 03).
- Cloning, creating or modifying repositories. Multiple execution environments.

## Dependencies

- Milestone 01: running shell, supervised backend, storage/migration foundation, RPC dispatch.
- ADR 006 (schema, UUIDs, short transactions), ADR 008 (module boundaries), ADR 009 (repositories live in WSL).

## Deliverables

- Migration creating `projects`; `workspace` registration and listing service; two RPC methods.
- Project selector UI with registration form, validation errors and empty state.
- Tests for canonicalization and every rejection reason, run against a migrated SQLite database.

## Acceptance criteria

- Test: registering the same repository through a symlink and through its real path yields one project (second attempt rejected as duplicate).
- Test: non-existent path, a regular file and an unreadable directory each return their own error code, and nothing is written.
- Test: a project whose directory is removed after registration is listed with an "unreachable" state.
- Demo: register a repository, close PX, relaunch, and the project is listed with its name and canonical path.
- Empty state is shown on a fresh database.

## Risks & decisions

- **Path entry across the Windows–WSL boundary (needs developer approval):** a Windows folder picker returns `\\wsl.localhost\...` or drive paths, while the backend needs a Linux path. Options: accept only typed Linux paths in V1; or translate `\\wsl.localhost\<distro>\...` in the backend. Recommendation: typed Linux path plus optional `\\wsl.localhost` translation; reject `/mnt/<drive>` paths or warn about them, pending the developer's call.
- **Require a Git working tree? (needs approval):** evidence in Milestone 03 records commit SHA and dirty flag (ADR 007). Requiring Git at registration keeps that simple; allowing plain folders means evidence carries "no revision". Recommendation: require Git.
- Keep it thin: no repository metadata scanning, language detection or settings pages.

## Progress

—
