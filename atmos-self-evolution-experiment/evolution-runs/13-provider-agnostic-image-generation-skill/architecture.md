# Relevant architecture

- `.atmos/skills/` is the project-root skill directory and currently contains `evolution` and `mcp` skills. The resource tool exposes skill Markdown files in this directory and can create a new skill at `<name>/SKILL.md`.
- The evolution skill requires scoped, documented changes, baseline capture, verification, and truthful reporting.
- The current task is a capability/documentation addition only. No image-generation integration is established by this task; the skill must tell the assistant to use whatever compatible image capability is actually available and not claim a generation happened without evidence.
- Unknown: provider-specific image-generation tools may vary across runtimes; therefore no SDK, API, model ID, or endpoint can be assumed.
