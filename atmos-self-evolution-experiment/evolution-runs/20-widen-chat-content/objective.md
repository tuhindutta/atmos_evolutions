# Objective

Widen the main conversation text area because the existing chat content leaves excessive unused horizontal space on desktop.

- **Evolution type:** capability/UI presentation.
- **Scope:** widen conversation messages and composer together; preserve responsive mobile sizing and the separately bounded agent activity panel.
- **Acceptance criteria:**
  1. Desktop message area and composer increase from their 790px cap to a wider shared cap.
  2. Mobile width rules remain unchanged and content still fits within the available panel.
  3. The stylesheet cache key changes so clients load the update.
  4. Focused source checks and `git diff --check` pass.
- **Constraints:** preserve any pre-existing worktree changes; do not touch activity scrolling or theme behavior.
