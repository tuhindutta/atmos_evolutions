# Result

## Outcome

Completed the activity-window auto-follow behavior. While following, new activity stays in view; scrolling up disables following; scrolling back to the bottom re-enables it. The recovery fixed an existing state-owner mismatch that prevented the already-present logic from taking effect.

## Changed files

- `web/app.js` — create the activity wrapper before installing listeners, store `followLatest` on that wrapper, and have the scroll/toggle handlers and rendering helpers use the same state.

## Acceptance and checks

- Auto-follow new cards when enabled: PASS — `node .atmos/evolutions/20261214-221050-activity-auto-follow-recovery/behavior_test.cjs`.
- Pause on upward scroll: PASS — same focused test.
- Resume at bottom: PASS — same focused test.
- JavaScript syntax: PASS — `node --check web/app.js`.
- Whitespace/conflict-marker check: PASS — `git diff --check`.
- Browser visual/interaction check: NOT RUN — no browser test harness is present.

The earlier 409/503 errors were shell lifecycle/serialization failures rather than application errors. In this recovery, the first focused test exposed the genuine follow-state mismatch; a subsequent failure was due to the old mock test omitting the threshold constant. The recovery-local copy of that test supplies the constant and passes.

## Scope and recovery

Only `web/app.js` was edited in this recovery. Pre-existing edits to `web/index.html` and `web/styles.css`, the other pre-existing content in `web/app.js`, and the untracked shell wrapper were preserved. No rollback was needed. Review this run's isolated correction in `result.diff`; the broader pre-existing UI changes are intentionally excluded.

Evolution record: `.atmos/evolutions/20261214-221050-activity-auto-follow-recovery/`.
