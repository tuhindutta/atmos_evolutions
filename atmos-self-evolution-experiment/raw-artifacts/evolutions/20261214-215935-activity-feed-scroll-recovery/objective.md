# Objective

## Request
Resolve activity-feed page/conversation auto-scrolling so the activity remains a compact area beneath the progress report and the activity list scrolls within its collapsible section.

## Evolution type
UI behavior / capability.

## Scope
Preserve the existing `.activity-entries` height cap and internal overflow styles (already present from the interrupted prior attempt). Change activity-card auto-scroll behavior in `web/app.js`, and bump frontend asset cache keys in `web/index.html` so the current JS/CSS are loaded. Keep progress-report and message auto-scroll behavior unchanged.

## Acceptance criteria
1. Activity event cards do not programmatically move the outer conversation scroll position.
2. The bounded `.activity-entries` region continues to provide its own vertical scrolling when expanded; the summary and progress remain outside it.
3. Updated assets use fresh cache keys.
4. JavaScript syntax and whitespace checks pass; focused source checks confirm the intended scroll target and preserve progress scrolling.
