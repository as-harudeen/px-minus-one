# Writing Comments

Code and tests explain themselves. A comment is a last resort, for what the code genuinely cannot say.

**Delete on sight**

- Restatements of the code: `# loop over the nodes` above a loop over the nodes.
- Narration: `# fetch the task`, `# return the result`.
- Section banners (`# --- Helpers ---`), commented-out code, and `# TODO` with no owner or issue.
- Comments that exist only because a name is bad. Rename the thing instead.

**Keep**

- Why a non-obvious choice was made, especially where the obvious choice is wrong: a workaround, an ordering constraint, a deliberate rejection. In this codebase that often means *why we don't hold the transaction here* or *why this write goes to stderr*.
- The regression a line exists to prevent. Name the failure, not the ticket.
- A rule enforced somewhere the reader cannot see: a DB constraint, the SDK's behaviour, the desktop client's contract.

**Never point at a document.** No `(§05)`, no `see v1-architecture.md`, no `per ADR 004`. Section numbers drift and task files are deleted. State the reason in the comment itself. If the full story needs a page, it belongs in an ADR, and the one-line reason still belongs here.

**Docstrings stay.** On public functions, Pydantic models and RPC handlers, describe the contract: what it returns, what `None` means, what it raises, and what a caller must not do. Don't describe the implementation.
