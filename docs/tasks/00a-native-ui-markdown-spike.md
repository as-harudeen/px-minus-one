# Task 00a — Native UI Markdown and Streaming Spike

> Status: not started
> Milestone: 00 · Technical feasibility
> Phase: 0 · Integration spike
> Gate: Native UI rendering (`docs/validation-gates.md`)

## Overview

ADR 001 settles on a native, non-browser desktop UI but leaves the framework open. The riskiest screen in the product is the conversation pane: streamed Markdown with code, read for long stretches. This spike builds that screen twice, once per candidate, to answer the question with evidence instead of preference.

## Goal

Choose between **WinUI 3** and **Avalonia** for the desktop UI by building the riskiest screen in each: a conversation pane that renders streamed Markdown with code blocks.

## Scope

- A throwaway window: a left list (fake projects/tasks), a right pane with a breadcrumb and a conversation.
- Feed it a scripted stream of `message.delta` chunks (no backend needed) and render incrementally.
- Markdown: headings, lists, tables, inline code, fenced code with syntax highlighting, links (safe handling, no auto-navigation).
- Selectable "candidate" chips under an answer that fire a click handler.

## Out of scope

- Real IPC, persistence, styling polish.
- Backend launch or supervision (00c), and any production UI code (Milestone 01).

## Dependencies

- ADR 001 (native UI, framework open).
- No other task. A Windows development machine with both toolchains is required.

## Deliverables

- Two throwaway prototypes rendering the same scripted content.
- A comparison recorded in this file: smoothness, code rendering, selection/copy, effort and libraries (with versions and licences).
- An ADR choosing the framework, plus an update to the Native UI rendering gate.

## Acceptance criteria

- Both frameworks were tried on the same content. Record smoothness while streaming about 20 KB, code rendering quality, text selection/copy, and the effort and libraries needed.
- One framework chosen and recorded as an ADR (supersede the open part of ADR 001).
- If neither meets the bar, record that and the fallback per ADR 001.
- Verified by running each prototype on Windows and observing it. Note the machine and build used. Impressions without a run are not evidence.

## Risks & decisions

- **Developer approval:** the framework choice itself is architectural and needs the developer's sign-off before the ADR is accepted.
- Markdown and syntax-highlighting libraries may be immature or unmaintained for one candidate. A missing renderer that must be hand-built counts against it.
- Packaging differences (for example WinUI 3 packaged vs unpackaged) affect Milestone 07. Note them, but don't decide distribution here.
- Whether spike code is kept in the repository or discarded is the developer's call. It must not become product code by accident.
- **Fallback:** if neither meets the learning UX, revisit the framework choice before expanding scope (ADR 001).

## Progress

—
