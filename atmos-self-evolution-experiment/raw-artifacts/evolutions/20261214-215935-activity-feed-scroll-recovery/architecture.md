# Architecture

`web/index.html` references the frontend assets with versioned query strings. The current references were still `20261210-local-whisper`, despite the stylesheet having a newer, uncommitted activity-list scrolling change. Bumping the keys ensures clients request the updated JS and CSS rather than reusing a stale cached response.

`web/app.js` creates each agent update inside `.agent-activity`: a progress `<section>` followed by a native collapsed `<details class="activity-feed">`; the event-card list is `.activity-entries` inside the disclosure. `addActivityCard()` appended cards and set `conversation.scrollTop = conversation.scrollHeight`, moving the outer conversation viewport during activity events. Progress updates have a separate auto-scroll call in `renderTraceEvent()` and ordinary messages also scroll the conversation.

`web/styles.css` already contains a pre-existing partial fix in `.activity-entries`: `max-height: min(260px, 35vh)`, `overflow-y: auto`, and `overscroll-behavior: contain`. This came from the interrupted prior evolution `.atmos/evolutions/20261214-215703-activity-feed-scroll/`; it is preserved, not edited in this run. Thus the missing behavior is to stop activity-card insertion from auto-scrolling the outer conversation and to update the frontend asset keys. No browser automation or frontend test harness is configured.
