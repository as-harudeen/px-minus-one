# Task 02b — Edit and Remove Projects

> Status: not started
> Milestone: 02 · Workspace management
> Gate: none

## Overview

Complete project management: rename a project, re-point a broken repository path under controlled rules, and unregister a project without touching any repository file.

## Goal

A developer can correct or retire a registration safely. Removal is visibly an unregister, never a deletion, and no edit can silently detach a project from the provider sessions that will later reference its original working directory (ADR 004).

## Scope

- `projects.update`: rename, with the same validation and error codes as 02a. Repository path changes follow the rule chosen in Risks.
- `projects.remove`: unregister the project in one short transaction. The repository directory and its contents are never opened for writing, moved or deleted.
- Defined effect of removal on the project's tasks (see Risks). Behaviour must be the same now and after Milestone 03 adds exploration nodes.
- Desktop: rename in place, a "remove from PX" action whose confirmation states that repository files are untouched, and the selector updating after both.
- Stable error codes for "project not found" and "name invalid".

## Out of scope

- Deleting repository files, Git operations, archiving or undo history.
- Removal of provider transcripts. They are provider-owned (ADR 004); retention is Milestone 05.
- Bulk operations.

## Dependencies

- 02a.
- ADR 004 (session locator includes the original working directory; never infer it from a renamed project), ADR 006.

## Deliverables

- Update and remove service operations and RPC methods.
- Rename and remove interactions in the project selector.
- Tests against a migrated SQLite database and a temporary repository directory.

## Acceptance criteria

- Test: after `projects.remove`, the temporary repository's file listing and file contents are byte-identical to before (assert on a checksum of the tree, not on the absence of a delete call).
- Test: removing an unknown project returns "project not found" and changes nothing.
- Test: rename persists and the canonical repository path is unchanged.
- Test: the chosen path-change rule is enforced (for example, a re-point to a different repository is rejected if that is the rule).
- Demo: rename and remove a project, restart PX, and see the result persisted.

## Risks & decisions

- **What removal does to tasks (needs developer approval):** the IPC table says remove "unregisters". Options: (a) cascade-delete the project's tasks and, later, nodes and metadata; (b) soft-remove (hidden, restorable). Recommendation: (a) with an explicit confirmation listing the number of tasks, because soft-delete adds states every query must respect. Provider transcripts stay on disk either way.
- **Changing `repository_path` (needs developer approval):** sessions from Milestone 03 onwards bind to the original working directory. Recommendation: allow re-pointing only while the project has no exploration nodes (in practice, only to fix a mistyped or moved path); otherwise require registering a new project. Rename is always allowed because the locator never derives from the name.
- Removal of a project with a running agent run cannot happen in Milestone 02. Revisit the guard when Milestone 03 adds runs (refuse removal while a run is active).

## Progress

—
