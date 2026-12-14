# Plan

1. Prerequisites/dependencies: None.
2. Targets: `web/app.js` separates progress rendering from activity traces and supports both live and restored messages; `web/styles.css` adds the progress status/timeline appearance; `web/index.html` bumps static asset versions.
3. Implementation:
   - Run baseline JS syntax validation.
   - Refactor event rendering so progress updates create their own non-collapsible live region and do not populate activity details.
   - Ensure trace disclosure is created only when there are non-progress trace entries and remains collapsed by default; handle completed/stopped/empty request states and restored history.
   - Style the standalone progress list and bump static URL version tags.
4. Validation: `node --check web/app.js`; inspect scoped diff for correct ordering/handling and run focused structural assertions if feasible.
5. Compatibility/rollback: vanilla browser JS/HTML/CSS only; no dependency changes. Roll back only in-scope changes from the captured baseline if validation uncovers an unsafe regression. Stop if unrelated edits overlap target files.
6. Out of scope: backend event schema, activity content, overall app redesign, unrelated untracked shell artifact.
