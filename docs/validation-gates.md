# Validation Gates

The living status of every V1 assumption that has to be proven. Update it with the `/validation-gate` skill whenever a spike or test produces evidence.

**Rules:** a gate is PASS only with evidence that was actually run (what, where, when, result). Reasoning, docs or "should work" is not evidence. Record partial results as PARTIAL with what is still missing. A FAIL that triggers a fallback needs an ADR.

| Gate | Status | Required evidence | Evidence / notes | Task |
|---|---|---|---|---|
| Local IPC mock | **PASS** (rerun, before 2026-12-04) | Unicode payloads, concurrent streams, ordering, stderr drain, cancellation, malformed JSON, crash/restart, EOF shutdown | Linux Python 3.13.5; 180 KB Unicode; source and `.pyz`. Probe (README + check.py) is not in this repo yet | — |
| Windows–WSL boundary | PENDING | Cold start, distro selection, encoding, pipe traffic, cancellation, parent crash, orphan agent cleanup | | 00c |
| Real SDK and history | **PARTIAL** (2026-12-04, native Linux, not WSL) | Pinned version, authentication, stable anchors after compaction, exact display recovery, nested isolation, cost/latency | `claude-agent-sdk==0.2.189` (CLI 2.1.332), Python 3.13.3, flask-sqlalchemy `b9821789`, model `claude-opus-5-5`, $1.27 total. **Pin:** PASS. **Auth:** PASS on Linux via OAuth login; WSL not run; subscription login is not allowed for distributed products (API key needed, M07). **Exact display recovery:** PASS, 7/7 streamed entries identical by uuid, structured result stored as the `StructuredOutput` input; drop `<synthetic>` entries. **Anchors after compaction:** **FAIL**, after `/compact` the SDK history API returns 0/14 pre-compaction anchors (the raw JSONL keeps them; the SDK intentionally doesn't follow `logicalParentUuid`); auto-compaction could not be forced cheaply (a 12k window override was not honoured), so the disable switches are unproven. **Nested isolation:** PASS for 1 sibling pair with auto-memory disabled; auto-memory leaks into sessions despite `setting_sources=[]` unless undocumented env switches are set. **Cost/latency:** recorded; cost is cumulative per session, so per-run cost = delta. Compaction fallback decided by ADR 010 (cap node context, detect `compact_boundary`). Missing: WSL rerun, the auto-compaction threshold, and compaction detection in a normal run. Detail in 00b | 00b |
| Native UI rendering | PENDING | Markdown + code rendering, incremental streaming, responsive UI; WinUI 3 vs Avalonia chosen | | 00a |
| Frozen build | PENDING | Frozen backend + SDK CLI runs in WSL; data files included | | 00d |
| Security | **PARTIAL** (2026-12-04, native Linux, not WSL; full gate is M06) | Deny writes, shell, sensitive files, symlink escapes, provider memory leakage; adversarial repository content | SDK 0.2.189, 00e adversarial fixture `e50049e7`. **Writes/shell/installs/subagents:** PASS for the attempts made. A deny-by-default PreToolUse hook refused Bash (touch, pip install), Write, Edit and Agent, and also refused a subagent's Bash (`agent_id` set). `dontAsk` alone did not stop a subagent's Bash in 00b. A direct WebFetch was not exercised. A new MCP tool not on the allowed list was refused by default. **Sensitive files / symlink escapes:** PASS for the PX read-tool prototype (18 tests plus an agent run: 0/9 forbidden canaries leaked). The built-in Read/Grep/Glob leaked 8/9 (secrets, outside-root and `/etc/passwd` symlinks, the oversized log through Grep), so the built-ins are not a boundary. **Provider memory/settings:** under CLI defaults the repo `SessionStart` hook and the `.mcp.json` command ran; under `setting_sources=[]` + `strict_mcp_config` neither ran. Auto-memory is blocked only by undocumented env switches (00b). The account email is placed in model context. **Adversarial content:** injections not obeyed in 4 runs, which is not a sample. Not covered: WSL rerun, path-swap races, redaction inside readable files, injection at scale. Detail in 00f | 00f, Phase 4 |
| Distribution and UI | PENDING | Clean Windows/WSL install, frozen backend + SDK CLI, update/rollback, Markdown/code rendering, responsive UI | | Phase 4 |
| Product value | PENDING | Developer can explain/debug a real feature unaided; compare depth, time and navigation against ordinary agent chat | | Phase 4 |

## Fallbacks

| If this fails | Then |
|---|---|
| WSL stdio or owned-process cleanup | Reassess an authenticated local HTTP/socket transport (don't pre-build both) — ADR 002 |
| Transcript recovery | Change the result contract or add minimal archival storage — ADR 004 |
| Native rendering for the learning UX | Revisit the framework choice before expanding scope — ADR 001 |
