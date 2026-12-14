# Relevant architecture

`web/app.js` builds the progress report and the collapsible `<details>` activity feed as siblings in the activity container, with progress appended first and the activity feed second. `web/styles.css` owns their layout. `.activity-entries` is the scroll viewport for activity cards (`overflow-y: auto`, `overscroll-behavior: contain`) and currently limits the viewport to `min(260px, 35vh)`. Individual output cards also have internal limits, so the activity-list viewport height determines how much feed is visible before its own scrollbar is used.

The current worktree already contains a prior activity-feed scroll fix: `.activity-entries` has a bounded height and internal scrolling, and a prior change removed an automatic outer conversation scroll. The target CSS file is already modified before this run; its pre-run contents were copied to `baseline/web/styles.css`. Preserve these prior changes and adjust only the max-height value.

No `AGENTS.md` or frontend test/config files were found at the repository root or one level below. A browser interaction harness is not present in the inspected test/config candidates. CSS behavior will be verified by source assertions and scoped diff review; visual browser verification is not available in this run.
