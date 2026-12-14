# Relevant UI architecture

- `web/index.html` links `/static/styles.css` with a query-string cache key.
- `web/styles.css` owns layout dimensions. `.conversation` is the flex/scroll region inside `.main-panel`; its `#messages.messages` child and the footer `.composer-area` each have a centered width cap of 790px.
- At `max-width: 700px`, `.messages` and `.composer-area` switch to `calc(100% - 28px)`.
- `.agent-activity` has an independent 720px width cap and is intentionally out of scope.
- No CSS build or browser test harness was identified in the project root; validation will use source assertions and Git whitespace checks.
