# Plan

1. **Prerequisites:** None.
2. **Targets:** `web/app.js` activity DOM setup and `web/styles.css` activity styling as needed.
3. **Implementation:** Keep progress and detailed traces separate; ensure details remain closed by default; add accessible live announcements for progress/status; preserve responsive layout.
4. **Validation:** Run `node --check web/app.js`; exercise event rendering semantics using a lightweight DOM simulation if an installed browser/DOM package is available; inspect diff and status.
5. **Compatibility/rollback:** No API or dependency changes. Roll back only this run's accessibility refinement if it causes issues; preserve all initial worktree edits.
6. **Stop conditions/out of scope:** Do not alter backend event formats, unrelated UI, user changes, or shell wrapper. Stop if source state changes concurrently or verification reveals unsafe interaction.
