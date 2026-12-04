# V1 Scope Boundary

**Status:** deferred (2026-12-04)

## Description

The product concept (`docs/context/product-concept.md`) is broader than V1. These are deliberately **not** built in V1:

- Autonomous coding / agent orchestration
- Automatic before/during/after lifecycle reporting (V1 uses manually supplied task context)
- Approval workflows / gates
- Knowledge graphs and cross-project knowledge reuse
- Vector databases as a default dependency
- Team collaboration and sharing
- Remote or multi-client backends, cloud backend
- Competence or mastery scoring
- Exhaustive instrumentation
- Native full-prefix provider fork
- Multiple agent providers (one provider in V1)
- Runtime experiments by the agent (investigation is read-only)

## Why deferred

V1 has to validate the central hypothesis first: forked, grounded exploration improves real understanding enough to justify its navigation and context-management cost. Everything above either depends on that answer or adds complexity before it is known.

## Context

Building any item above needs an ADR that explains why it is now needed, and it must not break the V1 non-negotiables in `AGENTS.md`. Keep extension points (ports, versioned JSON) but don't pre-build the extensions.
