# Objective

- **Request:** Replace raw conversation-thread codes in the sidebar and active conversation header with meaningful words.
- **Evolution type:** Capability / user-interface behavior.
- **Scope:** Derive each saved thread's display title from its first user message; preserve internal thread IDs for routing and storage. Keep readable labels for the default and unsent/new conversations.
- **Acceptance criteria:**
  1. Existing threads display a concise title based on the first user message rather than any portion of the thread ID.
  2. Selecting a thread shows the same title in the active-thread header.
  3. Search results and newly saved conversations continue to render correctly; raw IDs remain available internally as data attributes/API thread IDs.
  4. Threads without a title use a human-readable fallback, not a code.
  5. Focused validation passes for title lookup, title formatting, JavaScript syntax, and Python syntax.
- **Verification:** Python compile check; JavaScript syntax check if Node is available; temporary SQLite test covering title lookup and ordering; source/diff review. Test artifacts remain in this run directory.
- **Constraints:** Preserve pre-existing worktree changes; do not inspect or copy secrets; no external service actions or dependency installation.
