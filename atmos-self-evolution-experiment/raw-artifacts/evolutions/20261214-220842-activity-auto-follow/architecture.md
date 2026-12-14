# Relevant architecture

- `web/app.js` owns chat rendering and activity-feed event updates. `createActivityFeed()` builds a `<details>` feed with `.activity-entries`; `renderTraceEvent()` handles streamed events; `addActivityCard()` appends cards.
- Existing CSS in `web/styles.css` (a pre-existing user change) gives `.activity-entries` a bounded `max-height`, `overflow-y: auto`, and contained overscroll. This is the scroll container to auto-follow.
- `web/index.html` includes versioned asset query strings. It is pre-modified and does not need a cache-key change for the JS functionality being added.
- `addMessage()` and progress updates scroll the outer `#conversation`. Pre-existing code in `addActivityCard()` no longer does so. Keep outer scroll behavior unchanged.
- No JS package/test harness or browser automation configuration is present in the repository. Assumption: follow state belongs to each activity feed independently.
