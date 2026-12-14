# Plan

1. Prerequisites/dependencies: None.
2. Target: `web/styles.css`, `.activity-entries`.
3. Add a viewport-aware height cap, internal vertical scrolling, and scroll containment to the entries list only; keep the summary and progress report outside it.
4. Verify JavaScript syntax, whitespace, focused CSS assertions for bounded overflow, and review the scoped diff and final Git status.
5. Compatibility/rollback: CSS-only change, no migration. Revert only the added declarations if focused checks fail. Stop if existing user changes overlap the target.
6. Out of scope: redesigning the activity disclosure, changing event rendering/limits, altering progress behavior, or other UI cleanup.
