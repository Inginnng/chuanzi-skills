#!/usr/bin/env python3
"""Validate corpus/*.json files and optionally verify generated docs are in sync."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORPUS_DIR = ROOT / "corpus"
SLUG_RE = re.compile(r"^[a-z0-9-]+$")
VALID_PLATFORMS = {"bilibili", "douyin", "tieba", "xiaohongshu", "live", "tech", "weibo"}


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise ValueError(f"Failed to parse {path.relative_to(ROOT)}: {exc}") from exc


def validate_memes(data: dict) -> list[str]:
    errors: list[str] = []
    if not isinstance(data.get("items"), list) or not data["items"]:
        return ["memes.json: 'items' must be a non-empty list"]

    seen_ids: set[str] = set()
    for idx, item in enumerate(data["items"]):
        prefix = f"memes.json[{idx}]"
        item_id = item.get("id", "")
        if not isinstance(item_id, str) or not SLUG_RE.match(item_id):
            errors.append(f"{prefix}: invalid id '{item_id}' (use lowercase a-z, 0-9, hyphen)")
        elif item_id in seen_ids:
            errors.append(f"{prefix}: duplicate id '{item_id}'")
        seen_ids.add(item_id)

        for field in ("title", "origin", "vibe", "usage_tips"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                errors.append(f"{prefix} ({item_id}): missing or empty '{field}'")

        intensity = item.get("intensity")
        if not isinstance(intensity, int) or not (1 <= intensity <= 5):
            errors.append(f"{prefix} ({item_id}): 'intensity' must be integer 1..5")

        examples = item.get("examples")
        if not isinstance(examples, list) or not examples:
            errors.append(f"{prefix} ({item_id}): 'examples' must be a non-empty list")

        platforms = item.get("platforms", [])
        if not isinstance(platforms, list) or not platforms:
            errors.append(f"{prefix} ({item_id}): 'platforms' must be a non-empty list")
        else:
            unknown = set(platforms) - VALID_PLATFORMS
            if unknown:
                errors.append(f"{prefix} ({item_id}): unknown platforms {sorted(unknown)}")

        tags = item.get("tags")
        if not isinstance(tags, list) or not tags:
            errors.append(f"{prefix} ({item_id}): 'tags' must be a non-empty list")

    return errors


def validate_templates(data: dict) -> list[str]:
    errors: list[str] = []
    if not isinstance(data.get("items"), list) or not data["items"]:
        return ["templates.json: 'items' must be a non-empty list"]

    seen_ids: set[str] = set()
    for idx, item in enumerate(data["items"]):
        prefix = f"templates.json[{idx}]"
        item_id = item.get("id", "")
        if not isinstance(item_id, str) or not SLUG_RE.match(item_id):
            errors.append(f"{prefix}: invalid id '{item_id}'")
        elif item_id in seen_ids:
            errors.append(f"{prefix}: duplicate id '{item_id}'")
        seen_ids.add(item_id)

        for field in ("title", "archetype", "template", "example", "why_it_works"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                errors.append(f"{prefix} ({item_id}): missing or empty '{field}'")

        intensity = item.get("intensity")
        if not isinstance(intensity, int) or not (1 <= intensity <= 5):
            errors.append(f"{prefix} ({item_id}): 'intensity' must be integer 1..5")

        slots = item.get("slots")
        if not isinstance(slots, list) or not slots:
            errors.append(f"{prefix} ({item_id}): 'slots' must be a non-empty list")

        platforms = item.get("platforms", [])
        if not isinstance(platforms, list) or not platforms:
            errors.append(f"{prefix} ({item_id}): 'platforms' must be a non-empty list")
        else:
            unknown = set(platforms) - VALID_PLATFORMS
            if unknown:
                errors.append(f"{prefix} ({item_id}): unknown platforms {sorted(unknown)}")

    return errors


def validate_lexicon(data: dict) -> list[str]:
    errors: list[str] = []
    for key in ("openers", "parentheticals", "closers", "buzzwords", "ai_smell_blacklist"):
        val = data.get(key)
        if not isinstance(val, list) or not val:
            errors.append(f"lexicon.json: '{key}' must be a non-empty list")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate chuanzi corpus JSON files.")
    parser.add_argument(
        "--check-sync",
        action="store_true",
        help="Also verify generated Markdown files match corpus/*.json.",
    )
    args = parser.parse_args()

    memes = load_json(CORPUS_DIR / "memes.json")
    templates = load_json(CORPUS_DIR / "templates.json")
    lexicon = load_json(CORPUS_DIR / "lexicon.json")

    errors = [
        *validate_memes(memes),
        *validate_templates(templates),
        *validate_lexicon(lexicon),
    ]

    if args.check_sync:
        from sync_skill import render_all

        expected = render_all()
        for rel_path, expected_content in expected.items():
            target = ROOT / rel_path
            if not target.exists():
                errors.append(f"Missing generated file: {rel_path} (run python scripts/sync_skill.py)")
            else:
                actual = target.read_text(encoding="utf-8").replace("\r\n", "\n")
                if actual != expected_content.replace("\r\n", "\n"):
                    errors.append(f"Out-of-sync generated file: {rel_path} (run python scripts/sync_skill.py)")

    if errors:
        for err in errors:
            print(f"[ERROR] {err}", file=sys.stderr)
        return 1

    print(
        f"[OK] Corpus valid: {len(memes['items'])} memes, "
        f"{len(templates['items'])} templates, "
        f"{len(lexicon['buzzwords'])} buzzwords."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
