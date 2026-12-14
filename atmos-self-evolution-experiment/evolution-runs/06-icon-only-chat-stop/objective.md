# Objective

- **Request:** Make the chat stop button render as its stop symbol only, with no visible text label.
- **Evolution type:** UI capability / presentation.
- **Scope:** Stop button markup, its runtime busy/stopping states, and its styling.
- **Acceptance criteria:**
  1. The chat stop control shows only the stop symbol during normal, stopping, and finishing states.
  2. The icon-only control remains keyboard-operable and has an accessible name.
  3. Other composer controls and stop request behavior are unchanged.
- **Verification:** Inspect scoped diff; run JavaScript syntax check and focused markup/style assertions if available.
- **Constraints:** Preserve pre-existing worktree changes; no dependencies or external services.
