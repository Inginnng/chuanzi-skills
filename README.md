# 串子写手 · chuanzi-writer

> 先串带动后串，最终实现共同串裕。

[读者选稿和试写](skills/chuanzi-writer/references/comment-library.md)　·　[回原楼看看](skills/chuanzi-writer/references/field-notes.md)　·　[给 AI 读的 SKILL.md](skills/chuanzi-writer/SKILL.md)　·　[投稿](CONTRIBUTING.md)

[GPT 不听听力，不看阅读原文，只看选项过了四级。](https://www.bilibili.com/video/BV1uMUizWENU/)

> 为什么不让它做完再把正确选项放上去？

[《出师表》，但诸葛亮在用 GPT。](https://www.bilibili.com/video/BV1ZNCwzfEcE/#reply326457331136)楼上扮刘禅，说自己要睡了，明早起来要看北伐结果。

> 第二天一看，是否允许相父访问蜀汉以外的目录？

[模型通关 Minecraft。](https://www.bilibili.com/video/BV1NgyuzYEQZ/#reply327105046976)楼上说碳基小模型通关只消耗了两个馒头。

> 预训练一句不提是吧

[她可能不会秒回，但是……](https://www.bilibili.com/video/BV1Wc536GEKr/#reply302482972720)楼上喊了声「康神开播了」。

> 真的假的

第一条是给视频写的主评，后三条接楼。四级和两个馒头用的是读者的改稿。[看同一批题加载旧提示词、不加载 Skill、加载精简提示词时各写成什么样](corpus/2026-12-27-skill-test.md)。

[12 月 29 日换题试写](corpus/2026-12-29.md)里有四级原稿，还有学校午餐、理发、程序员孔乙己等新题。文案库把读者选过的句子放在开头，其余稿件保留「试写」标记。

给一个视频，默认看完热评写一条新主评。想接哪一楼就把那句话贴过来。也可以点固定句式、装傻反串、弹幕、长串和改稿。

[怎么读评论和辨串](skills/chuanzi-writer/references/blind-review.md)　·　[哪些稿子该扔](skills/chuanzi-writer/references/anti-ai-checklist.md)　·　[47 个视频的盲写对照](corpus/2026-12-27.md)

## 装给 AI

```bash
npx skills add Inginnng/chuanzi-skills --skill chuanzi-writer
```

也可以[下载仓库](https://github.com/Inginnng/chuanzi-skills/archive/refs/heads/main.zip)，把整个 [chuanzi-writer](skills/chuanzi-writer) 文件夹复制到支持 Agent Skills 的工具目录。Codex 可放在 `~/.codex/skills/`，Claude Code 可放在 `~/.claude/skills/`。保留 `references/`，新开会话试用。直接给场景或贴评论就能写，不需要 Python。要看实时热评，需要能访问作品评论区的工具。

### 复制一句试试

```text
用 $chuanzi-writer 看看 https://www.bilibili.com/video/BV1FnC2ztE2V/ 现在的热评，给视频另写一条主评。只给文案。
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

12 月 29 日第一轮读了 43 条 B 站视频的热门主评，另查了 37 个指定楼层，其中 36 个能读到回复。抖音打开了 3 条作品的「全部评论」，只能看到未登录时展示的部分。笔记从 [B81](skills/chuanzi-writer/references/field-notes.md#b81) 和 [D22](skills/chuanzi-writer/references/field-notes.md#d22) 开始。

第二轮回查了[四级原楼](skills/chuanzi-writer/references/field-notes.md#b101)，另读 26 条 B 站视频的热门主评。选了洗牌、理发、程序员和[学校午餐](skills/chuanzi-writer/references/field-notes.md#b113)等例子。这里只记录当时看得见的内容。

| 看哪一楼 | 里面发生了什么 | 怎么用 |
| --- | --- | --- |
| [B 站 · 考生回忆版](https://www.bilibili.com/video/BV1MbUWzHEzZ/#reply323765998417) | 简介讲的是试卷来源。热评故意催人在考试前一天发答案 | 当作昨天真发过，接着演 |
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

第一条命令读 B 站当前热门页。要自己试接一句，用第二条隐藏楼中楼，写完再用第三条对照真实回复。返回的正文仅供现场参考，别将原始输出入库。[使用说明和抖音读楼方法](skills/chuanzi-writer/references/blind-review.md)。

```bash
python skills/chuanzi-writer/scripts/read_bilibili.py BV1MbUWzHEzZ
python skills/chuanzi-writer/scripts/read_bilibili.py BV11gxy6eE94 --roots-only
python skills/chuanzi-writer/scripts/read_bilibili.py BV11gxy6eE94 --root 322667483360
```

## 更新

先看原楼里的人在玩什么，再决定有没有话想接。只会概括视频、纠正玩笑或者换词复读的稿子不收。有值得看的楼、没写出满意的回复，就只更新观察。对照试写单独留档。文案库和 Skill 的参考页从同一份数据生成，提交后 [GitHub Actions](https://github.com/Inginnng/chuanzi-skills/actions/workflows/validate-corpus.yml) 检查两边是否一致。欢迎带原视频和上下文来[投稿](CONTRIBUTING.md)。

玩梗可以拿自己的操作、作品和公开场面开玩笑。别把臆测写成当事人黑料，也别组织刷屏。这个 Skill 只写稿，不会替你发评论。

[MIT](LICENSE) · 原视频与评论的权利归各自权利人。
