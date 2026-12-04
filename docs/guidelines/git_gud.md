# Git Gud

## Commits

- Commit in logical, self-contained groups. Each commit leaves the repo in a valid state.
- Don't mix unrelated fixes, refactors, formatting or generated files.
- No debugging code, commented-out code, local config or secrets.

## Messages

Conventional Commits: `<type>(<scope>): <description>`

Types: `feat`, `fix`, `refactor`, `test`, `docs`, `chore`, `perf`, `build`, `ci`.

Scopes: `backend/<module>` (e.g. `backend/exploration`, `backend/storage`), `transport`, `desktop`, `adr`, `docs`, `spike`. Use the narrowest useful scope.

```text
feat(backend/exploration): reuse existing child on repeated candidate selection
fix(transport): route sdk warnings to stderr
docs(adr): record avalonia as the desktop framework
```

Descriptions are imperative, lowercase and specific. Add a body when the reason, a constraint or a migration impact matters.

## Canonical history

Commits describe the final intended change, not the sequence of mistakes. Squash fixups before pushing a branch you own. Use `git push --force-with-lease`, never `--force`.

**Migrations** are the same: one canonical Alembic revision per unit of work until it has been applied anywhere shared or released. After that, only forward migrations. Verify that a fresh DB applies the full history and that an upgrade from the previous release works.

## Staging

Review `git status`, `git diff` and `git diff --staged` before committing. Use `git add -p` when a file holds changes for different commits. Never stage broadly without looking.
