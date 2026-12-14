# Result

Outcome: completed. Added the provider-agnostic image-generation skill at `.atmos/skills/image-generation/SKILL.md` and a narrow `.gitignore` exception so the new skill is included in project changes.

## Acceptance criteria

- PASS — Skill discoverable: listed as `skills/image-generation/SKILL.md` by `list_atmos_resources(category="skills")`.
- PASS — Full skill readable: `read_atmos_resource` returned the complete file.
- PASS — Provider agnostic: selects an actually available compatible image capability; does not assume vendor, model, API, or credentials.
- PASS — Safe and useful workflow: covers prompt ambiguity, secure credentials, tidy isolated local setup if needed, output handling, artifact verification, and honest failure/success reporting.
- PASS — Scope preserved: no provider API request, key inspection, package installation, or unrelated file modification. Existing unrelated untracked file preserved.
- PASS — Persistence: `.gitignore` allows only this skill directory through the custom-skill ignore rule.

## Checks

- `git status --short --branch` — initial state recorded, including an unrelated pre-existing untracked file.
- Atmos skill discovery and readback — passed.
- No external image generation test was run; the change is skill documentation and an API call was unnecessary.

## Changed files

- Updated `.gitignore` with an allowlist for `.atmos/skills/image-generation/`.
- Added `.atmos/skills/image-generation/SKILL.md`.

## Risks / rollback

The skill cannot provide an image tool or credentials where the runtime has none; it explicitly says to report that limitation. Rollback status: no rollback needed. The unrelated pre-existing untracked file was left untouched.
