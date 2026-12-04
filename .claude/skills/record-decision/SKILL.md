---
name: record-decision
description: Record an architectural or project-wide decision as an ADR in docs/adrs/ and index it in ARCHITECTURE.md, superseding older ADRs where needed. Use when the user says "record this decision", "write an ADR", or after a consequential choice is agreed (framework pick, transport fallback, schema exception, new dependency).
user-invocable: true
allowed-tools: Read, Grep, Glob, Write, Edit, AskUserQuestion
---

# record-decision

## 1. Confirm the decision exists

An ADR records a decision that was **made**, not one being explored. If the user hasn't agreed to it, summarize the options and ask. Don't write a `Proposed` ADR unless asked.

## 2. Check what it touches

- Read `ARCHITECTURE.md` and grep `docs/adrs/` for ADRs covering the same area.
- If this changes an accepted decision, the old ADR becomes `Superseded by NNN`. Never rewrite its body.
- If it relies on something unproven, name the gate in `docs/validation-gates.md`.
- If it pulls in scope listed in `docs/deferred/v1-scope-boundary.md`, the ADR must say why now.

## 3. Write the ADR

File: `docs/adrs/NNN-kebab-title.md`. Use the next free number and a title stated as the decision ("Forks Are New Provider Sessions…", not "Forking").

```
# NNN — <Decision as a sentence>

**Date:** <today>
**Status:** Accepted | Accepted, conditional on <gate> | Proposed

## Context
<the forces, briefly; what was observed, with evidence if a spike produced it>

## Decision
<numbered, concrete rules>

## Rationale
<why this over the alternatives considered; name the alternatives>

## Consequences
<what becomes easier or harder, what's now forbidden, follow-up work>
```

Keep it short. Don't claim results that weren't run.

## 4. Index it

Add one bold line and at most two sub-bullets to the right section of `ARCHITECTURE.md` (see `docs/guidelines/compressing_adrs.md`). Update or remove lines for superseded ADRs. If an `AGENTS.md` non-negotiable changed, update it too.

## 5. Report

List the files written or changed and the one-line summary. Don't commit.
