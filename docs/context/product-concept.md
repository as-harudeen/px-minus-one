# Engineering Understanding Workspace: Product Concept v0.1

> Markdown copy of `Engineering_Understanding_Workspace_Concept.docx` (the original wins on conflict).
> This is the **long-term product direction**. V1 (`v1-architecture.md`) implements only part of it.

**Build with AI. Understand the system yourself.**

A project-grounded learning and development-awareness application that lets engineers delegate implementation to coding agents without delegating their understanding of the software.

**Core principle: delegate execution, not understanding.**

## 1. Problem statement

AI coding agents can implement unfamiliar technologies faster than a developer can learn them. As a project grows, the developer may know what features exist but not why decisions were made, how components interact, what happens internally, or how to diagnose a failure. Task trackers capture progress, and chat captures a linear conversation. Neither preserves a structured, explorable understanding of a changing codebase.

## 2. Product vision

A dedicated workspace where developers follow the meaningful evolution of their projects and explore any technical concept at their own depth. It starts with a concise overview, then forks into independent conversations that keep relevant context without importing unrelated discussions. **The actual project becomes the learning curriculum.**

## 3. Intended user and outcome

The initial user is an individual software engineer building a real project with AI assistance, possibly in an unfamiliar stack. The outcome: they can **explain, defend, debug and extend** the system independently, even when an agent wrote most of the code.

*Scope of this document:* product behaviour, responsibilities, information boundaries and validation criteria. It does not prescribe frameworks, schemas, APIs, deployment or a final product name. Examples are illustrative.

## 02 — Product model

### Two connected experiences

| Dimension | Development awareness | Knowledge exploration |
|---|---|---|
| Question | What are we building, and why? | How does it work, and why? |
| Trigger | A task or meaningful development event | A developer question or selected concept |
| Primary structure | Projects, tasks, decisions, evidence | Topics, conversation nodes, forks |
| Agent behaviour | Capture and explain changes | Investigate, teach and suggest branches |
| Outcome | An intelligible history of the implementation | A navigable record of technical understanding |

### Conceptual entities

| Entity | Meaning |
|---|---|
| Project | A workspace linked to a repository and its relevant technical context |
| Task | A bounded development objective with a plan, status, decisions and outcomes |
| Decision | A consequential choice, rationale, alternatives, trade-offs and evidence |
| Evidence | A source reference, revision, test result, observation or documented claim |
| Exploration node | A focused topic or question with its own conversation and context boundary |
| Fork | A parent-to-child relationship created from a specific explanation or question |
| Knowledge reference | A link to a related concept, source or previously explored branch |

### Experience principles

Projects and tasks are navigation anchors, not the primary value. Every task can be explored, and exploration can also begin at the project level without a task. **Implementation status and understanding are independent.** A task can be complete while its concepts remain unexplored.

## 03 — Development awareness: the task lifecycle

Capture meaningful information, not a transcript of the coding agent's actions.

- **Before (establish intent):** what will be built, why it matters, the simplest viable approach and why it was chosen. The agent identifies assumptions, alternatives, acceptance criteria, consequential risks and unfamiliar concepts. The developer can open exploration branches before approving a significant decision.
- **During (communicate changes and evidence):** what has been established, what changed from the plan and why, what is blocked, and what evidence supports the status. Routine edits, tool output and repeated status messages are not prominent updates. Preserve raw evidence, but present a concise semantic summary.

  | Information type | Expected content |
  |---|---|
  | Decision / deviation | What changed, why, alternatives considered, consequences |
  | Finding / blocker | What was discovered, impact, uncertainty, next action |
  | Evidence / progress | What was verified, method, outcome, relevant revision |

- **After (reconcile):** what actually shipped, how components interact, differences from the plan, how behaviour was verified, and known limitations. Link introduced concepts and unresolved questions. If the result differs from prior reports, **mark superseded decisions instead of silently overwriting history.**

**Developer control.** Routine, reversible choices proceed without approval. Consequential but reversible decisions are surfaced for review. Architectural, security-sensitive, data-integrity or irreversible decisions are eligible for an explicit approval gate, and the policy is configurable. **A progress report must never imply that unobserved work was verified.**

*Boundary:* automatic lifecycle reporting depends on cooperation or observable output from the implementation agent. A read-only exploration agent cannot reconstruct all historical decisions from source code alone.

## 04 — Knowledge exploration: progressive, fork-based learning

A short explanation is the entry point, not the limit of understanding.

**The explanation contract.** Start at the requested abstraction level. Explain what the concept is, why it exists, how it relates to the current project, and the minimum mechanism needed for a correct mental model. Identify the next meaningful concepts as selectable candidates, and **do not eagerly generate every descendant.**

A **candidate** is a proposed topic, not an existing conversation. Opening it creates a node with its own history. Follow-up questions stay in the active node or become a new fork. Users can select a suggestion, highlight a claim, or write their own question to branch from.

Illustrative tree:

```
SQLAlchemy Session — overview of the ORM persistence boundary
  ↳ Identity Map — why repeated primary-key lookup returns the same object
      ↳ Weak references — how references affect retention in memory
  ↳ Unit of Work — how pending changes become ordered SQL
      ↳ Change tracking — how attribute assignments are observed
  ↳ Transactions — how logical and database transactions relate
      ↳ Flush vs commit — when SQL executes vs when a transaction completes
```

**Navigation:**
- **Concept fork:** explore an underlying component or mechanism.
- **Question fork:** investigate a doubt, alternative, failure or hypothetical.
- **Return and resume:** switch branches without merging histories, and reopen any time.
- **Cross-reference:** link overlapping concepts rather than forcing a strict taxonomy.

The tree is the path of exploration, not an authoritative knowledge map. A cross-project knowledge graph is not needed to validate the interaction.

## 05 — Context policy: isolation with selective inheritance

A fork should know enough to answer correctly without inheriting irrelevant dialogue.

Each node receives an **explicit context package at creation**. The parent reference identifies the exact message or explanation it came from. The package preserves relevant meaning, not the transcript. Each later turn uses the package, the node's own history and newly retrieved evidence.

| Include by default | Exclude by default |
|---|---|
| Project and task ids; relevant revision or working-tree state | Unrelated task histories and raw implementation logs |
| Fork question, parent claim, necessary definitions, established assumptions | Full ancestor transcripts and sibling conversations |
| Relevant code, evidence pointers, explicit user depth preferences | Unverified agent speculation treated as fact |
| Applicable corrections, constraints, explicitly imported branch findings | Credentials, irrelevant private data, arbitrary provider memory |

**Branch consistency.** A child does not mutate its parent. A contradiction or useful conclusion becomes a proposed linked finding or correction, which the user (or an explicit policy) can promote. Corrections identify the affected claims, the supporting evidence, and whether related nodes need review.

**Historical vs current state.** A branch created at an earlier revision keeps that provenance. For current behaviour, retrieve fresh evidence and label the change rather than rewriting the old explanation. A dirty working tree needs an explicit state marker.

**Isolation is a behavioural guarantee.** Use independent provider sessions or fresh requests with explicit context. Don't rely on a provider's native fork unless its inheritance semantics match. Shared repository content is intended common knowledge. Hidden memory, sibling transcripts and session reuse are not. **Test isolation with identifiable branch-specific facts.**

## 06 — Agent contract: a small exploration agent

Use an existing coding agent as an execution and investigation capability, not as the owner of the product.

| Layer | Owns |
|---|---|
| Workspace application | Projects, tasks, node identity, parent links, user actions, permissions, persistence, navigation |
| Exploration agent | Explanation policy, context selection, repo investigation, evidence classification, candidate forks, correction proposals |
| Agent adapter | Invocation, capabilities, response normalization, session isolation, failure handling |
| Configured coding agent | Reading permitted sources, investigating, returning findings; execution only within granted permissions |
| Repository / evidence | Implementation facts, config, tests, docs, revision provenance |

**Behavioural instructions:**
- **Teach progressively:** explain the requested level first, and don't expand every topic.
- **Ground claims:** separate general technology behaviour, observed project configuration and verified runtime behaviour.
- **Make uncertainty visible:** label assumptions, missing sources, failed verification and conflicting evidence.
- **Propose, do not mutate:** suggest fork candidates and context imports. The application validates and executes state changes.
- **Respect scope:** read-only by default. Edits, state-altering commands and external side effects need explicit authorization.

**Structured response:** a focused explanation, its relevance, evidence references, uncertainty, and optional fork candidates (title, question, reason, relevance: *essential / supporting / deep internals*). If the structure fails, preserve the readable answer and retry or request repair, **without creating invalid nodes**.

Claude Code or another agent is a *proposed* backend, not a verified integration. Its invocation, permissions, context control, structured output and cost must be validated.

## 07 — Example journey: learning while building

Task: introduce SQLAlchemy Session in a Python/PostgreSQL app.

1. **Before:** the agent proposes a session factory and bounded sessions per business operation (avoid sharing mutable ORM state across concurrent requests, explicit transaction boundaries). Session, Engine, connection pooling and transactions appear as explorable topics.
2. **Current level only:** opening *Session* explains that it manages ORM objects and coordinates persistence and transactions. It does not dive into descriptors, dependency sorting or isolation levels.
3. **Two independent branches:** A, *Identity Map* (why two lookups return the same object, then a further fork into weak references). B, *Transactions* (flush vs commit, then what happens if a flush fails). B knows nothing about weak references unless the findings are explicitly imported. Both reference the same revision, and both resume independently.
4. **During/after:** the agent reports a deviation (the commit moved from repository level to the business-operation boundary to preserve atomicity), with a rollback test attached **only if it actually ran**. The final explanation reconciles design and implementation, and all branches remain available.
5. **Verify understanding:** the developer can explain why sharing a Session is unsafe, predict flushed-row visibility in another transaction, and inspect the code. Reading is not mastery, and task completion is not understanding.

## 08 — MVP and validation

**First version:** a personal, local workspace with project registration, task anchors, a repository-aware exploration agent, concise explanations, candidate forks, independent persistent branches, selective inheritance, evidence links and navigation. One backend behind a replaceable boundary. Task context is supplied manually. Before/during/after reporting is automated only after the core exploration experience is proven.

**Deferred:** autonomous agent orchestration, automated knowledge graphs, vector DBs as a default dependency, team collaboration, competence scoring, exhaustive instrumentation.

| Risk | Mitigation / validation |
|---|---|
| Context leakage or omission | Test sibling isolation and whether inherited facts suffice; allow explicit imports |
| Plausible but incorrect explanations | Require evidence distinctions; test against source and reproducible behaviour |
| Stale repository knowledge | Record revision and evidence state; show freshness and contradictions |
| Infinite exploration / duplicate topics | Relevance labels, cross-links, short overviews, easy return to task |
| Agent overhead / cost | Generate branches on demand; measure latency and tokens against ordinary chat |
| False confidence | Optional prediction, explanation and debugging exercises; no invented mastery scores |

**Prototype acceptance:** a developer can create a topic from a real task, get a correct top-level explanation, open two independent branches, resume either after a restart, verify references, and promote a correction without silently altering history. Compare several real sessions against ordinary chat on time to a useful answer, repeated context, branch navigation, and unaided explain/debug ability.

**Open decisions:** backend selection and permission model; how implementation agents emit semantic reports; context size and correction policy; cross-project knowledge reuse. **The central hypothesis is unvalidated:** branching must improve real understanding enough to justify the added navigation and context-management complexity.
