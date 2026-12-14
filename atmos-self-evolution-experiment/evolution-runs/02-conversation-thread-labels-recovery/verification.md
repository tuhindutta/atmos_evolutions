# Verification: Conversation thread-labels recovery

## Recorded checks

verify_titles.py checks first user prompt selection over later prompts, a title mapping for several threads including default, the additive thread_titles API field while preserving threads and matches, and search results. sqlite-api-check.txt records three PASS lines. result.md reports Python syntax, node --check, git diff --check, and byte-for-byte baseline comparisons as PASS. The header and fallback behavior were source-inspected, not browser-tested.

## Evidence location

Original logs, scripts, and status records are preserved under `evolutions/20261205-220904-conversation-thread-labels-recovery/` in [the original archive](../../raw-artifacts/evolutions.zip). Any script copied into this folder is byte-for-byte identical to the original archive member.

## Evidence boundary

No browser test. Test evidence is narrow and report-based; exact output files for syntax and diff checks are empty, while current_status/result record those checks as passing. The final Git status remains dirty because pre-existing changes and an untracked generated wrapper were preserved.
