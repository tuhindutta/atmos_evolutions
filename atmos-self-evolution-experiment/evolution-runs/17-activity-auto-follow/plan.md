# Plan

1. Prerequisites: None.
2. Target: `web/app.js`; use the existing `.activity-entries` internal scroller.
3. Add a small bottom-distance check and a per-feed follow flag. Pause when scroll position is away from the bottom; resume at the bottom. Reconcile scroll on newly-added/updated entries and on opening the details element.
4. Validate with `node --check web/app.js`, a focused assertion/source review of every mutation path, and `git diff --check`; verify only this run's scoped source change is included in the report.
5. Rollback: restore only `web/app.js` from this run's baseline if review finds an unsafe or failed implementation, preserving unrelated existing changes. Stop if the in-scope file changes concurrently and cannot be safely separated.
6. Out of scope: conversation scrolling, progress panel scrolling, styles, cache keys, backend behavior, and unrelated dirty/untracked files.
