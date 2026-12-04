# Compressing ADRs

ADRs under `docs/adrs/NNN-kebab-title.md` hold the full context, decision, rationale and consequences. That is good history but slow to scan.

Every time an ADR is added, add it to `ARCHITECTURE.md` under the matching heading. Use one bold one-line summary with a link, plus at most two indented sub-bullets for the gotchas a reader must not miss.

- Keep `ARCHITECTURE.md` thin. Use point form, no prose, only the decisions that shape the code.
- ADR numbers are unique and never reused. Take the next free number.
- **Status** is one of `Proposed`, `Accepted`, `Accepted, conditional on <gate>`, `Superseded by NNN` or `Rejected`.
- When an ADR is superseded, keep the file, set its status, and point its `ARCHITECTURE.md` line at the replacement (or remove the line if the new ADR's entry covers it).
- An ADR that depends on an unproven assumption names the gate in `docs/validation-gates.md`.
