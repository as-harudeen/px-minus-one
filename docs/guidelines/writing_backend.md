# Writing the Backend

Rules for `px_backend`. They come from ADRs 002, 004, 006, 007 and 008. Read the ADR before bending one.

## Layering

- Follow the dependency direction: transport → application services → domain/storage/provider ports. Adapters implement ports.
- RPC handlers parse and validate params (Pydantic), call one application service, and map the result or error. No business logic in handlers.
- Domain and application code never import Claude SDK types, RPC envelopes or UI concepts. Normalize SDK messages into PX `AgentEvent`s inside `agent_adapter`.
- No new frameworks (DI containers, orchestration, task queues) without an ADR.

## Process and I/O

- **stdout is the protocol.** Never `print()`. Configure logging to stderr at startup, before any import that might log.
- All protocol writes go through the single serialized writer. Never write to stdout from two tasks.
- Enforce frame limits and request timeouts. Bounded queues: when full, fail the request explicitly rather than growing.
- Never block the event loop. Run blocking file, Git or SQLite work off-loop, or keep it trivially short.

## Persistence

- Short transactions. **Never hold a DB transaction while awaiting the provider.** Commit the run ledger entry, release, call the model, then open a new transaction to finalize.
- Emit terminal `run.event`s only **after** the metadata commit succeeds.
- Persisted JSON columns are Pydantic models with a `schema_version`. Bump the version on a shape change and keep readers for old versions.
- Migrations represent the final intended schema per unit of work (see `git_gud.md`). Upgrades back up the DB first.
- No messages table, and no copying of assistant answers or tool calls into SQLite. If display recovery forces an exception, write an ADR first.

## Agent runs

- One active run per node, plus a small global concurrency cap.
- Cancellation is cooperative. `cancel` requested ≠ `cancelled`. Only a confirmed stop is terminal.
- On startup, mark unfinished runs `interrupted` and reconcile session anchors. Never auto-resend an ambiguous turn.
- Validate the structured result before making candidates actionable. On failure, keep the readable text, mark the result invalid and offer repair. Never create nodes from invalid output.

## Repository access and security

- Every path goes through canonical containment (resolve symlinks, then check it is under the registered repo root) before reading.
- Exclude sensitive files (env files, keys, credentials) and redact before anything leaves the backend.
- Read and search tools are bounded (size, count, depth).
- No API keys or tokens in RPC payloads, prompts, logs or SQLite.
- If a required restriction can't be verified at startup, refuse to run the agent (fail closed) and report why.

## Errors

- Map domain errors to stable JSON-RPC error codes with a human-readable message that names the input that caused them, not internals.
- Missing provider history is a state (`unavailable`), not an exception the UI has to guess at.
