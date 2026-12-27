# 给下一楼留点东西

可以在 Issue 或 PR 里贴公开视频链接，简单说一下画面、主评和下一层是怎么接的。请省略评论者昵称、头像和无关个人信息。

## 更新场景文案

1. 每次主动采样先按[盲写和复测](skills/chuanzi-writer/references/blind-review.md)进行。只读题面，存下一两句试写，再开原视频的评论区。用户投稿里已有评论时直接标明已看，不算盲测。搜索摘要、视频标题、弹幕、字幕、AI 文稿各自分开。分不清回复关系就写成几条独立评论。看不到评论的页面先跳过。
2. 在 [corpus/comments.json](corpus/comments.json) 的 `sources` 下追加编号。B 站用 `B` 加数字，链接带 `#reply` 和主楼编号。抖音用 `D` 加数字，写原视频链接。`seen` 填实际观察日期，`note` 用自己的话记录现场和可借鉴的接法。旧编号要留给已经引用它的文案。链接失效时在概述中注明。说清哪层在演，有什么接话证据。单独一句反对、点赞数或一句“别串了”都不够。看不准的只作对照。
3. 在 `items` 中写试稿，`sources` 关联观察编号。用 `scene` 写清上文，`lines` 只放能发出去的文案。主评、接楼、弹幕、长串各占一个字符串，单条长文可用 `\n` 换行。接龙按楼层顺序放多个字符串。改一下 `updated_at`。
4. 比较盲稿和原楼的口气、故意错认的地方、交给下一楼的那半句。猜错就记下错在哪，换没见过评论的视频复测。能跨视频复读的固定句式要保留。试写和改稿分开，不把网友整段评论搬来当示例。可参照[一次完整实测](corpus/2026-12-27.md)。

例如，借用 [B03](skills/chuanzi-writer/references/field-notes.md#b03) 那种把提问当成找字题的接法，可以这样投稿。

```json
{
  "id": "where-is-innovation",
  "topic": "顺着楼上接",
  "mode": "接楼",
  "scene": "发布会背景板上写着“创新中心”，楼上问创新在哪",
  "lines": ["中心左边"],
  "sources": ["B03"]
}
```

## 更新词条与模板

- [memes.json](corpus/memes.json) 放梗、别名、语境和试写。保留原有字段 `origin`，只写能说明的语境，别把最早找到的一条当成首创。也可以运行 `python scripts/chuanzi_cli.py add-meme --help`。
- [templates.json](corpus/templates.json) 放可改写的句式。示例里的动作、胜负关系和角色要说得通。
- [lexicon.json](corpus/lexicon.json) 放备选用词。它不表示词频排名。

## 同步与检查

用 Python 3.10+ 在仓库根目录运行。生成的目录和参考页随源文件一起提交，不要直接改带自动生成注释的页面。

```bash
python scripts/sync_skill.py
python scripts/validate_corpus.py --check-sync
python scripts/chuanzi_cli.py search B03
```

校验检查结构、观察编号、重复文案与生成页同步。它无法验证原楼含义，投稿前请再看一遍原视频下的上下文。没有新增接法时不必只改日期。
