# Plan

1. **Prerequisites:** None.
2. **Targets:** `web/index.html`, `web/app.js`, `web/styles.css`.
3. **Steps:** Make the symbol the only button content, update accessible state labels instead of visible text in each runtime state, and use compact icon-button geometry.
4. **Checks:** JS syntax check; focused static assertions for symbol-only markup/state behavior and icon dimensions; scoped diff review.
5. **Compatibility/rollback:** No API changes. Restore only target files from this run's baseline if validation reveals an issue and no concurrent edit is present.
6. **Stop conditions/out of scope:** Do not alter cancel API semantics, other controls, dependencies, or unrelated work. Browser test not run if no harness exists.
