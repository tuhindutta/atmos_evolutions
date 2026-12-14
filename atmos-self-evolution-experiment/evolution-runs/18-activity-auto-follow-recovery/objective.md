# Objective

Continue the interrupted activity-feed auto-follow request. While the agent is working, the activity entries should follow new output unless the user scrolls up; reaching the bottom should resume following.

- Evolution types: capability/UI behavior and recovery/verification.
- Scope: existing activity-feed scrolling logic in `web/app.js` and focused validation only.
- Acceptance: (1) new entries auto-follow when enabled; (2) scrolling up pauses; (3) scrolling to bottom resumes; (4) mutations do not cause page-wide scrolling from the activity cards; (5) syntax and whitespace checks pass.
- Constraints: preserve dirty worktree changes, avoid unrelated files, no commit or external changes.
