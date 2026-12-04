# Task 08d — V1 Release Decision Checkpoint

> Status: not started
> Milestone: 08 · Product validation and V1 release
> Gate: Product value and Distribution and UI (`docs/validation-gates.md`). Checkpoint "After 08 · V1 release".

## Overview

The roadmap's final decision checkpoint: **is the packaged experience reliable and demonstrably useful?** Weigh the evidence from Milestones 04–08 and record the decision.

## Goal

A release decision that the developer can defend from recorded evidence, including the decision not to release, or to change course on the central hypothesis.

## Scope

- **The final understanding demonstration:** without relying entirely on the agent, the developer:
  - explains the architecture of an evaluated feature;
  - defends its major decisions, with alternatives and trade-offs;
  - diagnoses a meaningful behaviour.
  The prompts were fixed in task 08a. Record what was done unaided, what needed the source code and what needed the agent.
- **Assess the result against the task 08a thresholds**, set side by side:
  - the comparison with ordinary chat (task 08b);
  - the Milestone 04 formative results;
  - the reliability evidence (Milestone 06 suite, task 07e journey, upgrade/rollback runs).
- **Decide one of:** release V1; release with listed limitations; do not release yet (name the blockers); or revisit the hypothesis. Revisiting is triggered when branching does not beat ordinary chat by enough to justify its navigation and context-management cost.
- **Update the gates:** set Product value and Distribution and UI to PASS, PARTIAL or FAIL, with what was run, when, and the result.
- **Record the decision** as an ADR. It is a project-wide decision. Add the matching index line in `ARCHITECTURE.md`.

## Out of scope

- Publishing, marketing or team rollout.
- Planning post-V1 features. At most, list the candidate next questions the evidence raised, and leave them as deferred records.

## Dependencies

- Tasks 08a–08c; task 07e (Distribution and UI evidence); Milestone 04 comparison results; Milestone 06 security evidence.
- All earlier validation gates resolved (PASS, or an accepted fallback via ADR).

## Deliverables

- The release decision ADR, citing the evidence records.
- Updated validation gates.
- A tagged release candidate, if the decision is to release. Tagging and commits only with the developer's approval.

## Acceptance criteria

- The ADR distinguishes what was observed, what was measured and what is still an assumption. It claims no improvement over ordinary chat that the 08b records do not support.
- The understanding demonstration is recorded honestly. Points where the developer relied on the agent are stated, not omitted.
- The validation gates show a dated status for Product value and Distribution and UI, and no gate is marked PASS without run evidence.

## Risks & decisions

- **This whole task is a developer decision.** The agent prepares the evidence summary and a recommendation. It does not decide.
- Reading is not mastery. A smooth session in PX is not proof of understanding; only the unaided checks count toward it.
- A negative or mixed result is a valid outcome of V1, which exists to test the hypothesis. Record it as plainly as a positive one.

## Progress

—
