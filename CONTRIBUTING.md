# 怎么给视频写主评

可以在 Issue 或 PR 里贴公开视频链接，简单说一下画面、几条主评在聊什么，以及自己的试写。请省略评论者昵称、头像和无关个人信息。

## 更新场景文案

1. 默认[先读热评再写](skills/chuanzi-writer/references/blind-review.md)。当前选稿和每周维护只看主评，不展开楼中楼。B 站用 `--hot` 读公开热门页。抖音看作品的「全部评论」中独立发出的主评。对照同一视频下几种说法，分清置顶、图评和纯文字。搜索摘要、标题、弹幕、字幕、AI 文稿都不能当成评论。看不到正文就跳过。
2. 在 [corpus/comments.json](corpus/comments.json) 的 `sources` 下追加编号。B 站用 `B` 加数字，链接带 `#reply` 和主楼编号。抖音用 `D` 加数字，写原视频链接。`seen` 填实际观察日期，`note` 用自己的话记录现场和可借鉴的接法。旧编号要留给已经引用它的文案。链接失效时在概述中注明。说清是认真讨论、顺着聊、套句式，还是较像反串。判断有人在演时给出楼里的依据。单独一句反对、点赞数或一句“别串了”都不够。看不准就保留不确定性。
3. 可以只交原楼观察。有试稿再写到 `items`，`sources` 关联观察编号。用 `scene` 写清上文，`lines` 只放能发出去的文案。主评、接楼、弹幕、长串各占一个字符串，单条长文可用 `\n` 换行。接龙按楼层顺序放多个字符串。改一下 `updated_at`。`feedback` 默认留空不写。只有读者明确挑过的原句才加 `"feedback": "保留"`，用读者给出的改句时填 `"改稿"`。原楼点赞、作者自选和模型打分都不算。
4. 把热评遮住，读者只看视频也应该能懂。再把试稿放回同一组主评，检查是不是换词重讲了别人的笑点。固定暗号确实在现场流行时可以复读。读者没选的稿子和近义改写留作历史记录，别塞回示例。做盲写对照时，先在仓库外存好题目和原稿，再打开热门主评。

同一题读者喜欢原稿又亲自改了，文案库用改稿，原版留在试写记录里，别算两次。看[四级那条](corpus/2026-12-29.md)。练挑稿时可以[先藏住点赞数](skills/chuanzi-writer/references/blind-review.md)，再看不同说法在同一视频里的反响。两条网友评论谁赞多，不能代替读者对新稿的评价。

借用 [B03](skills/chuanzi-writer/references/field-notes.md#b03) 那种把提问当成找字题的接法，可以这样投稿。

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
