# Plan

1. **Prerequisites:** None.
2. **Targets:** Verify existing behavior in `web/index.html`, `web/app.js`, and `web/styles.css`; no implementation edits planned.
3. **Steps:** Validate markup and runtime state updates are symbol-only; confirm accessible names, compact styles, and idle hidden handling; inspect scoped changes and final worktree status.
4. **Checks:** `node --check web/app.js`; focused source assertions; `git diff --check`; scoped diff review.
5. **Compatibility/rollback:** No code change means no rollback is required. Preserve the earlier uncommitted implementation and unrelated work.
6. **Stop conditions/out of scope:** Stop if checks reveal a defect that cannot be safely separated from the earlier uncommitted changes. No changes to cancellation semantics, other composer controls, or dependencies.
