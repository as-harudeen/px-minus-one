# 003 — Claude Agent SDK Behind a PX-Defined Adapter

**Date:** 2026-12-04
**Status:** Accepted, conditional on the Real SDK and history gate.

## Context

The concept requires an existing coding agent as an *investigation capability*, not as the owner of the product. The SDK's real behaviour (resume, history, structured output, compaction, cost) is unverified.

## Decision

1. Use the **Claude Agent SDK** for investigation and conversation continuity. **Only one provider in V1.**
2. PX defines the port, and the adapter implements it:

   ```
   start(context, question) -> AsyncIterator[AgentEvent]
   resume(session_ref, question) -> AsyncIterator[AgentEvent]
   history(session_ref, cursor, limit) -> HistoryPage
   session_info(session_ref) -> SessionInfo | None
   cancel(run_id) -> None
   ```

   A native fork may be added later. It is not required for V1.
3. Exploration-agent instructions are **versioned files**, not a second autonomous agent (see `docs/guidelines/exploration_agent_instructions.md`).
4. The agent returns a structured result:

   ```
   ExplorationResult {
     explanation, project_relevance, uncertainties[],
     evidence[{path, start_line, end_line, kind, description}],
     candidates[{title, question, reason, relevance, context_seed}]
   }
   ```

   `relevance` is one of `essential`, `supporting` or `deep internals`.
5. PX validates the result, assigns stable candidate ids and verifies evidence paths. **Partial streaming is provisional.** Only a validated final result makes candidates actionable. If validation fails, show the readable output and an explicit repair action. Never create invalid nodes.

## Rationale

- An adapter keeps Claude-specific message classes out of domain code and leaves room for another provider later.
- Structured candidates with a `context_seed` mean selecting a fork needs no extra summarization call.

## Consequences

- The PENDING gate must prove a pinned version, authentication, stable anchors after compaction, exact display recovery, nested isolation, and cost/latency.
- Usage and cost are recorded per run (`agent_runs.usage`).
