# Plan

1. **Prerequisites:** None.
2. **Targets:** `web/styles.css` (chat and composer widths), `web/index.html` (stylesheet cache key).
3. **Implementation:** Change both matching desktop caps from 790px to 1080px; leave mobile overrides and agent activity width untouched; bump the stylesheet query token.
4. **Validation:** Assert both desktop selectors use the intended cap, the activity width and mobile rules are unchanged, and the cache token changed; run `git diff --check` and inspect scoped diffs/status.
5. **Compatibility/rollback:** CSS-only responsive layout adjustment. Restore only these two files from the run baseline if validation fails and no concurrent changes are present.
6. **Out of scope:** Activity feed sizing/scrolling, colors, general layout cleanup, and unrelated runtime files.
