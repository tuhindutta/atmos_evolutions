# Plan

1. Prerequisites/dependencies: None.
2. Target: add `.atmos/skills/image-generation/SKILL.md`; keep all other project files unchanged.
3. Steps: capture absent baseline; write skill through the Atmos resource tool; rediscover and read it back; inspect content and worktree.
4. Verification: ensure the resource is listed/readable and skill is provider-neutral, does not assume provider/tool access, and specifies truthful completion reporting. No external service/API checks.
5. Rollback: if content is incorrect, correct only the new skill; if removal is needed, remove only this run's new skill. Stop if a concurrent conflicting edit appears. Out of scope: creating/running provider scripts, API calls, keys, packages, or altering desktop artifacts.

## Scope adjustment
Repository inspection showed `.gitignore` explicitly ignores all new skills except named allowlisted directories. To make the requested skill a durable project change rather than a local ignored file, add a narrow `.gitignore` allowlist for only `.atmos/skills/image-generation/`. Baseline for `.gitignore` captured before editing; no existing modification was present.
