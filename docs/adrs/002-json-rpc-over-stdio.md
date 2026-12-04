# 002 — JSON-RPC 2.0 over stdio (Newline-Delimited UTF-8)

**Date:** 2026-12-04
**Status:** Accepted, conditional on the Windows–WSL boundary gate (`docs/validation-gates.md`).

## Context

The desktop UI and the Python core are two processes on one machine, often split across Windows and WSL. They need request/response calls plus asynchronous streaming of agent output.

## Decision

1. **JSON-RPC 2.0** envelopes, **protocol version 1**, with **one UTF-8 JSON object per LF-terminated line**. Embedded newlines are JSON-escaped.
2. **stdout is reserved for the protocol.** stderr carries diagnostics and is drained concurrently by the desktop side.
3. One **serialized writer**, **bounded frames** (proposed 4 MiB), bounded queues and explicit request timeouts. Never block the UI thread on pipe I/O.
4. Methods:

   | Method | Purpose |
   |---|---|
   | `system.initialize` / `system.shutdown` | Version/capability handshake; orderly termination |
   | `projects.list/create/update/remove` | Workspace CRUD (remove unregisters, never deletes repo files) |
   | `tasks.list/create/update/get` | Task context and status |
   | `exploration.open/tree/history` | Ensure a root or fetch existing nodes; paginated history |
   | `exploration.fork/send` | Return `node_id` and `run_id` immediately; generation is async |
   | `runs.get/cancel` | Status; cooperative cancel with escalation |
   | `run.event` (notification) | `run_id`, `sequence`, `type`, `payload`; no request id |

5. Run events: `started`, `progress`, `message.delta`, `completed`, `failed`, `cancelled`, `interrupted`. **Terminal events are sent only after durable metadata commits.** On gaps or restart, clients fetch the final state and history.
6. Shutdown: the frontend requests shutdown, cancels active work, closes stdin and waits. **EOF on stdin is also a shutdown signal.**

## Rationale

- No HTTP server, ports or auth tokens are needed for a single local client.
- Request ids correlate replies and run ids correlate streams, so the two concerns stay separate.
- The local IPC mock already passed (Unicode up to 180 KB, concurrent streams, ordering, stderr drain, cancellation, malformed JSON, crash/restart, EOF shutdown).

## Consequences

- Any accidental write to stdout (`print`, a library banner) corrupts the protocol. All logging must go to stderr.
- **Fallback:** if WSL stdio or owned-process cleanup proves unreliable, reassess an authenticated local HTTP/socket transport. Do not pre-build both.
