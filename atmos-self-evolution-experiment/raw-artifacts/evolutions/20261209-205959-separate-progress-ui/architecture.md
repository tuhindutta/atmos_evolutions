# Relevant architecture

- `web/index.html` provides the static chat shell and loads versioned `/static/styles.css` and `/static/app.js` assets.
- `web/app.js` owns DOM rendering. `createActivityFeed()` creates a `<details>` disclosure without an `open` attribute. `renderTraceEvent()` translates SSE trace records to activity cards. Both live requests and restored conversation history use this renderer. The request lifecycle currently removes the activity feed only when it has no rendered entries.
- Server-sent events include the `progress` type; current handling adds it as a card inside the same activity disclosure, so it is hidden with that disclosure.
- `web/styles.css` owns the dark theme and existing activity card styles.
- `atmos.py` serves `web/index.html` and mounts the web directory at `/static`. HTML uses query-string version tags for static cache busting.
- No UI test harness or package manifest was observed. Node.js is available for syntax checks.
- Unknown: no automated browser/runtime test harness was found during initial inspection.
