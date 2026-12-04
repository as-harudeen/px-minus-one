# Task 08b — Comparative Learning Sessions

> Status: not started
> Milestone: 08 · Product validation and V1 release
> Gate: Product value (`docs/validation-gates.md`)

## Overview

Run the end-to-end learning sessions defined in task 08a, using the installed PX build and comparable ordinary Claude Code sessions on real development repositories, and record the results.

## Goal

Produce the evidence the release decision rests on: what PX did better, worse or the same as ordinary chat, and whether the developer's unaided understanding actually changed.

## Scope

- Run every planned task pair under both conditions, following the protocol exactly. Record any deviations and why they happened.
- **PX sessions:** go from root explanation to forks at several depths, return to parents, resume after a restart, and verify the evidence references against the source.
- **Isolation probes:** plant an identifiable fact in one branch and confirm that a sibling and a fresh fork do not know it. Use the Milestone 04 method, now on the installed build.
- **Observations captured:**
  - correctness findings, with the source location that confirms or refutes each claim;
  - evidence that resolved, went stale or failed to resolve;
  - repeated context;
  - time to a first useful answer;
  - provider usage per session;
  - a friction log with timestamps.
- Run the unaided understanding checks after each session, before looking at PX or the chat again.
- Classify every claim the agents made as general behaviour, observed source or verified runtime behaviour, and note any claim of verification that did not happen. That is a release-relevant defect for PX.

## Out of scope

- Changing PX during the sessions. Friction is logged here and fixed in task 08c, so that conditions stay comparable.
- Competence scores, dashboards or new telemetry.

## Dependencies

- Task 08a (approved protocol); Milestone 07 (installed build passing task 07e).
- ADR 005 (isolation as a behavioural guarantee), ADR 007 (read-only; the ordinary Claude Code condition must also be run read-only).

## Deliverables

- One record per session, following the 08a template.
- A comparison summary per dimension that cites the session records and keeps observation separate from interpretation.
- A triaged friction and defect list for task 08c.

## Acceptance criteria

- Every planned pair has records for both conditions, or a written reason it was not run.
- Each correctness judgement cites the source it was checked against. Claims that could not be checked are marked unverified, not counted as correct.
- Provider usage and latency figures come from recorded data, not estimates.
- The summary states plainly where ordinary chat was equal or better.

## Risks & decisions

- **Repository confidentiality:** sessions send repository context to the provider. Use only repositories the developer is allowed to share with Claude.
- **Cost:** the comparison doubles provider usage. The developer sets a budget before starting.
- If a session exposes a security or data-integrity defect (writes, leaks, invented verification), stop, write an incident note and fix it with a reproducing test before continuing. Do not just log it as friction.

## Progress

—
