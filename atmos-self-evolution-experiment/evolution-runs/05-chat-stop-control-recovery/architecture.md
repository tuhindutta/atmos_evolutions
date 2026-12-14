# Relevant architecture

- `atmos.py` constructs a FastAPI app. `POST /api/chat` returns server-sent events; the route serializes agent use with `AgentRuntime.request_lock`, streams events from `stream_agent_events`, and records completed turns through the runtime memory adapter.
- The current worktree version includes `ChatJob` tracking and `POST /api/chat/{request_id}/cancel`. The request task streams into an asyncio queue so the HTTP stream can deliver a `cancelled` event when its worker is cancelled.
- `web/app.js` sends a unique request ID, reads the SSE response, and posts to the cancel endpoint when the Stop control is clicked. It shows a stopped message and updates activity state.
- `web/index.html` places the Stop button inside the chat composer. `web/styles.css` styles it and respects its hidden state.
- No `AGENTS.md` or repository test files were found. Requirements provide FastAPI and related packages; no project test/lint command is documented. A mocked ASGI verification is appropriate to avoid contacting configured model or shell services.
- Uncertainty: the targeted edits were already present as uncommitted work at the start of this resumed run. Their provenance cannot be established from Git status alone, so they are treated as existing work and preserved.
