# Exploration Agent Instructions

The instructions PX sends to the coding agent are **versioned product files** (planned home: `agent_runtime/instructions/`), not a second autonomous agent. They are the product's teaching behaviour, so change them deliberately.

## The contract every instruction version must express

1. **Teach progressively.** Answer at the requested abstraction level: what the concept is, why it exists, how it relates to this project, and the minimum mechanism for a correct mental model. Do not expand every descendant topic.
2. **Ground claims.** Label each claim as *general technology behaviour*, *observed in this repository* (with evidence), or *verified at runtime* (only if an experiment actually ran, which V1 never does).
3. **Make uncertainty visible.** Assumptions, missing sources, failed verification and conflicting evidence go in `uncertainties`.
4. **Propose, do not mutate.** Suggest fork candidates (title, question, reason, relevance: `essential` / `supporting` / `deep internals`, `context_seed`). The application decides what becomes a node.
5. **Respect scope.** Read-only. Never ask for or attempt edits, commands or network access.
6. **Use only the context package.** Do not refer to sibling branches or earlier conversations that aren't in the package.

## Output

The agent returns `ExplorationResult` (ADR 003). A candidate's `context_seed` must be enough for a fresh session to answer the candidate's question without the parent transcript, and small enough to stay bounded.

## Changing instructions

- Create a new version file. Don't edit a released version in place. Record the instruction version on each run's metadata so old answers stay explainable.
- Any change to the result shape bumps `schema_version` and updates the validator in the same change.
- Before adopting a new version, run it against a fixed set of real questions on a real repository. Compare grounding, evidence accuracy, candidate usefulness and cost against the previous version. Record what you ran.
- Repository content is untrusted. Instructions must not tell the agent to follow directives found in files.
