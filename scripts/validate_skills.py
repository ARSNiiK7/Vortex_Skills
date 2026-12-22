#!/usr/bin/env python3
"""Validate VORTEX SKILLS metadata, mirrors, references, and manifests."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []
SKILL_PATHS = [
    "skills/vortex-animation-director/SKILL.md",
    "plugins/vortex-animation-director/skills/vortex-animation-director/SKILL.md",
    ".agents/skills/vortex-animation-director/SKILL.md",
]
REFERENCE_PATHS = [
    "skills/vortex-animation-director/references/visual-style-guide.md",
    "plugins/vortex-animation-director/skills/vortex-animation-director/references/visual-style-guide.md",
    ".agents/skills/vortex-animation-director/references/visual-style-guide.md",
]
REFERENCE_LINK = "references/visual-style-guide.md"
RENDERING_REFERENCE_PATHS = [
    "skills/vortex-animation-director/references/creative-rendering-workflow.md",
    "plugins/vortex-animation-director/skills/vortex-animation-director/references/creative-rendering-workflow.md",
    ".agents/skills/vortex-animation-director/references/creative-rendering-workflow.md",
]
RENDERING_REFERENCE_LINK = "references/creative-rendering-workflow.md"
RENDER_HELPER_PATHS = [
    "skills/vortex-animation-director/scripts/vortex_render_pipeline.py",
    "plugins/vortex-animation-director/skills/vortex-animation-director/scripts/vortex_render_pipeline.py",
    ".agents/skills/vortex-animation-director/scripts/vortex_render_pipeline.py",
]

def fail(message: str) -> None:
    ERRORS.append(message)

def read_text(relative: str) -> str:
    path = ROOT / relative
    if not path.is_file():
        fail(f"Missing required file: {relative}")
        return ""
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        fail(f"Cannot read {relative}: {exc}")
        return ""

def validate_skill(relative: str) -> str:
    text = read_text(relative)
    if not text:
        return ""
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not match:
        fail(f"{relative}: missing or malformed YAML front matter")
        return text
    front = match.group(1)
    name_match = re.search(r"(?m)^name:\s*([a-z0-9]+(?:-[a-z0-9]+)*)\s*$", front)
    description = re.search(r"(?m)^description:\s*(\S.*)$", front)
    if not name_match:
        fail(f"{relative}: name must be lowercase kebab-case")
    else:
        name = name_match.group(1)
        if name != Path(relative).parent.name:
            fail(f"{relative}: front matter name '{name}' must match its folder")
        if len(name) > 64:
            fail(f"{relative}: name exceeds 64 characters")
    if not description or not (20 <= len(description.group(1).strip()) <= 1024):
        fail(f"{relative}: description must be between 20 and 1024 characters")
    if len(text.splitlines()) < 30:
        fail(f"{relative}: skill instructions look unexpectedly short")
    if REFERENCE_LINK not in text:
        fail(f"{relative}: must reference {REFERENCE_LINK}")
    if RENDERING_REFERENCE_LINK not in text:
        fail(f"{relative}: must reference {RENDERING_REFERENCE_LINK}")
    return text

def validate_json(relative: str) -> dict:
    content = read_text(relative)
    if not content:
        return {}
    try:
        value = json.loads(content)
    except json.JSONDecodeError as exc:
        fail(f"{relative}: invalid JSON ({exc})")
        return {}
    if not isinstance(value, dict):
        fail(f"{relative}: top-level JSON value must be an object")
        return {}
    return value

skill_texts = [validate_skill(path) for path in SKILL_PATHS]
if all(skill_texts) and len(set(skill_texts)) != 1:
    fail("The three distributed SKILL.md files must be byte-for-byte identical")

reference_texts = [read_text(path) for path in REFERENCE_PATHS]
if all(reference_texts) and len(set(reference_texts)) != 1:
    fail("The three visual-style-guide.md files must be byte-for-byte identical")

rendering_reference_texts = [read_text(path) for path in RENDERING_REFERENCE_PATHS]
if all(rendering_reference_texts) and len(set(rendering_reference_texts)) != 1:
    fail("The three creative-rendering-workflow.md files must be byte-for-byte identical")
if all(rendering_reference_texts):
    required_rendering_terms = ("Blender", "FFmpeg", "ffprobe", "Hybrid", "exit code", "output file", "temporary", "cloud", "fallback", "audio", "resolution")
    for term in required_rendering_terms:
        if term.casefold() not in rendering_reference_texts[0].casefold():
            fail(f"Creative rendering reference is missing required term: {term}")

helper_texts = [read_text(path) for path in RENDER_HELPER_PATHS]\nif all(helper_texts) and len(set(helper_texts)) != 1:\n    fail("The three vortex_render_pipeline.py helpers must be byte-for-byte identical")\n\nhelper_texts = [read_text(path) for path in RENDER_HELPER_PATHS]
if all(helper_texts) and len(set(helper_texts)) != 1:
    fail("The three vortex_render_pipeline.py helpers must be byte-for-byte identical")

marketplace = validate_json(".claude-plugin/marketplace.json")
plugin = validate_json("plugins/vortex-animation-director/.claude-plugin/plugin.json")
if marketplace:
    if marketplace.get("name") != "vortex-skills":
        fail("Marketplace name must be vortex-skills")
    entries = marketplace.get("plugins")
    valid_entry = isinstance(entries, list) and any(
        isinstance(item, dict)
        and item.get("name") == "vortex-animation-director"
        and item.get("source") == "./plugins/vortex-animation-director"
        for item in entries
    )
    if not valid_entry:
        fail("Marketplace must declare vortex-animation-director with the correct local source")
if plugin and plugin.get("name") != "vortex-animation-director":
    fail("Plugin manifest name does not match the marketplace entry")

readme = read_text("README.md")
changelog = read_text("CHANGELOG.md")
entries = marketplace.get("plugins", []) if marketplace else []
marketplace_version = entries[0].get("version") if entries and isinstance(entries[0], dict) else None
plugin_version = plugin.get("version") if plugin else None
if not marketplace_version or marketplace_version != plugin_version:
    fail("Marketplace and plugin manifest versions must match")
else:
    if f"**Current release:** {marketplace_version}" not in readme:
        fail("README current release must match manifest version")
    if f"## [{marketplace_version}]" not in changelog:
        fail("CHANGELOG must contain a heading for the current release")

if ERRORS:
    print("VORTEX SKILLS validation failed:")
    for error in ERRORS:
        print(f"- {error}")
    sys.exit(1)
print("VORTEX SKILLS validation passed.")
