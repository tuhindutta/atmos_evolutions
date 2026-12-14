# Architecture

The chat page is served from `web/index.html`, which loads `web/styles.css` and `web/app.js`. `web/app.js:createActivityFeed()` appends a progress `<section>` and a native `<details class="activity-feed">` below it inside `.agent-activity`; event cards are appended to `.activity-entries` within the details disclosure. The details element starts collapsed.

`web/styles.css` defines `.conversation` as a flex column with its own `overflow: auto`; `.messages` is a flex column; `.agent-activity` is a grid with progress and details rows. `.activity-output` already limits scrolling within each individual output, but `.activity-entries` had no maximum height or overflow behavior, so many event cards could make the disclosure and conversation grow.

The bounded fix belongs on `.activity-entries`: constrain its height and enable vertical overflow there. This leaves the `<summary>` and separate progress report outside that scrolling region. No backend/API changes are involved. Assumption: a viewport-relative cap with a modest pixel ceiling is appropriate on both desktop and smaller screens.
