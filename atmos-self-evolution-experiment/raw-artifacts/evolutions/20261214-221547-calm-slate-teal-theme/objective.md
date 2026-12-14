# Objective

Replace Atmos's high-saturation violet UI accents with a calmer, cohesive slate-and-muted-teal theme while preserving layout, semantic status colors, and existing activity-feed behavior.

- **Evolution type:** capability / UI presentation (web frontend styling).
- **Scope:** `web/styles.css` palette and matching browser theme metadata/cache key in `web/index.html`.
- **Acceptance criteria:**
  1. Main surfaces, borders, typography, and controls form a readable slate-based dark palette.
  2. Violet branding, focus, links, progress/activity accents, and gradients are replaced with restrained teal/sea-glass tones; error and success semantics remain distinct.
  3. Existing activity-feed scrolling and layout declarations are preserved.
  4. White text on brand/action gradient fills retains at least 4.5:1 contrast.
  5. CSS structural checks and `git diff --check` pass; changed metadata matches the new page background.
- **Constraints:** Existing uncommitted changes in `web/app.js`, `web/index.html`, and `web/styles.css` belong to earlier activity-feed work. Preserve them; only make scoped theme edits. Do not touch the unrelated untracked shell runtime file. No external services or dependencies.
