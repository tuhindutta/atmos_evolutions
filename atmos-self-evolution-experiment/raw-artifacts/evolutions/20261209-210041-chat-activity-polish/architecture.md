# Relevant architecture

The UI is a small static frontend (`web/index.html`, `web/app.js`, `web/styles.css`) served by the FastAPI app. `web/app.js` consumes SSE events from `/api/chat`, maps event types in `renderTraceEvent`, and reconstructs stored event traces in `showMessages`. Backend `atmos.py` already maps `agent_progress` custom events to `{type: "progress", message}` and persists non-delta trace events; no API change is needed.

Current behavior: `createActivityFeed()` adds a native `<details>` element without setting `open` (so initially collapsed), but `renderTraceEvent` adds progress cards to the same details as tool/AI trace. User asks for a distinct expanded-by-default progress region. Both live stream and restored history use the same renderer, so separating event handling there covers both paths. Relevant styling is in `web/styles.css` around `.activity-feed` and `.progress-card`.

Constraints/unknowns: no frontend package manifest or visible JS test framework; use the installed runtime for syntax checks and local source-level checks. UI verification through an actual browser may not be available.
