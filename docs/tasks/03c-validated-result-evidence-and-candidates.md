# Task 03c — Validated Result, Evidence and Candidates

> Status: not started
> Milestone: 03 · Root exploration
> Gate: depends on Real SDK and history (00b item 2: structured output and how it fails).

## Overview

Turn the root explanation into the `ExplorationResult` contract of ADR 003: explanation, project relevance, uncertainties, evidence and candidates. PX validates it, verifies evidence against the repository, records interactive metadata, and shows evidence, uncertainty and candidate topics in the UI. Invalid or incomplete output stays readable and never produces actionable candidates.

## Goal

The developer can see which statements are grounded in this repository and where, what is uncertain, and which deeper topics are worth exploring and why, with every candidate backed by a validated result.

## Scope

- Pydantic `ExplorationResult` with a `schema_version`, bounded field sizes and the `relevance` values `essential`, `supporting`, `deep internals`.
- Validation in `agent_runtime` after the run completes. On success, store a `response_metadata` row (candidates with stable PX ids, evidence refs, uncertainties, repository state, turn anchor as proven by 00b).
- Evidence verification through `repository`: path containment, file exists, line range within the file, commit SHA and dirty flag at observation time. Unverifiable references are kept and marked, never dropped silently.
- Claim grounding: the instruction file asks the agent to label general behaviour vs observed in this repository, and states that V1 never verifies at runtime. Finalize the instruction version together with the validator.
- Incomplete or invalid results: keep the readable text, mark the result invalid with the reason, make no candidates actionable, and offer the repair action agreed in Risks.
- Desktop: evidence list (path and line range, stale/unverified badges), an uncertainties panel, and candidate chips with title, relevance and reason. In Milestone 03 a chip shows its question; opening it as a fork is Milestone 04.

## Out of scope

- Creating child nodes from candidates (Milestone 04). Opening evidence in an editor or file viewer.
- Re-validating evidence when the repository changes later (stale detection is Milestone 06).

## Dependencies

- 03b, 03a (Git state, containment).
- ADR 003, ADR 004 (metadata joined on verified anchors), ADR 006 (versioned JSON columns), ADR 007 (evidence fields); `docs/guidelines/exploration_agent_instructions.md`.

## Deliverables

- Result model and validator, evidence verifier, `response_metadata` migration.
- Final first instruction version recorded on each run.
- Evidence, uncertainty and candidate display; invalid-result state with repair action.

## Acceptance criteria

- Test: a result citing a path outside the repository, a missing file and a line range past the end of the file produces three references marked unverified, with reasons.
- Test: malformed or truncated output produces no `response_metadata` candidates, the run is marked with the validation failure, and the readable text is still returned.
- Test: candidate ids are stable across reading the metadata twice.
- Demo against the real SDK: the root answer shows evidence, uncertainties and candidates with relevance labels.

## Risks & decisions

- **Facts vs assumptions in the schema (needs developer approval):** `ExplorationResult` has no per-claim label; only evidence and `uncertainties`. Options: rely on instruction-driven inline labels in the Markdown; or add a `claims[]` field with a grounding label (a schema change, so ADR 003 must be updated first). Recommendation: inline labels plus evidence and uncertainties for V1; revisit after 03d.
- **Repair action (needs developer approval):** "explicit repair" is undefined. Options: a user-triggered request in the same session to restate the answer in the schema (needs resume, Milestone 05 territory), or only show the readable text with "candidates unavailable". Recommendation: the second for Milestone 03.
- Evidence `kind` values are undefined. Propose a small set (for example definition, usage, configuration, test, documentation) and validate it.

## Progress

—
