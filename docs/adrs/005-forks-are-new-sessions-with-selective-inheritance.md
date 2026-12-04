# 005 — Forks Are New Provider Sessions with Selective Inheritance

**Date:** 2026-12-04
**Status:** Accepted

## Context

The product promise is that a fork knows enough to answer correctly without inheriting irrelevant dialogue. A provider's native fork copies the full prefix, which does not match that policy.

## Decision

1. Each fork starts a **fresh provider session** with an explicit **context package** built at creation.
2. **Include:** project/task ids, repository revision or working-tree state, task objective, the selected parent claim or question, the definitions it needs, established assumptions, evidence pointers, applicable corrections and explicitly imported findings, and the user's depth preferences.
3. **Exclude:** sibling conversations, full ancestor transcripts, unrelated task history, raw logs, unverified speculation presented as fact, credentials, and provider memory.
4. A child **never mutates its parent**. A correction is proposed as a linked finding and promoted only by the user. Superseded claims are marked, never silently rewritten.
5. A branch keeps the **revision provenance** it was created against. Current behaviour requires fresh evidence, labelled as such. A dirty tree needs an explicit state marker.
6. Selecting a candidate that was already opened **reuses the existing child** (the candidate origin is unique per parent/message/candidate).

## Rationale

- Isolation is a behavioural guarantee and must be testable, so it cannot depend on hidden provider semantics.

## Consequences

- Isolation is tested with identifiable branch-specific facts (a fact planted in sibling A must not appear in B).
- Native full-prefix fork is deferred. Adopt it only if its inheritance semantics match this policy.
