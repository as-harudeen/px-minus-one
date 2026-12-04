---
name: validation-gate
description: Record evidence from a spike or test run against a V1 validation gate — update docs/validation-gates.md and the related task file, and trigger an ADR when a fallback applies. Use after running a Phase 0 spike or any check that proves or disproves an architecture assumption (WSL stdio, SDK history/anchors, isolation, security, frozen build, UI rendering).
user-invocable: true
allowed-tools: Bash, Read, Grep, Glob, Edit, AskUserQuestion
---

# validation-gate

The architecture is only as good as the assumptions it has proven. This skill keeps `docs/validation-gates.md` honest.

## Hard rule

**Only evidence that was actually run counts.** Docs, reasoning, "the SDK says it supports X" and an unrun script are not evidence. If you didn't see the output in this session (or the user didn't paste it), it isn't evidence. Say so and record nothing as PASS.

## Run

1. **Identify the gate** and its required evidence items from `docs/validation-gates.md`. Open the linked task file (`docs/tasks/00*-*.md`).
2. **Collect the evidence:** what was run (command or script, briefly), where (OS, distro, Python and SDK versions), when (date), and the observed result. Re-run cheap checks yourself if the user is unsure.
3. **Classify each required item:** PASS, FAIL, PARTIAL (what's missing) or NOT RUN.
4. **Update the gate row:**
   - Status is PASS only if every required item passed. Otherwise PARTIAL or FAIL.
   - Evidence/notes: versions, date, a one-line result per item, and a pointer to the task file for detail.
5. **Update the task file:** add results under *Progress*. Set Status to completed only if its acceptance criteria are met.
6. **Fallbacks:** if a FAIL hits a row in the *Fallbacks* table, or a result contradicts an accepted ADR, stop and propose the decision to the user. Once they agree, use `/record-decision`.
7. **Report:** the gate, the new status, what is still unproven, and the next check worth running.
