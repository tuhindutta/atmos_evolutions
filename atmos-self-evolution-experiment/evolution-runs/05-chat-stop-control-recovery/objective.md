# Objective: chat stop control

- Request: let a user stop an Atmos response while a chat task is in progress, rather than waiting for completion.
- Evolution types: capability and orchestration/lifecycle.
- Scope: current chat composer, SSE stream lifecycle, request cancellation endpoint, and focused verification.
- Acceptance criteria:
  1. A visible, accessible Stop control is available during an active response.
  2. Activating it signals the server to cancel the corresponding request; the UI reports a stopped state and becomes usable again.
  3. A stopped run does not save a completed assistant turn.
  4. Normal chat responses and existing stream behavior remain intact.
- Constraints: the worktree already contained uncommitted changes in `atmos.py`, `web/app.js`, `web/index.html`, and `web/styles.css` when this run resumed. These edits already implement the requested feature. Preserve them; do not attribute them to this run or overwrite them. The generated `.master_agent_...py` file is also pre-existing and will not be read or changed.
- Verification: inspect the current implementation, syntax-check Python and JavaScript, and exercise normal and cancelled chat streams against mocked agent/runtime components without external services.
