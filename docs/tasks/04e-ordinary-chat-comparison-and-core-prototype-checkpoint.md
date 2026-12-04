# Task 04e — Ordinary Chat Comparison and Core Prototype Checkpoint

> Status: not started
> Milestone: 04 · Forking and context isolation
> Gate: Product value (produces formative evidence only; does not pass the gate)

## Overview

Before investing in continuity, hardening and distribution, check whether branching actually helps. Run a small, honest comparison between PX branching and an ordinary Claude Code chat on the same real learning task, then make the roadmap's **"After 04 · Core prototype"** decision: does branching improve the learning experience enough to continue?

## Goal

A recorded, developer-approved go / adjust / stop decision backed by real sessions, not by impressions or by the existence of the feature.

## Scope

- Pick two or three comparable learning questions from a real repository the developer works on (one can be the SQLAlchemy *Session* example). Use a different question, or a different area of the codebase, for each arm, so knowledge from the first arm does not inflate the second.
- Arm A: PX root plus forks. Arm B: an ordinary Claude Code chat, read-only, on the same repository.
- Observe and note per session: time to a useful answer, how often context had to be repeated, navigation friction, branch confusion, evidence quality, wrong or unsupported claims, and rough latency and token use where available.
- Afterwards, without the agent: can the developer explain the mechanism and point to the relevant code? Note it as self-assessment, not a score.
- List the friction worth fixing before Milestone 05, and anything that challenges the branching hypothesis.
- Decision: continue as planned, adjust (named changes), or stop or rethink. The developer makes the call.

## Out of scope

- The final release evaluation, competence scoring and analytics (Milestone 08, deferred scoring).
- Building instrumentation for the comparison. Notes and the run ledger's usage are enough.
- Usability fixes themselves (scheduled as follow-up work if the decision is "adjust").

## Dependencies

- 04a to 04d complete and demonstrable. The Milestone 03 root exploration is usable on a real repository.
- The Product value gate in `docs/validation-gates.md`.

## Deliverables

- A short comparison record in this file: setup, questions, observations per arm, limitations of the comparison.
- The checkpoint decision recorded as an ADR (it sets project direction), indexed in `ARCHITECTURE.md`.
- A Product value gate note marked PARTIAL (formative, Milestone 04) through the validation-gate skill.

## Acceptance criteria

- At least one full session in each arm was actually run and recorded. The record says what was not compared.
- The decision ADR names the evidence it rests on and is approved by the developer.
- The gate stays PENDING or PARTIAL. Nothing claims the hypothesis is validated.

## Risks & decisions

- One developer, few sessions and learning effects make this weak evidence. Say so plainly. It is a checkpoint, not proof.
- Reading an explanation is not mastery (roadmap risk "Unproven product hypothesis"). Weight the unaided explain step over how pleasant the session felt.
- If the decision is "stop" or "rethink", Milestones 05 to 08 are re-planned before more work starts.

## Progress

—
