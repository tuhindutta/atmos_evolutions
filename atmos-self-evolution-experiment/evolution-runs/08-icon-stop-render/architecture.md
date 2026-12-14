# Relevant architecture

- `web/index.html` contains the chat composer controls and loads `/static/styles.css` and `/static/app.js`.
- `web/app.js` updates stop-button content and accessibility state when chat is busy or cancellation is requested.
- `web/styles.css` determines the composer layout and stop button appearance.
- `atmos.py` serves the root HTML with `FileResponse` and mounts `web/` at `/static` using FastAPI `StaticFiles`.
- Current worktree already contains uncommitted edits to all three web files from the previous attempt. Those are pre-existing changes and will be preserved; this run builds on them.
- Evidence: committed `HEAD` markup and script still contain `Stop`, `Stopping…`, and `Finishing…`, while current working-tree changes removed those visible text writes. A browser tab with old HTML/JS can therefore continue showing the prior rendering until refreshed. The current markup also provides a `title` tooltip.
