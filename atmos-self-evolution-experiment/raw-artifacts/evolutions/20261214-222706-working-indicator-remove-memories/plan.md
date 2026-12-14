# Plan

1. Prerequisites/dependencies: None.
2. Target components: add top-bar status markup in `web/index.html`; synchronize its visibility with `setChatBusy` in `web/app.js`; add theme-matched spinner and reduced-motion behavior in `web/styles.css`.
3. Remove only the top-bar Memories trigger plus its now-invalid binding; leave memory dialog/API functionality otherwise unchanged.
4. Refresh static asset query strings. Verify JS syntax, source assertions for state toggling/button removal, and `git diff --check`; review scoped diff and worktree status.
5. Rollback: restore only this run's edits from baseline if needed, preserving any concurrent or pre-existing edits. Stop if target files change concurrently in a way that prevents safe separation. Out of scope: removal of memory API/dialog, other UI redesign, browser automation setup.
