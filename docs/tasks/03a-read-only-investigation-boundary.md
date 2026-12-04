# Task 03a — Read-Only Investigation Boundary

> Status: not started
> Milestone: 03 · Root exploration
> Gate: depends on Real SDK and history (00b, item 7: effective read-only tool configuration) and the read-only permission spike (00f). Produces PARTIAL evidence for Security; the full gate stays with Milestone 06.

## Overview

Before the agent reads a real repository, PX must enforce the minimum read-only boundary of ADR 007 and refuse to run when it cannot. This task builds the bounded repository access the agent is allowed to use, the provider permission configuration behind the adapter port, and a fail-closed readiness check the UI can show.

## Goal

The exploration agent can only read and search inside the registered repository, cannot run shell, edit, install, use network tools, external MCP or subagents, and PX blocks investigation with a stated reason if any of that cannot be verified.

## Scope

- `repository` module: canonical path containment (resolve symlinks, then check the result is under the project's repository root), sensitive-file exclusion (env files, keys, credential stores), size/count/depth limits on reads and searches, and redaction before content leaves the backend.
- `repository` Git state: commit SHA, dirty flag and observation time for the project's repository (used by evidence in 03c).
- `agent_adapter` permission configuration: deny-by-default tool policy, working directory set to the repository, provider settings and memory disabled where the SDK supports it, using the mechanism 00b proved effective.
- A readiness check run before any agent start that verifies the effective configuration (not just the requested one). If it fails, no run starts and the reason is returned.
- Desktop: an investigation-availability indicator on the task view showing "ready" or "blocked: <reason>".
- No API keys in RPC payloads, prompts, logs or SQLite. Authentication uses the provider's own login in the WSL environment.

## Out of scope

- Adversarial repository content tests, provider memory leakage tests and the full Security gate (Milestone 06).
- Starting sessions or streaming (03b). Runtime experiments of any kind (deferred).

## Dependencies

- Milestone 02 (registered projects with canonical paths).
- 00f's recommended minimum boundary (implement that recommendation here rather than re-deriving it); 00e's adversarial fixture repository can seed the tests.
- 00b results for SDK permission mechanisms and authentication. If 00b shows the SDK cannot enforce a restriction, this task needs the fallback chosen first (see Risks).
- ADR 003, ADR 007, ADR 008; `docs/guidelines/writing_backend.md`.

## Deliverables

- Bounded read/search functions and Git state in `repository`.
- Permission configuration and readiness check in `agent_adapter`, exposed to application services through the port as a capability, not SDK types.
- Availability indicator in the task view.
- Tests with fixture repositories containing a symlink pointing outside the root, an `.env` file and an oversized file.

## Acceptance criteria

- Test: reading through a symlink that escapes the repository is refused; reading the `.env` fixture is refused; the oversized file is truncated at the limit and marked truncated.
- Test: with a fake provider that reports an effective configuration missing a denial, the readiness check fails and no run is created.
- Real check, recorded with what ran: against the pinned SDK, a scripted attempt to write a file and to run a shell command is denied, and the repository tree is unchanged afterwards. Record the result as PARTIAL Security evidence with the `/validation-gate` skill.
- Demo: the task view shows "ready" for a valid repository, and "blocked" with a reason when the check is forced to fail.

## Risks & decisions

- **Built-in provider read tools vs PX-owned tools (needs developer approval):** restricting the SDK's own read/search tools with a permission callback is less code; exposing only PX's bounded tools (in-process, not an external MCP server) gives PX containment and redaction on every read. Recommendation: PX-owned tools if 00b shows in-process tools work; decide after 00b.
- If the effective configuration cannot be verified at all, investigation stays blocked. Do not ship on a system-prompt-only restriction (ADR 007).
- A read-only filesystem sandbox is the fallback if tool-level denial proves leaky; it needs its own ADR.

## Progress

—
