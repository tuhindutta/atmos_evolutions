# Objective

- **Request:** Continue the interrupted UI evolution so the chat stop button shows its symbol only, with no written label.
- **Evolution type:** UI presentation/accessibility.
- **Scope:** Validate the existing symbol-only changes in `web/index.html`, `web/app.js`, and `web/styles.css`; make no duplicate or unrelated edits.
- **Acceptance criteria:**
  1. Stop control content is only the stop glyph during active, stopping, and finishing states.
  2. It retains an accessible name and title, and its glyph is hidden from assistive technology.
  3. The CSS keeps the control compact and respects `hidden` while idle.
  4. Existing stop/cancel behavior and unrelated work remain unchanged.
- **Verification:** JavaScript syntax validation, focused static assertions, scoped diff and Git status review.
- **Constraints:** The three target files already contain uncommitted changes from the earlier attempt; treat those as pre-existing and preserve them. Do not overwrite, stage, or revert them.
