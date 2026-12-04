# Task 01b — Storage, Configuration and Diagnostics

> Status: not started
> Milestone: 01 · Application foundation
> Gate: informed by Frozen build (00d: Alembic scripts as shipped data files)

## Overview

The backend gains its local state foundation: a validated configuration, a SQLite database in the WSL environment managed by Alembic (ADR 006), and diagnostics that tell the developer what is running and where. Product tables are not created yet. Milestone 02 adds them through this foundation.

## Goal

The backend starts against a fresh or existing data directory, brings the schema to head before serving, and reports its own state through the handshake, all without writing anything but protocol frames to stdout.

## Scope

- **Configuration:** a small Pydantic-validated settings model (data directory on the Linux filesystem, log level), supplied by launch arguments or environment with a documented precedence. It never holds secrets.
- **Storage:** an SQLAlchemy engine for the SQLite file in the data directory, with foreign keys enabled on every connection, and one short-transaction helper in `storage` for later milestones.
- **Migrations:** Alembic wired for programmatic use. An empty baseline revision proves the chain. Pending migrations run at startup before the first request is served.
- **Failure handling:** an unwritable data directory, a failed migration or a database newer than the code produces a clear stderr diagnostic and a handshake error. Never serve with a half-migrated database.
- **Diagnostics:** the `system.initialize` result adds the schema revision and data directory to the backend and protocol versions. A startup log line summarises the effective configuration.

## Out of scope

- Product tables (Milestone 02), the run ledger (Milestone 03).
- Backup and restore (Milestone 05), upgrade and rollback procedures (Milestone 07).
- A diagnostics UI (01c shows the handshake result).

## Dependencies

- 01a.
- ADRs 006 and 009. 00d findings on packaging Alembic scripts.

## Deliverables

- Configuration, storage and migration foundation in the backend.
- Tests that run the real Alembic migrations against a temporary SQLite file. No hand-written schema.

## Acceptance criteria

- First start on an empty data directory creates the database at head. A second start is a no-op. Both shown by tests.
- A test confirms foreign keys are on for connections the engine hands out.
- A protocol-hygiene test that includes a startup migration shows no non-protocol bytes on stdout.
- A forced migration failure and an unwritable data directory each give a readable error naming the cause. Shown by tests.

## Risks & decisions

- Alembic and other libraries can print or log to stdout. Route their logging to stderr and cover it with the hygiene test.
- The database must live on the Linux filesystem, not a mounted Windows drive, where SQLite locking is unreliable. Refuse or warn. The developer decides which.
- **Developer approval:** SQLite journal mode (WAL or default) and whether to back up the file before applying migrations now (ADR 006) or leave it to Milestone 07.

## Progress

—
