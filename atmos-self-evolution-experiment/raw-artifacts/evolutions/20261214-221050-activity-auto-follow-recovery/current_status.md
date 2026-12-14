# Current status

## Evidence

- Initial worktree: `## main...origin/main`; `web/app.js`, `web/index.html`, and `web/styles.css` were already modified, plus an unrelated untracked `.master_agent_...py` runtime wrapper. All were preserved; no files other than `web/app.js` were edited during recovery.
- Existing auto-follow code was present in `web/app.js`, but the state was attached to the `<details>` element while `scrollActivityToBottom()` and `addActivityCard()` receive the wrapper object returned by `createActivityFeed()`. Thus the helper read an undefined `followLatest` and did not auto-scroll. The focused test initially exposed this.
- After correcting the state owner, the prior test copy then revealed a harness defect: its dynamically constructed test function omitted `ACTIVITY_BOTTOM_THRESHOLD`. A copy under this recovery directory injects the threshold (24px) and passes all assertions.
- `node --check web/app.js`: PASS.
- Focused behavior test: PASS — auto-follow new cards, pause after upward scroll, resume after reaching the bottom.
- `git diff --check`: PASS.
- No `AGENTS.md` or tracked frontend test runner was found. Browser interaction/visual test was not available.
- Baseline snapshot: `baseline/web/app.js`, copied before recovery edit.

## Changes needed

The scroll-follow state had to live on the same wrapper object used by rendering helpers. The recovery changed `createActivityFeed()` to create and return that wrapper before adding listeners; both the entry scroll listener and details-open handler now reference it.

## Constraints

Preserved existing changes in all initially dirty paths and the unrelated untracked runtime file. No changes to CSS, HTML, back-end code, dependencies, or prior evolution artifacts.

## Recovery notes

Earlier shell errors were operational: HTTP 409 means another command was still active; HTTP 503 means the managed shell exited before that command completed. This recovery used sequential commands and explicitly checked command/test exit statuses. No additional shell conflict occurred.
