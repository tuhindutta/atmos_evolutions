# Reproducibility and inspection guide

## What this package contains

The package contains a byte-for-byte copy of the original evolution ZIP and the original SKILL.md in `raw-artifacts/`. That ZIP contains 80 entries and five run directories, with baseline snapshots, two Python verification scripts, one pre-existing Stop diff, and a SQLite test database. Sixteen additional run directories were supplied separately under `evolutions/` and are represented as entries 06–21 in `evolution-runs/`; their original objective, architecture, plan, status, result, diffs, scripts, and small check outputs are copied where present. The later source tree, including baseline snapshots, is also copied under `raw-artifacts/evolutions/`; generated Python bytecode caches are excluded.

This is not a full Atmos checkout. The archive lacks the complete source tree, commit history, dependency lock, exact project setup, and final source state for all runs. A compatible Atmos checkout is required to execute the verification scripts because they import `atmos` and `agents.sqlite_memory` from the current working directory.

## Prerequisites and assumptions visible in the records

The records describe a Python environment with FastAPI and related project dependencies, an installed `.venv`, Node.js for JavaScript syntax checks, and (for the title check) the project's SQLite memory module. The Stop script imports `httpx`. Exact package versions, a lockfile, and a complete setup command are not in the artifact ZIP. Do not infer or install versions based on this package alone.

The Stop check uses a fake agent and memory adapter with an ASGI transport, so its recorded check does not require external model credentials. The title test constructs SQLite test data in the run directory. Both tests assume the source APIs match the archived scripts.

## Inspect a run

For each directory under `evolution-runs/` (21 entries total):

1. Read README.md for the editorial status and scope.
2. Compare objective.md and plan.md, which are copied from the original ZIP where present.
3. Read baseline-summary.md for the exact recorded starting state and caveats.
4. Read verification.md and result.md. A PASS is only as broad as the named check.
5. Inspect implementation.diff. If it says no attributable diff is available, do not treat a pre-existing diff as run output.
6. For original files and snapshots, use the unmodified ZIP in raw-artifacts/evolutions.zip. Its internal paths are listed in the original archive and preserved byte-for-byte.

Run 04 includes a separately copied file named pre-existing.diff for convenience. It is an exact copy of the archive's preexisting.diff and must not be interpreted as Run 04's implementation.

## Available verification scripts

### Conversation-title SQLite/API check

The included script is `evolution-runs/02-conversation-thread-labels-recovery/verify_titles.py`. The original result record gives the command:

    .venv/bin/python .atmos/evolutions/20261205-220904-conversation-thread-labels-recovery/verify_titles.py

That exact path is from the original Atmos checkout and its original evolution directory. The publication package relocates a copy of the script, so that original command will work only in the original checkout where that path exists. A compatible Atmos checkout must be the current working directory because the script adds `Path.cwd()` to Python's import path. The script derives its SQLite file location from its own location and writes `titles-test.sqlite3`; run it in a disposable copy of the publication package if you want to keep the published package unchanged. The original binary fixture remains in the ZIP and is not copied as a separate top-level artifact.

The script asserts first-prompt title mapping, that later turns do not replace titles, preservation of `threads` and `matches` while `thread_titles` is added, and search returning the relevant thread/title. It prints three PASS lines on success. The source record does not provide an external checkout URL or a dependency installation recipe.

### Chat-cancellation mocked ASGI check

The included script is `evolution-runs/05-chat-stop-control-recovery/verify_cancel.py`. The original result record gives the command:

    .venv/bin/python .atmos/evolutions/20261205-222723-chat-stop-control/verify_cancel.py

As above, the path assumes the original checkout and original run directory. The test imports `atmos` from the current working directory and requires project dependencies plus `httpx`. It uses fake agent/memory objects and ASGI transport; it does not contact a model provider. Its two assertions cover a normal response and cancellation after the fake agent begins. Successful execution prints two PASS lines.

### Syntax and whitespace checks

The archive records these checks as passing in specific run contexts:

- `node --check web/app.js`
- Python parsing/compilation of `atmos.py`, and in the Stop recovery also `agents/master_agent.py`
- `git diff --check` or the scoped form recorded in the result

Some original files record only outputs/status, not exact executable command strings. Do not infer an exact command from an empty output file. The baseline checks in Runs 01, 03, and 04 are baseline checks, not proof of feature behavior.

## What exact reproduction cannot establish

Even if the scripts pass against a compatible checkout, that would reproduce only those narrow checks. It would not establish browser rendering, accessibility behavior, all cancellation races, lock-wait cancellation, disconnect cleanup, multi-worker state handling, provider/tool interruption, or rollback of external side effects. The original checks were reported by the archived run records and were not rerun while assembling this publication package.

## Missing information needed for full reproduction

- A complete Atmos repository revision matching the baseline snapshots.
- Git commit history or a verified run-owned diff showing who introduced each feature and when.
- Exact dependency versions and installation/setup instructions.
- Final source snapshots corresponding to the recovered behavior.
- Browser automation/manual test records.
- Tests for the unverified title and cancellation acceptance criteria.
- Deployment topology confirmation beyond the records' single-process assumption.

The right conclusion is partial reproducibility: the evidence scripts and their stated assertions are inspectable, but the full project state and entire experiment cannot be reconstructed from this package alone.


## Additional run records

Entries 06–21 document source runs from December 9–14. Their README and verification summaries classify each record as planning-only, incomplete, recovery/verification, or completed based on the supplied result/status artifacts. Original check outputs and scripts are copied when present, but results were not rerun. The complete source records and baseline snapshots are preserved under `raw-artifacts/evolutions/`, except generated Python bytecode caches.
