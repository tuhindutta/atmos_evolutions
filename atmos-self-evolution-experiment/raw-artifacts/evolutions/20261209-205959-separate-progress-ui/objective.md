# Objective

- Request: Polish the chat UI so detailed agent activity is collapsed by default while progress reports appear separately and remain visible by default, in a familiar assistant-chat pattern.
- Evolution type: capability/UI behavior and presentation.
- Scope: `web/app.js`, `web/styles.css`, and static asset version references in `web/index.html`.
- Acceptance criteria:
  1. Tool/AI/custom activity details remain available under a collapsed-by-default disclosure.
  2. `progress` stream events render in a separate, non-collapsible visible progress area, not inside the activity disclosure.
  3. Progress history and activity traces remain associated with the correct assistant turn, including when restoring saved messages and when a response is stopped.
  4. The progress presentation has clear accessible semantics and fits existing dark UI styling.
  5. JavaScript syntax and the diff are validated; no unrelated files are changed.
- Constraints: Preserve pre-existing work; do not touch secrets or generated shell files. No external services or package installs.
