# PX Minus One: Architecture

A thin index of architectural decisions, with one point-form summary per ADR. The full context is in `docs/adrs/*.md`. Read the ADR before changing behaviour it covers. The complete baseline is `docs/context/v1-architecture.md`.

## Shape

- **Local-first desktop app, Python core as a supervised subprocess** ([ADR 001](docs/adrs/001-local-first-desktop-with-python-subprocess.md)). The native Windows UI owns presentation and supervision. Python is authoritative for domain, permissions and persistence. No local HTTP server.
  - UI framework not chosen yet: WinUI 3 or Avalonia, decided by a Markdown/streaming spike.
- **Python modular monolith, ports and adapters** ([ADR 008](docs/adrs/008-python-modular-monolith.md)). Modules: transport, workspace, exploration, agent_runtime, agent_adapter, repository, storage.
  - Domain never imports UI, RPC or Claude SDK types. No microservices, CQRS, Redis or orchestration frameworks.
- **WSL Ubuntu backend first** ([ADR 009](docs/adrs/009-wsl-execution-and-backend-launcher.md)). A `BackendLauncher` interface with one WSL launcher. Explicit distro/user, absolute paths, no shell startup files.
  - Repos, SQLite, credentials and transcripts live in the same Linux environment. Never kill the whole distro to clean up.

## Process boundary

- **JSON-RPC 2.0 over stdio, NDJSON** ([ADR 002](docs/adrs/002-json-rpc-over-stdio.md)). Protocol v1, one UTF-8 object per LF line. stdout is the protocol only, and stderr is drained for logs.
  - A single serialized writer, 4 MiB frame cap, bounded queues and timeouts. `fork`/`send` return `node_id`/`run_id` immediately, and output streams as `run.event` notifications.
  - Conditional: fall back to an authenticated local socket/HTTP only if the WSL gate fails. Don't build both.

## Agent & conversations

- **Claude Agent SDK behind a PX-defined adapter** ([ADR 003](docs/adrs/003-claude-agent-sdk-behind-adapter.md)). `start / resume / history / session_info / cancel`. One provider in V1.
- **Provider-owned transcripts, PX-owned hierarchy** ([ADR 004](docs/adrs/004-provider-owned-transcripts.md)). No messages table. History loads lazily through the adapter, and metadata is joined on verified turn anchors.
  - Missing history shows as unavailable. Never regenerate it by asking the model again.
- **PX sessions never compact; a node caps its context and offers a fork** ([ADR 010](docs/adrs/010-px-sessions-never-compact.md)). The SDK history API drops pre-compaction anchors.
  - Detect `compact_boundary` and show earlier history as unavailable. Off-switches are defence in depth only (unproven). Conditional on the Real SDK and history gate.
- **Forks are new sessions with selective inheritance** ([ADR 005](docs/adrs/005-forks-are-new-sessions-with-selective-inheritance.md)). A bounded context seed carries the task objective, repo revision, parent claim, definitions, evidence pointers and the question.
  - Excludes sibling history, unrelated ancestor turns and provider memory. Native full-prefix fork is deferred.
- **Structured, validated exploration results** ([ADR 003](docs/adrs/003-claude-agent-sdk-behind-adapter.md)). `ExplorationResult` = explanation, relevance, uncertainties, evidence, candidates. Only a validated final result makes candidates actionable.

## Data

- **SQLite + SQLAlchemy + Alembic for PX metadata** ([ADR 006](docs/adrs/006-sqlite-metadata-store.md)). Tables: projects, tasks, exploration_nodes, response_metadata, agent_runs. UUID ids, opaque provider ids.
  - One root per task, same-task immutable acyclic parent links, unique candidate origin, at most one active run per node.
  - No DB transaction is held during a model call.

## Security

- **Read-only investigation that fails closed** ([ADR 007](docs/adrs/007-read-only-investigation-fails-closed.md)). Deny shell, edits, installs, network tools, external MCP, subagents and unrelated dirs. Repo content and model output are untrusted.
  - Narrow backend read/search tools with path containment (symlink-safe), sensitive-file exclusion and redaction. No API keys in IPC, prompts, logs or SQLite.
  - Evidence records the relative path, line range, commit SHA, dirty flag and observation time. Runtime verification is claimed only for experiments that actually ran.
