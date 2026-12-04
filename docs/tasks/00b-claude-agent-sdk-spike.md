# Task 00b — Claude Agent SDK Spike

> Status: not started
> Milestone: 00 · Technical feasibility
> Phase: 0 · Integration spike
> Gate: Real SDK and history (`docs/validation-gates.md`); first evidence toward Security (deepened in 00f)

## Overview

The adapter contract (ADR 003), provider-owned transcripts (ADR 004) and fork isolation (ADR 005) all rest on assumptions about how the Claude Agent SDK really behaves in WSL. This spike runs the SDK against a real repository and records what actually happens.

## Goal

Prove that the Claude Agent SDK can back the PX adapter contract (ADR 003) with the persistence model of ADR 004 and the isolation of ADR 005. Measure, don't assume.

## Scope

Run a script in WSL against a real small repository (the representative repository from 00e):

1. **Pin** an SDK version and record how authentication works in WSL (no API key in code or logs).
2. `start` with a context package and question, and get a **structured `ExplorationResult`**. Record how structured output is requested and how failures look.
3. Capture the session id as early as possible, then `resume` it with a follow-up.
4. Read **history** back from the SDK's own storage. Can each assistant turn be anchored stably? Does the displayed content match what was streamed (exact display recovery)?
5. Force or simulate **compaction** and recheck the anchors.
6. **Isolation:** start sibling sessions A and B from the same parent, plant a unique fact in A, and confirm B never sees it. Check the effect of provider memory/settings, and disable what's unwanted.
7. **Read-only tool config:** restrict tools and confirm that write/shell attempts are denied in the effective configuration.
8. Record **latency and token cost** per turn.
9. Note where the transcript lives on disk and what a session locator needs (env, cwd, profile).

## Out of scope

- The production adapter, run ledger or any persistence (Milestones 03–05).
- Adversarial repository content, path containment and settings-source leakage (00f).
- UI and IPC.

## Dependencies

- 00e for the representative repository (any small real repository is enough to start items 1–3).
- A WSL Ubuntu environment with Python 3.13, `uv` and a Claude account that can authenticate there.
- ADRs 003, 004, 005 and 007.

## Deliverables

- A throwaway spike script and the pinned SDK version.
- A recorded result per numbered item in this file, and the gate updated through `/validation-gate`.
- ADR updates or a fallback decision for every mismatch.

## Acceptance criteria

- Each numbered item has a recorded result (what ran, output, verdict) in this file and in `docs/validation-gates.md`.
- Any mismatch with ADR 003/004/005 results in an ADR update or a fallback decision.
- Items that could not be run (for example, compaction could not be forced) are recorded as PARTIAL with what is missing, not as passed.

## Risks & decisions

- Compaction may be hard to trigger deliberately. Simulating it is weaker evidence; record which was done.
- Structured output may change what the transcript stores, breaking exact display recovery. **Fallback** (ADR 004): change the result contract or add minimal archival storage, as an explicit ADR-backed exception.
- Authentication in WSL may need an interactive login. Record the steps Milestone 07 must guide users through.
- SDK versions move quickly. Pin one and record what would force an upgrade.
- Real model calls cost money. Keep the run count small and record the spend (item 8).

## Progress

—
