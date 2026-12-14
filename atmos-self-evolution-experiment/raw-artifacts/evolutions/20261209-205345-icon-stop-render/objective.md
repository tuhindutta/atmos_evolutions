# Objective

- **Request:** Fix the chat stop control, which the user still sees rendering as text in the composer below the message box.
- **Evolution type:** Capability/UI behavior.
- **Scope:** Stop-control markup, runtime behavior, styling, and static asset refresh identifiers. Preserve pre-existing local edits.
- **Acceptance criteria:**
  1. The visible control shows only the square stop symbol while active, stopping, or finishing; no visible text or tooltip is shown.
  2. Accessible name remains available to assistive technology.
  3. The icon remains visible even if legacy script code replaces the button's text content.
  4. A page refresh loads current CSS and JavaScript assets.
- **Verification:** Inspect markup and state handlers; syntax-check JavaScript; run focused automated or static assertions; review scoped diff.
