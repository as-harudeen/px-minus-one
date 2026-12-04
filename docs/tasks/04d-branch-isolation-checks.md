# Task 04d — Branch Isolation Checks with Planted Facts

> Status: not started
> Milestone: 04 · Forking and context isolation
> Gate: Real SDK and history (produces evidence for: nested isolation)

## Overview

Isolation is a behavioural guarantee (ADR 005), so it is tested rather than assumed. Plant identifiable facts in specific branches and check that they never reach unrelated branches, first deterministically against a fake provider, then against the real SDK.

## Goal

Show, with tests that can fail, that a branch's context package and provider calls exclude sibling and unrelated ancestor history, and record live evidence for the milestone acceptance: fork *Session* into *Identity Map* and *Transactions*, create deeper branches, and confirm unrelated sibling context is excluded.

## Scope

- Deterministic tests (fake provider at the `agent_adapter` port, migrated SQLite): plant a unique marker string in sibling A's question, follow-up and scripted answers. Assert the marker is absent from everything B's provider calls received (package, question, resume calls), and from B's deeper descendants.
- Ancestor check: a marker that appears only in a parent's follow-up turns, not in the claim or evidence a child was forked from, must not reach the child's package.
- Positive check: what the child is meant to inherit (parent claim, evidence pointers, revision) does reach it, so the test can't pass by sending nothing.
- Live check against the real SDK in WSL on the test repository: build Session → Identity Map and Transactions, then Identity Map → weak references. Plant a nonsense fact in Identity Map (for example a made-up codename) and ask Transactions and its descendants about it. Ask each branch to list what it knows about the conversation so far.
- Check provider-side leakage paths found in 00b: memory, project settings files, session reuse.

## Out of scope

- Adversarial repository content and full read-only enforcement tests (Milestone 06).
- Explicitly imported findings (not built in V1 Milestone 04).

## Dependencies

- 04a, 04b and 04c.
- 00b isolation results and its list of provider memory/settings sources.
- ADRs 005 and 007.

## Deliverables

- An isolation test suite in the backend test tree.
- A recorded live isolation run (what ran, prompts, observed replies, verdict) in this file and in `docs/validation-gates.md` through the validation-gate skill.

## Acceptance criteria

- The deterministic tests fail when a deliberately broken package builder includes sibling or parent transcript text. Demonstrate this once and note it in Progress.
- The live run shows no planted sibling fact in any unrelated branch. Record each reply verbatim enough to check. A branch that guesses or refuses is not a leak, but note it.
- Gate status is updated honestly: PASS only for what this run covered, PARTIAL otherwise.

## Risks & decisions

- A live model check is evidence for one run, not proof. Keep the deterministic tests as the regression guard and say so in the gate entry.
- If the live run shows leakage the package builder does not explain (provider memory, shared settings), treat it as a gate FAIL: stop forking work, record it with the validation-gate skill and agree a fix or fallback with the developer (ADR needed).
- Repository content is shared, intended common knowledge. A fact that both branches find in the repository is not a leak, so planted facts must not exist in the repository.

## Progress

—
