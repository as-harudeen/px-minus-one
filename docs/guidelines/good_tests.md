# Good Tests

> The one rule underneath all of this: a test must be able to fail for a reason someone cares about.

See also: `AGENTS.md` (write the reproducing test before the fix), `writing_comments.md` (applies to tests unchanged).

## Delete on sight

- `assert True`, or any test whose body asserts nothing.
- A test that would still pass if the function under test returned its input or was deleted.
- Assertions that restate a literal defined a few lines above.
- Tests of Pydantic, SQLAlchemy, asyncio or the SDK themselves. Test **our** decisions.

## Doubles

- Mock the **edge**: the provider (at the `agent_adapter` port), the clock, the pipe. Never mock the thing under test.
- **The double must not contain the behaviour under test.** A fake provider whose own filtering produces the candidates you assert on tests nothing.
- Prefer one driveable fake provider that honours its inputs (scripted events per session, a recorded `start`/`resume` call log) over chains of canned return values.
- Never hand-write `CREATE TABLE` in a test. Run the Alembic migrations, or the test passes when the migration doesn't create the table.
- A test under `integration/` must not mock the boundary it integrates. If the SQLite DB is stubbed, it is a unit test.

## Assertions

- `pytest.raises` always names the exception class, plus `match=` where the message is the claim. A bare `Exception` passes on a typo's `AttributeError`.
- Assert exact values, not truthiness, when the value is known.
- Assert the absence of *behaviour*, never the absence of code.
- An assertion inside a loop needs a length assertion first, or it passes on an empty list.

## Async and time

- Never `await asyncio.sleep(n)` to wait for something. Await the event, or use a fake clock or an injected `now`.
- Race every awaited event against a named timeout (`asyncio.wait_for`), so a missing event says which one.
- Seed explicit timestamps. Assert order with `>`, not `>=`.

## What this project must cover

These are the product's guarantees. Each needs a test that fails when it breaks:

- **Fork isolation:** plant a branch-specific fact in sibling A and assert it never reaches B's context package or provider calls.
- **Selective inheritance:** the context seed contains the parent claim, question, revision and evidence pointers, and excludes sibling and full-ancestor history.
- **Protocol hygiene:** nothing but JSON-RPC frames reaches stdout, oversized frames are rejected, malformed JSON gets an error reply rather than a crash, and EOF shuts down cleanly.
- **Run lifecycle:** terminal events are emitted only after the metadata commit; a crash leaves runs `interrupted`; an ambiguous turn is never auto-resent.
- **Data invariants:** one root per task, no cross-task or cyclic parent links, duplicate candidate selection reuses the existing child, one active run per node.
- **No transaction across a model call:** a fake provider that blocks must not hold a DB transaction open.
- **Read-only boundary:** path containment, symlink escape, sensitive-file exclusion, and denied tools are tested with adversarial fixtures.
- **Evidence honesty:** stale or missing evidence paths are flagged, not silently accepted.

## Keep

- The docstring naming the regression the test prevents.
- A note on what a test deliberately does *not* assert.
- Repetition across invariant tests. Failures stay local and name their own case.
