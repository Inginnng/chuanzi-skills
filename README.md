# 串子写手 · chuanzi-writer

> 先串带动后串，最终实现共同串裕。

[直接翻文案](skills/chuanzi-writer/references/comment-library.md)　·　[回原楼看看](skills/chuanzi-writer/references/field-notes.md)　·　[给 AI 读的 SKILL.md](skills/chuanzi-writer/SKILL.md)　·　[投稿](CONTRIBUTING.md)

**[同一条考研视频](https://www.bilibili.com/video/BV1LHyxzFExN/)，三种接法。**

自己发一条，把年年来做题的 AI 当成考生。

> 怎么又是它，去年没录取吗？

[好几个人在猜它答完题以后，花多久斟酌措辞。](https://www.bilibili.com/video/BV1LHyxzFExN/#reply321049754593)顺着这个话题，换考生来讲。

> 我就问了句能不能考上，它先肯定了我这一年的努力

换到[问能不能用它辅导考研](https://www.bilibili.com/video/BV1LHyxzFExN/#reply324862079808)那一楼。

> 挺有耐心的，讲到第三遍就开始问我哪一步能看懂了

**[听键盘声猜古诗](https://www.bilibili.com/video/BV1FnC2ztE2V/#reply327102415648)，有人替模型想了个偷懒的办法，直接打开文档看。**

> 它听见你按 Ctrl+S 才去看的，怎么不算听声辨诗了

上面都是试写。给一个视频，先看当时可见的热评和楼中楼，再选适合的说法。有人套句式，有人装傻反串，也有人只是顺着楼上的话开个玩笑。默认给一条，读一遍就懂。也可以点接龙、长串、改稿和盲测。

[怎么读评论和辨串](skills/chuanzi-writer/references/blind-review.md)　·　[看改稿前后](skills/chuanzi-writer/references/anti-ai-checklist.md)　·　[看 47 个视频的盲写对照](corpus/2026-12-27.md)

## 装给 AI

```bash
npx skills add Inginnng/chuanzi-skills --skill chuanzi-writer
```

也可以[下载仓库](https://github.com/Inginnng/chuanzi-skills/archive/refs/heads/main.zip)，把整个 [chuanzi-writer](skills/chuanzi-writer) 文件夹复制到支持 Agent Skills 的工具目录。Codex 可放在 `~/.codex/skills/`，Claude Code 可放在 `~/.claude/skills/`。保留 `references/`，新开会话试用。直接给场景或贴评论就能写，不需要 Python。要看实时热评，需要能访问作品评论区的工具。

### 复制一句试试

```text
用 $chuanzi-writer 看看 https://www.bilibili.com/video/BV1FnC2ztE2V/ 现在的热评。选两条在聊不同事情的，各接一句，给我看你回的是哪一楼。
```

```text
用 $chuanzi-writer 串一句。AI 用鼠标把自己生成的图临摹了一遍，你坚持说它没拿到原画师授权。
```

```text
用 $chuanzi-writer 接楼。视频是 AI 做数学题，楼上说真厉害就治好全人类的近视。回他一句。
```

```text
用 $chuanzi-writer 写个固定句式。寝室球赛遇上校队，地上摆了两只拖鞋当球门。用“你才是挑战者”。
```

## 去哪看的

首轮于 2026 年 12 月 26 日整理。12 月 27 日做过一轮先写再看的测试，保留了错例、存疑发言和认真讨论作对照。随后又按热评先行的方式看了 16 条 B 站视频和 4 条抖音作品的公开评论，含回看。新观察从 [B55](skills/chuanzi-writer/references/field-notes.md#b55) 和 [D19](skills/chuanzi-writer/references/field-notes.md#d19) 开始。B 站读了公开主评和楼中楼，抖音读了原视频页面实际显示的「全部评论」区域。旧切片用来理解上下文，近期视频用来看变化。只记录能看见的内容，不推断账号身份或全网热度。

| 看哪一楼 | 里面发生了什么 | 怎么用 |
| --- | --- | --- |
| [B 站 · 考生回忆版](https://www.bilibili.com/video/BV1MbUWzHEzZ/#reply323765998417) | 热评怪答案发得晚，简介却说卷子是考生回忆版 | 找简介里刚好能回上这一楼的词 |
| [B 站 · 拼图论实验](https://www.bilibili.com/video/BV1AFC4zgED7/#reply326823996736) | 有人把拼接缩小到一个像素 | 抓住对方一个词不肯松口 |
| [B 站 · 奥数速通](https://www.bilibili.com/video/BV1WCyAz2Eom/#reply326935565184) | 拿初中月考压奥数，楼下沿用开头，连饭量都比上了 | 自夸的口气不变，成绩越报越小 |
| [抖音 · CXY 合集](https://www.douyin.com/video/7713090497107100762) | 年龄被听成报价，楼下开始谈学生价。另一楼有人问梗，大家认真指路 | 看谁先换了单位，别把真提问当反串 |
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

要读一条 B 站视频当前的公开评论，可用下面两条命令分别看热门页和某一楼。只读首批结果，不需要登录。返回的正文仅供现场参考，别将原始输出入库。[使用说明和抖音读楼方法](skills/chuanzi-writer/references/blind-review.md)。

```bash
python skills/chuanzi-writer/scripts/read_bilibili.py BV1MbUWzHEzZ
python skills/chuanzi-writer/scripts/read_bilibili.py BV1MbUWzHEzZ --root 323765998417
```

## 更新

更新时先找这条视频下被多人提起的细节，再看不同楼层怎么接。试写要分清主评和回楼，不照搬热评，也不按长短选稿。盲测单独留原稿做对照。没看到新接法就不凑数。文案库和 Skill 的参考页从同一份数据生成，提交后 [GitHub Actions](https://github.com/Inginnng/chuanzi-skills/actions/workflows/validate-corpus.yml) 检查两边是否一致。欢迎带原视频和上下文来[投稿](CONTRIBUTING.md)。

玩梗可以拿自己的操作、作品和公开场面开玩笑。别把臆测写成当事人黑料，也别组织刷屏。这个 Skill 只写稿，不会替你发评论。

[MIT](LICENSE) · 原视频与评论的权利归各自权利人。
