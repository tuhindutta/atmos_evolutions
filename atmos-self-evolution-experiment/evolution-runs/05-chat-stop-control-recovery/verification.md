# Verification: Chat Stop-control recovery

## Recorded checks

verify_cancel.py uses FakeAgent/FakeMemory and httpx ASGI transport. The normal path asserts HTTP 200, final answer, one persisted turn, and lock release. The active cancel path waits for the agent to start, calls the request-specific cancel endpoint, then asserts cancelling status, a cancelled event, no final event, no persisted turn, lock release, and an empty job registry. verification-output.txt records both cases PASS. final-checks.txt records Python parsing, node --check, and git diff --check PASS. Browser/manual interaction is explicitly NOT RUN.

## Evidence location

Original logs, scripts, and status records are preserved under `evolutions/20261205-222723-chat-stop-control/` in [the original archive](../../raw-artifacts/evolutions.zip). Any script copied into this folder is byte-for-byte identical to the original archive member.

## Evidence boundary

Does not prove browser behavior, cancellation while waiting for the lock, client disconnect cleanup, completion/Stop race behavior, repeated/unknown IDs, or termination of synchronous operations. The result warns that asyncio cancellation may not terminate a synchronous tool/subprocess already running.
