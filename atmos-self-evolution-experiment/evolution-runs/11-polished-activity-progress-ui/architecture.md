# Relevant architecture

- `web/index.html` contains the conversation shell and loads `web/app.js` and `web/styles.css` as static assets.
- `web/app.js` creates one activity region for each streamed assistant request. `renderTraceEvent()` consumes `progress`, AI, tool, retry, and custom trace events. The request handler sets terminal progress status and renders the final answer.
- `showMessages()` reconstructs saved trace events alongside historical assistant messages, so disclosure defaults need to hold for both live and restored history.
- `atmos.py` emits progress events as `{type: "progress", message: ...}` from agent progress tool callbacks.
- CSS styles the conversation as a vertical message flow and includes a mobile breakpoint at 700px. No dedicated JS package/test harness was found; Node is available.
- Existing uncommitted edits in `web/app.js` and `web/styles.css` already contain the feature requested. They were present before this run's edits, are treated as user-owned baseline, and will be preserved. An untracked `.master_agent_...py` shell wrapper is unrelated and will not be inspected or modified.
