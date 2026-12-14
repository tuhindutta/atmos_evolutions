# Relevant architecture

- `agents/sqlite_memory.py` owns persistent conversation records. `save_turn()` stores user and assistant messages; `list_threads()` returns recently active thread IDs.
- `atmos.py` exposes `GET /api/threads`, currently returning a list of IDs and optional search matches. Additive title metadata can be introduced without changing the existing `threads` field.
- `web/app.js` renders the sidebar and active conversation header. Its `threadName()` currently exposes the first eight characters of non-default thread IDs. Thread IDs must continue to be used for API calls and local storage, not for display.
- `web/styles.css` already truncates long sidebar titles with ellipsis, so no styling change appears necessary.
- No project test files or test configuration were found. Focused validation will use isolated SQLite test data under this run directory.
- Constraint/evidence: initial `git status --short --branch` was clean except for one pre-existing untracked shell-generated `.master_agent_...py` file. Preserve it and exclude it from this run's change report.
