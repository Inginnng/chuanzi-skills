#!/usr/bin/env python3
"""Validate corpus/*.json and optionally check generated pages and shared skill files."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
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


def validate_comments(data: dict) -> list[str]:
    """Keep original examples tied to retrievable observation notes."""
    sources, items = data.get("sources"), data.get("items")
    if not isinstance(sources, dict) or not sources or not isinstance(items, list) or not items:
        return ["comments.json: sources and items must be populated"]

    def valid_day(value: str) -> bool:
        try:
            return date.fromisoformat(value).isoformat() == value
        except (TypeError, ValueError):
            return False

    def has_text(value: object) -> bool:
        return isinstance(value, str) and bool(value.strip())

    errors = []
    if not valid_day(data.get("updated_at")):
        errors.append("comments.json: invalid updated_at")
    patterns = {
        "B": r"https://www\.bilibili\.com/video/BV[A-Za-z0-9]{10}/#reply[0-9]+",
        "D": r"https://www\.douyin\.com/video/[0-9]+",
    }
    for key, source in sources.items():
        prefix = f"comments.json source {key}"
        if not re.fullmatch(r"[BD][0-9]{2,}", key) or not isinstance(source, dict):
            errors.append(f"{prefix}: invalid source")
            continue
        if not re.fullmatch(patterns[key[0]], str(source.get("url"))):
            errors.append(f"{prefix}: expected a video link (with a reply ID on Bilibili)")
        if not valid_day(source.get("seen")) or not all(has_text(source.get(k)) for k in ("title", "note")):
            errors.append(f"{prefix}: missing title, note or observation date")

    ids, examples = set(), set()
    for idx, item in enumerate(items):
        prefix = f"comments.json item {idx}"
        if not isinstance(item, dict) or not all(has_text(item.get(k)) for k in ("id", "scene", "topic")):
            errors.append(f"{prefix}: missing id, scene or topic")
            continue
        name, mode = item["id"], item.get("mode")
        if not SLUG_RE.fullmatch(name) or name in ids:
            errors.append(f"{prefix}: invalid or duplicate id {name}")
        ids.add(name)
        if mode not in ("主评", "接楼", "接龙", "长串", "弹幕"):
            errors.append(f"{name}: invalid mode")
        if "feedback" in item and item["feedback"] not in ("保留", "改稿"):
            errors.append(f"{name}: feedback must be 保留 or 改稿, or omitted for drafts")
        refs = item.get("sources")
        if not isinstance(refs, list) or not refs or any(not has_text(k) or k not in sources for k in refs):
            errors.append(f"{name}: missing or unknown observation")
        lines = item.get("lines")
        if not isinstance(lines, list) or not lines or not all(map(has_text, lines)):
            errors.append(f"{name}: expected nonempty lines")
            continue
        if (len(lines) > 1) != (mode == "接龙"):
            errors.append(f"{name}: only 接龙 has multiple turns")
        text = tuple(line.strip() for line in lines)
        if text in examples:
            errors.append(f"{name}: duplicate example")
        examples.add(text)
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate chuanzi corpus JSON files.")
    parser.add_argument(
        "--check-sync",
        action="store_true",
        help="Also verify generated pages and shared skill files are in sync.",
    )
    args = parser.parse_args()

    memes = load_json(CORPUS_DIR / "memes.json")
    templates = load_json(CORPUS_DIR / "templates.json")
    lexicon = load_json(CORPUS_DIR / "lexicon.json")
    comments = load_json(CORPUS_DIR / "comments.json")

    errors = [
        *validate_memes(memes),
        *validate_templates(templates),
        *validate_lexicon(lexicon),
        *validate_comments(comments),
    ]

    if args.check_sync and not errors:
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
        f"{len(lexicon['buzzwords'])} buzzwords, {len(comments['items'])} scenes, "
        f"{len(comments['sources'])} observations."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
