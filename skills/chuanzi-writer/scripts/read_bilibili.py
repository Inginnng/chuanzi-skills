#!/usr/bin/env python3
"""Read one public Bilibili hot page or one comment thread. No account or cache."""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, datetime, timedelta, timezone
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def fetch(path: str, **params) -> dict:
    url = "https://api.bilibili.com/x/" + path + "?" + urlencode(params)
    request = Request(url, headers={"User-Agent": "Mozilla/5.0", "Referer": "https://www.bilibili.com/"})
    with urlopen(request, timeout=12) as response:
        data = json.load(response)
    if data.get("code") != 0 or not isinstance(data.get("data"), dict):
        raise ValueError(f"平台返回 {data.get('code')}，{data.get('message', '无可用数据')}")
    return data["data"]


def row(comment: dict) -> dict:
    content = comment["content"]
    text = content.get("message") or ""
    for mention in content.get("members") or []:
        if mention.get("uname"):
            text = text.replace("@" + mention["uname"], "@…")
    return {
        "id": str(comment["rpid"]),
        "parent": str(comment["parent"]) if comment.get("parent") else None,
        "day": datetime.fromtimestamp(comment["ctime"], timezone(timedelta(hours=8))).date().isoformat(),
        "likes": comment.get("like"),
        "text": re.sub(r"@[^\s:：]+", "@…", text),
        "pictures": len(content.get("pictures") or []),
    }


def read(video: str, root: str | None = None, *, roots_only: bool = False) -> dict:
    match = re.search(r"\bBV[A-Za-z0-9]{10}\b", video)
    if not match:
        raise ValueError("请提供 BV 号或含 BV 号的原视频链接")
    if not root and (fragment := re.search(r"#reply(\d+)\b", video)):
        root = fragment[1]
    if roots_only and root is not None:
        raise ValueError("--roots-only 只接受视频链接或 BV 号，请去掉 --root 或链接里的 #reply 楼号")
    if root is not None and not re.fullmatch(r"[1-9]\d*", root):
        raise ValueError("楼号应为正整数")
    view = fetch("web-interface/view", bvid=match[0])
    base = f"https://www.bilibili.com/video/{view['bvid']}/"
    result = {"seen": date.today().isoformat(), "video": base, "title": view["title"], "description": view.get("desc", "")}
    if root:
        data = fetch("v2/reply/reply", type=1, oid=view["aid"], root=root, pn=1, ps=20)
        top = data.get("root") or {}
        if str(top.get("rpid")) != root or str(top.get("oid")) != str(view["aid"]):
            raise ValueError("未能核对指定主楼和视频的对应关系")
        result.update(scope="指定主楼和首批回复", url=base+"#reply"+root, root=row(top),
                      replies=[row(r) for r in data.get("replies") or []])
        return result

    data = fetch("v2/reply/main", type=1, oid=view["aid"], mode=3, next=0)
    cursor = data.get("cursor") or {}
    if cursor.get("mode") != 3:
        raise ValueError("未能核对热门排序")
    result.update(scope="热门排序首批主评，已隐藏楼中楼" if roots_only else "热门排序首批主评和可见回复",
                  pinned=[], comments=[])
    seen = set()
    for group, records in (("pinned", data.get("top_replies")), ("comments", data.get("replies"))):
        for comment in records or []:
            if comment["rpid"] in seen:
                continue
            seen.add(comment["rpid"])
            item = dict(row(comment), url=base+"#reply"+str(comment["rpid"]))
            if not roots_only:
                item["replies"] = [row(r) for r in comment.get("replies") or []]
            result[group].append(item)
    if not seen:
        raise ValueError("没有读到公开评论正文")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", help="BV 号或原视频链接，含 #reply 楼号时直接读该楼")
    parser.add_argument("--root", help="指定主楼编号，展开首批回复")
    parser.add_argument("--roots-only", action="store_true", help="回楼盲测时只显示置顶和热门主评，隐藏楼中楼")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(json.dumps(read(args.video, args.root, roots_only=args.roots_only), ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"无法读取评论，改看原页面或说明缺失。{exc}\n")
