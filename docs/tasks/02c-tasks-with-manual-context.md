# Task 02c — Tasks with Manual Objective and Context

> Status: not started
> Milestone: 02 · Workspace management
> Gate: none

## Overview

Tasks are the anchors exploration starts from. Each task belongs to one project and carries a title, an objective, free-form context supplied by the developer, and a status. This task adds task CRUD and the project → task navigation, and closes Milestone 02.

## Goal

Meet the Milestone 02 acceptance: register a repository, create a task with its objective and context, restart PX, and find both exactly as entered.

## Scope

- `tasks` table through an Alembic migration (ADR 006 fields), foreign key to `projects` enforced, bounded text lengths.
- `workspace` service and RPC: `tasks.list` (per project), `tasks.create`, `tasks.get`, `tasks.update` (title, objective, context, status).
- A small fixed status set validated by the backend (see Risks). Status describes implementation progress only; it says nothing about understanding.
- Desktop: task list under the selected project, a task detail view showing objective and context verbatim, create/edit form, status selector, and empty states for "no project selected" and "project has no tasks".
- Navigation: selecting a project lists its tasks; selecting a task shows its detail on the right. The last selection need not be restored after restart.

## Out of scope

- Automatic task generation or extraction from Git, issues or agent output (V1 scope boundary).
- Before/during/after reporting, plans, decisions or approval workflows.
- Task deletion (not in the V1 IPC method list; raise it if needed).
- Starting exploration from a task (Milestone 03).

## Dependencies

- 02a, 02b (removal semantics for tasks).
- ADR 006, ADR 008; `docs/deferred/v1-scope-boundary.md`.

## Deliverables

- Migration, task service and four RPC methods with Pydantic models.
- Task list, task detail and task form in the desktop app, with empty states.
- Tests against a migrated SQLite database.

## Acceptance criteria

- Test: a task cannot be created for an unknown project (foreign key enforced, stable error code).
- Test: an invalid status and over-long fields are rejected with errors naming the field.
- Test: multi-line, Unicode objective/context round-trips unchanged through RPC and storage.
- Demo (milestone acceptance): register a repository, create a task with an objective and multi-line context, quit PX, relaunch, select the project and task, and see the original title, objective, context and status.
- Empty states appear for no projects, no project selected and no tasks.

## Risks & decisions

- **Objective field (needs developer approval):** the schema has `description` and `context`; the roadmap says "objective/context". Recommendation: use `description` as the objective and label it "Objective" in the UI, rather than adding a column.
- **Status values (needs developer approval):** none are defined yet. Recommendation: `open`, `in_progress`, `done`, stored as a string validated by the backend so the set can grow without a migration.
- Keep it thin: no search, sorting options, tags or due dates. The roadmap warns against infrastructure before learning value.

## Progress

—
