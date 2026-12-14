# Objective

- **Request:** Polish agent activity presentation so detailed agent activity is collapsed by default while progress reports appear separately and remain expanded, similar to common coding-agent interfaces.
- **Evolution types:** UI capability and presentation.
- **Scope:** Existing conversation activity/progress rendering in `web/app.js` and corresponding styles in `web/styles.css`; focused accessibility and behavioral verification.
- **Acceptance criteria:** (1) Progress updates render in a separate, visible, non-collapsible progress panel. (2) Detailed agent/tool traces use a collapsed-by-default disclosure control. (3) Progress status communicates completion, stop, or interruption. (4) The change preserves existing conversation behavior and remains usable at mobile widths.
- **Verification:** Review event rendering/lifecycle paths; run JavaScript syntax and focused DOM-behavior checks if feasible; inspect scoped diffs and final worktree state.
- **Constraints:** Preserve all pre-existing worktree changes; do not touch the untracked shell wrapper or secrets. No dependency installation or external service calls.
