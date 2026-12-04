# Task 00g — Feasibility Review and Decisions

> Status: not started
> Milestone: 00 · Technical feasibility
> Gate: reviews all Milestone 00 gates (Native UI rendering, Windows–WSL boundary, Real SDK and history, Frozen build, Security partial)

## Overview

The roadmap's Milestone 00 deliverable includes "decisions on unresolved choices", and its acceptance requires that every critical assumption has evidence of feasibility or an agreed alternative before dependent work begins. Individual spikes record their own results. This short task checks that, taken together, they leave Milestone 01 onward unblocked.

## Goal

A recorded, developer-approved go/no-go for each dependent milestone, with every open architectural choice closed by an ADR or explicitly deferred.

## Scope

- Review each gate's status and evidence against what its dependent milestones assume: Milestone 01 (00a, 00c), Milestone 03 (00b, 00f), Milestones 04–05 (00b anchors, isolation, display recovery) and Milestone 07 (00d).
- Confirm that each choice left open by the baseline has an ADR: UI framework, transport confirmation or fallback, SDK pin and structured-output approach, transcript display recovery, packaging approach and the minimum read-only boundary.
- For any gate still PENDING, PARTIAL or FAIL: record the agreed alternative, or name which milestone is blocked until it is resolved.
- Update the Status section of `AGENTS.md` to reflect the outcome.

## Out of scope

- New spikes. A gap found here becomes a new 00-series task.
- Backend toolchain choices (linter, type checker, test runner), which are made in Milestone 01.

## Dependencies

- 00a, 00b, 00c, 00d, 00e and 00f, completed or explicitly parked.

## Deliverables

- A short decision summary in this task's Progress section: gate, status, decision, ADR and the milestones it unblocks.
- Any missing ADRs written through `/record-decision`, with superseded ADRs marked.

## Acceptance criteria

- Every Milestone 00 gate in `docs/validation-gates.md` shows evidence or a named alternative. Checked against the table, not from memory.
- The developer has approved the summary. Recorded with the date.

## Risks & decisions

- **Developer approval** is the purpose of this task. Nothing is closed without it.
- The temptation is to start Milestone 01 while gates are pending. Milestone 01 may start once 00a and 00c are resolved, even if 00b, 00d or 00f are still open, because it has no agent integration or packaging. Record that explicitly if it happens.

## Progress

—
