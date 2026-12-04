# 006 — SQLite + SQLAlchemy + Alembic for PX Metadata

**Date:** 2026-12-04
**Status:** Accepted

## Context

PX owns a small hierarchy (projects, tasks, nodes) and per-response metadata for one local user.

## Decision

1. **SQLite** stored in the backend's execution environment, accessed through **SQLAlchemy** with **Alembic** migrations.
2. Four product tables plus an operational run ledger:

   | Table | Essential fields |
   |---|---|
   | `projects` | id, name, repository_path, execution_env_id, created_at, updated_at |
   | `tasks` | id, project_id, title, description, context, status, timestamps |
   | `exploration_nodes` | id, task_id, parent_node_id?, title, initial_question, source_message_id?, source_candidate_id?, inherited_context, provider, session_id?, session_locator?, status, timestamps |
   | `response_metadata` | id, node_id, run_id, provider_message_id? / stable turn anchor, schema_version, fork_candidates, evidence_refs, uncertainties, repository_state, created_at |
   | `agent_runs` | id, node_id, request_key, state, error_code?, usage?, started_at, finished_at? |

3. **Invariants:** PX ids are UUIDs and provider ids are opaque. Each task has one root once initialized (partial unique index). Parent and child share a task, and parent links are immutable and acyclic. Candidate origin is unique per parent/message/candidate. The provider/session/locator binding is unique. A node has at most one active run. Foreign keys are enforced and request keys are unique.
4. JSON columns are **bounded, validated (Pydantic) and versioned**.
5. **Transactions are short. Never hold a database transaction during a model call.**
6. Run states: `queued → running → completed | failed | cancelled | interrupted`.

## Rationale

- Single user, single process: SQLite needs no server, and backups are a file copy.
- The run ledger allows reconciliation after a crash (unfinished runs → `interrupted`).

## Consequences

- Upgrades back up the DB before migrating.
- Concurrency is low (one active run per node, global cap of about 2). SQLite write contention is not expected to matter. Revisit only if measured.
