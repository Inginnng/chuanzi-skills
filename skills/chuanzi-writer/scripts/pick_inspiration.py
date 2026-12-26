#!/usr/bin/env python3
"""Lightweight inspiration picker for the chuanzi-writer skill.

Works both inside the full chuanzi-skills repository (reading corpus/*.json)
and when installed standalone (falling back to parsing references/*.md).
Zero external dependencies (Python 3.8+ standard library only).
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
from pathlib import Path
from typing import Any


def _find_repo_corpus() -> Path | None:
    here = Path(__file__).resolve()
    # skills/chuanzi-writer/scripts/pick_inspiration.py -> repo root is 3 levels up
    candidate = here.parents[3] / "corpus"
    if (candidate / "memes.json").exists() and (candidate / "templates.json").exists():
        return candidate
    return None


def _parse_markdown_items(md_path: Path) -> list[dict[str, Any]]:
    if not md_path.exists():
        return []
    text = md_path.read_text(encoding="utf-8")
    sections = re.split(r"^###\s+", text, flags=re.MULTILINE)[1:]
    items: list[dict[str, Any]] = []
    for sec in sections:
        lines = sec.strip().splitlines()
        if not lines:
            continue
        title = lines[0].strip()
        body = "\n".join(lines[1:]).strip()
        fields = dict(re.findall(r"\*\*([^*]+)\*\*[：　]([^｜\n]*)", body))
        platforms = fields.get("平台") or fields.get("适配平台", "")
        item = {
            "title": title,
            "intensity": int(fields["串度"].strip(" `L")),
            "platforms": [p.strip() for p in platforms.split(",")],
        }
        quotes = re.findall(r"^  > (.+)$", body, re.MULTILINE)
        if "流派" in fields:
            item.update(archetype=fields["流派"].strip(), template=quotes[0], example=quotes[1])
        else:
            item.update(vibe=fields["核心气质"].strip(), examples=quotes)
        items.append(item)
    return items


def load_data() -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    corpus_dir = _find_repo_corpus()
    if corpus_dir is not None:
        memes = json.loads((corpus_dir / "memes.json").read_text(encoding="utf-8"))["items"]
        templates = json.loads((corpus_dir / "templates.json").read_text(encoding="utf-8"))["items"]
        lexicon = json.loads((corpus_dir / "lexicon.json").read_text(encoding="utf-8"))
        return memes, templates, lexicon

    refs_dir = Path(__file__).resolve().parents[1] / "references"
    memes = _parse_markdown_items(refs_dir / "memes-catalog.md")
    templates = _parse_markdown_items(refs_dir / "templates-library.md")
    catalog = (refs_dir / "memes-catalog.md").read_text(encoding="utf-8")
    lexicon = {}
    for key, label in (("openers", "起手式"), ("parentheticals", "括号补刀"), ("closers", "收尾词")):
        line = next((s for s in catalog.splitlines() if s.startswith(f"- **{label}**")), "")
        lexicon[key] = re.findall(r"`([^`]+)`", line)
    return memes, templates, lexicon


def main() -> int:
    parser = argparse.ArgumentParser(description="抽取串子文案灵感组合（热梗 + 模板 + 补刀词）")
    parser.add_argument("--intensity", type=int, choices=[1, 2, 3, 4, 5], help="筛选串度等级 L1-L5")
    parser.add_argument("--platform", type=str, help="筛选平台：bilibili/douyin/tieba/xiaohongshu/tech")
    parser.add_argument("--count", type=int, default=2, help="抽取热梗数量（默认 2）")
    parser.add_argument("--seed", type=int, help="可选随机种子，便于复现")
    args = parser.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    memes, templates, lexicon = load_data()

    def match(item: dict[str, Any]) -> bool:
        if args.intensity and item["intensity"] != args.intensity:
            return False
        if args.platform and item.get("platforms") and args.platform not in item["platforms"]:
            return False
        return True

    filtered_memes = [m for m in memes if match(m)]
    filtered_templates = [t for t in templates if match(t)]
    if args.count < 1:
        parser.error("--count must be positive")
    if not filtered_memes and not filtered_templates:
        parser.error("没有匹配项，请放宽平台或等级条件")

    picked_memes = random.sample(filtered_memes, k=min(args.count, len(filtered_memes)))
    picked_template = random.choice(filtered_templates) if filtered_templates else None

    result: dict[str, Any] = {
        "memes": [
            {
                "title": m.get("title"),
                "intensity": f"L{m.get('intensity', 3)}",
                "vibe": m.get("vibe") or m.get("summary", ""),
                "examples": m.get("examples", [])[:2],
            }
            for m in picked_memes
        ],
        "template": {
            "title": picked_template.get("title"),
            "archetype": picked_template.get("archetype"),
            "template": picked_template.get("template") or picked_template.get("summary", ""),
            "example": picked_template.get("example"),
        }
        if picked_template
        else None,
    }

    if lexicon:
        result["opener"] = random.choice(lexicon.get("openers", [""]))
        result["parenthetical"] = random.choice(lexicon.get("parentheticals", [""]))
        result["closer"] = random.choice(lexicon.get("closers", [""]))

    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
