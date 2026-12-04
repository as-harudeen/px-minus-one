# PX Minus One: V1 Final Architecture

> Markdown copy of `PX_Minus_One_V1_Final_Architecture.docx` (architecture baseline, V1, 04 Dec 2026). The original wins on conflict.
> Decisions are split into ADRs under `docs/adrs/` and indexed in `ARCHITECTURE.md`. Gate status lives in `docs/validation-gates.md`.

**Local-first desktop application.** A single-user workspace that organizes real repositories into tasks and lets a developer progressively investigate their implementation through independent, persistent conversations. It delegates investigation to a coding agent without delegating the developer's understanding.

## 01 — Architecture decision

Ship one desktop application with a **native, non-browser UI** and a **Python application core running as a supervised subprocess**. Use the **Claude Agent SDK** for investigation and conversation continuity, **SQLite** for PX-owned metadata, and **JSON-RPC over stdio** for the local process boundary. No local HTTP server.

| Decision | Baseline / status |
|---|---|
| Product scope | Projects → tasks → exploration nodes; manual task context; read-only investigation |
| Frontend | Native desktop UI. Framework not selected; evaluate WinUI 3 or Avalonia with a Markdown spike |
| Backend | Python modular monolith: asyncio, Pydantic, SQLAlchemy, Alembic, SQLite |
| Agent | Claude Agent SDK; one provider in V1, behind a small adapter |
| IPC | JSON-RPC 2.0 + newline-delimited UTF-8 over stdio; conditional approval |
| Execution | Windows desktop / WSL Ubuntu backend first; no cloud backend |
| Persistence | Provider-owned transcripts; PX-owned hierarchy and interactive metadata |
| Forking | Selective inheritance via a new provider session; native full-prefix fork deferred |

**Scope boundary:** defer autonomous coding, automatic before/during/after reporting, approval workflows, knowledge graphs, vector DBs, team sharing, cross-project knowledge reuse and remote/multi-client backends. The concept remains the direction. V1 validates the exploration experience first.

*Status: a consolidated design baseline, not a claim of production readiness. The frontend framework, WSL process lifecycle, actual SDK behaviour and frozen packaging remain validation gates.*

## 02 — System boundaries and deployment

```
WINDOWS — native desktop process
  Views / ViewModels / Markdown + code renderer
  IPC client / BackendLauncher / process supervisor
             | stdin: requests     stdout: responses + events
             | stderr: diagnostics (separate)
             v wsl.exe --distribution Ubuntu --exec ...
WSL — long-running Python subprocess (one per selected distro)
  RPC dispatcher -> Projects / Tasks / Exploration services
                 -> Agent runtime -> Claude SDK -> Claude CLI
                 -> Repository access / evidence validation
                 -> SQLite (PX metadata)
  SDK transcript storage (provider-owned)
             | authorized model requests
             v Claude service
```

The desktop owns presentation and backend supervision only. Python is authoritative for domain operations, permissions and persistence. The backend is not a network service, but the agent may need internet access and sends permitted context to its provider. Repositories, SQLite, agent credentials and transcripts stay in the same Linux environment.

| Module | Responsibility |
|---|---|
| workspace | Project registration, canonical repository paths, task CRUD, task status |
| exploration | Root creation, child links, candidate selection, history assembly, navigation |
| agent_runtime | Context seeds, prompts, run scheduling, cancellation, result validation, event normalization |
| agent_adapter | Provider-specific start/resume/history/session lookup, permission configuration, usage |
| repository | Canonical paths, bounded reads/searches, Git state, evidence verification |
| storage | SQLite repositories, transaction boundaries, migrations, recovery ledger |
| transport | Protocol framing, dispatch, validation, error mapping, ordered writes |

**Dependency direction:** desktop → transport → application services → domain/storage/provider ports. Adapters implement ports. Domain logic must not import Qt/.NET, RPC handlers or Claude-specific message classes. Avoid microservices, CQRS, Redis and extra agent orchestration frameworks.

## 03 — Domain model and data ownership

Four product tables plus a small operational run ledger. All PX ids are UUIDs, and provider ids are opaque. JSON fields are bounded, validated and versioned.

| Entity | Essential fields |
|---|---|
| projects | id, name, repository_path, execution_env_id, created_at, updated_at |
| tasks | id, project_id, title, description, context, status, timestamps |
| exploration_nodes | id, task_id, parent_node_id?, title, initial_question, source_message_id?, source_candidate_id?, inherited_context, provider, session_id?, session_locator?, status, timestamps |
| response_metadata | id, node_id, run_id, provider_message_id? / stable turn anchor, schema_version, fork_candidates, evidence_refs, uncertainties, repository_state, created_at |
| agent_runs | id, node_id, request_key, state, error_code?, usage?, started_at, finished_at? |

```
Project 1 ── * Task 1 ── * ExplorationNode
                               | 1 ── * child nodes (self-FK)
                               | 1 ── * AgentRun
                               └ 1 ── * ResponseMetadata
```

**Invariants:** one root per task after initialization (partial unique index). Parent and child belong to the same task, and parent links are immutable and acyclic. A unique candidate origin per parent/message/candidate prevents duplicate opens. The provider/session/locator binding is unique, and a node has at most one active run. Enforce foreign keys, short transactions and unique request keys. **Never hold a database transaction during a model call.**

**Conversation persistence:** no messages table. The SDK manages user/assistant turns and tool history. PX loads history lazily through its adapter, normalizes visible turns and joins interactive metadata using verified anchors. The session locator includes the execution environment, original working directory and storage/profile identity. Do not infer it from a renamed project.

A candidate context seed and initial question are product data, not a duplicate transcript. Do not store raw tool calls or full assistant answers by default. If structured output or compaction prevents exact display recovery, use supported transcript storage or store only the missing canonical display payload as an explicit exception. **Never reconstruct missing history by asking the model again.**

**Retention:** configure and test transcript backup/restore. If the SDK's default storage is insufficient, evaluate its SessionStore capability. Missing history shows as unavailable. Preserve PX nodes and offer explicit recovery.

## 04 — Exploration and agent integration

| Action | Execution |
|---|---|
| Open task | Load the existing root; if absent, atomically create the root and a run. Start a fresh session with task context and bind the returned session id as soon as it is available |
| Open existing node | Read metadata and provider history without invoking an LLM; attach candidates and evidence; return the available/incomplete/missing state |
| Ask follow-up | Acquire the node/session lock, create a run ledger entry, resume only that provider session, stream, and finalize metadata |
| Select candidate | Validate the parent, source and candidate; reuse the existing child or create a new child with a bounded context seed. Start a fresh provider session |
| Custom fork | The user selects a parent claim or question; create a new node with bounded relevant context, not the full ancestor transcript |
| Return to parent | Navigate to the existing node; never merge histories. A correction can be copied explicitly as a linked follow-up, never silently rewrite history |

**Agent adapter contract (PX-defined):**

```
start(context, question) -> AsyncIterator[AgentEvent]
resume(session_ref, question) -> AsyncIterator[AgentEvent]
history(session_ref, cursor, limit) -> HistoryPage
session_info(session_ref) -> SessionInfo | None
cancel(run_id) -> None
# Native fork may be added later; not required for V1.
```

**Context and response contract:** instructions are versioned files, not a second autonomous agent. Include the task objective, repository scope/revision, the selected parent claim, necessary definitions, evidence pointers and the question. Exclude sibling history, unrelated ancestor turns and arbitrary provider memory. A suggested candidate supplies a bounded context seed, so selection does not need a summarization call.

```
ExplorationResult {
  explanation, project_relevance, uncertainties[],
  evidence[{path, start_line, end_line, kind, description}],
  candidates[{title, question, reason, relevance, context_seed}]
}
```

Validate structured results, assign stable candidate ids and verify evidence paths. Distinguish general behaviour, observed source and actual runtime verification. Partial streaming is provisional, and only a validated final result makes candidates actionable. If validation fails, show the readable output and an explicit repair action.

## 05 — IPC and execution lifecycle

JSON-RPC 2.0 envelopes, protocol version 1, one UTF-8 JSON object per LF-terminated frame. Embedded newlines are JSON-escaped. stdout is reserved for the protocol, and stderr is drained concurrently for logs. Use one serialized writer, bounded frames (proposed 4 MiB), bounded queues and explicit request timeouts. Never block the UI thread on pipe I/O.

| Method | Purpose |
|---|---|
| system.initialize / shutdown | Version/capability handshake; orderly process termination |
| projects.list / create / update / remove | Workspace CRUD; remove unregisters, does not delete repository files |
| tasks.list / create / update / get | Task context and status |
| exploration.open / tree / history | Ensure a root or retrieve existing nodes; paginated history |
| exploration.fork / send | Return node_id and run_id promptly; generation is async |
| runs.get / cancel | Current status; cooperative cancel with escalation |
| run.event (notification) | run_id, sequence, type, payload; no JSON-RPC request id |

```
{"jsonrpc":"2.0","id":17,"method":"exploration.fork","params":{"node_id":"n1","candidate_id":"c1","request_key":"k1"}}
{"jsonrpc":"2.0","id":17,"result":{"node_id":"n2","run_id":"r1"}}
{"jsonrpc":"2.0","method":"run.event","params":{"run_id":"r1","sequence":1,"type":"run.started","payload":{}}}
```

Request ids correlate replies, and run ids correlate async notifications. Events: started, progress, message.delta, completed, failed, cancelled, interrupted. Terminal events follow durable metadata commits. Clients fetch the final state and history on gaps or after a restart.

**Run lifecycle:** queued → running → completed | failed | cancelled | interrupted. Cancel is cooperative until confirmed, so a cancellation request is not a terminal state. On frontend exit: request shutdown, cancel active work, close stdin and wait. Escalate only against the owned process tree. EOF is also a shutdown signal. On a crash, mark unfinished runs interrupted and reconcile transcript/session anchors before any retry. **Do not automatically resend an ambiguous turn.**

Default: one active run per node and a small global concurrency cap (proposed two). Coalesce text deltas for UI rendering, and never discard terminal state. No background agent operation after the desktop closes.

## 06 — Security, frontend and packaging

**Trust boundaries:** treat repository files and model output as untrusted data. A system prompt or allowed-tool list alone is not a security boundary. Deny shell execution, editing, installs, arbitrary network tools, external MCP, subagents and unrelated directories. Disable unwanted provider settings and memory where supported, and test the effective configuration.

Prefer narrowly scoped backend read/search tools with canonical path containment (including symlink escape checks), sensitive-file exclusion, limits and redaction. Restrict provider tools, and use a read-only filesystem sandbox where needed. No API keys in IPC, prompts, logs or SQLite. Use provider authentication in the selected environment. **Fail closed** when a required restriction cannot be verified.

Evidence references record the relative path, line range and repository state (commit SHA, dirty flag, observation time, optional file hash). Show stale or unverifiable references. A dirty flag is not a snapshot. Do not claim runtime verification unless an authorized experiment actually ran.

**Desktop interaction model:** project selector and task list on the left; breadcrumb and conversation on the right; selectable concepts open independent child nodes. Only opened nodes enter the tree. Use a native Markdown/code renderer, safe link handling and incremental rendering. The UI does not directly access SQLite or SDK transcripts.

**Launch:**

```
wsl.exe -d Ubuntu --exec /home/USER/.px/backend/.venv/bin/python -u -m px_backend
```

Implement a BackendLauncher interface, with only the WSL launcher in V1. Select an explicit distro/user, use absolute executable paths and a non-interactive launch. Store runtime metadata and the database in that environment. Do not depend on shell startup files. Do not terminate the user's whole WSL distro to clean up an agent.

| Stage | Approach |
|---|---|
| Development | uv lock/sync; Python backend in WSL; native desktop build on Windows |
| Distribution | Windows installer plus a versioned Linux backend provisioned into the selected WSL distro. PyInstaller one-directory candidate; test SDK executable and data inclusion |
| Upgrade | Handshake version compatibility, stop the backend, install the versioned build, back up the DB and migrate; preserve the transcript location. Report missing runtime/auth clearly |

## 07 — Implementation plan and release gates

| Phase | Exit condition |
|---|---|
| 0 · Integration spike | Native UI Markdown/streaming; real SDK start/resume/history/structured output; WSL launch and process cleanup; frozen build |
| 1 · Core workspace | RPC handshake, storage/migrations, project/task CRUD, repository validation |
| 2 · Root exploration | First useful grounded explanation with visible evidence and candidates |
| 3 · Branching | Independent children, recursive branches, reopen/resume, stable history anchors |
| 4 · Reliability | Retention/restore, cancellation/restart, permission tests, packaged install; evaluation against ordinary chat |

Gate status is tracked in `docs/validation-gates.md`.

**Decision gates and fallback:** if WSL stdio or owned-process cleanup proves unreliable, reassess a local authenticated HTTP/socket transport, but do not pre-build both. If transcript recovery fails, change the result contract or introduce minimal archival storage. If native rendering cannot satisfy the learning UX, revisit the framework choice before expanding scope.

*Internal basis:* Engineering Understanding Workspace Concept v0.1 (§04–08); V1 Session Persistence & Data Ownership addendum; PX IPC probe (README and check.py); the project architecture discussion. SDK references: code.claude.com/docs/en/agent-sdk/sessions and /structured-outputs. WSL: learn.microsoft.com/windows/wsl/basic-commands. These are design references, not newly executed integration tests.
