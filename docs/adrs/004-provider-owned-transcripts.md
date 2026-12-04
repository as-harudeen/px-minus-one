# 004 — Provider-Owned Transcripts, PX-Owned Hierarchy

**Date:** 2026-12-04
**Status:** Accepted, conditional on the Real SDK and history gate.

## Context

The SDK already persists user/assistant turns and tool history. Keeping a second copy in PX would duplicate data and drift.

## Decision

1. **No `messages` table.** The SDK manages turns and tool history.
2. PX loads history **lazily through the adapter**, normalizes visible turns and joins interactive metadata (`response_metadata`) using **verified turn anchors**.
3. A candidate's context seed and the initial question are **product data**, not a duplicate transcript. Raw tool calls and full assistant answers are not stored by default.
4. The **session locator** includes the execution environment, the original working directory and the storage/profile identity. Never infer it from a (possibly renamed) project.
5. **Never reconstruct missing history by asking the model again.** Missing history shows as *unavailable*. PX nodes are preserved and explicit recovery is offered.

## Rationale

- One source of truth for conversation content.
- PX owns what the provider cannot: the hierarchy, candidate identity, evidence and run state.

## Consequences

- Transcript backup/restore must be configured and tested. If the SDK's default storage is insufficient, evaluate its `SessionStore` capability.
- If structured output or compaction prevents exact display recovery, use supported transcript storage, or store **only** the missing canonical display payload as an explicit, documented exception (new ADR).
