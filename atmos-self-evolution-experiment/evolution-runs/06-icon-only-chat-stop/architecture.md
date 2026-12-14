# Relevant architecture

The browser interface is in `web/`. `web/index.html` defines the chat composer including the stop button; `web/app.js` reveals it during an active chat and updates it on cancel/error states; `web/styles.css` styles composer controls. Stop API behavior remains in `atmos.py` and is out of scope. README confirms this is a browser UI. No `AGENTS.md` files or dedicated front-end test/package configuration were found.

**Evidence-based limitation:** No browser automation harness is present in the repository; validate through markup/state source inspection and available JavaScript syntax tooling.
