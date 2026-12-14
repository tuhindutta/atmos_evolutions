# Chat Stop-control recovery

**Status: Verification only**

## 1. Overview

Verify the pre-existing Stop workflow using a fake runtime and preserve the dirty worktree without rewriting it.

## 2. Context

The original objective and architecture notes are preserved alongside this entry point. This summary distinguishes the intended change from what the archived evidence says was actually done.

## 3. Scope

Verify the pre-existing Stop workflow using a fake runtime and preserve the dirty worktree without rewriting it.

## 4. Evolution type

Capability and orchestration/lifecycle.

## 5. Process

The run inspected the API/UI wiring, copied the four pre-modified target files into the baseline, exercised normal and active-cancel ASGI paths, ran syntax and whitespace checks, and compared files to the baseline.

## 6. Implementation attribution

No source changes were made by this run. Its result.diff explicitly says no run-owned source diff; the Stop changes existed in the working tree before it started.

## 7. Verification

verify_cancel.py uses FakeAgent/FakeMemory and httpx ASGI transport. The normal path asserts HTTP 200, final answer, one persisted turn, and lock release. The active cancel path waits for the agent to start, calls the request-specific cancel endpoint, then asserts cancelling status, a cancelled event, no final event, no persisted turn, lock release, and an empty job registry. verification-output.txt records both cases PASS. final-checks.txt records Python parsing, node --check, and git diff --check PASS. Browser/manual interaction is explicitly NOT RUN.

See [verification.md](verification.md) for the evidence-by-evidence account and [baseline-summary.md](baseline-summary.md) for the recorded initial state.

## 8. Outcome

Focused mocked verification of two stream paths in a pre-existing implementation; no application changes authored by this recovery.

## 9. Limitations

Does not prove browser behavior, cancellation while waiting for the lock, client disconnect cleanup, completion/Stop race behavior, repeated/unknown IDs, or termination of synchronous operations. The result warns that asyncio cancellation may not terminate a synchronous tool/subprocess already running.

## 10. Artifacts

Original objective, architecture, current_status, plan, result, result.diff, final-checks, verification-output, verify_cancel.py, and four baseline source snapshots are in the raw ZIP. Selected original records and the verification script are copied here unchanged.

The authoritative unmodified evidence is in [raw-artifacts/evolutions.zip](../../raw-artifacts/evolutions.zip). The package’s editorial files do not replace the original records.
