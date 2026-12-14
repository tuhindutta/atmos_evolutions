# Objective

Add an unobtrusive animated working-state indicator visible for the full duration of an active agent request, and remove the Memories button from the top bar.

- Evolution types: capability/UI behavior.
- Scope: `web/index.html`, `web/app.js`, `web/styles.css`.
- Acceptance: (1) working indicator is hidden at rest and visible while chat request is busy, with an animated visual affordance; (2) Memories control is absent from the top bar and its removed DOM reference does not cause JavaScript errors; (3) existing Memories dialog code remains intact; (4) JS syntax, diff whitespace, focused source assertions pass.
- Constraints: preserve all pre-existing edits, especially the widened chat rules and stylesheet cache key; no browser test harness was found during initial discovery.
