# Task 04b — Custom Forks and Recursive Branching

> Status: not started
> Milestone: 04 · Forking and context isolation
> Gate: Real SDK and history (depends on: stable turn anchors for source links)

## Overview

Let the developer branch on their own terms: highlight a claim in any answer or type their own question, and fork from it. Allow forking from any node at any depth, so a child such as *Identity Map* can fork further into *weak references*.

## Goal

The exploration tree can grow recursively from any answer, through candidates or custom questions. Every node keeps a stable link to the exact answer it came from and receives only a bounded context package.

## Scope

- Custom fork through `exploration.fork`: the parent node, the source response anchor, an optional selected claim (the highlighted text, bounded in length) and the developer's question. No candidate id.
- The context package for a custom fork is built **without a model call**: task objective, revision marker, the selected claim verbatim, the developer's question, and the evidence pointers attached to the source response. Same versioned shape as 04a.
- Recursive forks: candidate and custom forks work from any non-root node. The package for a grandchild carries the immediate parent's claim and evidence pointers, not the chain of ancestor transcripts.
- Invariants hold at every depth: same task, immutable and acyclic parent links, one active run per node (ADR 006).
- Idempotency: a retried custom fork with the same request key returns the same node. Two different custom forks with the same question are allowed and produce two nodes.
- Desktop: text selection in a rendered answer offers "Fork from this", and a question box opens a custom fork. Candidate chips work on child answers too.

## Out of scope

- Tree view and sibling navigation (04c).
- Model-generated summaries of a parent conversation as fork context.
- Importing findings from other branches, corrections and claim supersession.
- Merging branches (deferred, `docs/deferred/v1-scope-boundary.md`).

## Dependencies

- 04a (fork path, context package builder, links).
- 00b: response anchors are stable enough to serve as a source link. Milestone 00a: the chosen UI supports text selection in rendered Markdown.
- ADRs 005, 006.

## Deliverables

- Custom fork and recursive fork support in the backend and desktop.
- Invariant tests at depth three or more.

## Acceptance criteria

- Test: a custom fork's package contains the selected claim, question, revision marker and source evidence pointers, and no transcript turns from the parent or any ancestor.
- Test: a grandchild's package contains nothing from the grandparent's other children.
- Test: a parent link cannot be changed after creation, and a fork cannot link across tasks or create a cycle (rejected by the service and enforced by the schema where possible).
- Test: a retried custom fork with the same request key creates exactly one node and one run.
- Demo: Session → Identity Map → weak references, plus a custom question fork from the root, each streaming its own answer.

## Risks & decisions

- **Decision needed:** whether a custom fork with no highlighted claim may rely only on the question and the source response's evidence pointers. The alternative, a summarization call, adds cost and a second agent-like step, so it needs approval and probably an ADR.
- If 00b finds turn anchors unstable, a custom fork can only link to the parent node, not the exact answer. Record that as a fallback through the validation-gate skill before relying on it.
- Highlight-to-fork depends on the UI framework's selection API. If that is costly, ship the question box first and keep claim selection as a follow-up within this milestone.

## Progress

—
