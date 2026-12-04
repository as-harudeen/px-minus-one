# Task 06d — Stale Evidence Detection and Clear Errors

> Status: not started
> Milestone: 06 · Reliability, security and recovery
> Gate: Security (honest verification part). Real SDK and history (missing-session behaviour)

## Overview

Show the developer when an answer's evidence no longer matches the repository, and replace generic failures with specific, actionable errors for authentication, runtime and missing-session problems.

## Goal

PX never presents stale, unverifiable or invented evidence as current, never claims runtime verification that did not happen, and every expected failure tells the user what went wrong and what they can do.

## Scope

- **Evidence freshness:** when a node is opened, compare each evidence ref's recorded repository state (commit SHA, dirty flag, optional file hash) with the current Git state in `repository`. Classify each ref as *current*, *changed*, *missing* or *unverifiable* without a model call.
- **Dirty-tree honesty:** a dirty flag is not a snapshot. Evidence observed on a dirty tree is at best *unverifiable* unless its file hash still matches.
- **Verification labels:** results that claim *verified at runtime* are downgraded and flagged, because V1 runs no experiments (ADR 007). The general / observed / verified distinction survives into the UI.
- **Error taxonomy:** stable JSON-RPC error codes and UI states for: provider not authenticated, provider runtime/CLI missing or the wrong version, provider unreachable or rate-limited, session not found or the transcript missing (shown as *unavailable*, ADR 004), repository path missing or moved, and restriction verification failed (task 06a).
- **Messages:** each error names the failing input and a next step. No stack traces, internal paths or credentials in the message.

## Out of scope

- Re-running the agent to refresh stale evidence automatically. Asking again is a new explicit follow-up.
- Reconstructing missing history (ADR 004).
- Install-time runtime detection and authentication guidance (Milestone 07).

## Dependencies

- Milestone 03 (evidence refs with repository state) and Milestone 05 (missing-history state).
- Task 06a (the restriction-failure error).
- ADR 004, ADR 007, ADR 002 (error mapping).

## Deliverables

- Evidence freshness classification in `repository`/`exploration`, with stale markers in the conversation view.
- An error code catalogue in `transport`, with Pydantic error payloads.
- Fixture repositories with scripted Git histories (commit, amend, delete, rename, uncommitted edit).

## Acceptance criteria

- For each scripted Git change, the affected evidence ref gets the expected classification and unaffected refs stay *current* (tests on real Git fixtures).
- Opening a node with stale evidence makes no provider call. The fake provider's call log is empty (test).
- A fake result claiming runtime verification is shown flagged, not as verified (test).
- With the provider logged out, a missing CLI or a deleted session file, the user sees the specific error, and the node and its metadata are intact. These are tests with the fake adapter plus a manual check against the real SDK in WSL, recorded here.
- No error payload contains a credential, token or absolute home path (test with a planted marker).

## Risks & decisions

- How the SDK reports authentication and missing-session failures is unknown until task 00b. The adapter must map them, and unmapped errors become a generic *provider error* that keeps the raw detail in stderr only.
- **Needs approval:** whether to hash evidence files by default (more accurate, slower on large repositories).
- Renames are reported as *missing*. Rename tracking is not attempted.

## Progress

—
