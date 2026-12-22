#!/usr/bin/env python3
"""Acceptance tests for the VORTEX creative and rendering workflow."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = [
    ROOT / "skills/vortex-animation-director/SKILL.md",
    ROOT / "plugins/vortex-animation-director/skills/vortex-animation-director/SKILL.md",
    ROOT / ".agents/skills/vortex-animation-director/SKILL.md",
]
SUPPORT_SCRIPTS = [
    ROOT / "skills/vortex-animation-director/scripts/vortex_render_pipeline.py",
    ROOT / "plugins/vortex-animation-director/skills/vortex-animation-director/scripts/vortex_render_pipeline.py",
    ROOT / ".agents/skills/vortex-animation-director/scripts/vortex_render_pipeline.py",
]
GUIDES = [
    ROOT / "skills/vortex-animation-director/references/creative-rendering-workflow.md",
    ROOT / "plugins/vortex-animation-director/skills/vortex-animation-director/references/creative-rendering-workflow.md",
    ROOT / ".agents/skills/vortex-animation-director/references/creative-rendering-workflow.md",
]
REQUIRED_SKILL_SECTIONS = (
    "## Creative Studio workflow",
    "## Rendering workflow",
    "## Hybrid production workflow",
    "references/creative-rendering-workflow.md",
)
REQUIRED_GUIDE_TERMS = (
    "Blender", "FFmpeg", "ffprobe", "exit code", "output file",
    "temporary", "cloud", "fallback", "audio", "resolution", "image", "vortex_render_pipeline.py", "vortex_render_pipeline.py",
)

def main() -> int:
    errors = []
    for path in SKILLS + GUIDES + SUPPORT_SCRIPTS:
        if not path.is_file():
            errors.append(f"Missing required file: {path.relative_to(ROOT)}")
    if not errors:
        skill_texts = [path.read_text(encoding="utf-8") for path in SKILLS]
        if len(set(skill_texts)) != 1:
            errors.append("Distributed SKILL.md copies are not identical")
        for marker in REQUIRED_SKILL_SECTIONS:
            if marker not in skill_texts[0]:
                errors.append(f"SKILL.md is missing required marker: {marker}")
        support_texts = [path.read_text(encoding="utf-8") for path in SUPPORT_SCRIPTS]
        if len(set(support_texts)) != 1:
            errors.append("Distributed render helper copies are not identical")
        guide_texts = [path.read_text(encoding="utf-8") for path in GUIDES]
        if len(set(guide_texts)) != 1:
            errors.append("Distributed creative-rendering references are not identical")
        for term in REQUIRED_GUIDE_TERMS:
            if term.casefold() not in guide_texts[0].casefold():
                errors.append(f"Rendering guide is missing required term: {term}")
    if errors:
        print("Creative/rendering acceptance tests failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Creative/rendering acceptance tests passed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
