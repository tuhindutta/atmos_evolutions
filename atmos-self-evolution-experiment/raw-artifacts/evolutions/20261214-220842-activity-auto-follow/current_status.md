# Current status

## Evidence

- Initial Git state: `## main...origin/main`; pre-existing modifications in `web/app.js`, `web/index.html`, and `web/styles.css`; an unrelated untracked `.master_agent_...py` shell wrapper. Do not attribute or alter these unrelated changes.
- `web/app.js` already has the earlier user change removing conversation auto-scroll from `addActivityCard()`; preserve that deletion.
- Existing `.activity-entries` CSS already makes this a bounded internal scroll area.
- Baseline `node --check web/app.js`: pending.
- No repository test harness found for this front-end behavior.

## Changes needed

- Track per-feed follow-latest mode, update it based on the activity container's scroll position, and scroll it to the bottom only when that mode is active.
- Invoke follow behavior when cards are added or their content changes, and when a collapsed feed opens.

## Constraints

- `web/app.js` is already modified before this run. Its current contents were copied to `baseline/web/app.js`; restrict edits to the activity rendering area and preserve all existing edits.
- No CSS, HTML, dependency, service, or external changes are necessary.
