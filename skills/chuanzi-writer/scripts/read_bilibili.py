#!/usr/bin/env python3
"""Read public Bilibili comments. Use --hot for a sample of top-level comments."""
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
        "parent": str(comment["parent"]) if comment.get("parent") not in (0, "0", None) else None,
        "day": datetime.fromtimestamp(comment["ctime"], timezone(timedelta(hours=8))).date().isoformat(),
        "likes": comment.get("like"),
        "text": re.sub(r"@[^\s:：]+", "@…", text),
        "pictures": len(content.get("pictures") or []),
    }


def hot_page(oid: int, offset: int) -> dict:
    data = fetch("v2/reply/main", type=1, oid=oid, mode=3, next=offset)
    if (data.get("cursor") or {}).get("mode") != 3:
        raise ValueError("未能核对热门排序")
    return data


def read(video: str, root: str | None = None, *, roots_only: bool = False, hot: bool = False) -> dict:
    match = re.search(r"\bBV[A-Za-z0-9]{10}\b", video)
    if not match:
        raise ValueError("请提供 BV 号或含 BV 号的原视频链接")
    if not root and (fragment := re.search(r"#reply(\d+)\b", video)):
        root = fragment[1]
    if (roots_only or hot) and root is not None:
        option = "--hot" if hot else "--roots-only"
        raise ValueError(f"{option} 只接受视频链接或 BV 号，请去掉 --root 或链接里的 #reply 楼号")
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

    result.update(scope="热门排序首批主评，已隐藏楼中楼" if roots_only else "热门排序首批主评和可见回复",
                  pinned=[], comments=[])
    if hot:
        result.update(scope="热门页主评按采样时赞数分组排序，置顶、带图另列，不含回复", illustrated=[])
    seen, offsets = set(), set()
    offset = 0
    page_limit = 3 if hot else 1
    for page in range(1, page_limit + 1):
        try:
            data = hot_page(view["aid"], offset)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            if page == 1:
                raise
            result["warning"] = f"第 {page} 页未能核实，仅展示此前采样。{exc}"
            break
        offsets.add(offset)
        for group, records in (("pinned", data.get("top_replies")), ("comments", data.get("replies"))):
            for pos, comment in enumerate(records or [], 1):
                rid = str(comment["rpid"])
                if rid in seen or comment.get("parent") not in (0, "0", None):
                    continue
                seen.add(rid)
                item = dict(row(comment), url=base+"#reply"+rid)
                if hot:
                    item.update(page=page, position=pos)
                elif not roots_only:
                    item["replies"] = [row(r) for r in comment.get("replies") or []]
                target = "illustrated" if hot and group == "comments" and item["pictures"] else group
                result[target].append(item)
        if not hot:
            break
        result["pages_read"] = page
        cursor = data["cursor"]
        if cursor.get("is_end") or not data.get("replies") or page == page_limit:
            break
        offset = cursor.get("next")
        if not isinstance(offset, int) or offset <= 0 or offset in offsets:
            result["warning"] = "未取得有效的下一页游标，仅展示已读取的主评。"
            break
    if not seen:
        raise ValueError("没有读到公开评论正文")
    if hot:
        for group in ("comments", "illustrated"):
            result[group].sort(key=lambda x: x["likes"] if x["likes"] is not None else -1, reverse=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", help="BV 号或原视频链接，含 #reply 楼号时直接读该楼")
    parser.add_argument("--root", help="指定主楼编号，展开首批回复")
    parser.add_argument("--hot", action="store_true", help="只取前三页可见热门主评，去重后按赞数排，置顶、带图另列")
    parser.add_argument("--roots-only", action="store_true", help="按原顺序显示首批热门主评和置顶，隐藏楼中楼")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(json.dumps(read(args.video, args.root, roots_only=args.roots_only, hot=args.hot), ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"无法读取评论，改看原页面或说明缺失。{exc}\n")
