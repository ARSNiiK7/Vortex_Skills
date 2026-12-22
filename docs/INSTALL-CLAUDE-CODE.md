# Install VORTEX SKILLS in Claude Code

## Add the marketplace

Open Claude Code and run:

```text
/plugin marketplace add ARSNiiK7/Vortex_Skills
```

## Install the first plugin

```text
/plugin install vortex-animation-director@vortex-skills
```

Follow the confirmation prompts and enable the plugin. You can inspect installed plugins through Claude Code's plugin interface.

## Update

Use Claude Code's plugin management/update commands or interface to refresh the marketplace and update the plugin. Exact command availability can vary by Claude Code version.

## Troubleshooting

- Confirm GitHub access to the public repository.
- Confirm the repository contains `.claude-plugin/marketplace.json`.
- Check that the plugin slug is exactly `vortex-animation-director`.
- Check Claude Code's plugin diagnostics if installation fails.
- Do not confuse Claude Code marketplace installation with submission to Claude's hosted plugin directory; those are separate distribution paths.

## Trust and review

Read the skill instructions before enabling them. A plugin's instructions do not automatically provide external tools, paid subscriptions, or rendering services.