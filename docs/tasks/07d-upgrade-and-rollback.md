# Task 07d — Upgrade and Rollback with Migration Safety

> Status: not started
> Milestone: 07 · Desktop distribution
> Gate: Distribution and UI (`docs/validation-gates.md`, update/rollback). Relies on the Real SDK and history gate for the transcript location.

## Overview

A safe upgrade path from one installed PX version to the next, and a documented rollback. Both preserve the SQLite metadata, the provider session location and every stored session locator (ADR 004, ADR 006).

## Goal

An upgrade never loses or silently changes the exploration workspace. A failed upgrade leaves the user on a working previous version with their data intact.

## Scope

- Upgrade sequence (ADR 009):
  1. Handshake to read the current versions.
  2. Request backend shutdown and confirm no active runs. Refuse to upgrade during a run; do not cancel it silently.
  3. Provision the new version alongside the old one (task 07a).
  4. Take a consistent copy of the SQLite database.
  5. Run the Alembic migrations.
  6. Switch the active version only after migration and a post-migration handshake succeed.
- **Migration safety:** a migration that fails stops the upgrade, restores the pre-upgrade database copy and keeps the previous version active. Migrations are tested from every released schema revision, not only from empty.
- **Transcript location:** the provider session storage and the identity recorded in session locators do not move. A backend version that would change them is blocked until a migration exists for them. Re-pointing locators silently is not allowed.
- **Rollback procedure:** reactivate the previous backend and desktop version and restore the matching database copy. Document what is lost: metadata created after the upgrade. Transcripts created after the upgrade stay in provider storage but are no longer referenced.
- Reuse the Milestone 05 metadata and session backup/restore rather than building a second mechanism.

## Out of scope

- Automatic background updates, delta patches or update servers.
- Migrating data between machines or distros.
- Reconstructing anything through the model (ADR 004).

## Dependencies

- Tasks 07a, 07b and 07c; Milestone 05 (backup/restore of metadata and session data); Milestone 06 (interrupted-run reconciliation).
- ADR 004, ADR 006 (back up before migrating; never hold a transaction across a model call), ADR 009.

## Deliverables

- An upgrade flow in the installed app and a written rollback procedure the user can follow by hand.
- Migration tests that start from a database at each released revision, populated with nested nodes, runs and response metadata.

## Acceptance criteria

- Install version N, create nested explorations, upgrade to N+1. Every node reopens with its history, and the session locators are byte-identical before and after. Verify by comparing exports of the locator values.
- Inject a failing migration. The upgrade aborts, the database matches the pre-upgrade copy and version N still launches. Run this, do not just describe it.
- Follow the rollback procedure from N+1 to N on a test install and record the outcome.
- An upgrade attempted during an active run is refused with a clear message.

## Risks & decisions

- **Rollback strategy (needs developer approval):** the proposal is forward-only migrations, with rollback done by restoring the pre-upgrade database copy (KISS), rather than relying on Alembic downgrade scripts. Downgrades are rarely tested and can be lossy. Record the choice as an ADR.
- A pinned SDK CLI upgrade may change the transcript format or location. Treat that as a blocking compatibility check, not a routine bump.
- Backup copies hold the user's metadata. Keep them in the same environment, and never write them to Windows-side temporary locations.

## Progress

—
