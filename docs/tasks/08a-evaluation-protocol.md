# Task 08a — Release Evaluation Protocol

> Status: not started
> Milestone: 08 · Product validation and V1 release
> Gate: Product value (`docs/validation-gates.md`)

## Overview

Define how V1 will be evaluated before any release session runs. The protocol extends the formative comparison from Milestone 04 into a summative comparison: PX against ordinary Claude Code sessions on real development repositories.

## Goal

A written protocol, fixed in advance, that can actually show PX is *not* better than ordinary chat. The criteria are set before the results are seen.

## Scope

- **Start from the Milestone 04 results:** keep the measures that discriminated, drop the ones that did not, and carry forward the open questions they raised.
- **Repositories and tasks:** at least two real development repositories the developer works on, and several comparable learning tasks per repository. Each task names a feature, the questions to answer and a behaviour to diagnose.
- **Conditions:** PX (installed build from Milestone 07) vs ordinary Claude Code on the same model, with the same read-only stance and comparable prompts. Assign comparable but *different* features to each condition, so that learning in one condition does not carry over to the other.
- **Assessment dimensions:**
  - explanation correctness, checked against the source and, where safe, reproducible behaviour;
  - evidence quality (references resolve, line ranges are right, staleness is flagged);
  - context isolation, checked with identifiable branch-specific facts;
  - navigation across depths.
- **Observations:**
  - repeated context the developer had to retype;
  - latency to a first useful answer;
  - provider usage, taken from the run ledger and from Claude Code's own reporting;
  - interaction friction, kept as a dated log.
- **Understanding checks**, run unaided after each session: explain the feature's architecture, defend its major decisions, and diagnose a meaningful behaviour. The developer writes the prompts and the expected answers before the session. Each check is recorded as done unaided / done with help / not done, with notes. This is not a score.

## Out of scope

- Competence or mastery scoring, team studies, analytics pipelines or new instrumentation beyond the existing run ledger and manual notes (V1 scope boundary).
- Statistical claims. With one developer and a few sessions, the result is qualitative evidence.

## Dependencies

- Milestone 04 comparison results and their recorded method.
- Milestone 07 (the evaluation runs on the installed build, not a development build).
- `docs/context/product-concept.md` §08 (prototype acceptance and comparison measures).

## Deliverables

- The protocol document: repositories, task pairs, conditions, recording template and decision thresholds.
- Explicit **release thresholds**, agreed with the developer, for "demonstrably useful" and "reliable".

## Acceptance criteria

- The protocol is reviewed and approved by the developer before task 08b starts. Record the approval date in Progress.
- Every assessment dimension and observation maps to a concrete recording field and a source (run ledger, transcript, notes).
- The thresholds include at least one outcome that would mean "do not release as is".

## Risks & decisions

- **Self-evaluation bias:** the developer is builder, subject and judge at once. Mitigations: pre-written checks, fixed expected answers, and the source code as the arbiter. Optionally, a second developer runs one pair. That needs approval and must not turn into a team rollout.
- **Whose architecture?** The roadmap acceptance ("explain the architecture, defend major decisions") could mean the evaluated repositories or PX itself. This protocol assumes the evaluated repositories. Confirm with the developer.
- Reading an answer is not mastery. The checks must ask for prediction or diagnosis, not recall of the explanation just read.

## Progress

—
