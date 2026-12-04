# Task Index

Tasks derived from the V1 Implementation Roadmap (`PX_Minus_One_V1_Implementation_Roadmap.docx`, 04 Dec 2026). Each file follows the roadmap's standard specification: Overview, Goal, Scope / Out of scope, Dependencies, Deliverables, Acceptance criteria, Risks & decisions, Progress.

Letters give the order within a milestone, with one exception: **00e runs first** (or alongside 00a), because the other spikes need its test repositories.

The three decision checkpoints (04e, 06e, 08d) are each recorded as an ADR the developer approves.

## 00 · Technical feasibility
- 00a: Native UI Markdown and streaming spike (WinUI 3 vs Avalonia)
- 00b: Claude Agent SDK spike (auth, start/resume, history, anchors, isolation)
- 00c: WSL launch and process cleanup spike
- 00d: Frozen backend build spike
- 00e: Representative and adversarial test repositories
- 00f: Read-only permission spike
- 00g: Feasibility review and go/no-go decisions

## 01 · Application foundation
- 01a: Backend runtime and JSON-RPC transport
- 01b: Storage, configuration and diagnostics
- 01c: Desktop shell and supervised backend
- 01d: Repeated launch/exit verification (milestone acceptance)

## 02 · Workspace management
- 02a: Register and list projects
- 02b: Edit and remove projects
- 02c: Tasks with manual context (milestone acceptance)

## 03 · Root exploration
- 03a: Read-only investigation boundary (minimum enforcement)
- 03b: Root session and streaming
- 03c: Validated result, evidence and candidates
- 03d: SQLAlchemy Session acceptance

## 04 · Forking and context isolation
- 04a: Candidate fork with bounded context seed
- 04b: Custom forks and recursive branching
- 04c: Exploration tree navigation
- 04d: Branch isolation checks
- 04e: Ordinary-chat comparison and **After 04 · Core prototype** checkpoint

## 05 · Conversation continuity
- 05a: Reopen nodes from provider history
- 05b: Resume branches independently
- 05c: Transcript integrity and compaction
- 05d: Workspace backup and restore

## 06 · Reliability, security and recovery
- 06a: Read-only boundary vs adversarial repositories (hardens 03a)
- 06b: Cancellation, crash and interrupted runs
- 06c: Concurrency limits and safe retry
- 06d: Stale evidence and clear errors
- 06e: **After 06 · Personal-use build** checkpoint

## 07 · Desktop distribution
- 07a: Frozen backend build and WSL provisioning
- 07b: Windows desktop installer
- 07c: Runtime detection and first-run diagnostics
- 07d: Upgrade and rollback (reuses 05d)
- 07e: Clean-install acceptance

## 08 · Product validation and V1 release
- 08a: Evaluation protocol (builds on 04e results)
- 08b: Comparative learning sessions
- 08c: Usability refinements and limitations
- 08d: **After 08 · V1 release** decision
