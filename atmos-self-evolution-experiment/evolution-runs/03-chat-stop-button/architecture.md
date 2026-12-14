# Relevant architecture

- `atmos.py` creates a single `AgentRuntime` in FastAPI lifespan. It contains the master agent, SQLite memory, persistent shell tools, and an `asyncio.Lock` serializing chat use. `/api/chat` returns a `StreamingResponse`; its lazy event generator acquires the lock, sets a thread `ContextVar`, reads history, iterates `stream_agent_events`, saves only on `final`, and emits SSE frames.
- `stream_agent_events` converts LangChain `astream_events` into agent/tool/progress/final events and retries ordinary execution exceptions. Cancellation must bypass its retry loop and close its underlying async generator.
- `web/app.js` owns active thread state, chat form, and `fetch`/ReadableStream SSE parsing. Submission uses a global busy flag and disables message entry/send; current stream only ends successfully after `final`.
- `web/index.html` contains the composer and send/voice actions. `web/styles.css` styles composer actions.
- Existing backend middleware checks same-origin for POST/DELETE under `/api/`; cancellation should use that protection.
- Assumption/unknown: app currently runs as one process; no external multi-worker job state is present. Cancellation cannot guarantee rollback of side effects from already-running synchronous tools.
