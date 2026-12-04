# Task 03b — Root Session and Streamed Explanation

> Status: not started
> Milestone: 03 · Root exploration
> Gate: depends on Real SDK and history (00b items 1–3, 8–9: pinned version, auth, structured start, early session id, cost, locator) and Native UI rendering (00a).

## Overview

Opening a task creates its root exploration node and starts one fresh provider session with a task-aware context package. The explanation streams into the conversation pane as rendered Markdown with code blocks. This is the first slice that touches the Claude Agent SDK, and it does so only behind the PX adapter port.

## Goal

From a task, the developer gets a streamed, readable explanation from a real read-only session, and PX durably records which node, run and provider session it belongs to.

## Scope

- Adapter port (ADR 003) with `start` and `session_info` implemented for the Claude Agent SDK; SDK messages normalized into PX `AgentEvent`s inside `agent_adapter`. `cancel` is a stub that returns "not supported" until Milestone 06.
- `exploration.open`: return the existing root if present; otherwise, in one short transaction, create the root node and a queued run (one root per task, unique request key). Commit, then call the provider. Never hold a transaction across the model call (ADR 006).
- Bind the provider session id and session locator (execution environment, original working directory, storage/profile identity) as soon as the SDK reports them.
- Versioned instruction file in `agent_runtime`, draft for 03c to finalize: teach progressively, ground claims, read-only, use only the context package. The context package carries the task title, objective, context and repository revision. The instruction version is recorded on the run.
- `run.event` notifications: started, progress, message.delta, completed, failed. Terminal events only after the metadata commit. Usage recorded on the run.
- On backend start, mark unfinished runs `interrupted`. Never resend automatically.
- Desktop: breadcrumb (project › task › root), conversation pane with incremental Markdown/code rendering, safe link handling and a running indicator.
- Investigation refuses to start unless the 03a readiness check passes.

## Out of scope

- Structured result validation, evidence, uncertainties and candidates (03c).
- Follow-up questions, forks and reopening history after restart (Milestones 04–05). Cancellation and crash hardening (Milestone 06).

## Dependencies

- 03a, Milestone 02, Milestone 01 transport.
- 00b, 00a outcomes. ADR 003, 004, 005 (root is a new session), 006, 008.

## Deliverables

- Adapter port, Claude SDK adapter (start, session_info), fake provider for tests.
- `exploration_nodes` and `agent_runs` migrations, `exploration.open`, run event streaming.
- First instruction file version; conversation pane in the desktop app.

## Acceptance criteria

- Test (fake provider): opening the same task twice, including concurrently, yields one root and one run.
- Test: while the fake provider is blocked mid-stream, no database transaction is open.
- Test: `completed` is emitted only after the run and session binding are committed; a simulated restart leaves the unfinished run `interrupted`.
- Demo against the real SDK: open a task, watch the explanation stream and render with code blocks, see the session id stored on the node.
- Reopening a task whose root exists starts no new run.

## Risks & decisions

- **Streaming with structured output:** if 00b shows that structured output arrives only at the end, stream progress events and render the explanation when the result completes. Record the choice.
- **Reopened root before Milestone 05:** with no messages table, a root opened after restart has no displayable answer until history loading exists. Recommendation: show the root with a "history arrives in Milestone 05" notice rather than re-asking the model (ADR 004). Needs developer agreement.
- The SDK must not appear in domain or application imports (ADR 008).

## Progress

—
