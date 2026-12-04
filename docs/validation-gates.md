# Validation Gates

The living status of every V1 assumption that has to be proven. Update it with the `/validation-gate` skill whenever a spike or test produces evidence.

**Rules:** a gate is PASS only with evidence that was actually run (what, where, when, result). Reasoning, docs or "should work" is not evidence. Record partial results as PARTIAL with what is still missing. A FAIL that triggers a fallback needs an ADR.

| Gate | Status | Required evidence | Evidence / notes | Task |
|---|---|---|---|---|
| Local IPC mock | **PASS** (rerun, before 2026-12-04) | Unicode payloads, concurrent streams, ordering, stderr drain, cancellation, malformed JSON, crash/restart, EOF shutdown | Linux Python 3.13.5; 180 KB Unicode; source and `.pyz`. Probe (README + check.py) is not in this repo yet | — |
| Windows–WSL boundary | PENDING | Cold start, distro selection, encoding, pipe traffic, cancellation, parent crash, orphan agent cleanup | | 00c |
| Real SDK and history | PENDING | Pinned version, authentication, stable anchors after compaction, exact display recovery, nested isolation, cost/latency | | 00b |
| Native UI rendering | PENDING | Markdown + code rendering, incremental streaming, responsive UI; WinUI 3 vs Avalonia chosen | | 00a |
| Frozen build | PENDING | Frozen backend + SDK CLI runs in WSL; data files included | | 00d |
| Security | PENDING | Deny writes, shell, sensitive files, symlink escapes, provider memory leakage; adversarial repository content | | Phase 4 |
| Distribution and UI | PENDING | Clean Windows/WSL install, frozen backend + SDK CLI, update/rollback, Markdown/code rendering, responsive UI | | Phase 4 |
| Product value | PENDING | Developer can explain/debug a real feature unaided; compare depth, time and navigation against ordinary agent chat | | Phase 4 |

## Fallbacks

| If this fails | Then |
|---|---|
| WSL stdio or owned-process cleanup | Reassess an authenticated local HTTP/socket transport (don't pre-build both) — ADR 002 |
| Transcript recovery | Change the result contract or add minimal archival storage — ADR 004 |
| Native rendering for the learning UX | Revisit the framework choice before expanding scope — ADR 001 |
