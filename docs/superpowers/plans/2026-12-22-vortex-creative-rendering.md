# VORTEX Creative Studio and Rendering Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Extend vortex-animation-director with a tested Creative Studio, Blender/FFmpeg rendering, and conditional Hybrid production workflow.

**Architecture:** Keep one core skill and add one focused rendering reference mirrored across the three existing distribution roots. Enforce required behavior and mirror parity with a Python acceptance test in CI.

**Tech Stack:** Markdown skill documentation, Python 3.12 standard library for repository tests, GitHub Actions.

**Spec:** docs/superpowers/specs/2026-12-22-vortex-creative-rendering-design.md

## Global Constraints

- Preserve all 15 existing VORTEX styles and the existing visual-style guide.
- Blender is the local 3D creation/render engine; FFmpeg/ffprobe handle media processing and verification.
- Hybrid may use only an actually available and authorized cloud provider.
- No Hashtpa integration, engine manager, or desktop application is in scope.
- Never claim a render exists until process completion and output verification.
- Keep the three distributed skill files and three rendering-reference files byte-identical.
- Keep version metadata synchronized at 0.2.0.

## Review Focus

- Blender missing or not executable: provide setup/handoff; do not claim rendering.
- FFmpeg present but ffprobe missing: fail verification clearly.
- Paths with spaces or Unicode: preserve them safely.
- Render interrupted or partial frames: describe resumable image-sequence recovery and incomplete status.
- Cloud provider absent, paid, or requires upload: fallback locally or ask consent.

---

### Task 1: Acceptance coverage

**Files:** scripts/test_creative_rendering.py; .github/workflows/validate.yml

- [x] Add acceptance tests for three skill copies, three guide copies, required sections, and required rendering terms.
- [x] Verify RED: CI run 51044038201 failed because all three rendering references were missing.
- [x] Wire test into GitHub Actions.

### Task 2: Production reference

**Files:** three copies of references/creative-rendering-workflow.md

- [x] Define Creative Studio workflow.
- [x] Define Blender preflight, scene automation, render settings, preview, image-sequence recovery, logs, and exit-code checks.
- [x] Define FFmpeg/ffprobe preflight, safe paths, post-production, and output verification.
- [x] Define Hybrid availability, authorization, cost/upload consent, and local fallback.
- [x] Mirror byte-identical reference to all three distribution paths.

### Task 3: Core skill integration

**Files:** three copies of SKILL.md

- [x] Add Creative Studio, Rendering, and Hybrid workflow sections.
- [x] Link the detailed rendering reference.
- [x] Preserve existing style definitions and creative workflow.
- [x] Mirror byte-identical skill to all three distribution paths.

### Task 4: Validator and release metadata

**Files:** scripts/validate_skills.py, README.md, CHANGELOG.md, marketplace.json, plugin.json

- [x] Require rendering reference links and three-way reference parity.
- [x] Require core rendering terms in the reference.
- [x] Update README, CHANGELOG, and manifests to 0.2.0.

### Task 5: Final verification

- [x] Run scripts/validate_skills.py and scripts/test_creative_rendering.py in CI; both passed in run 51044968497.
- [x] Inspect complete diff; confirm 15 styles remain and no Hashtpa/provider assumptions.
- [x] Confirm CI run 51044968497 completed successfully.
- [x] Record that CI checks documentation only; actual Blender/FFmpeg rendering needs a real local smoke test and was not executed in CI.

**Final review:** Self-review (no subagent tool available). Verified mirror parity, required workflow sections and reference, release metadata validation, CI test wiring, 15 style definitions, and absence of Hashtpa/provider assumptions. No critical or important findings identified.
