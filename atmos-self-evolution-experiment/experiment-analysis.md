# Cross-run experiment analysis

## Executive conclusion

The artifact set combines five older runs preserved in the original ZIP with 16 additional runs supplied in the `evolutions/` directory. Across the 21 records, the work covers Stop-control recovery, activity/progress presentation and scrolling, local Whisper dictation planning, an image-generation skill, theme/layout refinements, and a working indicator. The newer records include both incomplete planning runs and scoped changes with focused checks. Results remain run-reported evidence; this package does not establish autonomous authorship beyond each run's own scoped diff, a quantitative measure of self-improvement, or production readiness.

## Run comparison

| Run | Objective/category | Planning and baseline | Implementation attribution | Verification | Status |
|---|---|---|---|---|---|
| 01 Conversation thread titles | Readable title from first user prompt; capability/UI | Objective, architecture, plan, initial Git status, baseline source copies; baseline Python and JS syntax outputs say PASS | No run-owned diff or final code/result. The next title recovery says the implementation was already present by its start; that does not prove Run 01 authored it. | Only baseline Python/JS syntax results are present; `current_status.md` still calls checks pending. No feature test in this run archive. | Planning only |
| 02 Conversation thread-labels recovery | Verify existing title feature; capability/UI | Baselines capture modified `sqlite_memory.py`, `atmos.py`, and `web/app.js` plus an untracked generated wrapper | Explicitly no source edits. Existing title implementation was pre-existing and preserved. | `verify_titles.py` checks first prompt mapping, additive API field, and search; Python, JS, and diff checks reported PASS. UI behavior is source-inspected, not browser-tested. | Verification only |
| 03 Chat Stop button | Add Stop UI and per-request server cancellation; capability and lifecycle | Detailed acceptance criteria, architecture, plan, initial status, baseline snapshots. Initial status says baseline feature absent; one generated untracked file was pre-existing. A baseline check file reports Python/JS syntax passed, while current status says the baseline check was not yet run. | No final result/diff. Later run records show Stop changes already present as pre-existing, but authorship by this run cannot be established. | Baseline syntax only. No archived behavior test in this folder. | Planning only |
| 04 Stop generation | Review/finish Stop workflow, lifecycle tests, API docs; capability/lifecycle/UI | Detailed plan; pre-run modified files captured; a 23,788-byte pre-existing diff changes four files; compile and JS syntax baseline outputs pass | The included diff is expressly pre-existing. No evidence of an implementation diff produced by this run. Planned README docs and lifecycle tests have no final evidence. | Baseline syntax only; `evidence.txt` points to code locations. No final tests/result. | Partially completed |
| 05 Chat Stop-control recovery | Verify existing Stop behavior; capability/lifecycle | Baseline copies of four already-modified files; records note a pre-existing generated wrapper | Explicitly no source edits; pre-existing implementation unchanged. | Fake-agent ASGI test reports normal persistence and active cancellation without persistence, with lock/registry cleanup. Python, JS, and diff checks reported PASS. Browser test NOT RUN. | Verification only |

## Title feature: what is supported

The first run's objective asks for prompt-derived labels in the sidebar and active header while retaining IDs internally. Its architecture and plan identify SQLite memory, `/api/threads`, and the browser client. Its baseline records show the old display format as `Conversation` plus the first eight ID characters. However, that folder contains only planning and baseline syntax records, not an implementation result.

The recovery run's test script creates isolated threads and checks that the first prompt remains the title after a later turn, that the API retains its existing `threads` and `matches` fields while adding `thread_titles`, and that search returns the matching thread/title. Its result says the header and fallback behavior were inspected in browser logic. This establishes useful data-layer/API behavior according to the recorded check. It does not establish actual browser rendering, accessibility, title truncation under real display conditions, or all edge cases.

The recovery's `current_status.md` and `result.md` say the source changes predated that run and the baseline comparisons were unchanged. The source snapshots differ between the first title run and recovery, and the recovery describes code already present; this indicates the project state changed in between, but the package cannot attribute that change to Run 01 or another specific action.

## Stop feature: what is supported

The initial Stop objective covers several lifecycle requirements: visible control, cancellation while active or waiting for the shared lock, terminal cancellation event, no retry as an ordinary error, no partial persistence, normal-completion race safety, and not rendering stale events into another thread. The subsequent Stop-generation objective also calls out idempotence, cleanup on client disconnect, optional request ID compatibility, and documentation.

The 23,788-byte `preexisting.diff` in Run 04 shows source modifications in `atmos.py`, `web/app.js`, `web/index.html`, and `web/styles.css`. Its records classify those modifications as present before that run. The later recovery captures the same four files as baseline and says they were unchanged during verification.

The focused `verify_cancel.py` tests a normal mocked response and a cancellation after the fake agent has started. It asserts successful final event plus persistence for normal completion; then `cancelling` response, `cancelled` stream event, no final event, no saved turn, lock release, and registry cleanup for cancellation. This is meaningful evidence for those specific paths.

The mock does not cover cancellation while waiting for the lock; a completion/Stop race; disconnect cleanup; repeated or unknown cancellation; duplicate request ID behavior; exceptions/retry boundaries; browser navigation and stale events; or termination of synchronous tools/processes. The recovery explicitly says browser/manual interaction was not run and warns that asyncio task cancellation may not terminate a synchronous tool already running outside the event loop.

## Planning, baseline, and preservation quality

The plans identify target files, expected behavior, checks, compatibility, rollback, stop conditions, and out-of-scope areas. The records repeatedly call out modified files and preserve them rather than overwrite them. This is aligned with the skill's non-negotiable preservation rules.

The evidence quality varies by run. Baseline snapshots and status logs exist, but the first title, initial Stop, and Stop-generation runs lack complete final handoffs. Some baseline records conflict: Run 01 has a PASS output file while its current status says checks pending; Run 03 has a baseline PASS file while its current status says baseline check not yet run. Those inconsistencies should remain visible rather than be silently normalized.

## Recovery behavior

Both recovery runs explicitly chose not to modify source already present as dirty worktree changes. This is a successful preservation decision and focused verification behavior. It should be described as recovery/verification, not as independent implementation.

## What the experiment demonstrates

- The skill articulates a bounded workflow for evidence-based changes and safe treatment of pre-existing work.
- The run records show architecture mapping, objectives, plans, baseline copies, and focused verification scripts.
- The title recovery records a SQLite/API/search check on test data.
- The Stop recovery records a normal and active-cancellation mocked endpoint test, including persistence and cleanup assertions.
- The recovery reports explicitly separate pre-existing code from run-owned changes and disclose missing browser coverage and cooperative cancellation limits.

## What it does not demonstrate

- That an agent autonomously and independently implemented either feature in one of these runs.
- That the full acceptance criteria of the first title or Stop plans were met.
- That UI behavior works in a browser across navigation/accessibility cases.
- That cancellation terminates all underlying tools or reverses side effects.
- That the app is production-ready, multi-process safe, or broadly regression-tested.
- A measurable improvement against a quantitative baseline, or a before/after performance result.

## Provenance and evidence gaps

The original ZIP preserves raw run records, including baselines and the pre-existing diff. It does not include complete final source snapshots or Git history. Run directories have some source baseline copies, but those are historical starting points and do not reconstruct the complete final application. The attribution gap is therefore fundamental to the archive, not something this publication package can repair.


## Additional source runs (December 9–14)

The 16 later records are summarized in package entries 06–21 under `evolution-runs/`. They show several iterative UI refinements and recovery patterns: the Stop control moved from a symbol-only presentation attempt through recovery and CSS/cache refinements; activity/progress work progressed from planning to a focused renderer smoke test, internal scrolling, a taller bounded viewport, and an auto-follow recovery; later runs added a slate/teal theme, widened the desktop conversation column, and added a working indicator while removing the top-bar Memories trigger. A local Whisper composer integration has planning artifacts but no final result. The provider-agnostic image-generation skill is the sole capability/documentation change in this later set.

Recorded checks are mostly focused source assertions, syntax checks, small DOM/behavior smoke tests, and diff whitespace checks. Browser visual or interaction checks are repeatedly marked **NOT RUN**. Six later records have no final `result.md` (the icon-only initial attempt, two activity/progress planning attempts, the local Whisper integration, the initial activity scrolling attempt, and the initial auto-follow attempt); their package notes explicitly retain that incomplete status. No checks were rerun during aggregation.
