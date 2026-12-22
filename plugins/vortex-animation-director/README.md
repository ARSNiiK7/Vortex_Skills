# VORTEX Animation Director

A production-oriented creative skill for art direction, storyboarding, Blender scene rendering, FFmpeg post-production, and delivery checks.

## What it does

- Develops a visual concept, story, visual bible, and timed storyboard.
- Specifies shot composition, camera, lighting, movement, timing, and transitions.
- Authors prompts and production assets for supported image/video tools when available.
- Directs local 3D scene creation and rendering through Blender when installed.
- Uses FFmpeg to assemble image sequences, add audio, encode video, and prepare exports.
- Uses ffprobe to inspect and verify exported media.
- Includes a Python helper for preflight, rendering an authored Blender project, MP4 assembly, and media verification.
- Supports Hybrid workflows only when an actual cloud integration is connected and authorized.

## Capability boundary

This is an instruction package, not a bundled renderer or cloud subscription. Local orchestration requires host-agent permission to execute processes and installed Blender/FFmpeg/ffprobe binaries. The helper renders an existing Blender scene; it does not automatically create all models, characters, animation, or assets from a text brief. The agent must author those assets first. If execution is unavailable, it must provide an explicit project/script handoff and must not claim a finished video exists.

## Skill location

The canonical portable package is in [skills/vortex-animation-director](../../skills/vortex-animation-director/).
