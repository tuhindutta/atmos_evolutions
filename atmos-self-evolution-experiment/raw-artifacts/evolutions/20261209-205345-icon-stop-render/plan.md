# Plan

1. **Prerequisites:** None.
2. **Targets:** `web/index.html`, `web/app.js`, `web/styles.css`.
3. **Steps:**
   - Keep accessible labels but remove title tooltips and button text-node updates.
   - Use CSS-generated square glyph and suppress any legacy text nodes.
   - Add asset query versions to HTML references.
4. **Checks:** JavaScript syntax; assertions for no visible stop label or title, CSS glyph/content and hidden text; inspect scoped diff.
5. **Compatibility/rollback:** No API changes. Changes can be reverted per-file to the pre-run baseline only if safe; pre-existing user edits must remain.
6. **Out of scope:** Redesigning composer, changing cancellation semantics, or removing error feedback.
