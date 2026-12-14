# Objective

Create a reusable Atmos skill for fulfilling user requests to generate images, independent of image provider (for example, OpenAI, Anthropic, Google/Gemini, or another available provider).

- Evolution type: capability.
- Scope: add `.atmos/skills/image-generation/SKILL.md`; do not change scripts, credentials, packages, APIs, or provider configuration.
- Acceptance: skill is discoverable; instructions route image requests to an available image-generation capability regardless of vendor; prompts, files, secrets, ambiguity, and success claims are handled safely and clearly.
- Verification: read the saved skill, inspect resource discovery, check required sections/provider neutrality and confirm no provider call or secret access occurred.
- Constraints: keep artifacts in this run directory; preserve unrelated worktree changes; do not contact external services or expose secret values.
