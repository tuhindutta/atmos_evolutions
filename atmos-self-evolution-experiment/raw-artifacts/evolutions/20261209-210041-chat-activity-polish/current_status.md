Initial git status: clean tracked branch main; pre-existing untracked runtime artifact .master_agent_8082api.210658.d55cfad13943485c891806c033264bcb.e90ohd53.py preserved.
Baseline: copied web/app.js, web/styles.css, web/index.html before edits.

## Evidence
- `git status --short --branch`: branch `main...origin/main`, no tracked modifications; one pre-existing untracked shell runtime file was preserved.
- `web/app.js`: `createActivityFeed`, `renderTraceEvent`, and `showMessages` are the shared live and persisted activity renderer.
- `atmos.py`: progress events are already streamed as `type: progress` and included in persisted events; no backend contract change required.
- Existing frontend behavior places progress in `.activity-feed` details; the details is already initially closed, but progress is consequently hidden with trace.
- No `package.json`, `pyproject.toml`, or `pytest.ini` found at project depth <=2.

## Changes needed
- Add a response activity wrapper with a distinct progress region and a separate collapsed details trace.
- Render progress messages in the expanded region, track its lifecycle, and preserve it when there are no detailed trace events.
- Style progress more visibly and consistently with the polished dark UI.

## Constraints
- Frontend-only; preserve SSE and persistence event formats. Keep output text-safe (use `textContent`).
