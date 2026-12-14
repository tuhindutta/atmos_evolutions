## Objective

- Request: Replace opaque thread codes in the conversation sidebar with meaningful words.
- Type: UI/capability behavior.
- Scope: Verify and, only if needed, complete the existing thread-title implementation across SQLite title lookup, GET /api/threads metadata, and browser rendering. Keep thread IDs internal for routing/storage.
- Acceptance: (1) Sidebar titles are human-readable prompt-derived text, not IDs. (2) Active header uses the same title when a thread is opened and after it is saved. (3) Existing API fields, search, and internal IDs remain unchanged. (4) New/untitled threads use readable fallback. (5) Focused Python, JavaScript, and SQLite checks pass.
- Constraints: Preserve pre-run edits in atmos.py, agents/sqlite_memory.py, and web/app.js; do not inspect secrets, contact external services, or install dependencies.
