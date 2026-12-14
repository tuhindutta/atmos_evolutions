# Raw evidence and provenance

This directory preserves the source materials used to prepare the reader-facing package.

- `evolutions.zip` is a byte-for-byte copy of the uploaded archive. SHA-256: `074379269f0d7ec556ee9573205cb4e910b13d706f554b57fc09a87fb3b0c23e`.
- `SKILL.md` is a byte-for-byte copy of the uploaded evolution skill. SHA-256: `0a030d7921adb23c11a1270de4b2b5974adca295cd06b75cdc520742ff03b4bf`.
- The archive has 80 entries, including directory entries, and five run directories. Its full entry manifest is below. The separate supplied `evolutions/` directory contains 16 later runs (December 9–14); those were not part of this ZIP. A full copy of those 16 run trees is preserved under `raw-artifacts/evolutions/` with generated `pycache` directories and `.pyc` files excluded. Reader-facing summaries and selected logs/scripts are also organized in `../evolution-runs/06` through `21`.
- The archive's `preexisting.diff` is preserved under Run 04 in a clearly named convenience copy, but its authoritative copy is in the original ZIP.
- The SQLite test fixture is preserved inside the original ZIP. It is not copied as a loose database into the publication package; the title verification script creates its own run-local SQLite data.

The original ZIP and SKILL.md are preserved byte-for-byte. The later `evolutions/` source tree is copied with its run structure intact, excluding only generated Python bytecode caches. Reader-facing documentation elsewhere in the package is editorial material, not original execution evidence.

## Original ZIP entry manifest

- evolutions/
- evolutions/20261205-220628-conversation-thread-titles/
- evolutions/20261205-220628-conversation-thread-titles/objective.md
- evolutions/20261205-220628-conversation-thread-titles/architecture.md
- evolutions/20261205-220628-conversation-thread-titles/current_status.md
- evolutions/20261205-220628-conversation-thread-titles/plan.md
- evolutions/20261205-220628-conversation-thread-titles/baseline-checks.txt
- evolutions/20261205-220628-conversation-thread-titles/baseline/
- evolutions/20261205-220628-conversation-thread-titles/baseline/atmos.py
- evolutions/20261205-220628-conversation-thread-titles/baseline/agents/
- evolutions/20261205-220628-conversation-thread-titles/baseline/agents/sqlite_memory.py
- evolutions/20261205-220628-conversation-thread-titles/baseline/web/
- evolutions/20261205-220628-conversation-thread-titles/baseline/web/app.js
- evolutions/20261205-222723-chat-stop-control/
- evolutions/20261205-222723-chat-stop-control/verify_cancel.py
- evolutions/20261205-222723-chat-stop-control/baseline/
- evolutions/20261205-222723-chat-stop-control/baseline/atmos.py
- evolutions/20261205-222723-chat-stop-control/baseline/web/
- evolutions/20261205-222723-chat-stop-control/baseline/web/app.js
- evolutions/20261205-222723-chat-stop-control/baseline/web/index.html
- evolutions/20261205-222723-chat-stop-control/baseline/web/styles.css
- evolutions/20261205-222723-chat-stop-control/objective.md
- evolutions/20261205-222723-chat-stop-control/architecture.md
- evolutions/20261205-222723-chat-stop-control/current_status.md
- evolutions/20261205-222723-chat-stop-control/plan.md
- evolutions/20261205-222723-chat-stop-control/final-checks.txt
- evolutions/20261205-222723-chat-stop-control/verification-output.txt
- evolutions/20261205-222723-chat-stop-control/result.md
- evolutions/20261205-222723-chat-stop-control/result.diff
- evolutions/20261205-222344-stop-generation/
- evolutions/20261205-222344-stop-generation/baseline/
- evolutions/20261205-222344-stop-generation/baseline/atmos.py
- evolutions/20261205-222344-stop-generation/baseline/web/
- evolutions/20261205-222344-stop-generation/baseline/web/app.js
- evolutions/20261205-222344-stop-generation/baseline/web/index.html
- evolutions/20261205-222344-stop-generation/baseline/web/styles.css
- evolutions/20261205-222344-stop-generation/baseline/notes.md
- evolutions/20261205-222344-stop-generation/preexisting.diff
- evolutions/20261205-222344-stop-generation/preexisting-stat.txt
- evolutions/20261205-222344-stop-generation/initial-status.txt
- evolutions/20261205-222344-stop-generation/project-files.txt
- evolutions/20261205-222344-stop-generation/evidence.txt
- evolutions/20261205-222344-stop-generation/baseline-checks.txt
- evolutions/20261205-222344-stop-generation/objective.md
- evolutions/20261205-222344-stop-generation/architecture.md
- evolutions/20261205-222344-stop-generation/current_status.md
- evolutions/20261205-222344-stop-generation/plan.md
- evolutions/20261205-222211-chat-stop-button/
- evolutions/20261205-222211-chat-stop-button/baseline-check.txt
- evolutions/20261205-222211-chat-stop-button/objective.md
- evolutions/20261205-222211-chat-stop-button/current_status.md
- evolutions/20261205-222211-chat-stop-button/architecture.md
- evolutions/20261205-222211-chat-stop-button/plan.md
- evolutions/20261205-222211-chat-stop-button/baseline/
- evolutions/20261205-222211-chat-stop-button/baseline/atmos.py
- evolutions/20261205-222211-chat-stop-button/baseline/web/
- evolutions/20261205-222211-chat-stop-button/baseline/web/app.js
- evolutions/20261205-222211-chat-stop-button/baseline/web/index.html
- evolutions/20261205-222211-chat-stop-button/baseline/web/styles.css
- evolutions/20261205-220904-conversation-thread-labels-recovery/
- evolutions/20261205-220904-conversation-thread-labels-recovery/final-review.txt
- evolutions/20261205-220904-conversation-thread-labels-recovery/verify_titles.py
- evolutions/20261205-220904-conversation-thread-labels-recovery/baseline/
- evolutions/20261205-220904-conversation-thread-labels-recovery/baseline/web/
- evolutions/20261205-220904-conversation-thread-labels-recovery/baseline/web/app.js
- evolutions/20261205-220904-conversation-thread-labels-recovery/baseline/agents/
- evolutions/20261205-220904-conversation-thread-labels-recovery/baseline/agents/sqlite_memory.py
- evolutions/20261205-220904-conversation-thread-labels-recovery/baseline/atmos.py
- evolutions/20261205-220904-conversation-thread-labels-recovery/titles-test.sqlite3
- evolutions/20261205-220904-conversation-thread-labels-recovery/objective.md
- evolutions/20261205-220904-conversation-thread-labels-recovery/architecture.md
- evolutions/20261205-220904-conversation-thread-labels-recovery/current_status.md
- evolutions/20261205-220904-conversation-thread-labels-recovery/plan.md
- evolutions/20261205-220904-conversation-thread-labels-recovery/sqlite-api-check.txt
- evolutions/20261205-220904-conversation-thread-labels-recovery/python-syntax-check.txt
- evolutions/20261205-220904-conversation-thread-labels-recovery/javascript-syntax-check.txt
- evolutions/20261205-220904-conversation-thread-labels-recovery/diff-check.txt
- evolutions/20261205-220904-conversation-thread-labels-recovery/final-git-status.txt
- evolutions/20261205-220904-conversation-thread-labels-recovery/result.md
- evolutions/20261205-220904-conversation-thread-labels-recovery/result.diff


## Additional source-run copy

`evolutions/` contains the complete supplied directory structure for the 16 later runs, including original objective/architecture/plan/status/result records, baselines, diffs, scripts, and verification outputs. Generated Python bytecode caches are omitted. The sibling `evolution-runs/06`–`21` entries provide normalized summaries without replacing these source artifacts.
