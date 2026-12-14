# Current status

## Evidence
- Initial Git state: `## main...origin/main` with one untracked `.master_agent_8082api.48842.e1c2816e3ab2427792895c1bf8ee23e9.e763o_36.py` file. This is unrelated and must be preserved.
- Existing skills discovered: `evolution` and `mcp`; the evolution workflow was read in full.
- `.atmos/skills/image-generation/SKILL.md` did not exist before this run; recorded as absent in `baseline/`.
- No API key or provider call is needed for creating/verifying skill documentation.

## Changes needed
Add focused, provider-neutral instructions for image requests, including tool/capability selection, prompt handling, safe persistence of artifacts, honest verification, and fallback when image generation is unavailable.

## Constraints
Do not access `.env`, make network calls, install dependencies, alter prior desktop files, or imply the skill itself creates provider access.

## Progress / checks
- Baseline check: `git status --short --branch` — completed; unrelated untracked file noted above.
- Skill target status: absent before change.
- Implementation: created `.atmos/skills/image-generation/SKILL.md` through the Atmos resource tool.
- Discovery check: `list_atmos_resources(category="skills")` lists `skills/image-generation/SKILL.md`.
- Readback check: `read_atmos_resource` successfully read the complete skill. It requires a real compatible image capability, avoids assumptions about vendor/model/key paths, includes tidy local-script and output guidance, and requires artifact verification and truthful reporting.
- External API calls, credential access, and package installation: not performed (not needed).
- Additional persistence finding: `.gitignore` explicitly ignored new skill directories except `mcp` and `evolution`. Captured its clean pre-change baseline, then added a narrow allowlist for `image-generation` so this requested skill is visible as a project change. No unrelated ignore rules changed.
- Ignore-rule check: target skill is no longer ignored.
