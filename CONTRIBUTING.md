# Contributing to VORTEX SKILLS

Thank you for helping improve the library.

## Principles

- Keep each skill focused on one clear job.
- Write activation descriptions that explain both what the skill does and when it should be used.
- Use progressive disclosure: keep essential instructions in `SKILL.md` and move substantial references into `references/`.
- Prefer explicit, testable steps over vague claims.
- Never claim external actions, rendering, execution, or validation that did not happen.
- Avoid collecting secrets or unnecessary personal information.
- Use original content and respect intellectual-property rights.

## Required structure

Each skill should have:

```text
skill-name/
├── SKILL.md
├── references/   # optional
├── scripts/      # optional, documented and safe
└── assets/       # optional
```

The `SKILL.md` front matter must include a lowercase, hyphenated `name` and a useful `description`.

## Before submitting

- Check Markdown formatting and front matter.
- Check every referenced file path.
- Validate JSON manifests.
- Test installation using the target host when possible.
- Document platform limitations and any required tools.
- Update the changelog when user-visible behavior changes.

## Pull requests

Use a clear title, describe the user-facing change, list validation performed, and disclose any limitations or untested behavior.