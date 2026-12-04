# 001 — Local-First Desktop App with a Python Core as a Supervised Subprocess

**Date:** 2026-12-04
**Status:** Accepted (baseline). The UI framework is pending task 00a.

## Context

PX Minus One is a single-user tool that works against repositories on the developer's machine. The agent needs repository access, credentials and transcript storage in one execution environment. A browser UI plus a local web server would add an HTTP surface, auth and port management for a single local user.

## Decision

1. Ship **one desktop application experience** with a **native, non-browser UI**.
2. The UI launches and supervises a **long-running Python subprocess** that is the application core.
3. The **desktop process owns presentation and backend supervision only**. Python is authoritative for domain operations, permissions and persistence.
4. **No local HTTP server.** The process boundary is JSON-RPC over stdio (ADR 002).
5. The UI never reads SQLite or SDK transcripts directly. The backend supplies normalized view data. Selection and transient UI state stay in the UI.
6. **No cloud backend.** No background agent work after the desktop closes.

## Rationale

- A subprocess over pipes has no network surface to secure and no port to discover.
- Python is where the Claude Agent SDK, SQLAlchemy and repository tooling live, so domain logic stays in one language.
- A native renderer is required for a responsive Markdown/code reading experience. That is the core UX.

## Consequences

- The UI framework is still open: **WinUI 3 or Avalonia**, evaluated with a Markdown + streaming spike (task 00a). If native rendering cannot meet the learning UX, revisit the framework before expanding scope.
- The desktop side needs a `BackendLauncher` and process supervisor (ADR 009).
- The configured agent still needs internet access and sends permitted context to its provider. "Local-first" describes PX's own state, not the model.
