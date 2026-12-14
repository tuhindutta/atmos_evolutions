# Relevant architecture

- `web/index.html` owns the top bar, composer, memories dialog, and static-asset cache-busting query strings.
- `web/app.js` owns chat request lifecycle. `setChatBusy(isBusy)` is called before streaming begins and reset in the request `finally` block; it is the appropriate source of truth for a persistent working-state indicator. An existing assistant “thinking” message is removed after the first non-final trace event, so it does not cover the entire busy period.
- `web/styles.css` contains the dark slate/teal theme, responsive layout, existing animated thinking dots, and keyframes. A small CSS spinner can match current theme and respect reduced-motion settings.
- The current Memories button is the only control that opens `#memory-dialog`. Its click listener currently assumes that button exists. The dialog and memory API handlers are independent of the top-bar markup and can remain without disrupting behavior.
- No project-level test/package configuration or browser test harness was found in initial discovery; source checks will be used.
