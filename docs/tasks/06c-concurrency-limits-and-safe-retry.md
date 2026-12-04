# Task 06c — Concurrency, Resource Limits and Safe Retry

> Status: not started
> Milestone: 06 · Reliability, security and recovery
> Gate: none directly. Depends on the Real SDK and history gate for reconciliation

## Overview

Enforce the concurrency and resource limits the architecture proposes, make every mutating request idempotent through its request key, and add an explicit, reconciled retry for turns that ended ambiguously.

## Goal

Concurrent or repeated requests cannot create duplicate nodes, runs or provider turns. Limits fail explicitly instead of growing without bound. An uncertain turn is never duplicated.

## Scope

- **Run limits:** at most one active run per node (enforced in the database, not only in memory) and a global cap on concurrent runs (proposed two). A request over the cap is queued or refused with a clear error, never dropped silently.
- **Idempotency:** `exploration.fork`/`send` with a repeated `request_key` return the original `node_id`/`run_id` and start no new run. Duplicate candidate selection reuses the existing child.
- **Transport limits:** frame cap (proposed 4 MiB), bounded outbound queue, request timeouts and text-delta coalescing that never drops terminal events.
- **Per-run limits:** a per-run wall-clock timeout and a maximum number of agent turns/tool calls, recorded in `usage` and surfaced when hit.
- **No transaction across a model call:** a fake provider that blocks indefinitely must leave no open SQLite transaction, and other requests must still commit meanwhile.
- **Explicit retry after reconciliation:** retry is offered only for runs task 06b classified *not sent*. For *unknown*, the user first sees what the provider history shows, then chooses. Every retry uses a new request key and a new run row, linked to the run it replaces.

## Out of scope

- Raising concurrency or adding a job queue framework (ADR 008).
- Cost dashboards or usage analytics.
- Automatic retry of any kind.

## Dependencies

- Task 06b (interrupted-run classification).
- Milestones 03–05 (runs, forks, resume).
- ADR 006 (invariants, short transactions), ADR 002 (limits, timeouts), ADR 009 §5 (no automatic resend).

## Deliverables

- Database-level constraints and service checks for the run and request-key invariants, with migrations.
- Configured limits with documented defaults (in the backend configuration, not in code constants scattered across modules).
- The retry flow in the UI, showing the reconciliation result.
- Concurrency tests that use real SQLite through Alembic migrations.

## Acceptance criteria

- Two concurrent `send` calls on one node give one run and one clear refusal (test).
- Replaying a `fork` with the same request key returns the same ids, and the fake provider's call log shows one `start` (test).
- A third concurrent run over the cap is refused or queued as designed, and the queued run starts when a slot frees (test).
- An oversized frame and a request timeout each produce an error reply, and the backend keeps serving (test).
- While a fake provider blocks, a parallel `tasks.update` commits within its timeout (test).
- Retrying an *unknown* turn without first viewing the reconciled history is not possible from the UI (demo step).

## Risks & decisions

- **Needs approval:** the default global cap, the per-run timeout and the turn/tool-call limits. The architecture only proposes the cap. Measure latency in task 00b first.
- **Needs approval:** whether over-cap requests queue or are refused. Queueing adds a `queued` state the UI must show.
- If the SDK exposes no reliable turn limit, enforce the limit in the adapter by counting events and cancelling.

## Progress

—
