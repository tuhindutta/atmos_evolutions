# Chat Stop button

**Status: Planning only**

## 1. Overview

Plan a visible Stop button and request-specific cancellation across the browser, SSE stream, backend task, and persistence lifecycle.

## 2. Context

The original objective and architecture notes are preserved alongside this entry point. This summary distinguishes the intended change from what the archived evidence says was actually done.

## 3. Scope

Plan a visible Stop button and request-specific cancellation across the browser, SSE stream, backend task, and persistence lifecycle.

## 4. Evolution type

Capability and architectural lifecycle; frontend interaction.

## 5. Process

The run maps the chat route, event stream, shared asyncio lock, retry loop, frontend SSE parser, composer, and same-origin middleware. It lays out acceptance criteria for active and queued cancellation, retry handling, persistence, completion races, and thread navigation.

## 6. Implementation attribution

No run-owned implementation diff or final result is present. The next Stop-generation run describes a Stop implementation as pre-existing, but provenance cannot be assigned from the archive.

## 7. Verification

baseline-check.txt records `python -m py_compile atmos.py && node --check web/app.js` with exit 0. current_status.md says the baseline check was not yet run; this is an internal record inconsistency. No cancellation behavior test is included in this run directory.

See [verification.md](verification.md) for the evidence-by-evidence account and [baseline-summary.md](baseline-summary.md) for the recorded initial state.

## 8. Outcome

Planning and baseline capture only; the feature objective is not proven complete by this run’s records.

## 9. Limitations

No result.md, final checks, implementation diff, or test output. Criteria include lock-wait cancellation, completion race safety, stale UI event handling, and no partial persistence; these are not demonstrated here.

## 10. Artifacts

Original objective.md, architecture.md, plan.md, current_status.md, baseline-check.txt, and four baseline source files are preserved in the raw ZIP. The original objective, architecture, and plan are copied unchanged here. No original result or implementation diff exists.

The authoritative unmodified evidence is in [raw-artifacts/evolutions.zip](../../raw-artifacts/evolutions.zip). The package’s editorial files do not replace the original records.
