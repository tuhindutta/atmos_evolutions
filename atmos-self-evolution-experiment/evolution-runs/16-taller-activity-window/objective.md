# Objective

Increase the vertical room available to the collapsible Agent activity window, while keeping the activity list bounded and internally scrollable below the progress report.

- Evolution type: UI capability/presentation refinement.
- Scope: `web/styles.css`, specifically `.activity-entries` max-height.
- Acceptance criteria:
  1. The activity-list viewport is taller than the existing `min(260px, 35vh)` limit.
  2. Scrolling remains inside the activity list; the section remains below the progress report.
  3. Existing unrelated and pre-existing changes are preserved.
  4. Focused source checks and scoped diff checks pass.
- Constraint: the user asked for a modest increase in height; do not change width or broader page layout.
