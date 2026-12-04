# 008 — Python Modular Monolith with Ports and Adapters

**Date:** 2026-12-04
**Status:** Accepted

## Decision

1. The backend is one Python package (`px_backend`) using asyncio, Pydantic, SQLAlchemy, Alembic and SQLite, managed with `uv`.
2. Modules:

   | Module | Responsibility |
   |---|---|
   | `transport` | Protocol framing, dispatch, validation, error mapping, ordered writes |
   | `workspace` | Project registration, canonical repository paths, task CRUD and status |
   | `exploration` | Root creation, child links, candidate selection, history assembly, navigation |
   | `agent_runtime` | Context seeds, prompts, run scheduling, cancellation, result validation, event normalization |
   | `agent_adapter` | Provider-specific start/resume/history/session lookup, permission configuration, usage |
   | `repository` | Canonical paths, bounded reads/searches, Git state, evidence verification |
   | `storage` | SQLite repositories, transaction boundaries, migrations, recovery ledger |

3. **Dependency direction:** desktop → transport → application services → domain/storage/provider ports. Adapters implement ports. Domain logic never imports Qt/.NET, RPC handlers or Claude-specific message classes.

## Rationale

KISS for a single-user local app. Ports keep the provider and transport replaceable (both have fallback gates) without a framework.

## Consequences

- No microservices, CQRS, Redis or agent-orchestration frameworks. Adding one needs a new ADR.
- Tests can drive application services with a fake provider at the port (see `docs/guidelines/good_tests.md`).
