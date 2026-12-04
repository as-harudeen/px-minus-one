# Task 04c — Exploration Tree Navigation

> Status: not started
> Milestone: 04 · Forking and context isolation
> Gate: Native UI rendering (depends on)

## Overview

Make the growing exploration tree navigable. The developer moves between a node, its parent, its children and its siblings, sees where they are through a breadcrumb, and never ends up with two views of the same node.

## Goal

A developer can find and switch between any opened node of a task in a few clicks, and always knows which conversational scope they are in.

## Scope

- `exploration.tree` returns the opened nodes of a task: id, parent, title, source (candidate or custom), status, and whether a run is active. Only opened nodes enter the tree; unselected candidates do not.
- Navigation from the current node to its parent, children and siblings. Breadcrumb from the root to the current node.
- Switching nodes in the current session reloads that node's own conversation view. Histories are never merged (architecture §04, "Return to parent").
- Under an answer, a candidate that is already open shows as "opened" and navigates to the existing child instead of forking again.
- Duplicate-open prevention in the desktop: selecting a node that is already shown focuses the existing view rather than opening a second one.
- Each node view shows its origin: the parent title and the claim, question or candidate it came from.

## Out of scope

- Reopening history after an application restart, and resuming after a restart (Milestone 05). In this task, switching relies on what the running session already has.
- Tree search, filtering, drag-and-drop, merges, cross-task links.
- Visual polish beyond what makes the scope clear.

## Dependencies

- 04a and 04b (nodes, links and fork paths).
- 00a: chosen UI framework. Milestone 01 shell and Milestone 02 task navigation.
- ADR 001, ADR 005.

## Deliverables

- The tree RPC, tree/breadcrumb UI and parent/child/sibling navigation.
- Origin labels and "already opened" candidate state.

## Acceptance criteria

- Test: `exploration.tree` returns exactly the opened nodes with correct parent links for a seeded tree of depth three, and excludes unselected candidates.
- Test: the candidate state for a response marks the already-opened candidate and links to its node id.
- Demo: with Session, Identity Map, Transactions and one grandchild opened, navigate root → child → sibling → grandchild → parent through the tree and breadcrumb. Each view shows only its own conversation and its origin label.
- Demo: selecting an opened candidate chip or an already visible node focuses the existing view and starts no run (check the run ledger).

## Risks & decisions

- The tree layout (side panel or within the conversation pane) is a UX choice for the developer. Start with the simplest one the chosen framework supports.
- While a child's run is streaming, navigating away must not cancel it. Confirm that background streams keep updating the run ledger and that the UI catches up through `runs.get` on return.

## Progress

—
