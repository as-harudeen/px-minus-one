# 007 — Investigation Is Read-Only and Fails Closed

**Date:** 2026-12-04
**Status:** Accepted, conditional on the Security gate.

## Context

The agent reads arbitrary repositories, which may contain adversarial content. A system prompt or allowed-tool list alone is **not** a security boundary.

## Decision

1. Treat **repository files and model output as untrusted data**.
2. **Deny:** shell execution, editing, installs, arbitrary network tools, external MCP, subagents, and directories outside the registered repository. Disable unwanted provider settings and memory where supported, and **test the effective configuration**.
3. Prefer **narrow backend read/search tools** with canonical path containment (including symlink escape checks), sensitive-file exclusion, size limits and redaction. Use a read-only filesystem sandbox where needed.
4. **No API keys** in IPC, prompts, logs or SQLite. Use provider authentication in the selected environment.
5. **Fail closed** when a required restriction cannot be verified.
6. **Evidence references** record the relative path, line range and repository state (commit SHA, dirty flag, observation time, optional file hash). Stale or unverifiable references are shown as such. A dirty flag is not a snapshot.
7. Runtime verification is claimed only when an authorized experiment actually ran.

## Consequences

- The security gate must test: denied writes and shell, sensitive files, symlink escapes, provider memory leakage and adversarial repository content.
- Any future "run an experiment" feature needs explicit authorization and a new ADR.
