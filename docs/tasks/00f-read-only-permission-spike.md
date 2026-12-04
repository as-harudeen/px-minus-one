# Task 00f — Read-Only Permission Feasibility Spike

> Status: not started
> Milestone: 00 · Technical feasibility
> Gate: Security (`docs/validation-gates.md`), PARTIAL evidence only. The full gate is Milestone 06.

## Overview

Milestone 03 may not touch a real repository until a minimum read-only boundary is enforced (ADR 007, roadmap Milestone 03 dependency). 00b item 7 checks that restricted tools are denied in a plain setup. This spike goes further: it checks whether the restrictions hold against adversarial repository content, whether provider settings and memory leak in, and whether PX can detect a missing restriction and fail closed.

## Goal

Know which enforcement mechanisms actually work in WSL with the pinned SDK, and choose the minimum read-only boundary Milestone 03 will build.

## Scope

- **Effective denials:** attempt shell, file writes and edits, installs, network fetch, external MCP and subagents, and observe that each is refused at the permission layer, not only by the prompt. Force the attempts directly where the model won't try them.
- **Default deny:** confirm whether an unknown or newly added tool is refused by default.
- **Settings sources:** with the adversarial fixture as the working directory, record whether repository-level agent instructions or settings, user-level settings or memory are loaded, and how to disable each.
- **Backend read tool prototype:** a narrow PX-owned read/search tool with canonical path containment, rejecting `..`, absolute paths outside the root and symlink escapes, excluding sensitive files and enforcing size limits. Compare it with restricting the provider's built-in read tools.
- **Fail closed:** a startup check that verifies the restrictions are in effect, and what PX can observe when they are not.
- **Filesystem sandbox:** record whether a read-only sandbox is available and practical in WSL. Assess only, don't build.

## Out of scope

- Production repository module, redaction and evidence verification (Milestones 03 and 06).
- The full adversarial test suite and the Security gate PASS (Milestone 06).

## Dependencies

- 00b items 1 and 7 (pinned SDK, authentication, basic tool restriction).
- 00e adversarial fixture repository.
- ADR 007.

## Deliverables

- A result per scope item in this file. The Security gate updated as PARTIAL, naming what was covered and what remains for Milestone 06.
- A recommended minimum boundary for Milestone 03: which tools, which settings, which startup check.
- An ADR if the recommendation refines or changes how ADR 007 is enforced.

## Acceptance criteria

- Every denial claim names the attempt made and the observed refusal. A model that simply didn't try is recorded as "not exercised", never as "denied".
- The symlink-escape and sensitive-file cases from 00e are each shown to be refused by the prototype tool. Verified by running it.

## Risks & decisions

- **Developer approval:** the chosen boundary (PX-owned tools only, restricted built-ins, or both) is security-sensitive.
- The SDK may not expose enough to verify the effective configuration. Per ADR 007 that means failing closed, which could block Milestone 03. Escalate early.
- Permission behaviour can change between SDK versions. Tie results to the pinned version.

## Progress

—
