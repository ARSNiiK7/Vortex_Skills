# VORTEX Creative Studio and Rendering Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Extend `vortex-animation-director` with a tested Creative Studio, Blender/FFmpeg rendering, and conditional Hybrid production workflow.

**Architecture:** Keep one core skill and add one focused rendering reference mirrored across the three existing distribution roots. Enforce required behavior and mirror parity with a Python acceptance test in CI.

**Tech Stack:** Markdown skill documentation, Python 3.12 standard library for repository tests, GitHub Actions.

**Spec:** `docs/superpowers/specs/2026-12-22-vortex-creative-rendering-design.md`

## Global Constraints

- Preserve all 15 existing VORTEX styles and the existing visual-style guide.
- Blender is the local 3D creation/render engine; FFmpeg/ffprobe handle media processing and verification.
- Hybrid may use only an actually available and authorized cloud provider.
- No Hashtpa integration, engine manager, or desktop application is in scope.
- Never claim a render exists until process completion and output verification.
- Keep the three distributed skill files and three rendering-reference files byte-identical.
- Keep version metadata synchronized at 0.2.0.

## Review Focus

- Blender missing or not executable: provide a local setup/handoff path; do not claim rendering.
- FFmpeg present but ffprobe missing: fail verification clearly instead of claiming a valid export.
- Paths with spaces or Unicode: examples must preserve them safely.
- Render interrupted or partial frames: describe resumable image-sequence recovery and incomplete status.
- Cloud provider absent, paid, or requires upload: fallback locally or ask consent; never assume availability or upload permission.

---

### Task 1: Add focused acceptance coverage

**Files:**
- Modify: `scripts/test_creative_rendering.py`
- Test: GitHub Actions job `validate`

**Interfaces:**
- The test script is a standard-library Python executable and returns exit status 1 for any missing required file, section, or mirror mismatch.

- [x] **Step 1: Write the failing acceptance test**
  - Assert the three skill files and three rendering-reference files exist.
  - Assert all three copies of each file are byte-identical.
  - Assert Creative Studio, Rendering, and Hybrid sections and the reference link exist.
  - Assert the reference contains Blender, FFmpeg, ffprobe, exit-code, output-verification, temporary-file, cloud, fallback, audio, and resolution guidance.

- [x] **Step 2: Run the test to verify RED**
  - GitHub Actions run 51044038201 failed in the new acceptance-test step because all three rendering-reference copies were missing. The existing metadata validator passed.

- [ ] **Step 3: Keep the test wired into CI**
  - Run: `python scripts/test_creative_rendering.py`
  - Expected after implementation: `Creative/rendering acceptance tests passed.`

### Task 2: Write the production reference

**Files:**
- Create: `skills/vortex-animation-director/references/creative-rendering-workflow.md`
- Mirror: `plugins/vortex-animation-director/skills/vortex-animation-director/references/creative-rendering-workflow.md`
- Mirror: `.agents/skills/vortex-animation-director/references/creative-rendering-workflow.md`

**Interfaces:**
- The reference defines the detailed pipeline, prerequisites, safe command patterns, failure recovery, Hybrid selection, and export verification.

- [ ] **Step 1: Write the local Blender workflow**
  - Include executable discovery, background-mode scene automation, project folder layout, frame/image-sequence strategy, CPU/GPU caveats, logs, and exit-code checks.

- [ ] **Step 2: Write the FFmpeg/ffprobe workflow**
  - Include tool discovery, safe path handling, encoding/assembly/audio/subtitles, metadata inspection, and output validation.

- [ ] **Step 3: Write Hybrid rules**
  - Include provider availability checks, permission/cost/upload consent, local fallback, and truthful incomplete-state reporting.

- [ ] **Step 4: Mirror and compare**
  - Copy the exact same bytes to all three reference paths.

### Task 3: Extend the core skill

**Files:**
- Modify: `skills/vortex-animation-director/SKILL.md`
- Mirror: `plugins/vortex-animation-director/skills/vortex-animation-director/SKILL.md`
- Mirror: `.agents/skills/vortex-animation-director/SKILL.md`

**Interfaces:**
- Add concise Creative Studio, Rendering, and Hybrid workflow sections and a link to the new reference; preserve existing style definitions and creative workflow.

- [ ] **Step 1: Add Creative Studio workflow**
  - Define the brief → visual bible → storyboard → asset/scene breakdown → production plan → review path.

- [ ] **Step 2: Add Rendering workflow**
  - Route Blender to 3D scene creation/rendering and FFmpeg/ffprobe to post-production and verification; link detailed reference.

- [ ] **Step 3: Add Hybrid production workflow**
  - Require real tool/provider discovery and authorization; provide local fallback.

- [ ] **Step 4: Mirror and compare**
  - Copy exact same bytes to all three skill paths.

### Task 4: Tighten repository validation and release metadata

**Files:**
- Modify: `scripts/validate_skills.py`
- Modify: `README.md`
- Modify: `CHANGELOG.md`
- Modify: `.claude-plugin/marketplace.json`
- Modify: `plugins/vortex-animation-director/.claude-plugin/plugin.json`

**Interfaces:**
- Validator checks the new required reference link and three-way reference parity.
- README lists the added production capabilities and release 0.2.0.
- Marketplace and plugin manifests both declare 0.2.0.

- [ ] **Step 1: Add failing validator assertions**
  - Require the new reference in each distributed skill and require the three rendering references to be identical.

- [ ] **Step 2: Run full repository validation**
  - Run: `python scripts/validate_skills.py`
  - Expected: `VORTEX SKILLS validation passed.`

- [ ] **Step 3: Update documentation and versions**
  - Update README, CHANGELOG, and both manifests together.

### Task 5: Final verification and review

**Files:**
- Test: `scripts/validate_skills.py`
- Test: `scripts/test_creative_rendering.py`
- Test: GitHub Actions workflow

- [ ] **Step 1: Run all checks**
  - Run both Python scripts and verify all three mirrors.
  - Expected: both pass with clean output.

- [ ] **Step 2: Inspect the complete diff**
  - Confirm the 15 styles remain unchanged, no Hashtpa references were added, no unrelated engine-manager or desktop-app scope was introduced, and no credentials/provider assumptions appear.

- [ ] **Step 3: Review CI**
  - Confirm the newest GitHub Actions run for the final commit is completed with conclusion `success`.

- [ ] **Step 4: Report limitations**
  - State that CI validates the skill and documentation; actual Blender/FFmpeg rendering must be smoke-tested on a machine where those tools are installed. Never imply a video was rendered during repository validation.
