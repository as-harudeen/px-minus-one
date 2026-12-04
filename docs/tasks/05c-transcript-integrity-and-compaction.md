# Task 05c — Transcript Integrity, Missing History and Compaction

> Status: not started
> Milestone: 05 · Conversation continuity
> Gate: Real SDK and history (produces evidence for: stable anchors after compaction, exact display recovery)

## Overview

Provider transcripts can disappear, be truncated, or be compacted by the provider during long sessions. PX must detect each case, label it clearly, keep its own nodes intact, and offer only honest recovery. It never asks the model to recreate history (ADR 004).

## Goal

Every history failure has a defined, visible state and a tested behaviour. The behaviour after compaction is measured, and the fallback is triggered through an ADR if exact recovery fails.

## Scope

- Detection in history loading: transcript file or session missing, transcript unreadable or truncated, turns missing relative to the run ledger's completed runs, metadata anchors no longer found. Map each case to `unavailable` or `incomplete` with a reason code.
- Recovery actions offered for an unavailable or incomplete node: restore from backup (05d), keep the node as an archive of its PX metadata (title, origin, inherited context, candidates, evidence), or start a **new** child or sibling from the same inherited context, clearly labelled as a new conversation. No silent re-ask of old questions.
- Compaction: drive a real session until the provider compacts it, or use whatever mechanism 00b found to trigger it. Then check that pre-compaction turns still display, that anchors still join, and that the session still resumes.
- Record the compaction result with the validation-gate skill.
- If exact recovery fails, write the fallback ADR: either change the result contract, or store only the missing canonical display payload as an explicit exception. The developer chooses and approves before implementation.

## Out of scope

- Implementing the archival-storage fallback before its ADR is approved.
- Automatic repair or model-based reconstruction of turns.
- Backup and restore mechanics themselves (05d).

## Dependencies

- 05a and 05b.
- 00b compaction findings. ADRs 004 and 006.

## Deliverables

- Reason-coded history states, the recovery actions in the desktop, and a recorded compaction experiment.
- A fallback ADR, only if recovery fails.

## Acceptance criteria

- Tests with fixture transcripts or a fake provider: a deleted transcript gives `unavailable`; a truncated one gives `incomplete` with the missing turns identified against the run ledger; in both cases the node, links and metadata survive and no model call is made.
- Test: "start new conversation from this context" creates a new node with a new session and labels it as such, and leaves the original node's session binding unchanged.
- Live: a compaction run is recorded (SDK version, how compaction was triggered, what displayed, whether anchors joined, whether resume worked), with an honest gate status.
- Demo: delete one branch's transcript in a copy of the workspace, reopen PX, and see that branch clearly marked unavailable while its siblings load normally.

## Risks & decisions

- Compaction may be hard to trigger on purpose or expensive to reach. If it cannot be triggered, record the gate as PARTIAL with that limitation rather than assuming it works.
- A provider-side summary of compacted turns is not the original answer. Do not present it as the original.
- Choosing between the fallback options is a data-integrity decision and needs the developer's approval and an ADR.

## Progress

—
