# Task 05a — Reopen Nodes from Provider History

> Status: not started
> Milestone: 05 · Conversation continuity
> Gate: Real SDK and history (depends on: exact display recovery, stable turn anchors)

## Overview

After PX restarts, opening any node shows its original conversation exactly as it was answered, with its candidates, evidence and origin, and **without calling the model**. Content comes from the provider's own transcript through the adapter, and PX joins its metadata onto it (ADR 004).

## Goal

The whole exploration tree, and every conversation in it, is available after a restart from provider history plus PX metadata alone. Missing or incomplete history is shown as such, never regenerated.

## Scope

- `exploration.history` for a node, paginated: call the adapter's `history` with the node's session reference (session id plus locator), normalize the visible user and assistant turns, and join `response_metadata` (candidates, evidence references, uncertainties, repository state) on verified turn anchors.
- Return a per-node history state: `available`, `incomplete` (some turns or metadata joins could not be matched) or `unavailable` (no transcript at the locator). Each state is data for the UI, not an exception (writing_backend.md).
- A response whose anchor does not match any transcript turn keeps its metadata but shows as unmatched. Do not guess a join.
- On startup, the tree, breadcrumbs, origin labels and "already opened" candidate state load from SQLite as in 04c, independently of transcript availability.
- Evidence references show their recorded revision and are flagged stale when the repository has moved on, where Milestone 03 already provides that check.
- Desktop: reopening a node renders the recovered turns with their candidate chips and evidence. Incomplete and unavailable states show a clear banner with what is missing and the recovery options (05c).
- Lazy loading: history is fetched when a node is opened, not for the whole tree at startup.

## Out of scope

- Resuming a session with a new question (05b). Compaction and damaged-transcript cases (05c). Backup and restore (05d).
- Any `messages` table or copy of assistant answers in SQLite (ADR 004).
- Regenerating or summarizing missing turns with the model.

## Dependencies

- Milestone 04 (tree, links, response metadata on child nodes).
- 00b results on history retrieval, anchor stability and exact display recovery.
- ADRs 003, 004, 006.

## Deliverables

- History loading, normalization and metadata join in `agent_runtime` and `exploration`, the adapter's `history` and `session_info` implemented against the SDK, and the reopen view in the desktop.

## Acceptance criteria

- Test (fake provider with a recorded call log): opening a node after a simulated restart calls `history` and never `start` or `resume`.
- Test: metadata joins to the right turns by anchor, and a metadata row with an unknown anchor yields `incomplete` with that row reported as unmatched.
- Test: a node whose session is missing at its locator yields `unavailable`, and its node, links and metadata remain intact.
- Demo with the real SDK: build Session → Identity Map and Transactions → one grandchild, close PX, reopen, and open each node. The answers match what was shown before closing (compare against notes or screenshots taken before closing). The run ledger shows no new runs.

## Risks & decisions

- If 00b shows that structured output is not recoverable for display from the transcript, the fallback is to change the result contract or store only the missing canonical display payload. Either needs an ADR and the developer's approval first (ADR 004). Do not add storage silently.
- Locator mismatches (different working directory or profile) look like missing history. Report the locator that was tried so the cause is diagnosable.

## Progress

—
