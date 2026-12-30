#!/usr/bin/env python3
"""CLI helper for browsing, searching, rolling, and updating the chuanzi corpus."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import random
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORPUS_DIR = ROOT / "corpus"
CIRCLE_DIR = ROOT / "skills/chuanzi-writer/references/circles"


def load_json(name: str) -> dict:
    return json.loads((CORPUS_DIR / name).read_text(encoding="utf-8"))


def save_json(name: str, data: dict) -> None:
    (CORPUS_DIR / name).write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def cmd_stats(_: argparse.Namespace) -> int:
    comments = load_json("comments.json")
    videos = {s["url"].split("#")[0] for s in comments["sources"].values()}
    print(f"Scenes:    {len(comments['items'])} (updated {comments['updated_at']})")
    print(f"Fieldwork: {len(comments['sources'])} notes from {len(videos)} videos")
    memes = load_json("memes.json")
    templates = load_json("templates.json")
    lexicon = load_json("lexicon.json")
    print(f"Memes:     {len(memes['items'])} (updated {memes.get('updated_at')})")
    print(f"Templates: {len(templates['items'])} (updated {templates.get('updated_at')})")
    print(f"Buzzwords: {len(lexicon['buzzwords'])}")
    print(f"Circles:   {len(list(CIRCLE_DIR.glob('*.md')))} guides")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    q = args.query.lower()
    memes = load_json("memes.json")["items"]
    templates = load_json("templates.json")["items"]

    print(f"=== Search: {args.query} ===")
    hits = 0
    circle_query = q.replace(" ", "").removesuffix("圈")
    for path in sorted(CIRCLE_DIR.glob("*.md")):
        intro, *sections = path.read_text(encoding="utf-8").split("\n### ")
        name = intro.splitlines()[0].lstrip("# ")
        whole_guide = (circle_query and circle_query in name.lower().replace(" ", "")) or q == path.stem
        for section in sections:
            if whole_guide or q in section.lower() or q in intro.lower():
                title, _, body = section.strip().partition("\n")
                print(f"[圈内梗 · {name}] {title}")
                print(body.strip())
                hits += 1
    comments = load_json("comments.json")
    for item in comments["items"]:
        if q not in json.dumps(item, ensure_ascii=False).lower():
            continue
        hits += 1
        status = "读者" + item["feedback"] if item.get("feedback") else "试写"
        print(f"[{status} · {item['mode']} · {item['topic']}] {item['scene']}  ({', '.join(item['sources'])})")
        for line in item["lines"]:
            print("  > " + line.replace("\n", "\n    "))
    for key, source in comments["sources"].items():
        if q == key.lower() or q in (source["title"] + source["note"]).lower():
            hits += 1
            print(f"[观察 {key}] {source['title']}  {source['url']}")
            print(f"  {source['note']}")
    for m in memes:
        blob = json.dumps(m, ensure_ascii=False).lower()
        if q in blob:
            hits += 1
            print(f"[Meme L{m['intensity']}] {m['id']} — {m['title']}")
            print(f"  示例: {m['examples'][0]}")
    for t in templates:
        blob = json.dumps(t, ensure_ascii=False).lower()
        if q in blob:
            hits += 1
            print(f"[Template L{t['intensity']}] {t['id']} — {t['title']} ({t['archetype']})")
            print(f"  示范: {t['example']}")
    if hits == 0:
        print("没搜到相关词条，看来是个新梗，快用 add-meme 收录进去。")
    return 0


def cmd_random(args: argparse.Namespace) -> int:
    memes = load_json("memes.json")["items"]
    templates = load_json("templates.json")["items"]
    lexicon = load_json("lexicon.json")

    if args.intensity:
        memes = [m for m in memes if m["intensity"] == args.intensity] or memes
        templates = [t for t in templates if t["intensity"] == args.intensity] or templates

    meme = random.choice(memes)
    tpl = random.choice(templates)
    print(f"🎲 抽签热梗 [L{meme['intensity']}]: {meme['title']}")
    print(f"   示范: {random.choice(meme['examples'])}")
    print(f"🧩 抽签模板 [L{tpl['intensity']}]: {tpl['title']} ({tpl['archetype']})")
    print(f"   骨架: {tpl['template']}")
    print(f"🧷 推荐补刀: {random.choice(lexicon['parentheticals'])} / 收尾: {random.choice(lexicon['closers'])}")
    return 0


def cmd_add_meme(args: argparse.Namespace) -> int:
    data = load_json("memes.json")
    if any(m["id"] == args.id for m in data["items"]):
        print(f"[ERROR] Meme id '{args.id}' already exists.", file=sys.stderr)
        return 1

    today = dt.date.today().isoformat()
    entry = {
        "id": args.id,
        "title": args.title,
        "aliases": [a.strip() for a in args.aliases.split(",") if a.strip()] if args.aliases else [],
        "origin": args.origin,
        "vibe": args.vibe,
        "call_and_response": [c.strip() for c in args.call_and_response.split("|") if c.strip()]
        if args.call_and_response
        else [],
        "usage_tips": args.usage_tips,
        "examples": [e.strip() for e in args.examples.split("|") if e.strip()],
        "intensity": args.intensity,
        "platforms": [p.strip() for p in args.platforms.split(",") if p.strip()],
        "tags": [t.strip() for t in args.tags.split(",") if t.strip()],
        "added_at": today,
    }
    data["items"].append(entry)
    data["updated_at"] = today
    save_json("memes.json", data)
    print(f"[ADDED] Meme '{args.id}' saved to corpus/memes.json")

    if not args.no_sync:
        return subprocess.call([sys.executable, str(ROOT / "scripts" / "sync_skill.py")])
    return 0


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="串子文案库管理工具（chuanzi-skills）")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("stats", help="查看文案库统计")

    p_search = sub.add_parser("search", help="按关键词或观察编号搜索圈内梗、文案、原楼和模板")
    p_search.add_argument("query", help="搜索词（如 康神 / 以下犯上 / 挑战者 / 理中客）")

    p_rand = sub.add_parser("random", help="随机抽签一组热梗+模板灵感")
    p_rand.add_argument("--intensity", type=int, choices=[1, 2, 3, 4, 5], help="指定串度 L1-L5")

    p_add = sub.add_parser("add-meme", help="快速新增一条热梗并自动同步 Skill 参考库")
    p_add.add_argument("--id", required=True, help="英文短横线 slug，如 chuan-zi-xin-geng")
    p_add.add_argument("--title", required=True, help="梗标题")
    p_add.add_argument("--aliases", default="", help="别名/缩写，英文逗号分隔")
    p_add.add_argument("--origin", required=True, help="梗出处")
    p_add.add_argument("--vibe", required=True, help="核心气质")
    p_add.add_argument("--call-and-response", default="", help="暗号接龙，竖线 | 分隔")
    p_add.add_argument("--usage-tips", required=True, help="使用技巧")
    p_add.add_argument("--examples", required=True, help="示范文案，竖线 | 分隔")
    p_add.add_argument("--intensity", type=int, default=3, choices=[1, 2, 3, 4, 5])
    p_add.add_argument("--platforms", default="bilibili,douyin", help="适用平台，英文逗号分隔")
    p_add.add_argument("--tags", required=True, help="标签，英文逗号分隔")
    p_add.add_argument("--no-sync", action="store_true", help="仅写入 JSON，不自动运行 sync_skill.py")

    args = parser.parse_args()
    handlers = {
        "stats": cmd_stats,
        "search": cmd_search,
        "random": cmd_random,
        "add-meme": cmd_add_meme,
    }
    return handlers[args.command](args)


if __name__ == "__main__":
    raise SystemExit(main())
