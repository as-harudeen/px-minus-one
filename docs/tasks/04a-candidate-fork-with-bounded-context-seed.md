# Task 04a — Candidate Fork with a Bounded Context Seed

> Status: not started
> Milestone: 04 · Forking and context isolation
> Gate: Real SDK and history (depends on: independent sessions, isolation, stable turn anchors)

## Overview

Turn a validated candidate under a root answer into a real child node. The child is a new exploration node linked to its parent, its source answer and its source candidate, and it runs in a **fresh provider session** started from a bounded context package (ADR 005). This is the first time a developer leaves the root conversation.

## Goal

Selecting a candidate such as *Identity Map* under the SQLAlchemy *Session* root opens a child conversation that knows the task, the parent claim and the evidence it needs, and nothing else. Selecting the same candidate again returns the same child.

## Scope

- `exploration.fork` for a candidate: validate that the parent node, source response and candidate exist, belong to the same task, and that the candidate came from a validated final result (ADR 003). Return `node_id` and `run_id` promptly. Generation runs asynchronously and streams as `run.event`s (ADR 002).
- Context package builder in `agent_runtime`: task objective, project/task ids, repository revision and dirty-state marker at fork time, the candidate's question and `context_seed`, the parent claim it came from, and the parent's evidence pointers. Version the package shape and store it as the node's `inherited_context` (product data, not transcript: ADR 004).
- The child's first run calls the adapter's `start` (never `resume` of the parent session) and binds the returned session id and locator to the child as soon as they are available.
- Stable links: `parent_node_id`, source response anchor and source candidate id are written once and never change (ADR 006).
- Duplicate-open prevention: the unique candidate origin per parent/response/candidate means a repeated selection returns the existing child and starts no new run. A concurrent double-click resolves to one child (unique constraint plus request key).
- Desktop: candidate chips under a validated answer open the child. Chips under a provisional or invalid answer are not actionable.

## Out of scope

- Custom forks and forks from a child (04b). Tree view and sibling navigation (04c).
- A summarization model call to build the seed. Native full-prefix provider fork (deferred, ADR 005).
- Corrections, linked findings and explicit finding imports (see Risks).

## Dependencies

- Milestone 03: root node, validated `ExplorationResult`, stable candidate ids, run ledger and streaming.
- 00b: independent sessions, nested isolation and stable anchors proven, or an agreed fallback.
- ADRs 003, 004, 005, 006, 007.

## Deliverables

- The candidate fork path end to end: RPC method, application service, context package builder, persistence and desktop chip action.
- Tests against migrated SQLite and a driveable fake provider.

## Acceptance criteria

- Test: the context package for a candidate fork contains the task objective, revision, parent claim, candidate question and seed, and evidence pointers, and contains no parent transcript turns. Assert on the arguments the fake provider's `start` actually received.
- Test: a fork calls `start` exactly once and never calls `resume` with the parent's session.
- Test: selecting the same candidate twice, including two concurrent requests, yields one child and one run.
- Test: a fork from an unvalidated result, a foreign-task parent or an unknown candidate is rejected with a stable error code, and no node is created.
- Test: no DB transaction is open while the fake provider blocks during the child's first run.
- Demo: in the desktop app, open *Identity Map* from the *Session* root and see a streamed, grounded child answer.

## Risks & decisions

- If 00b shows the SDK cannot keep sessions isolated (shared memory, settings or project files leaking in), stop. Disabling those sources is a security setting (ADR 007) and needs the developer's approval and possibly an ADR.
- The exact package fields are an open choice: how much of the parent claim to include, and whether to cap it by size. Propose a bounded shape and get approval before persisting it, because it is a versioned JSON column.
- ADR 005 lists corrections and imported findings in the package. V1 Milestone 04 does not build them. Confirm with the developer that the field stays empty until a later milestone.

## Progress

—
