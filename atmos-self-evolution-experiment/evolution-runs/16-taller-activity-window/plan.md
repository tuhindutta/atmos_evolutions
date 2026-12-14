# Plan

1. Prerequisites/dependencies: None.
2. Target: `.activity-entries` in `web/styles.css`; increase its maximum visible height while retaining the `vh` cap and contained internal scrolling.
3. Steps: change only the `max-height` declaration from `min(260px, 35vh)` to `min(400px, 50vh)`; leave all pre-existing changes intact.
4. Validation: assert the new cap and existing overflow/overscroll declarations, run `git diff --check`, and inspect the target file's diff against the captured baseline.
5. Compatibility/rollback: standard CSS `min()` and viewport units are already used here; rollback only the one-line max-height edit if focused checks fail. Stop if concurrent edits to the target are detected.
6. Out of scope: width, activity card internals, progress report, conversation scrolling, JS/HTML, and unrelated worktree files.
