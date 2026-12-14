# Objective

Add a visible Stop control to Atmos chat so a user can interrupt the currently running assistant response instead of waiting for completion.

- Evolution types: capability and architectural lifecycle; frontend interaction.
- Scope: browser chat UI, backend chat streaming/cancellation lifecycle, user-facing API documentation, focused tests if feasible.
- Acceptance criteria:
  1. A Stop control appears only while a chat request is active, and issuing stop cancels that request without allowing a later completion to be presented as successful.
  2. The backend exposes an idempotent cancellation action associated with a specific request, and safely cleans up task/job state for cancellation, normal completion, and client disconnect.
  3. A cancelled turn is not persisted as a completed assistant turn; the UI clearly reports that it stopped and restores chat controls.
  4. Normal chat submission and completion remain intact; compatibility is retained for clients omitting request IDs.
  5. Focused backend and frontend syntax/tests pass, or any unavailable check is explicitly reported.
- Constraints: preserve all pre-existing worktree changes; no commit, network calls, dependency installation, or secret access. The existing dirty target files already contain an in-progress implementation and must be preserved while reviewed.
