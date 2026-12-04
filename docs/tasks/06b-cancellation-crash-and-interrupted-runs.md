# Task 06b — Cancellation, Crash Recovery and Interrupted Runs

> Status: not started
> Milestone: 06 · Reliability, security and recovery
> Gate: Windows–WSL boundary (consumes it, and adds cancellation and parent-crash evidence for the full app). Real SDK and history (consumes the anchor stability result)

## Overview

Make every way a run can stop early predictable: a user cancel, a desktop exit, a backend crash, a parent (desktop) crash and a provider stream that ends partway through. The run ledger (`agent_runs`) is the record of what happened. Provider history is checked for what actually reached the session.

## Goal

After any early stop, the run has a correct terminal state, the node is usable again, a partial answer is never shown as complete, and no orphan agent process stays alive.

## Scope

- **Cooperative cancel with escalation:** `runs.cancel` requests a stop. The run becomes `cancelled` only once the stop is confirmed. If it is not confirmed within the timeout, escalate against the owned process tree only (ADR 009).
- **Desktop exit:** the shutdown request, cancelling active runs, closing stdin and waiting. EOF on stdin is treated the same way.
- **Backend crash/restart:** harden the startup marking introduced in Milestone 03 (03b): every `queued`/`running` run becomes `interrupted` in one short transaction before any new work is accepted, proven under injected crashes. The desktop restarts the backend and fetches the final state and history (ADR 002).
- **Parent crash:** the backend and its agent processes exit when the desktop disappears. There is no background agent work after the desktop closes.
- **Partial responses:** a stream that ends without a validated `ExplorationResult` gives `failed` or `interrupted`. Streamed text is shown as provisional. Its candidates are never actionable, and no nodes are created from it.
- **Reconciliation:** for an interrupted run, compare the ledger with the provider history (via the adapter) to classify the turn as *not sent*, *answered* or *unknown*. Show that classification. Do not resend automatically.
- **Terminal events after commit:** `completed`/`failed`/`cancelled`/`interrupted` are emitted only after the ledger commit.

## Out of scope

- Automatic retry of ambiguous turns (task 06c covers explicit retry).
- Transcript backup/restore (Milestone 05).
- Crash reporting or monitoring infrastructure.

## Dependencies

- Milestones 01 (supervision), 03 (runs) and 05 (history loading, missing-history state).
- Task 00c (owned-process cleanup in WSL) and task 00b (anchors and history).
- ADR 002, ADR 004, ADR 006, ADR 009.

## Deliverables

- A failure-injection harness: a driveable fake provider that can block, emit partial deltas, raise or hang, plus a way to kill the backend process during a run.
- Startup reconciliation in `agent_runtime`/`storage`, and the interrupted/unknown states shown in the UI.
- A manual crash checklist for the real Windows–WSL setup, with results recorded in this file.

## Acceptance criteria

- Cancelling a blocked fake run ends `cancelled`, and `cancelled` is emitted after the commit. A run that ignores cancel is escalated, and only owned processes are terminated (tests).
- Killing the backend during a run, then restarting, leaves the run `interrupted`, the node usable and the database passing an integrity check (test).
- A stream cut after partial deltas creates no nodes and no actionable candidates (test).
- An interrupted turn is not resent on restart. The fake provider's call log shows no second `resume` (test).
- On the real Windows–WSL setup, killing the desktop leaves no PX backend or agent process alive, and the WSL distro is not terminated. This is a manual demo with the process listing recorded.

## Risks & decisions

- Whether the SDK history can tell *answered* from *not sent* depends on the Real SDK and history gate. If it cannot, every interrupted turn is classified *unknown*.
- **Needs approval:** the cancel escalation timeout and the UI wording for *unknown*.
- Partial text is not persisted (ADR 004). After a crash, the only copy of a partial answer is whatever the provider stored.

## Progress

—
