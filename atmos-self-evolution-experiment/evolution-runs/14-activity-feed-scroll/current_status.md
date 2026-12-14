# Current status

## Evidence
- Initial Git state: `main...origin/main` with one pre-existing untracked generated shell wrapper (`.master_agent_8082api.17955.e61f83ee3faf4e429ea51886b8675d46.aig5upe1.py`). It is unrelated and must remain untouched.
- No `AGENTS.md` instructions were found.
- `web/app.js:createActivityFeed()` places the visible progress section above the collapsed `details.activity-feed`; event cards are children of `.activity-entries`.
- `.activity-entries` currently has display/grid gap/padding only; there is no overall list height limit or overflow. Individual `.activity-output` blocks have their own limits.
- `web/styles.css` is the only intended implementation target. The matching test harness/package config is absent; a prior activity smoke script exists under its historical evolution directory.

## Changes needed
Add a viewport-aware maximum height and contained vertical scrolling to `.activity-entries` so only the event-card list scrolls.

## Constraints
Preserve existing untracked file and avoid changing JavaScript, HTML, backend, or unrelated styles. No browser automation is configured in the repository.

## Baseline checks
- `node --check web/app.js` — recorded in `checks/baseline.log`.
- `git diff --check` — recorded in `checks/baseline.log`.
