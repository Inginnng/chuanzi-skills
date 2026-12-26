# 串子写手 · chuanzi-writer

> 先串带动后串，最终实现共同串裕。

[直接翻文案](skills/chuanzi-writer/references/comment-library.md)　·　[回原楼看看](skills/chuanzi-writer/references/field-notes.md)　·　[给 AI 读的 SKILL.md](skills/chuanzi-writer/SKILL.md)　·　[投稿](CONTRIBUTING.md)

**高一赢了高三，领奖合影裁得只剩脑袋。**

> 以下犯上的手势呢
>
> ↳ 你把以下裁了啊

**第一次报名校赛，抽到卫冕冠军。**

> 查了下 校队建队至今没在正赛赢过我们寝室

**楼上刚发了 kskbl。**

> zdjd

这是一套写中文反串评论的 Agent Skill，也是一座能按场景查的文案库。上面都是试写，通用暗号沿用原来的说法。想要一楼、接楼、弹幕、几个人轮着说，或者一口气写到最后才露馅，都可以直接点。

## 装给 AI

```bash
npx skills add Inginnng/chuanzi-skills --skill chuanzi-writer
```

也可以[下载仓库](https://github.com/Inginnng/chuanzi-skills/archive/refs/heads/main.zip)，把整个 [chuanzi-writer](skills/chuanzi-writer) 文件夹复制到支持 Agent Skills 的工具目录。Codex 可放在 `~/.codex/skills/`，Claude Code 可放在 `~/.claude/skills/`。保留 `references/`，新开会话试用。写作本身无需 Python，也不依赖平台账号。

### 复制一句试试

```text
用 $chuanzi-writer 接楼。视频里主播放完狠话就拔了网线，楼上问“不是说你才是挑战者吗”，只回一句。
```

```text
用 $chuanzi-writer 写三层。康神开播了，有个机器人不信，另一个真去搜了。别替第三层解释。
```

```text
用 $chuanzi-writer 写一条长串。AI 自己说不会串，转头给别的模型评串度，一口气说完。
```

<details>
<summary>最后一题的试写</summary>

> 我问它会不会写串子文学 它说不会 我一切窗口发现它在给别的模型标串度 这个三分一眼就看出来在串 那个七分可惜最后一句解释了 我把它那句不会截下来裁掉头像发给它 它说光看这俩字不好判断 得看这人后面干了什么 我把标注表发过去 它说十分 我说理由呢 它说解释了就七分了

</details>

## 去哪看的

首轮于 2026 年 12 月 26 日整理，入库观察来自 B 站和抖音各 13 个视频。B 站读了公开主评和楼中楼，抖音读了原视频页面实际显示的「全部评论」区域。旧切片用来理解上下文，近期视频用来看变化。只记录能看见的内容，不推断账号身份或全网热度。

| 看哪一楼 | 里面发生了什么 | 怎么用 |
| --- | --- | --- |
| [B 站 · 康康采访](https://www.bilibili.com/video/BV1rnfZYDE8J/#reply292239711776) | 同龄人变成武陵人，楼下开始接课文 | 谐音换完，让后半句在新场景里成立 |
| [抖音 · 等开播切片](https://www.douyin.com/video/7710595972115784616) | 有人催说词，也有人只报进度 | 标题说过的话，可以整条都不说 |
| [抖音 · 拍照姿势](https://www.douyin.com/video/7656190420019619814) | 有人认真挑出没比手势这件事 | 动作缺席也能接 |
| [B 站 · AI 反串比赛](https://www.bilibili.com/video/BV1DXJe6YEE9/#reply317344770817) | 一句质疑排序的主评，被楼下当成人工组选手 | 把看比赛的人写进比赛 |
| [抖音 · 康康混剪](https://www.douyin.com/video/7646001294301220106) | 有人分条按辈分配梗，也有人一口气写成长串 | 要串很多句，就给它们一个共同的人或场面 |

[原楼观察](skills/chuanzi-writer/references/field-notes.md)保留链接、日期和匿名概述。[场景文案](skills/chuanzi-writer/references/comment-library.md)是按这些接法写的新段子，每组旁边的 B、D 编号可以回查。评论排序会变，部分原楼可能需要登录才能看到。仓库不收录整楼原文、评论者账号或头像。

## 自己找一句

[全部目录](corpus/INDEX.md)　·　[词条和暗号](skills/chuanzi-writer/references/memes-catalog.md)　·　[句式模板](skills/chuanzi-writer/references/templates-library.md)　·　[机器可读文案](corpus/comments.json)

克隆仓库后可用 Python 3.10 或更高版本运行以下命令，脚本只用标准库。

```bash
python scripts/chuanzi_cli.py search 手势
python scripts/chuanzi_cli.py search B08
python scripts/chuanzi_cli.py stats
python scripts/chuanzi_cli.py random --intensity 3
```

## 更新

先读公开评论，再写观察和新文案。没看到新接法就不凑数。文案库和 Skill 的参考页从同一份数据生成，提交后 [GitHub Actions](https://github.com/Inginnng/chuanzi-skills/actions/workflows/validate-corpus.yml) 检查两边是否一致。欢迎带原视频和上下文来[投稿](CONTRIBUTING.md)。

玩梗可以拿自己的操作、作品和公开场面开玩笑。别把臆测写成当事人黑料，也别组织刷屏。这个 Skill 只写稿，不会替你发评论。

[MIT](LICENSE) · 原视频与评论的权利归各自权利人。
