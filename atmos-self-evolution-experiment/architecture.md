# Architecture and evolution workflow

## Scope of this description

This page reconstructs only the workflow and components named in the supplied Atmos skill and evolution records. It is not a full system architecture: the original project checkout, dependency lockfile, complete source tree, and commit history are not part of the ZIP. The run notes identify relevant files and behavior, and those claims are linked to the archived records in `raw-artifacts/evolutions.zip`.

## Evolution workflow from the skill

The skill treats evolution as an evidence-based change to Atmos itself. A request may cover one or more categories:

- **Cognitive:** reasoning or planning behavior.
- **Capability:** tools, skills, agents, or integrations.
- **Architectural:** orchestration, state, memory, or lifecycle.
- **Performance:** measured execution quality, latency, or resource use.

A run is expected to proceed through these stages:

1. **Inspect and define.** Read Git status and applicable project instructions, identify unrelated work, define scope and measurable acceptance criteria, and create a unique local-time run directory under `.atmos/evolutions/`.
2. **Orient and baseline.** Trace relevant behavior through the real project components and harness. Record evidence, needed changes, constraints, initial status, and useful baseline checks. Copy only in-scope files that may change into a baseline, excluding secrets, dependencies, caches, and generated runtime data.
3. **Plan.** Name prerequisites, target components, ordered implementation steps, validation, compatibility, rollback, stop conditions, and out-of-scope areas.
4. **Implement in owning files.** Change the actual project locations responsible for the behavior; integrate callers, schemas, registries, tests, and docs when required. Avoid parallel scaffolds and unrelated cleanup.
5. **Review and verify.** Compare the final work to pre-run state, inspect scope and secrets, run focused checks followed by broader relevant checks, record `PASS`, `FAIL`, or `NOT RUN`, and recover only run-owned changes when safe.
6. **Hand off truthfully.** Produce a scoped review diff and result record with changed files, acceptance results, checks, unresolved risks, and recovery state. Do not claim completion unless the requested implementation and required criteria are complete.

The skill also states boundaries: preserve secrets; do not overwrite, stage, commit, publish, push, merge, or make external service changes without explicit authorization; do not attribute pre-existing changes to a run; preserve unrelated work; do not claim unverified improvement; and keep all run artifacts beneath that run's directory.

## Components described by the artifacts

### Conversation labels

- `agents/sqlite_memory.py` stores turns and lists threads. The recovery notes describe a query that maps a thread to its first user prompt.
- `atmos.py` serves `GET /api/threads`; the described API adds a `thread_titles` mapping while retaining `threads` and `matches`.
- `web/app.js` renders sidebar entries and the active-thread header. Thread IDs remain keys for API calls, data attributes, and local storage; a prompt-derived label is intended for display.
- `web/styles.css` already truncates long labels with ellipsis, according to the initial architecture record.

### Chat cancellation

- `atmos.py` creates a FastAPI application and an `AgentRuntime`. The records describe `POST /api/chat` as a server-sent event stream, with agent use serialized by an `asyncio.Lock` and completed turns persisted through a memory adapter.
- The pre-existing Stop diff describes `ChatJob` records, request IDs, a worker task feeding an asyncio queue, and `POST /api/chat/{request_id}/cancel`.
- `web/app.js` owns request submission and SSE parsing; the described change sends the request ID, calls the cancellation endpoint, handles a `cancelled` event, and restores the chat state.
- `web/index.html` and `web/styles.css` hold the Stop control and its interaction states.
- The run notes assume a single-process local app for in-memory cancellation state. They explicitly do not establish hard termination of synchronous work or external side effects.

## Mermaid workflow

The following flow depicts the workflow in the skill, not proof that every archived run completed every stage.

```mermaid
flowchart TD
    A[User objective] --> B[Inspect instructions and Git state]
    B --> C[Define scope and acceptance criteria]
    C --> D[Inspect architecture and baseline]
    D --> E[Write bounded plan]
    E --> F[Implement in owning project files]
    F --> G[Run focused and broader checks]
    G --> H{Acceptance criteria met?}
    H -- Yes --> I[Review scoped diff and report]
    H -- No --> J[Diagnose, safely recover, or report blocker]
    J --> I
    I --> K[Truthful handoff]
```

## Preservation and recovery

The skill uses the initial Git state as a safety boundary. Existing modifications and untracked files are recorded and preserved. A run should not overwrite overlapping changes; if ownership or separation is unclear, it should ask how to proceed. Rollback is limited to run-owned files whose current contents still match the run's known version. If concurrent changes are detected, preserve the file and report the conflict. This distinction matters in this archive: two recovery reports state that the feature edits were pre-existing, so the appropriate outcome was verification and preservation rather than claiming authorship.

## Reporting model

A result is expected to connect each acceptance criterion to a command or observable evidence and label it `PASS`, `FAIL`, or `NOT RUN`. A skipped browser check is not a pass. A baseline syntax check does not establish feature correctness. A source diff is attributable only when it is created against that run's baseline and excludes prior changes. The archived recoveries follow the attribution principle; several earlier runs lack a complete final report.
