# PX Minus One

> **Build with AI. Understand the system yourself.** Core principle: *delegate execution, not understanding.*

PX Minus One is a local-first, single-user desktop workspace. It organizes real repositories into **projects → tasks → exploration nodes** and lets a developer investigate an implementation through independent, persistent, forkable conversations with a read-only coding agent. A short explanation is the entry point; the developer forks into concepts or questions at their own depth, and each fork gets a bounded context package instead of the whole ancestor transcript.

V1 validates the **exploration experience** only. Autonomous coding, before/during/after reporting, approval workflows, knowledge graphs, vector DBs, team sharing and remote backends are deferred (see `docs/deferred/v1-scope-boundary.md`).

## Read first

1. `ARCHITECTURE.md`: one-line index of every decision. Read the matching ADR in `docs/adrs/` before changing behaviour it covers.
2. `docs/context/v1-architecture.md`: the V1 architecture baseline (04 Dec 2026).
3. `docs/context/product-concept.md`: concept v0.1, the long-term product direction. V1 builds only part of it; do not build concept features V1 defers.
4. `docs/validation-gates.md`: what is proven and what is still an assumption.

The `.docx` files at the root are the authored originals. The Markdown copies in `docs/context/` are what agents read. If they disagree, the `.docx` wins, so fix the Markdown.

> A good practice is to check whether a relevant `docs/guidelines/*.md` exists for the task you're working on.

## Status

**Pre-implementation.** No code exists yet. The next work is the Phase 0 integration spike (`docs/tasks/00*-*.md`). Many architecture choices are **conditional on validation gates**. Treat anything marked PENDING in `docs/validation-gates.md` as an unverified assumption, not a fact.

## Repository layout (planned)

Update this section when the directories actually exist.

```
backend/                 Python application core (package `px_backend`), uv project; runs in WSL
  src/px_backend/
    transport/           JSON-RPC framing, dispatch, validation, error mapping, ordered writes
    workspace/           projects, canonical repo paths, tasks
    exploration/         roots, child links, candidates, history assembly, navigation
    agent_runtime/       context seeds, versioned instructions, runs, cancellation, result validation
    agent_adapter/       Claude Agent SDK: start/resume/history/session lookup, permissions, usage
    repository/          bounded reads/searches, Git state, evidence verification
    storage/             SQLite repositories, transactions, Alembic migrations, run ledger
desktop/                 native Windows UI (framework not chosen: WinUI 3 vs Avalonia, see task 00a)
docs/
spikes/                  (exists) throwaway Milestone 00 spike code, one folder per task; never imported by product code; deleted after 00g
```

## Commands

Not set up yet. Planned toolchain: `uv` (lock/sync) for the backend, Python 3.13, asyncio, Pydantic, SQLAlchemy, Alembic, SQLite. When you add the first real command (test, lint, run), write it here. Record linter/type-checker choices as an ADR.

## V1 non-negotiables

These come from the accepted ADRs. Breaking one needs a new ADR first.

- **Dependency direction:** desktop → transport → application services → domain/storage/provider ports. Domain code never imports UI, RPC handlers or Claude SDK message classes. No microservices, CQRS, Redis or agent-orchestration frameworks. (ADR 008)
- **stdout is the protocol.** One JSON-RPC object per LF-terminated UTF-8 line. Logs and diagnostics go to **stderr only**. A stray `print()` corrupts the stream. (ADR 002)
- **No messages table.** The SDK owns transcripts. PX stores hierarchy and interactive metadata only, and never reconstructs missing history by asking the model again. (ADR 004)
- **Never hold a DB transaction across a model call.** Keep transactions short and enforce foreign keys and unique request keys. (ADR 006)
- **A fork is a new provider session** with a bounded context seed. Never inherit sibling or full ancestor transcripts. (ADR 005)
- **Investigation is read-only and fails closed.** No shell, edits, installs, network tools, external MCP or subagents for the exploration agent. Repo files and model output are untrusted. No API keys in IPC, prompts, logs or SQLite. (ADR 007)
- **Never claim verification that did not happen.** Separate general behaviour, observed source and verified runtime behaviour, in product output and in your own reports.

## Coding guidelines

1. **KISS:** favour the simplest correct solution.
2. **YAGNI:** don't add functionality or abstraction until it is required. This applies especially to deferred V1 scope.
3. **DRY / PRY:** avoid duplication, but repetition beats an abstraction that costs more to read.
4. **Explicit > implicit:** no clever tricks. Prefer named intermediate variables.
5. **Linear readability:** use early returns and shallow nesting, and keep the happy path obvious.
6. **Types at boundaries:** use Pydantic models for every RPC payload, agent result and bounded JSON column. Version the JSON shapes you persist.

> [!IMPORTANT]
> When presented with a bug or logical error, you **MUST** write a test that reproduces it before fixing it. See `docs/guidelines/good_tests.md`.

## Report like the product asks agents to report

This project exists because developers lose understanding when agents build for them. Work here the way PX wants its agents to work:

- **Before** a consequential change: state the plan, the simplest viable approach, why it was chosen, and the alternatives and risks. Name the concepts the developer may want to explore.
- **During:** surface deviations from the agreed plan and why they happened. Don't narrate routine edits.
- **After:** reconcile what actually shipped against the plan, how it was verified (only what was actually run), and the known limitations.
- Routine, reversible choices proceed. Architectural, security-sensitive, data-integrity or irreversible choices need the developer's approval first.

## Decision records

Every architectural or project-wide decision gets an ADR in `docs/adrs/NNN-kebab-title.md` with a title, date, status, context, decision, rationale and consequences. Then add a one-line entry to `ARCHITECTURE.md` (see `docs/guidelines/compressing_adrs.md`). If a decision is replaced, mark the old ADR `Superseded by NNN`. Never silently rewrite history.

## Deferred issues / technical debt

Document anything deferred in `docs/deferred/*.md` with a title, description, reason for deferral and relevant context.

## Validation gates

When a spike or test produces evidence for a gate, update `docs/validation-gates.md` (status, date, what was run, the result). A gate fallback that triggers (for example, stdio over WSL proves unreliable) needs an ADR. Use the `/validation-gate` skill.

## Task files

When working from a task file (`docs/tasks/*.md`):

- Update it with progress, implementation notes and completion status.
- Avoid file paths and code snippets that will go stale. Describe the implementation instead.

## Incidents

When something breaks in a way worth remembering, write `docs/incidents/YYYY-MM-DD-title.md` with the summary, impact, cause, fix and related links.

## Commits

> Do not commit without user approval.

- Use Conventional Commits, scoped by area: `feat(backend/exploration): …`, `fix(transport): …`, `docs(adr): …`. Avoid co-authors unless instructed.
- Group changes logically. See `docs/guidelines/git_gud.md`.
