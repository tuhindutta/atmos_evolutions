# Plan

1. Prerequisites/dependencies: None.
2. Targets: `web/app.js:addActivityCard()` and the frontend asset cache keys in `web/index.html`. Rely on the already-present bounded scrolling rules in `.activity-entries`.
3. Remove activity-card-triggered outer conversation auto-scroll; refresh both frontend asset keys so clients load current styles and script. Leave progress updates and message rendering unchanged.
4. Verify JavaScript syntax, diff whitespace, focused source assertions for the activity/progress scroll distinction and asset versions, and scoped diff/status.
5. Compatibility/rollback: minimal frontend behavior change; restore only this run's `web/app.js` and `web/index.html` hunks if checks fail. Stop if unexpected overlapping changes are found.
6. Out of scope: progress-feed resizing, UI redesign, backend changes, unrelated cleanup, or generated files.
