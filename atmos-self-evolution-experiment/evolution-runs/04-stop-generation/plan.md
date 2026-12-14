# Plan

1. Prerequisites/dependencies: None; use the existing virtual environment and installed tools only.
2. Target components: `atmos.py`, `web/app.js`, `README.md`; focused tests under `tests/` if feasible. Existing HTML/CSS stop-button edits are already present and should only change if review finds a concrete defect.
3. Implementation: review task cancellation and frontend request lifecycle; make the smallest safe backend correction(s); document request ID and stop API; add fake-agent async endpoint tests without model/API startup; add a focused frontend state test only if existing available tools make it practical.
4. Validation: Python source compile; JS syntax check; focused tests; inspect scoped changes/status and produce a diff relative to this run's baseline.
5. Compatibility/rollback: request IDs remain optional; clients without IDs use server-generated IDs but cannot invoke stop unless they provide their ID. Roll back only changes made after this run if they fail validation; never overwrite baseline user changes.
6. Stop conditions: pause if safe cancellation requires changing external agent/tool behavior or a nontrivial schema/security decision. Out of scope: stopping an unrelated shell process, canceling other users' requests, provider-specific cancellation guarantees, cleanup of generated/user files.
