Prerequisites: None.
Target components: web/app.js event rendering and web/styles.css chat activity/progress styles.
Steps: inspect current DOM/event and responsive styles; render progress in its own expanded section while keeping trace collapsible; update styling; verify history + streaming paths and run focused checks.
Checks: JavaScript syntax check and available project tests/build; inspect diff.
Rollback: restore only changed frontend files from this run baseline if needed, after checking for concurrent edits.
Stop conditions: unexpected existing changes in target files or requiring backend/API contract changes.
Out of scope: changing agent event production, backend streaming, dependencies, unrelated UI.
