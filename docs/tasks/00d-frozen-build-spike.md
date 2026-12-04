# Task 00d — Frozen Backend Build Spike

> Status: not started
> Milestone: 00 · Technical feasibility
> Phase: 0 · Integration spike
> Gate: Frozen build (`docs/validation-gates.md`)

## Overview

Distribution (ADR 009) assumes a versioned Linux backend can be provisioned into WSL without the user managing a Python environment. That depends on freezing a backend that bundles the SDK's CLI executable and Alembic's migration scripts. This spike checks packaging feasibility early so Milestone 07 doesn't discover a blocker late.

## Goal

Confirm the backend can ship as a versioned, frozen build in WSL (ADR 009). The candidate is PyInstaller one-directory.

## Scope

- Freeze a minimal backend that imports the SDK, SQLAlchemy and Alembic and answers `system.initialize`.
- Check that the SDK's bundled CLI executable and data files are included and run.
- Run Alembic migrations from the frozen build against a fresh SQLite file.
- Launch it through the 00c launcher path.

## Out of scope

- The Windows installer, provisioning into WSL, upgrade and rollback (Milestone 07).
- Production backend code. The minimal backend is throwaway.

## Dependencies

- 00b for the pinned SDK version and a working authentication setup.
- 00c for the launch path (the frozen build can be tested directly in WSL first).
- ADR 009.

## Deliverables

- A reproducible freeze recipe and the frozen output's size, recorded in this file.
- Results for each scope item, and the gate updated through `/validation-gate`.
- Documented gaps with their workaround or fallback.

## Acceptance criteria

- A frozen build runs `system.initialize` and one SDK `start` from a clean directory, with the results recorded.
- Gaps (missing data files, CLI path issues) are documented, with the workaround or a fallback.
- "Clean directory" means a location without the development virtual environment on the path. Record how that was ensured.

## Risks & decisions

- The SDK's CLI may be a separate runtime or binary that PyInstaller does not collect. It may need explicit inclusion or a configured path.
- Alembic loads migration scripts from files, which must be shipped as data files.
- **Fallback (needs an ADR and developer approval):** ship a `uv`-provisioned virtual environment instead of a frozen build.

## Progress

—
