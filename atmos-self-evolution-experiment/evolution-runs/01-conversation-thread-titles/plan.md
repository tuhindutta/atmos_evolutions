# Plan

1. **Prerequisites:** None; no dependency changes.
2. **Targets:** `agents/sqlite_memory.py` for title query, `atmos.py` for additive API metadata, and `web/app.js` for display/fallback behavior.
3. **Implementation:** Add a single-query mapping of thread IDs to their first user prompt; include it alongside the unchanged `threads` and `matches` response fields; derive a concise title from the prompt and apply it to sidebar and active header. Keep IDs internal and retain meaningful default/new-chat fallbacks.
4. **Validation:** Check Python syntax, JavaScript syntax where supported, exercise SQL against a disposable SQLite database containing multiple turns and an empty/default thread case, then inspect scoped diff and Git status.
5. **Compatibility/rollback:** Keep existing API keys and thread IDs unchanged; new JSON field is additive. Roll back only edits from this run if focused checks expose unsafe or broken behavior. Stop if existing overlapping edits or concurrent changes appear.
6. **Out of scope:** Persisted custom title editing, migrations, unrelated sidebar redesign, and changes to conversation storage schema.
