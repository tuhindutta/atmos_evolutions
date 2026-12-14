# Objective

- Request: Keep the bounded agent activity list automatically following the latest activity while the agent is working; pause following when the user scrolls upward; resume when they scroll back to the bottom.
- Evolution type: Capability/UI behavior.
- Scope: `web/app.js`; preserve pre-existing modifications in this file and leave other dirty files untouched.
- Acceptance criteria:
  1. New activity cards and updates scroll the activity list to the bottom while follow mode is active.
  2. Scrolling away from the bottom pauses following; scrolling back within a small bottom threshold resumes it.
  3. Opening a collapsed activity feed in follow mode positions the list at its latest content.
  4. Other page/conversation scroll behavior and existing CSS are not changed.
  5. JavaScript syntax check and focused source/behavior checks pass.
- Constraints: No browser test harness was found. Do not touch `.env`, the unrelated untracked shell wrapper, or the pre-existing changes in `web/index.html` / `web/styles.css`.
