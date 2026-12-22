#!/usr/bin/env python3
"""Validate VORTEX SKILLS metadata and required distribution manifests."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def read_text(relative: str) -> str:
    path = ROOT / relative
    if not path.is_file():
        fail(f"Missing required file: {relative}")
        return ""
    return path.read_text(encoding="utf-8")


def validate_skill(relative: str) -> None:
    text = read_text(relative)
    if not text:
        return
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not match:
        fail(f"{relative}: missing YAML front matter")
        return
    front = match.group(1)
    name = re.search(r"(?m)^name:\s*([a-z0-9]+(?:-[a-z0-9]+)*)\s*$", front)
    description = re.search(r"(?m)^description:\s*(\S.*)$", front)
    if not name:
        fail(f"{relative}: name must be lowercase kebab-case")
    if not description or len(description.group(1).strip()) < 20:
        fail(f"{relative}: description is missing or too short")
    if len(text.splitlines()) < 30:
        fail(f"{relative}: skill instructions look unexpectedly short")


def validate_json(relative: str) -> dict:
    try:
        return json.loads(read_text(relative))
    except (json.JSONDecodeError, OSError) as exc:
        fail(f"{relative}: invalid JSON ({exc})")
        return {}


marketplace = validate_json(".claude-plugin/marketplace.json")
plugin = validate_json("plugins/vortex-animation-director/.claude-plugin/plugin.json")

if marketplace:
    if marketplace.get("name") != "vortex-skills":
        fail("Marketplace name must be vortex-skills")
    entries = marketplace.get("plugins")
    if not isinstance(entries, list) or not entries:
        fail("Marketplace must declare at least one plugin")
    elif not any(item.get("name") == "vortex-animation-director" for item in entries):
        fail("Marketplace is missing vortex-animation-director")

if plugin and plugin.get("name") != "vortex-animation-director":
    fail("Plugin manifest name does not match the marketplace entry")

validate_skill("skills/vortex-animation-director/SKILL.md")
validate_skill("plugins/vortex-animation-director/skills/animation-director/SKILL.md")
validate_skill(".agents/skills/vortex-animation-director/SKILL.md")

if errors:
    print("VORTEX SKILLS validation failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("VORTEX SKILLS validation passed.")
