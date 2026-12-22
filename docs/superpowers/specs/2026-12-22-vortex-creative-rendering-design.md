# VORTEX Creative Studio and Rendering — Design

**Date:** 2026-12-22  
**Status:** Proposed implementation design  
**Target skill:** `vortex-animation-director`

## Intent

Extend the existing VORTEX Animation Director skill from creative planning and prompt writing into an end-to-end production workflow. The skill should help an agent take a brief through creative development, scene preparation, local rendering, post-production, and verified delivery, while being honest about which tools and services are actually available.

## Goals

- Add a practical **Creative Studio** workflow from brief to shot/scene production plan.
- Add a **Rendering** workflow using Blender for scene creation/3D rendering and FFmpeg/ffprobe for media processing, encoding, inspection, and final verification.
- Add a **Hybrid** workflow that can combine local production with a cloud generation/rendering service only when a real, accessible provider/tool is present and the user has authorized its use.
- Preserve all 15 named VORTEX visual styles and style continuity requirements.
- Keep the skill portable across agent runtimes; treat tool access as conditional, not guaranteed.
- Add repeatable repository checks for the new guidance and all distributed copies.

## Non-goals

- Building a desktop application, renderer executable, engine manager, plugin manager, or remote rendering backend.
- Bundling Blender, FFmpeg, codecs, cloud credentials, models, or paid services.
- Assuming any specific cloud provider or account is installed or connected.
- Claiming that writing a scene script, command, prompt, or plan has produced a rendered file.

## User and project constraints

- The change belongs to the VORTEX SKILLS repository and its existing `vortex-animation-director` skill.
- Keep the skill's three distributed `SKILL.md` copies byte-identical.
- Keep the three distributed reference copies byte-identical.
- Blender is the local 3D scene and rendering engine.
- FFmpeg and ffprobe handle media assembly, transcoding, audio, metadata inspection, and output checks.
- Hybrid means a deliberate local + available cloud workflow, not an assumed cloud service.
- No Hashtpa integration is part of this design.
- Keep the existing 15 VORTEX styles intact.

## Approaches considered

1. **Add only short sections to SKILL.md.** Smallest diff, but command safety, render verification, and Hybrid decision rules would become cramped and difficult to maintain.
2. **Create a separate rendering skill.** Clean separation, but splits the user journey and makes the existing Animation Director handoff less cohesive.
3. **Extend Animation Director and add one focused rendering reference.** Keeps creative direction and production in one coherent skill while moving detailed engine procedures into a reusable guide. **Selected** because the requested capability is an extension of the existing VORTEX animation workflow, not a separate application.

## Design

### Creative Studio

The skill guides the agent through:
1. Brief and deliverable definition.
2. Style selection and visual bible, including character/environment continuity.
3. Story and timed storyboard.
4. Asset and scene breakdown.
5. Shot/scene production plan with camera, action, lighting, frame rate, resolution, aspect ratio, and output format.
6. Render plan, review, revision, and delivery checklist.

The agent should scale the depth to the request. Simple tasks stay concise; full productions get the complete pipeline.

### Blender local rendering

- Detect whether Blender is actually available before promising execution.
- Prefer Blender background mode for repeatable project renders.
- Use Blender Python scripts to create/update scenes and set render configuration when a scene must be generated or automated.
- Keep scene/project files, generated assets, temporary frames, logs, and final exports in clearly separated project folders.
- Render to an image sequence for longer or failure-prone animations when practical; resume from completed frames rather than blindly restarting.
- Use conservative, user-appropriate settings and explain GPU/CPU trade-offs; never assume a particular GPU backend exists.
- Check Blender's process exit code and expected output artifacts.

### FFmpeg post-production and verification

- Detect both `ffmpeg` and `ffprobe` before using them.
- Use argument arrays or correctly quoted command lines; do not build unsafe shell strings from user-controlled paths.
- Use FFmpeg for encoding, muxing, audio mixing, subtitles, scaling, frame-rate conversion, and final assembly where appropriate.
- Use ffprobe to inspect streams, duration, dimensions, frame rate, and codecs.
- Verify that the output exists, is non-empty, is readable by ffprobe, and matches the requested technical target before calling it complete.
- Surface non-zero exit codes, stderr/log excerpts, and the failed stage; preserve intermediate files when useful for recovery.

### Hybrid production

- Select a local-only, cloud-only, or hybrid path based on the actual task and available tools.
- Cloud services are optional adapters. Use only a provider/tool that is discoverable and connected in the current environment; verify its supported inputs, outputs, limits, and cost before invoking it.
- Ask before paid, credit-consuming, or external upload actions. Do not upload private source files without explicit permission.
- Prefer local Blender scene assembly/rendering and FFmpeg finishing when those are available; use a cloud provider for a specific stage only when it materially helps and is authorized.
- If cloud access is unavailable, continue with local rendering or provide a clearly labeled production-ready handoff. Never fabricate a cloud result.
- Make fallback behavior explicit and keep a project manifest of source assets, settings, generated outputs, and incomplete stages.

## Quality and safety rules

- No claim of successful rendering without a completed process and verified output.
- Never silently overwrite source media; use a separate output path or explicit overwrite confirmation.
- Validate paths and preserve spaces/unicode in filenames.
- Keep secrets out of prompts, scripts, logs, and committed files.
- Keep content age-appropriate and avoid disallowed graphic or dangerous material.
- Respect copyright: use original assets or assets the user has rights to use.

## Verification strategy

- Add acceptance tests before implementation; confirm they fail because the new workflow guide is absent.
- Validate all three skill copies and all three rendering-reference copies are identical.
- Check required Creative Studio, Blender, FFmpeg/ffprobe, Hybrid, fallback, and output-verification guidance.
- Run the existing repository validator and new acceptance tests in GitHub Actions.
- Review workflow examples for safe quoting, explicit tool detection, exit-code checks, and artifact verification.
- Cloud rendering cannot be integration-tested in CI without a real provider and user authorization. Local Blender/FFmpeg execution is an environment-dependent smoke test and must be reported separately from documentation/CI validation.

## Release

Bump the repository and plugin metadata consistently to `0.2.0`, update README and CHANGELOG, and keep the marketplace/plugin versions aligned.
