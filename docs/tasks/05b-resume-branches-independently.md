# Task 05b — Resume Any Branch Independently After Restart

> Status: not started
> Milestone: 05 · Conversation continuity
> Gate: Real SDK and history (depends on: resume; produces evidence for: isolation after resume)

## Overview

A reopened node is not read-only history. The developer can ask a follow-up in any branch after a restart, and PX resumes **that node's original provider session**, never a sibling's and never a new one.

## Goal

Every branch in a restored tree can continue independently, and resuming one branch leaves every other branch's history and metadata unchanged.

## Scope

- `exploration.send` on a reopened node: acquire the node's run lock, write a run ledger entry with a request key, release the transaction, check the session with `session_info`, then call `resume` with the node's own session reference. Finalize metadata in a new short transaction (ADR 006).
- Before resuming, check that the stored locator still matches the backend's environment, working directory and profile. On mismatch or missing session, fail with a clear, stable error and offer the 05c recovery options. Never silently start a fresh session in the node's place.
- Runs left unfinished by the previous process are already marked `interrupted` at startup (Milestone 01/03 ledger). Before a follow-up on such a node, reconcile its last anchor with the transcript. Never auto-resend an ambiguous turn.
- Forking from a reopened node works exactly as in 04a and 04b.
- Desktop: the follow-up box on a reopened node streams into that node's view only.

## Out of scope

- Crash-recovery hardening, cancellation escalation and concurrency limits beyond the existing defaults (Milestone 06).
- Native provider fork, or switching a node to a new session.

## Dependencies

- 05a (reopen and session reference handling).
- 00b resume results. Milestone 03 run ledger and `send`.
- ADRs 003, 004, 005, 006.

## Deliverables

- Resume-after-restart for any node, locator verification, and the missing-session error path.

## Acceptance criteria

- Test (fake provider): a follow-up on node B after a simulated restart calls `resume` with B's session reference, exactly once, and never touches A's.
- Test: a locator mismatch or missing session produces the stable error, creates no new session binding, and keeps the node intact.
- Test: a node with an `interrupted` run is not auto-resent. The follow-up requires an explicit new request.
- Demo with the real SDK: create the nested tree from 05a, close PX, reopen, ask a follow-up in Transactions and then in weak references. Each answer continues its own conversation, and the other branches' history is unchanged when reopened.
- Live isolation recheck: ask Transactions about the fact planted in Identity Map during 04d. Record the result with the validation-gate skill.

## Risks & decisions

- 00b may show that the SDK needs the original working directory or profile to resume. That makes the locator a hard requirement for renamed projects or moved repositories. If the developer wants moved repositories supported, that is a design decision to raise, not to work around.
- Resuming a long session may trigger compaction. Its effect on display and anchors is covered in 05c.

## Progress

—
