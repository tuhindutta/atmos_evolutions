# Plan

1. **Prerequisites:** None; no dependency or version changes.
2. **Targets:** `web/styles.css` for the dark slate/teal palette; `web/index.html` for the browser chrome color and cache-busted stylesheet URL.
3. **Implementation:** Replace violet accents and purple-tinted neutral surfaces with muted teal/slate equivalents; keep red error and green success colors; adjust page base surfaces and theme metadata; preserve prior activity-feed rules.
4. **Validation:** `node --check web/app.js` (guard the untouched interaction code), `git diff --check`, CSS brace balance, contrast checks for white-on-gradient controls, targeted assertions for absence of obvious violet accents and presence of semantic status colors / activity scroller, plus scoped review against `baseline/`.
5. **Rollback/stop conditions:** Roll back only this run's scoped edits if tests reveal a regression that cannot be repaired safely; stop if target files change concurrently. Do not alter activity-feed behavior, JavaScript, or the unrelated runtime file.
