# 010 — PX Sessions Never Compact; Nodes Cap Their Context and Fork Instead

**Date:** 2026-12-04
**Status:** Accepted, conditional on the Real SDK and history gate (cap threshold and compaction detection still to be proven)

## Context

ADR 004 loads history lazily through the SDK and joins PX metadata on stable turn anchors. Spike 00b (native Linux, `claude-agent-sdk==0.2.189`, CLI 2.1.332) tested whether anchors survive compaction:

- After `/compact` on a resumed session, `get_session_messages` returned only the compact summary chain, with **0 of the 14 pre-compaction anchors**. The raw transcript file still holds the old entries. The SDK documents that it intentionally does not follow the boundary's `logicalParentUuid`, because the summary "replaces earlier messages".
- Auto-compaction could not be forced cheaply: an undocumented 12k-token window override was not honoured. So the candidate off-switches (an undocumented `DISABLE_AUTO_COMPACT` environment variable and the `autoCompactEnabled: false` setting) are unproven. Proving them would mean filling a session close to its real context limit.

A compacted session therefore loses its earlier history through the supported API. ADR 004 left this case open, with a fallback.

## Decision

1. **PX never compacts a provider session.** It never sends `/compact` or any equivalent.
2. **Each node has a context cap**, set well below the provider's auto-compaction threshold. PX measures context size from each run's reported usage. When a node reaches the cap, it accepts no further turns and offers a fork, which is a new session with a bounded seed (ADR 005).
3. **Compaction is detected, not assumed absent.** If a `compact_boundary` system message appears in a run's stream, PX records it on the node and shows that node's pre-boundary history as *unavailable*, the state ADR 004 already defines. PX never regenerates it by asking the model.
4. **Off-switches are defence in depth only.** PX sets the known auto-compaction off-switches for its sessions. Correctness must not depend on them, because they are undocumented and unproven.

## Rationale

- Forking is already the product's way to go deeper, and a fork carries a bounded seed rather than a full transcript. Capping a node and offering a fork matches the product instead of working around the provider.
- **Rejected: reading the raw transcript across compaction boundaries.** The JSONL holds many undocumented internal entry types, and the SDK deliberately does not do this. PX would be parsing a private format that can change with any CLI release.
- **Rejected for now: storing each turn's display payload in PX.** It is an exception to "no messages table" (ADR 004). It stays the fallback if Decision 2 or 3 fails in practice.
- **Rejected: relying on the off-switches alone.** No run showed them working.

## Consequences

- ADR 004 stands. This ADR closes its open compaction case for V1 without a messages table.
- The adapter must surface `compact_boundary` events and per-run context usage as PX `AgentEvent`s. The cap is a configuration value, not a constant scattered through the code.
- **Still to prove (Real SDK and history gate):**
  - the provider's actual auto-compaction threshold for the chosen model, so the cap is set safely below it (Milestone 03 or 05)
  - that a `compact_boundary` in a normal run's stream is detected and marks the node correctly (Milestone 05c)
- Very long single-node conversations are deliberately unsupported. Users fork instead. If the cap proves too tight in practice (Milestone 08 evaluation), revisit with the display-payload fallback through a new ADR.
