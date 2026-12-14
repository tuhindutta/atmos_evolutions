# Relevant architecture

- `web/index.html` is the browser entry point and declares the browser chrome `theme-color` plus cache-busted CSS/JS URLs.
- `web/styles.css` is a single 1,108-line stylesheet. Its `:root` establishes dark-scheme typography and common surface/accent tokens; many component rules also have inline palette literals, so a complete theme update must cover both tokens and component accents.
- `web/app.js` owns interaction and activity rendering. Its current uncommitted activity-follow changes are outside scope and must remain untouched.
- Existing worktree baseline includes prior uncommitted activity-feed changes to `web/app.js`, `web/index.html`, and `web/styles.css`, plus one unrelated untracked runtime file. No `AGENTS.md` or frontend package/test configuration was found. The README describes serving the web app but no CSS test harness.
- **Assumption:** Retain the existing dark-mode presentation; replace the eye-straining violet accents with subdued teal and neutralize purple-tinted surfaces rather than introducing a whole new light theme.
