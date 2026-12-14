# Objective

Add a visible Stop button to Atmos chat so a user can stop work during a response, with cancellation propagated from browser to the individual backend agent run.

- Evolution types: capability and architectural lifecycle.
- Scope: chat composer UI, chat request API, task cancellation, and response/persistence behavior.
- Acceptance criteria:
  1. Stop is visible only while a chat is active and gives immediate feedback when clicked.
  2. The active agent task is canceled server-side, including while waiting for the shared runtime lock; the request stream terminates with a distinct cancellation event.
  3. Cancellation is not retried as an agent failure and partial answers are not saved as completed turns.
  4. A normal completion racing with Stop remains a normal completed answer.
  5. UI navigation or late events cannot place a response in a different thread.
  6. Focused checks validate the changed behavior; no unrelated tracked or pre-existing untracked files are modified.
- Verification: focused Python behavior tests, Python compile check, JavaScript syntax check, Git scoped diff/status review.
- Constraints: preserve same-origin protections, keep shared-agent request serialization, do not install dependencies or contact external services. Cancellation is cooperative; already-running sync tools and external side effects may not be reversible.
