# Task 03d — SQLAlchemy Session Acceptance and Instruction Evaluation

> Status: not started
> Milestone: 03 · Root exploration
> Gate: produces evidence toward Product value (formative only; the full gate is Milestone 08). Records SDK cost/latency observations alongside Real SDK and history.

## Overview

Prove Milestone 03 on a real repository and a real task, and evaluate the first instruction version the way `docs/guidelines/exploration_agent_instructions.md` requires before adopting it. No new features; fixes found here go into 03a–03c.

## Goal

For a task about SQLAlchemy Session in a real repository, PX explains Session's role in that repository, references relevant code, separates facts from assumptions, and offers Identity Map and Transactions as candidates, and we have a written record of what was run and how it went.

## Scope

- Choose a representative repository that uses SQLAlchemy Session (see Risks) and register it through the normal UI.
- Create the task through the UI with a manually written objective and context.
- Run the root exploration several times (at least three) on the same revision to see variation, not one lucky answer.
- Check each answer by hand against the source: are the evidence references correct, are repository claims actually observed, are general claims labelled as such, are uncertainties honest, are Identity Map and Transactions offered with sensible relevance and reasons.
- Run a small fixed question set (task phrasings, including one task where Session is barely used) and record grounding, evidence accuracy, candidate usefulness, latency and token cost per run.
- Adopt the instruction version as the first released version, or revise it and rerun.

## Out of scope

- Forks, follow-ups and restart continuity (Milestones 04–05). Comparison against ordinary chat (starts at Milestone 04).
- Adversarial repository content (Milestone 06).

## Dependencies

- 03a, 03b, 03c.
- Real SDK and history gate results from 00b (authentication and pinned version in the WSL environment).

## Deliverables

- A written evaluation in this file: repository and revision, task text, instruction version, each run's outcome, cost and latency, and the verdict per acceptance item.
- Any defects filed back as fixes in 03a–03c with a reproducing test first.

## Acceptance criteria

- Demo, recorded here: in at least three runs, the explanation describes Session's role in this repository and cites at least one evidence reference that a reviewer confirms points at real, relevant code.
- Facts observed in the repository and general SQLAlchemy behaviour are distinguishable in the displayed answer; assumptions appear as uncertainties.
- Identity Map and Transactions appear as candidates (or as clearly equivalent topics) with relevance and reason in the runs, and the record says how often.
- No file in the repository changed during the runs (tree checksum before and after).
- Only what was actually run is claimed. A failed item is recorded as failed, with the follow-up.

## Risks & decisions

- **Which repository (needs developer approval):** a real project of the developer's that uses SQLAlchemy is the most honest test; a small public example app is reproducible. Recommendation: one of each if time allows; at least the developer's own.
- Model variation can make "offers Identity Map / Transactions" intermittent. If it fails in most runs, revise the instructions rather than hard-coding topics.
- Cost per root run may be higher than expected. Record it; it informs the Milestone 04 checkpoint.

## Progress

—
