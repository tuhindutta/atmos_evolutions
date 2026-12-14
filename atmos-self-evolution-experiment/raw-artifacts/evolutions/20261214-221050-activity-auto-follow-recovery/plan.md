# Plan

1. Prerequisites: none.
2. Target: `web/app.js`, specifically ownership of activity follow-latest state.
3. Inspect existing dirty state and prior partial implementation; reproduce the focused behavior failure; move the state to the returned activity wrapper; validate follow/pause/resume, JavaScript syntax, whitespace, and preserved worktree status.
4. Acceptance: PASS when cards follow while enabled, upward scrolling pauses, reaching the bottom resumes; `node --check web/app.js` and `git diff --check` pass.
5. Compatibility/rollback: minimal local state-wiring correction; no API or persisted data changes. Baseline is `baseline/web/app.js`; revert only this recovery's hunk if a regression is found, without touching prior work.
6. Out of scope: progress panel and page scrolling, styles, cache keys, backend, dependencies, browser automation, commits, and unrelated dirty/untracked files.
