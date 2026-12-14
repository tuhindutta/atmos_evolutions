## Architecture

- `agents/sqlite_memory.py` persists messages and now has a pre-existing `list_thread_titles()` query mapping each thread to its first user message.
- `atmos.py` GET /api/threads now returns additive `thread_titles` while preserving `threads` and `matches`.
- `web/app.js` now maps prompt text to display names, strips common Markdown formatting, truncates labels, and reuses names for sidebar and active header. IDs remain dataset/API/localStorage keys.
- `web/styles.css` already handles title overflow. No AGENTS.md or dedicated project test harness was found.
- Existing evolution directory `20261205-220628-conversation-thread-titles` is retained untouched; this recovery uses a distinct run directory.
