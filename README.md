# VORTEX SKILLS

**A curated, practical library of high-quality AI skills.**

VORTEX SKILLS is an open collection of reusable workflows for creative production, animation, video, image-making, software development, web development, and other useful work. Skills are designed to be portable, explicit, and easy to inspect before installation.

- **Project:** VORTEX SKILLS
- **Current release:** 0.2.0
- **License:** Apache-2.0
- **Primary language:** English
- **First skill:** VORTEX Animation Director

> This repository is a growing skill library. A skill is an instruction package; it does not grant an AI model new tools, subscriptions, rendering engines, or external-service access.

## Included skills

| Skill | Purpose | Status |
|---|---|---|
| [VORTEX Animation Director](./skills/vortex-animation-director/) | Creative Studio workflow, animation direction, storyboards, Blender rendering, FFmpeg post-production, and conditional Hybrid production | Available |

## Install

### Claude Code — marketplace

In Claude Code, run these commands:

```text
/plugin marketplace add ARSNiiK7/Vortex_Skills
/plugin install vortex-animation-director@vortex-skills
```

Then enable the plugin when prompted. To update it, use Claude Code's plugin management/update flow.

**Compatibility note:** This marketplace manifest targets Claude Code's plugin marketplace format. Claude's hosted product directory is a separate publishing route; adding a GitHub URL here does not automatically publish a plugin to every Claude product.

### ChatGPT — upload a skill

1. Open the [VORTEX Animation Director skill folder](./skills/vortex-animation-director/).
2. Download the folder's contents, keeping the folder name and `SKILL.md` together.
3. If your ChatGPT workspace supports Skills, open **Settings / Skills** (or the workspace's Skills area), choose **Add → Upload from computer**, and upload a ZIP containing the single top-level folder `vortex-animation-director/`.
4. Review the skill scan and install it if approved.

A GitHub repository URL alone is not a ChatGPT skill installation. Availability and controls can vary by workspace and rollout.

### Codex

Clone this repository and open it as your project. Codex can discover the repository skill under `.agents/skills/`. If it does not appear, restart Codex or inspect the skill configuration.

## What makes a VORTEX skill

Every skill should:
- State exactly what it does and when it should activate.
- Use a repeatable workflow with clear inputs and deliverables.
- Prefer accurate, verifiable claims over invented capabilities.
- Keep optional references separate from core instructions.
- Include a final quality check.
- Be safe, transparent, and easy to review before use.

## Repository layout

```text
.claude-plugin/                 Claude Code marketplace metadata
plugins/                        Claude Code plugins
skills/                         Portable Agent Skills packages
.agents/skills/                 Repository-level Codex skills
docs/                           Installation and contribution guides
```

## Roadmap

- [x] Establish the VORTEX SKILLS repository structure.
- [x] Publish the first skill: VORTEX Animation Director.
- [x] Expand VORTEX Animation Director with Creative Studio, local rendering, and Hybrid production workflows.
- [ ] Add specialist skills for video, image, creative work, development, and web development.
- [x] Add automated validation for skill metadata, mirrored references, and distribution manifests.
- [ ] Publish versioned release bundles and checksums.

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](./CONTRIBUTING.md), keep each skill focused, and include clear usage examples and a quality checklist.

## Security

Review a skill's instructions and any scripts before installing. Do not provide secrets, credentials, or private files to an untrusted skill. Report suspected security issues privately to the repository maintainer rather than posting sensitive details publicly.

## License

VORTEX SKILLS is released under the [Apache License 2.0](./LICENSE).