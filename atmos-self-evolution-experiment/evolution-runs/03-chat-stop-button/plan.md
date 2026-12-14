# Plan

1. Prerequisites/dependencies: None.
2. Target components: `atmos.py` per-request chat job and cancellation API; `web/index.html` stop control; `web/styles.css` stop state; `web/app.js` request IDs, stop action, terminal cancellation handling, thread-safe UI rendering.
3. Implementation:
   - Introduce per-chat job state with request-scoped task and cancellation flags; register before streaming starts.
   - Run agent work in a task feeding an SSE queue. Expose idempotent per-ID cancellation independent of the shared request lock. Ensure successful final persistence and cancellation are mutually exclusive, and cleanup task/context/registry.
   - Treat asyncio cancellation as terminal; close the agent event iterator and don't retry or save partial assistant text.
   - Wire composer controls and client cancellation endpoint; track originating thread and report stopped work without confusing completion.
4. Validation: focused Python tests for cancellation/error recovery and job lifecycle; `python -m py_compile atmos.py`; `node --check web/app.js`; scoped diff and status inspection.
5. Compatibility/rollback: preserve existing `/api/chat` payload compatibility by allowing an optional client request ID only if safe; the frontend supplies UUIDs. Roll back only this run's edits using saved baseline if verification reveals an unsafe/unusable result. Stop if concurrency reveals a shared-agent lifecycle risk that cannot be addressed within scope. Out of scope: canceling/undoing synchronous tool side effects, multi-worker distributed cancellation, changing memory schema, general navigation redesign.
