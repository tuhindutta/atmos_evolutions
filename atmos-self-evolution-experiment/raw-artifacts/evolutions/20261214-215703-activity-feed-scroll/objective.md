# Objective

## Request
Keep the agent activity UI in a compact window below the progress report, with overflow scrolling inside the collapsible activity section instead of allowing the event list to expand the conversation/page.

## Evolution type
Capability/UI behavior.

## Scope
Adjust the activity event list styling in `web/styles.css`. Preserve the progress panel, native collapsed-by-default `<details>` disclosure, existing card-level output limits, and all unrelated UI behavior.

## Acceptance criteria
1. When the activity disclosure is expanded and contains many events, the event list is capped at a small viewport-aware height and scrolls vertically within the list.
2. The progress report and activity summary remain outside the scrolling event list and stay visible while browsing event cards.
3. Existing UI JavaScript syntax and patch whitespace checks pass; source review confirms only the intended stylesheet behavior changed.
