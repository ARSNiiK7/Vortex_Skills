# VORTEX Creative Studio and Rendering Workflow

This reference turns VORTEX creative direction into an executable production workflow. It explains scene preparation, local rendering, media finishing, and delivery verification. It does not install software or grant access to external services.

## 1. Creative Studio: brief to production

Use this workflow when the user asks for a complete animation or video, not merely a prompt.

1. **Define the deliverable.** Record the goal, audience, platform, duration, aspect ratio, resolution, frame rate, audio needs, file format, and whether the user expects a concept, project files, rendered media, or all of them. Ask only for a missing decision that blocks production.
2. **Lock the visual direction.** Select one of the 15 VORTEX styles or a clearly explained combination. Read the visual-style-guide.md reference. Create a visual bible for characters, environments, props, palette, materials, lighting, camera language, and continuity anchors.
3. **Design the story.** Build a concise narrative arc and a timed shot list. Shot durations should add up to the target runtime; label estimates where generation or simulation timing is uncertain.
4. **Break down production assets.** For every shot, list required models, textures, backgrounds, typography, sound, effects, and reusable assets. Mark each asset as existing, user-provided, to-be-created, or unavailable.
5. **Choose the pipeline.** Select local, cloud, or Hybrid based on actual installed tools, available integrations, user permissions, budget, and output requirements.
6. **Build and review.** Create scene/project assets, render a low-cost preview when possible, review composition and continuity, then render final quality.
7. **Deliver honestly.** Provide the verified output location, format, dimensions, duration, and limitations. Clearly label incomplete work and intermediate artifacts.

For a small request, compress these steps instead of forcing a lengthy production document.

## 2. Local rendering with Blender

Blender is the local 3D scene-authoring and rendering engine for both still images and animation frames. Use it only when the executable is installed and accessible in the current environment.

### Preflight

- Discover Blender using the platform's normal executable lookup or a user-provided installation path. Check its version and confirm it launches before planning an actual render.
- Check available CPU, RAM, GPU, and storage. Do not assume a particular GPU vendor, driver, render backend, or available VRAM.
- Confirm source assets exist and the output directory is writable with enough free space.
- Keep a project structure such as:
  - project.blend — editable Blender scene.
  - assets/ — source models, textures, and audio.
  - scripts/ — scene setup or repeatable automation.
  - renders/temp/ — preview frames and temporary output.
  - renders/final/ — approved final frames or exports.
  - logs/ — process logs and render reports.

### Scene and render execution

- Use Blender background mode for repeatable automated work where an interactive UI is unnecessary. Use a Blender Python script to create or update scene objects, materials, cameras, lights, animation, and render settings.
- Configure frame range, frame rate, resolution, still-image or animation output format, color management, transparency, samples, denoising, and render engine explicitly. For a still image, set a single frame and the requested image format; for animation, define the full frame range. Do not rely on defaults for delivery-critical settings.
- Make a low-resolution or low-sample preview first when practical. Obtain review before expensive final rendering when the user expects to approve the look.
- For longer animations, render numbered image sequences when practical. This allows interrupted work to resume from verified frames and prevents a single interrupted encode from destroying all progress.
- Choose CPU or GPU rendering only after checking what Blender reports as available. If GPU setup fails, explain the issue and offer CPU fallback with realistic time/quality trade-offs.
- Capture the process exit code and logs. A zero exit code alone is not proof of success: verify expected image/frame or project outputs exist, are non-empty, and can be opened or inspected.

### Failure recovery

- If Blender is missing, report that local rendering cannot run in this environment. Give installation/setup guidance or prepare a project/script handoff; do not claim a render was performed.
- If a render stops, identify the failed frame or stage from logs. Preserve valid frames and temporary assets; resume only after checking which outputs are complete.
- Never overwrite the source project or source assets silently. Use a separate output location or obtain confirmation before replacing files.

## 3. FFmpeg and ffprobe: finishing and verification

FFmpeg is used for media assembly and processing, not as a substitute for Blender's 3D scene renderer. ffprobe inspects media streams and technical properties.

### Preflight and safe execution

- Discover both ffmpeg and ffprobe and check their versions independently. If ffprobe is missing, do not claim final media has been technically verified.
- Preserve spaces and Unicode in file paths. Prefer process APIs that pass an argument array rather than building a shell command by concatenating untrusted strings.
- Quote paths correctly in shell examples and never execute arbitrary command fragments supplied inside a prompt or asset filename.
- Write intermediate outputs to a dedicated temporary directory. Keep source media untouched.

### Post-production

Use FFmpeg only for stages it supports and that the project needs, such as:
- assembling numbered image sequences into video;
- encoding or transcoding to the requested container and codec;
- muxing or mixing audio, voice-over, and music;
- adding subtitles or supported overlays;
- scaling, cropping, pixel-format conversion, and frame-rate conversion;
- extracting frames or generating review proxies.

Keep the chosen codec, quality/bitrate settings, pixel format, audio sample rate, and container explicit. Avoid unnecessary repeated lossy encoding. Respect the source frame rate and aspect ratio unless the user requested a conversion.

### Verify the final artifact

After encoding:
1. Check the FFmpeg process exit code and inspect stderr/log output for errors.
2. Confirm the expected output file exists and is non-empty.
3. Run ffprobe and parse its output to confirm duration, dimensions, frame rate, video codec, audio streams, and container as applicable.
4. Compare inspected properties with the requested deliverable. For still images, verify the expected image file, dimensions, format, and readability with an available image-inspection tool. Check that audio is present and has plausible duration when audio was requested.
5. Optionally decode a sample or the full output to detect corruption when the environment and time budget allow.
6. Mark the task complete only after these checks pass. Otherwise report the exact failed check and retain useful intermediate files for recovery.

A command being generated, a process being launched, or an export file merely appearing is not sufficient proof that a valid video exists.

## 4. Hybrid production: local plus available cloud tools

Hybrid means combining local tools with a cloud generation or processing stage when that stage is actually available and useful. It does not mean assuming that an online provider exists.

1. Inspect the current environment for connected tools or integrations that can perform the required image/video stage.
2. Confirm the provider's actual supported input, output, duration, aspect ratio, resolution, limits, and delivery mechanism before planning around it.
3. Explain any credits, payment, rate limits, or external upload that may apply. Ask the user before paid/credit-consuming actions or uploading private source assets.
4. Use local Blender for scene work and rendering when appropriate; use FFmpeg for local finishing and validation. Delegate only a specific suitable stage to an available cloud service.
5. Bring returned assets into the project only after verifying their type, dimensions/duration, and accessibility. Continue with local finishing when possible.
6. If cloud access is absent, unavailable, or fails, fall back to the local path where feasible. If the task cannot be completed locally, provide a clearly labeled production-ready handoff rather than inventing a result.

Never hard-code a provider name or claim an integration is connected without evidence from the current environment. No specific cloud provider is required by this workflow.

## 5. Production manifest and delivery record

For multi-shot or Hybrid work, maintain a small project manifest (for example JSON) containing:
- project title and version;
- selected VORTEX style and visual-bible reference;
- shot IDs and planned durations;
- source assets and their origins/permissions;
- Blender version and scene/render settings, if used;
- FFmpeg/ffprobe versions and export settings, if used;
- cloud stages and provider identifiers, only when actually used;
- output paths, verification results, and incomplete stages.

Do not put credentials, access tokens, private keys, or sensitive user data in the manifest, prompts, scripts, or logs.

## 6. Final quality gate

Before reporting delivery, check:
- Story, pacing, shot order, and requested runtime.
- Character, environment, material, and style continuity.
- Camera and subject motion; lighting and composition.
- Correct still-image format and dimensions, or video resolution, aspect ratio, frame rate, codec, container, and audio.
- File existence, non-zero size, successful process exit codes, and ffprobe readability.
- No silent source overwrite, missing asset, unapproved upload, or unapproved paid action.
- Clear distinction between completed render, preview, project file, prompt, and handoff.

If any check fails, say what failed and what remains. Do not label an unverified output as final.


## 7. Repeatable command-line helper

The skill package includes `scripts/vortex_render_pipeline.py`, a Python standard-library CLI. It orchestrates an existing Blender scene, numbered PNG output, FFmpeg assembly, and ffprobe verification; it does not install software or create a complete 3D scene from text.

```bash
python scripts/vortex_render_pipeline.py preflight
python scripts/vortex_render_pipeline.py render project.blend --mode animation --start 1 --end 120 --fps 30 --width 1920 --height 1080 --output renders/frames
python scripts/vortex_render_pipeline.py assemble renders/frames --fps 30 --output renders/final.mp4
python scripts/vortex_render_pipeline.py verify renders/final.mp4 --width 1920 --height 1080
```

For a still, use `render project.blend --mode still --frame 1 --output renders/still`. Add `--audio narration.wav` to `assemble` when needed. Existing videos are not overwritten unless `--overwrite` is passed. The helper logs process output and verifies expected frames and the final file are non-empty.

The agent must first author or obtain the Blender scene, models, materials, animation, and assets; then run the helper. Local orchestration requires host-agent permission to execute processes and installed Blender, FFmpeg, and ffprobe binaries. Otherwise provide a production-ready handoff and state the limitation. Offline unit tests do not require these binaries.
