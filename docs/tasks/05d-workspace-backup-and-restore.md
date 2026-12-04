# Task 05d — Workspace Backup and Restore with Session Data

> Status: not started
> Milestone: 05 · Conversation continuity
> Gate: Real SDK and history (depends on: transcript location and locator findings)

## Overview

PX metadata alone is useless without the provider transcripts it points to, and the transcripts are hard to navigate without the metadata. Back them up and restore them together, so a restored workspace reopens and resumes like the original.

## Goal

A developer can create a backup of a workspace, restore it into a clean backend data location, and reopen and resume every node that was available at backup time.

## Scope

- Backup command (an RPC method plus a minimal desktop action): take a consistent SQLite copy using SQLite's online backup, not a raw file copy of a live DB. Collect the provider session data referenced by the nodes' locators. Write one archive with a manifest: PX schema version, SDK version, execution environment, and per-node session ids with included or missing status.
- Include only the sessions PX references, not unrelated provider history. Never include credentials, auth files or API keys (ADR 007).
- Restore: validate the manifest and versions, refuse to overwrite an existing workspace without explicit confirmation, place the transcripts where the locators expect them, restore the DB, and run migrations if the DB is older.
- After restore, history states come from 05a and 05c, so anything missing from the archive is marked, not hidden.
- Evaluate whether the SDK's default storage is enough or whether its SessionStore capability is needed (ADR 004), using what 00b recorded about transcript location.

## Out of scope

- Scheduled or automatic backups, cloud sync, sharing workspaces between machines or users.
- Upgrade and rollback procedures for installed builds (Milestone 07). This task provides the mechanism they reuse.

## Dependencies

- 05a, 05b and 05c.
- 00b findings on where transcripts live and what a locator needs. Milestone 01 storage and migrations.
- ADRs 004, 006, 007, 009.

## Deliverables

- Backup and restore of metadata plus referenced session data, with a manifest.
- A short restore procedure recorded in this file.

## Acceptance criteria

- Test: the backup manifest lists every referenced session and marks missing ones. The archive contains no files outside the referenced sessions and the DB, and no credential files (checked against a fixture with a planted fake secret).
- Test: restoring into an empty data location and opening each node through a fake provider yields the same history states as before backup.
- Test: restore refuses a manifest from a newer PX schema version than the backend supports.
- Demo with the real SDK (milestone acceptance): create nested branches, close PX, back up, restore into a clean location, reopen the original answers and resume two different branches independently. A branch whose transcript was deliberately left out is clearly marked missing.

## Risks & decisions

- Copying provider files relies on SDK storage internals that may change between versions. Pin the SDK version in the manifest and refuse silent cross-version restores. If SessionStore offers a supported export path, prefer it. Adopting it is a decision for the developer and may need an ADR.
- Restoring to a different WSL user or path changes the locator. Supporting that is out of scope unless the developer asks for it.
- The archive holds repository-derived content from transcripts. Treat it as sensitive local data and warn on export.

## Progress

—
