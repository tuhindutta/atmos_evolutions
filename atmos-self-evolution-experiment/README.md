# Atmos self-evolution experiment: evidence package

This package organizes the supplied evolution records for engineers, AI researchers, and readers of a related engineering article. It aims to make the record understandable and inspectable without implying that more implementation or validation occurred than the evidence supports.

## What Atmos means here

The supplied records describe Atmos as an agent application with a FastAPI backend in `atmos.py`, a browser interface in `web/`, agent/tool integration, and SQLite-backed conversation memory in `agents/sqlite_memory.py`. The ZIP does not include the complete project checkout, a versioned source tree, or a commit history. This description is limited to the architecture notes and snapshots in the supplied artifacts.

## What “self-evolution” means in this experiment

The attached Atmos evolution skill defines a repeatable workflow for changing Atmos itself: classify the objective, inspect the current project and its state, establish a baseline, plan a bounded change, modify the actual owning files, verify the result, recover safely if needed, and report evidence and limitations. It is a workflow for agent-directed project evolution. The artifacts do not, by themselves, prove autonomous source-code authorship or measurable self-improvement.

## Why these runs were conducted

The original ZIP concerns conversation-thread labels and chat cancellation. The later runs extend the experiment with Stop-control presentation, progress and activity rendering/scrolling, local Whisper dictation planning, a provider-agnostic image-generation skill, theme and layout refinements, and a persistent working indicator. Several runs capture planning and baseline inspection; recovery records distinguish pre-existing changes from scoped corrections.

## Findings at a glance

The package now represents 21 runs: five older runs preserved in the original ZIP and 16 additional run directories supplied separately under `evolutions/`. The older five remain as previously assessed: two verification recoveries, two planning-only runs, and one partially completed review of pre-existing Stop changes. The 16 added records range from planning-only attempts and recovery checks to scoped UI changes and a capability-skill addition. Their dispositions are listed below. Claims below come from run records and were not rerun while preparing this package.

| Run | Status | Main evidence-based conclusion |
|---|---|---|
| [01 Conversation thread titles](evolution-runs/01-conversation-thread-titles/README.md) | Planning only | Objective, architecture, plan, and baseline syntax results are present; no final result or attributable implementation diff. |
| [02 Thread-label recovery](evolution-runs/02-conversation-thread-labels-recovery/README.md) | Verification only | A SQLite/API/search test and syntax/diff checks are reported passing for code already present before the recovery. |
| [03 Chat Stop button](evolution-runs/03-chat-stop-button/README.md) | Planning only | Detailed cancellation plan and baseline syntax check; no final result or attributable implementation diff. |
| [04 Stop generation](evolution-runs/04-stop-generation/README.md) | Partially completed | A pre-existing Stop implementation was inspected and baselined; further lifecycle tests/docs were planned, but no final result is included. |
| [05 Chat Stop-control recovery](evolution-runs/05-chat-stop-control-recovery/README.md) | Verification only | Mocked normal and active-cancellation paths passed according to recorded outputs; browser interaction was not run, and source edits were pre-existing. |

### Additional source runs added to the package

| Package entry | Source run | Disposition | Summary |
|---|---|---|---|
| [06-icon-only-chat-stop](evolution-runs/06-icon-only-chat-stop/README.md) | `20261209-204828-icon-only-chat-stop` | Planning only | Symbol-only Stop control objective; no final handoff. |
| [07-icon-only-stop-recovery](evolution-runs/07-icon-only-stop-recovery/README.md) | `20261209-205000-icon-only-stop-recovery` | Verification only | Existing icon-only control verified; browser check not run. |
| [08-icon-stop-render](evolution-runs/08-icon-stop-render/README.md) | `20261209-205345-icon-stop-render` | Scoped refinement | CSS icon, legacy-text suppression, cache refresh; browser check not run. |
| [09-separate-progress-ui](evolution-runs/09-separate-progress-ui/README.md) | `20261209-205959-separate-progress-ui` | Planning only | Separate visible progress from collapsed activity; no final handoff. |
| [10-chat-activity-polish](evolution-runs/10-chat-activity-polish/README.md) | `20261209-210041-chat-activity-polish` | Planning only | Activity/progress presentation plan; no final handoff. |
| [11-polished-activity-progress-ui](evolution-runs/11-polished-activity-progress-ui/README.md) | `20261209-210343-polished-activity-progress-ui` | Completed scoped refinement | Accessibility/live semantics and asset keys; browser and screen-reader checks not run. |
| [12-local-whisper-chat-dictation](evolution-runs/12-local-whisper-chat-dictation/README.md) | `20261210-224100-local-whisper-chat-dictation` | Incomplete | Local Whisper integration objective and plan; no final result. |
| [13-provider-agnostic-image-generation-skill](evolution-runs/13-provider-agnostic-image-generation-skill/README.md) | `20261211-211551-provider-agnostic-image-generation-skill` | Completed | Provider-agnostic image-generation skill reported discoverable. |
| [14-activity-feed-scroll](evolution-runs/14-activity-feed-scroll/README.md) | `20261214-215703-activity-feed-scroll` | Planning/baseline only | Bounded internal activity scrolling objective; no final result. |
| [15-activity-feed-scroll-recovery](evolution-runs/15-activity-feed-scroll-recovery/README.md) | `20261214-215935-activity-feed-scroll-recovery` | Completed recovery | Activity card no longer forces outer conversation scrolling. |
| [16-taller-activity-window](evolution-runs/16-taller-activity-window/README.md) | `20261214-220319-taller-activity-window` | Completed scoped refinement | Activity viewport height raised to `min(400px, 50vh)`. |
| [17-activity-auto-follow](evolution-runs/17-activity-auto-follow/README.md) | `20261214-220842-activity-auto-follow` | Planning/baseline only | Activity auto-follow plan; no final result. |
| [18-activity-auto-follow-recovery](evolution-runs/18-activity-auto-follow-recovery/README.md) | `20261214-221050-activity-auto-follow-recovery` | Completed recovery | Auto-follow state-owner mismatch corrected; focused behavior check reported passing. |
| [19-calm-slate-teal-theme](evolution-runs/19-calm-slate-teal-theme/README.md) | `20261214-221547-calm-slate-teal-theme` | Completed | Slate/teal theme and contrast checks reported passing. |
| [20-widen-chat-content](evolution-runs/20-widen-chat-content/README.md) | `20261214-222221-widen-chat-content` | Completed | Desktop message/composer width increased to 1080px. |
| [21-working-indicator-remove-memories](evolution-runs/21-working-indicator-remove-memories/README.md) | `20261214-222706-working-indicator-remove-memories` | Completed | Persistent working indicator added; top-bar Memories trigger removed. |

## Package guide

- [Architecture](architecture.md) explains the skill workflow and the components discussed in the run records.
- [Experiment analysis](experiment-analysis.md) compares planning, implementation attribution, verification, recovery, and limitations across all runs.
- [Reproducibility](reproducibility.md) explains what a reader can and cannot replay with this package.
- [PUBLICATION_REVIEW.md](PUBLICATION_REVIEW.md) records the editorial quality review, provenance, assumptions, and unresolved issues.
- `evolution-runs/` provides a consistent entry point for each of the 21 represented runs. The first five refer to records preserved in the original ZIP; entries 06–21 include copies of the supplied additional run records and selected logs/scripts. Complete baseline snapshots are included under `raw-artifacts/evolutions/`. Original objective, architecture, plan, and completed result files are copied without edits when present. Missing source records are explicitly identified.
- `raw-artifacts/` contains the byte-for-byte original ZIP and skill plus a full copy of the 16 later source run directories under `raw-artifacts/evolutions/` (excluding generated Python bytecode caches). Treat these as the provenance sources. Checksums and scope are recorded in `raw-artifacts/README.md`.

## How to inspect evidence

Start with a run's README, then compare its original objective and plan with its baseline summary, verification record, and result. The `implementation.diff` files intentionally state when no run-owned diff is available. In particular, the `pre-existing.diff` under Run 04 is **not** an implementation diff for that run; its original archive record calls it pre-existing. Original baselines, logs, scripts, and the complete pre-existing diff remain in the untouched ZIP.

A verification claim is scoped to the test that produced it. The title test exercises SQLite title mapping, API response shape, and search. The cancellation script uses fake agent/memory components and ASGI transport for a normal response and an active cancellation. Neither is a browser test or a substitute for checking the full production project.

## Important provenance statement

The recovery run records explicitly say that the relevant source modifications existed before those runs began and were left unchanged. Earlier snapshots show different project states, but there is no complete run-owned source diff or Git history that proves which earlier action authored the changes. This package therefore makes no claim that a specific run independently implemented either feature. The historical ZIP is preserved unchanged so readers can inspect the original evidence and execution records.
