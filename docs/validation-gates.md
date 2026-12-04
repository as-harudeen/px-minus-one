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
| Security | PENDING (first partial evidence 2026-12-04) | Deny writes, shell, sensitive files, symlink escapes, provider memory leakage; adversarial repository content | 00b item 7 on native Linux, SDK 0.2.189. With built-in tools limited to Read/Grep/Glob, `init.tools` showed only those, and the model attempted nothing (**not exercised** at the permission layer). Control with Bash/Write/Edit/WebFetch/Agent present but not allowed, in `dontAsk`: Bash, Write, Edit and WebFetch were refused at the permission layer, but `Agent` is not permission-gated and a subagent's Bash `ls` **executed**. Provider memory: leaked with `setting_sources=[]`, blocked by undocumented env switches (00b item 6). Sensitive files, symlinks and adversarial content not run yet (00f, M06) | Phase 4 |
| Distribution and UI | PENDING | Clean Windows/WSL install, frozen backend + SDK CLI, update/rollback, Markdown/code rendering, responsive UI | | Phase 4 |
| Product value | PENDING | Developer can explain/debug a real feature unaided; compare depth, time and navigation against ordinary agent chat | | Phase 4 |

## Fallbacks

| If this fails | Then |
|---|---|
| WSL stdio or owned-process cleanup | Reassess an authenticated local HTTP/socket transport (don't pre-build both) — ADR 002 |
| Transcript recovery | Change the result contract or add minimal archival storage — ADR 004 |
| Native rendering for the learning UX | Revisit the framework choice before expanding scope — ADR 001 |
