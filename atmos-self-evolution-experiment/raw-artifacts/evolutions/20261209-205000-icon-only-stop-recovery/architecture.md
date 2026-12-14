# Architecture

- `web/index.html` defines the chat composer and its stop control. The button uses a hidden square glyph, an accessible label, and a title.
- `web/app.js` owns chat busy/stopping UI state and cancellation requests. `setChatBusy` and the stop click handler update accessible state text without adding visible words to the button.
- `web/styles.css` gives the stop control compact icon-button geometry and explicitly hides `.stop-button[hidden]`, needed because the component sets `display: grid`.
- No frontend package manifest or dedicated test harness was found. Node.js is available for syntax checks; focused source assertions can cover the requested UI invariants.
- The earlier interrupted evolution directory is `.atmos/evolutions/20261209-204828-icon-only-chat-stop/`; it contains its own initial notes and baseline. This recovery uses a new run directory and does not alter those artifacts.
