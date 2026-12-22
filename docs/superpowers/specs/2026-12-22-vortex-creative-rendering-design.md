# VORTEX Creative Studio and Rendering — Design

**Date:** 2026-12-22  
**Status:** Approved for implementation  
**Target skill:** vortex-animation-director

## Intent

Extend VORTEX Animation Director from creative planning and prompt writing into an end-to-end production workflow: creative development, scene preparation, local rendering, post-production, and verified delivery.

## Goals

- Add a practical Creative Studio workflow from brief to shot/scene production plan.
- Add a Rendering workflow using Blender for scene creation/3D rendering and FFmpeg/ffprobe for media processing, encoding, inspection, and final verification.
- Add a Hybrid workflow that can combine local production with a cloud generation/rendering service only when a real, accessible provider/tool is present and the user has authorized its use.
- Preserve all 15 VORTEX visual styles and style continuity requirements.
- Keep the skill portable across agent runtimes; tool access is conditional, not guaranteed.
- Add repeatable repository checks for the new guidance and all distributed copies.

## Non-goals

- Building a desktop application, renderer executable, engine manager, plugin manager, or remote rendering backend.
- Bundling Blender, FFmpeg, codecs, cloud credentials, models, or paid services.
- Assuming any specific cloud provider or account is installed or connected.
- Claiming that writing a scene script, command, prompt, or plan has produced a rendered file.

## Constraints

- Work only in the VORTEX SKILLS repository and its existing vortex-animation-director skill.
- Keep three distributed SKILL.md copies byte-identical.
- Keep three distributed rendering-reference copies byte-identical.
- Blender is the local 3D scene and rendering engine.
- FFmpeg and ffprobe handle media assembly, transcoding, audio, metadata inspection, and output checks.
- Hybrid means a deliberate local + available cloud workflow, not an assumed cloud service.
- No Hashtpa integration is in scope.
- Keep all 15 existing VORTEX styles intact.

## Approaches

1. Add only short sections to SKILL.md — small diff, but command safety and verification become cramped.
2. Create a separate rendering skill — clean split, but fragments the existing animation workflow.
3. Extend Animation Director and add one focused rendering reference — selected because this is an extension of the existing creative pipeline, not a separate application.

## Design

### Creative Studio

Guide the agent through brief, style/visual bible, story and timed storyboard, asset and scene breakdown, shot/scene production plan, preview/review, revision, and delivery. Keep scope proportional to the user's request.

### Blender local rendering

Detect Blender before promising execution. Prefer background mode for repeatable scene renders. Use Blender Python scripts for scene automation. Keep project files, assets, temporary frames, final output, and logs separated. Use image sequences for long animations where resumability matters. Check exit code, logs, and expected artifacts. Explain CPU/GPU availability and fallback honestly.

### FFmpeg post-production

Detect both ffmpeg and ffprobe. Use safe argument arrays and preserve spaces/Unicode in paths. Use FFmpeg for encoding, muxing, audio, subtitles, scaling, frame-rate conversion, and assembly. Use ffprobe to inspect streams, duration, dimensions, frame rate, and codecs. Verify output exists, is non-empty, readable, and matches the requested target.

### Hybrid production

Select local-only, cloud-only, or hybrid based on actual task and available tools. Cloud services are optional adapters. Verify supported inputs/outputs, limits, and cost. Ask before paid/credit-consuming actions and external uploads. If cloud is unavailable, continue locally or provide a clearly labeled handoff. Never fabricate results.

## Quality and honesty

- Never claim successful rendering without a completed process and verified output.
- Never silently overwrite source media.
- Validate paths and preserve spaces/unicode.
- Keep secrets out of prompts, scripts, logs, and committed files.
- Use original assets or assets the user has rights to use.
- CI validates skill documentation; actual Blender/FFmpeg execution is an environment-dependent smoke test.

## Verification

- Acceptance tests are added before implementation and must fail because the rendering guide is missing.
- Validate all three skill copies and three rendering-reference copies are identical.
- Check Creative Studio, Blender, FFmpeg/ffprobe, Hybrid, fallback, and output-verification guidance.
- Run repository validator and acceptance tests in GitHub Actions.
- Review workflow examples for safe quoting, tool detection, exit-code checks, and artifact verification.

## Release

Bump repository and plugin metadata consistently to 0.2.0, update README and CHANGELOG, and keep marketplace/plugin versions aligned.
