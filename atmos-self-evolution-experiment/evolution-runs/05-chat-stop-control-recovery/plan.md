# Plan

1. Prerequisites/dependency changes: None.
2. Components: existing changes in `atmos.py`, `web/app.js`, `web/index.html`, `web/styles.css`; preserve the existing implementation and test it.
3. Steps: run syntax checks; exercise a normal response and cancellation against an in-memory fake runtime; inspect resulting behavior and worktree.
4. Validation: Python AST syntax check; `node --check` if Node is available; focused mocked HTTP/ASGI flow assertions for `final` + persistence on normal runs and `cancelled` + no persistence + lock release on stopped runs.
5. Compatibility/rollback: no existing edits will be rolled back. Any correction will be limited to the stop-control implementation and restored only if run-owned and safe. Stop if a failure needs live credentials, external services, or broad unrelated changes.
6. Out of scope: generated runtime files, agent tool internals, other UI/server features, external service changes.
