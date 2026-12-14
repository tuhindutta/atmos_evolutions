## Plan

1. Prerequisites: None.
2. Targets: Existing changes in agents/sqlite_memory.py, atmos.py, and web/app.js; source edits only if validation exposes a bounded defect.
3. Steps: Preserve baseline copies; run isolated SQLite lookup checks; run Python/JavaScript syntax checks; inspect final status and existing changes without paging.
4. Validation: Check per-thread first user message selection/order, API response compatibility if feasible, JavaScript syntax, Python compile; keep output in this run directory.
5. Compatibility/rollback: Preserve existing fields and raw IDs. If new edits become necessary, limit rollback to those edits and never revert pre-existing changes.
6. Out of scope: Custom title editing, schema changes, unrelated cleanup, dependency changes, commits/publishing.
