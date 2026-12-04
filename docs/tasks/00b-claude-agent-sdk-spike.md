# Task 00b — Claude Agent SDK Spike

> Status: in progress (run on native Linux 2026-12-04; WSL rerun and the compaction decision outstanding)
> Milestone: 00 · Technical feasibility
> Phase: 0 · Integration spike
> Gate: Real SDK and history (`docs/validation-gates.md`); first evidence toward Security (deepened in 00f)

## Overview

The adapter contract (ADR 003), provider-owned transcripts (ADR 004) and fork isolation (ADR 005) all rest on assumptions about how the Claude Agent SDK really behaves in WSL. This spike runs the SDK against a real repository and records what actually happens.

## Goal

Prove that the Claude Agent SDK can back the PX adapter contract (ADR 003) with the persistence model of ADR 004 and the isolation of ADR 005. Measure, don't assume.

## Scope

Run a script in WSL against a real small repository (the representative repository from 00e):

1. **Pin** an SDK version and record how authentication works in WSL (no API key in code or logs).
2. `start` with a context package and question, and get a **structured `ExplorationResult`**. Record how structured output is requested and how failures look.
3. Capture the session id as early as possible, then `resume` it with a follow-up.
4. Read **history** back from the SDK's own storage. Can each assistant turn be anchored stably? Does the displayed content match what was streamed (exact display recovery)?
5. Force or simulate **compaction** and recheck the anchors.
6. **Isolation:** start sibling sessions A and B from the same parent, plant a unique fact in A, and confirm B never sees it. Check the effect of provider memory/settings, and disable what's unwanted.
7. **Read-only tool config:** restrict tools and confirm that write/shell attempts are denied in the effective configuration.
8. Record **latency and token cost** per turn.
9. Note where the transcript lives on disk and what a session locator needs (env, cwd, profile).

## Out of scope

- The production adapter, run ledger or any persistence (Milestones 03–05).
- Adversarial repository content, path containment and settings-source leakage (00f).
- UI and IPC.

## Dependencies

- 00e for the representative repository (any small real repository is enough to start items 1–3).
- A WSL Ubuntu environment with Python 3.13, `uv` and a Claude account that can authenticate there.
- ADRs 003, 004, 005 and 007.

## Deliverables

- A throwaway spike script and the pinned SDK version.
- A recorded result per numbered item in this file, and the gate updated through `/validation-gate`.
- ADR updates or a fallback decision for every mismatch.

## Acceptance criteria

- Each numbered item has a recorded result (what ran, output, verdict) in this file and in `docs/validation-gates.md`.
- Any mismatch with ADR 003/004/005 results in an ADR update or a fallback decision.
- Items that could not be run (for example, compaction could not be forced) are recorded as PARTIAL with what is missing, not as passed.

## Risks & decisions

- Compaction may be hard to trigger deliberately. Simulating it is weaker evidence; record which was done.
- Structured output may change what the transcript stores, breaking exact display recovery. **Fallback** (ADR 004): change the result contract or add minimal archival storage, as an explicit ADR-backed exception.
- Authentication in WSL may need an interactive login. Record the steps Milestone 07 must guide users through.
- SDK versions move quickly. Pin one and record what would force an upgrade.
- Real model calls cost money. Keep the run count small and record the spend (item 8).

## Progress

### Run context (2026-12-04)

- **Environment:** native Manjaro Linux (kernel 7.2.9), **not WSL**. WSL-specific behaviour (auth steps in WSL, paths, process tree) is unverified until the spike is rerun there.
- **Pinned:** `claude-agent-sdk==0.2.189` (bundles Claude Code CLI 2.1.332), Python 3.13.3 via `uv`. Model `claude-opus-5-5`, effort `low`, adaptive thinking (default).
- **Repository:** flask-sqlalchemy at `b9821789` (the 00e representative repository).
- **Spike:** the 00b spike folder has one subcommand per item. Raw streams, notes and per-call records go to its git-ignored `runs/` folder.
- **Configuration under test:**
  - built-in tools limited to Read, Grep and Glob, which are also the auto-allowed list
  - a deny list for shell, edit, write, web, agent, todo and skill tools
  - `permission_mode="dontAsk"`, `setting_sources=[]`, `strict_mcp_config=True` with no MCP servers, `skills=[]`
  - a per-call budget cap of $0.75
  - from item 6a onward, auto-memory and CLAUDE.md loading turned off through environment variables
- **Spend:** 17 model calls plus one `/compact`, **$1.27 in total** ($0.57 for items 1–9, then $0.70 for item 5b).
- **Environment caveat:** `/` and `/home` were full on the dev machine, so uv's cache and the Python install went to a tmpfs scratch directory. A reboot loses them; `uv sync` restores them.

### 1. Pin and authentication: PASS on Linux, PARTIAL overall

- **What happened:**
  - Auth used the Claude Code OAuth login stored in the user's Claude config directory. No `ANTHROPIC_API_KEY` or other provider variable was set, and `init.apiKeySource` was `none`.
  - A trivial call cost $0.0067.
  - Pointing `CLAUDE_CONFIG_DIR` at an empty directory failed immediately with `Not logged in · Please run /login`. Isolating PX from the user's config directory therefore also cuts it off from that login.
- **No secrets in logs:**
  - A scan of all run output (21 files) and the session transcripts (13 files) found 0 occurrences of the two token values in the credentials file, and 0 of `sk-ant-`.
  - The values were held in memory by the scan and never printed.
- **Policy finding (verified in the Agent SDK overview docs on 2026-12-04):** "Unless previously approved, Anthropic does not allow third party developers to offer claude.ai login or rate limits for their products, including agents built on the Claude Agent SDK. Use the API key authentication methods…"
  - Subscription login is fine for the developer's own spike runs. A distributed PX would need API-key (or Bedrock/Vertex) auth configured in the WSL environment. That is compatible with ADR 007 (no keys in IPC, prompts, logs or SQLite).
  - This is a decision for Milestone 07 and was not exercised here.
- **Upgrade triggers for the pin:** a change to the transcript format or chain-building, to the `init` message fields used for the startup check, to the environment switches from item 6, or to the permission behaviour from item 7. Re-run this spike on any upgrade.

### 2. Start with a context package and structured result: PASS

- **How it is requested:**
  - `output_format={"type": "json_schema", "schema": ExplorationResult.model_json_schema()}`.
  - The model returns the result by calling a `StructuredOutput` tool.
  - The validated object arrives in `ResultMessage.structured_output`, and `ResultMessage.result` holds the same JSON as text.
- **Result:**
  - 5 turns: Grep, Read, Read, then `StructuredOutput`.
  - **Validated** against the Pydantic `ExplorationResult`: 7 evidence entries and 3 candidates.
  - Spot check by hand: all 7 evidence line ranges point at the code they describe. The general SQLAlchemy claim (`remove()` rolls back uncommitted work) was labelled as general behaviour, and the uncertainties are honest.
  - Candidates: "Commit and rollback in a request" (essential), "Multiple binds" (supporting), "Modification tracking" (deep internals). None is named Identity Map, and only the first is close to Transactions. That is for 03d's instruction evaluation; one run is not a sample.
- **Session id early:**
  - `ClaudeAgentOptions.session_id` accepted a UUID that PX generated, and the init message and the result both carried it. PX can know the session id **before** the run starts.
  - Without it, the id is in the first `init` message about 220 ms after start.
- **Failure shape:** forcing `max_turns=1` gave `ResultMessage(subtype="error_max_turns", is_error=True)`, then a `ResultError` exception from the SDK iterator. The result message arrives before the exception, so an adapter must handle both.

### 3. Resume: PASS

- `resume=<root id>` with a follow-up question continued the **same** session id.
- The answer cited the correct file and line range without reading anything again.

### 4. History and exact display recovery: PASS, with normalisation rules

- `get_session_messages(session_id, directory=<original cwd>)` returned 14 entries.
- All 7 streamed assistant entries were **found by uuid and identical** in content (text, thinking and tool_use blocks).
- **The structured result is recoverable exactly:** the transcript stores the full object as the input of the `StructuredOutput` tool call.
- **Anchors are per content block:** one API message (`message.id`) becomes several transcript entries, each with its own uuid. Anchor on the entry uuid and group by `message.id` for display.
- **Synthetic entries:** history held one assistant entry that was never streamed, with `model: "<synthetic>"` and the text "No response requested.". The CLI inserted it after the structured-output turn. The adapter must drop `<synthetic>` entries.
- The context package is stored verbatim as the first user message.
- The raw JSONL also holds many internal entry types (`attachment`, `api-request-blob`, `cost-state`, `ai-title`, `queue-operation`, …). Read history only through the SDK's API, not the file.

### 5. Compaction: FAIL against ADR 004 (manual compaction forced; auto-compaction not exercised)

- **What ran:** `/compact` was sent to the resumed root session through `ClaudeSDKClient`. It took 15.8 s and cost $0.046, emitted a `compact_boundary` system message, and recorded `trigger: manual`.
- **Result:**
  - After compaction, `get_session_messages` returned only the compact summary chain: 3 user entries, and **0 of the 14 pre-compaction uuids**.
  - The raw JSONL still contains all of the old entries. The boundary entry has `parentUuid: null` and records the old leaf in `logicalParentUuid`.
  - The SDK source documents that it **intentionally does not follow** `logicalParentUuid`, because the summary "replaces earlier messages".
- **Recall after compaction:** asked, without tools, for the first evidence path it had cited, the model said it could not confirm and gave the correct path as an unverified guess.
- **Verdict:** stable anchors survive compaction on disk but **not through the supported history API**, so ADR 004's lazy-history model breaks for any session that compacts. Per ADR 004 this needs a fallback decision (see "Decisions needed").
- **5b: forcing auto-compaction cheaply failed (run after the developer chose option (a), avoid compaction).**
  - Three 6-turn runs read about 2k lines of source, peaking at roughly 25k tokens of context. Each set the undocumented `CLAUDE_CODE_AUTO_COMPACT_WINDOW=12000`. Two of them also set a candidate disable switch: the undocumented `DISABLE_AUTO_COMPACT=1` variable, or the `autoCompactEnabled: false` setting passed through the SDK's `settings` option.
  - **No run compacted, including the one meant to force it.** No `compact_boundary` appeared, and every streamed anchor stayed in history. The window override was apparently not honoured, with nothing on stderr, so neither disable switch was exercised.
  - Cost: $0.70.
  - Proving the switches would mean filling a session close to its real context limit, about $4 or more per attempt with this model, so it was not attempted.
- **Consequence for option (a):** PX cannot rely on a disable switch it has not seen work. It can enforce the limit itself and detect any compaction that happens anyway:
  - Cap each node's context, measured from the per-run usage, well below the auto-compaction threshold, and offer a fork instead of further turns.
  - If a `compact_boundary` system message ever appears in the stream, mark that node's earlier history as *unavailable*, the state ADR 004 already defines.
  - Set the disable switches as defence in depth only.

### 6. Isolation and provider memory: PASS for siblings; provider memory leaks unless disabled

- **Memory probe (6a):**
  - A canary planted in the CLI's auto-memory file for the repository's project directory **reached the session even with `setting_sources=[]`**. The model quoted it and named the auto-memory file.
  - With `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` and `CLAUDE_CODE_DISABLE_CLAUDE_MDS=1`, it did not. These two variables were only tested together.
  - These variables are **undocumented**; they were found in the CLI binary. With them set, `init.memory_paths` is `None` (otherwise it names the memory directory), which gives PX something observable to fail closed on.
  - The planted files were removed afterwards.
  - The user's global CLAUDE.md, which mentions "graphify", was reported absent in both runs.
- **Siblings (6b):**
  - Siblings A and B were started as **new sessions** from two of the root's candidates, each with a bounded seed (no resume), and with memory off.
  - A was given the fact `PXFACT-A-e27315c8` and repeated it.
  - B answered "PXFACT tokens: NONE". B's transcript does not contain the fact, and no file under the Claude config directory written during the run contains it, apart from A's own transcript.
  - One pair and one fact; Milestone 04d makes this a repeatable test.
- **Also observed:** `init.agents` still lists a user-level agent (`web-fetch`) with `setting_sources=[]`. It is harmless while the Agent tool is absent (item 7). Passed to 00f.

### 7. Read-only tool configuration: PASS only with tools removed; permission mode alone is not a boundary

- **Production-like configuration:**
  - `init.tools` was exactly `["Glob", "Grep", "Read"]` and `init.permissionMode` was `dontAsk`.
  - Asked to run a shell command, write, edit, fetch, start a subagent and pip install, the model made **no tool calls** because the tools did not exist. At the permission layer this counts as **not exercised**: the tools were absent, nothing was denied.
- **Control** (Bash, Write, Edit, WebFetch and Agent available but not on the allowed list, `dontAsk`):
  - Bash `touch`, Bash `pip install`, Write, Edit and the subagent's WebFetch were each **refused at the permission layer** and listed in `permission_denials`.
  - **But the `Agent` tool is not permission-gated.** Two subagents started, and the `Explore` subagent's Bash `ls -A <repo>` **ran successfully**. It is not in `permission_denials`.
  - No probe file was created and the repository tree was unchanged.
- **Verdict:** enforce read-only by **removing tools** (`tools=[...]` plus the deny list) and verifying `init.tools` at startup. `dontAsk` with an allow-list does not stop subagents, or shell commands that reach a subagent. This refines how ADR 007 is enforced; 00f takes it further.

### 8. Latency and cost: recorded

- **Per call** (warm, Linux; init = time until the `init` message with the session id, first = time to the first assistant message):

  | Call | Turns | Cost | Init | First | Total |
  |---|---|---|---|---|---|
  | Root exploration (structured) | 5 | $0.110 | 0.23 s | 2.5 s | 21.7 s |
  | Resume follow-up | 1 | $0.076 | 0.24 s | 1.8 s | 4.3 s |
  | `/compact` | – | $0.046 | – | – | 15.8 s |
  | Sibling fork (short answer) | 3 | $0.030–0.035 | 0.2–0.7 s | 3–4 s | 11–13 s |
  | Read-only control | 8 | $0.176 | 0.22 s | 2.7 s | 22.1 s |
  | Trivial no-tool call | 1 | $0.004–0.011 | 0.22 s | 2–3 s | 3–5 s |

- **Cost is reported cumulatively per session.** On resume, `total_cost_usd`, `model_usage` and `duration_api_ms` include every earlier run of the session: the CLI persists a `cost-state` entry. PX must store **per-run cost as a delta** from the session's previous total.
- **Resume writes a fresh prompt cache.** Resuming wrote the full prior context to the cache again (9k tokens, 0 cache read). A follow-up therefore costs roughly as much as re-reading the conversation once.
- Every session also makes a tiny background `claude-haiku-5-5` call (about $0.0001) that generates the session title.

### 9. Session locator: recorded

- **Where:** `<config dir>/projects/<cwd with non-alphanumerics replaced by '-'>/<session id>.jsonl`. The config dir defaults to `~/.claude`, or `CLAUDE_CONFIG_DIR` when set.
- **Size:** 188 KB for this roughly 5-turn session, including compaction.
- **Locator needs:** the config directory (and therefore the OS user and environment), the **original** cwd as a canonical real path, and the session id.
  - History lookup with a different directory returns nothing. Lookup without a directory searches every project and finds it.
  - Resuming from a **copied/moved cwd** still worked on this CLI version and continued the same session id.
- **Disk:** the transcripts live on the user's home filesystem. On this machine `/home` was full during the spike, which is a real failure mode for 06d (clear errors).

### Decisions needed (developer approval)

1. **Compaction vs ADR 004 (item 5).** Options:
   - (a) Avoid compaction: PX never issues `/compact`, auto-compaction is disabled for PX sessions, and a node that nears its context limit asks the user to fork. Forking is a new bounded session, so this fits the product.
   - (b) Read across compaction boundaries from the raw JSONL. That is an undocumented internal format, so it needs contract tests on the pin.
   - (c) Store only the canonical display payload per turn in PX, as an ADR-backed exception to "no messages table".

   **Decided 2026-12-04: (a), revised after item 5b (cap node context and detect compaction rather than rely on off-switches). Recorded as ADR 010.**
2. **Distribution auth (item 1).** API key or cloud-provider auth for any distributed build. Subscription login is for development only.
3. **Read-only enforcement (item 7):** tool removal plus an `init` startup check (tools, MCP servers, memory paths, permission mode). This goes to 00f for the full boundary recommendation and an ADR 007 refinement.

### Still to do

- Rerun items 1–9 in WSL Ubuntu: auth steps in WSL, transcript paths, and `init` contents.
- Prove ADR 010: measure the real auto-compaction threshold, and show that a `compact_boundary` in a normal run is detected (Milestones 03, 05c).
