# Architecture

The browser client in `web/app.js` builds each assistant message's activity UI in `createActivityFeed()`: progress remains in a separate progress panel and detailed trace entries live in `.activity-entries` inside a collapsible `<details>`. `renderTraceEvent()` handles streamed AI/tool/retry/custom events and mutates or appends cards. The existing `.activity-entries` CSS in `web/styles.css` constrains the area and makes it internally scrollable.

The existing implementation maintains `feed.followLatest`, updates it from the entry container's scroll position using a 24px bottom threshold, and scrolls the entry area after card creation/content changes only when follow mode is active. Opening the details panel also attempts to follow the latest content. No frontend test runner is tracked in the project; a focused Node test was left in the interrupted evolution run.
