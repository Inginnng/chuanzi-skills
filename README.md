# 串子写手 · chuanzi-writer

> 先串带动后串，最终实现共同串裕。

[读者选稿和试写](skills/chuanzi-writer/references/comment-library.md)　·　[回原楼看看](skills/chuanzi-writer/references/field-notes.md)　·　[给 AI 读的 SKILL.md](skills/chuanzi-writer/SKILL.md)　·　[投稿](CONTRIBUTING.md)

[假如孔乙己是 2026 年的程序员](https://www.bilibili.com/video/BV1Xa27zTEh9/)

> 温两碗酒，要一碟茴香豆。先别温，说说你打算怎么温。

[一个国产软件里，究竟塞了多少功能？](https://www.bilibili.com/video/BV1b42FzmEsU/)

> 求推荐个利息低点的修图软件

[GPT 不听听力，不看阅读原文，只看选项过了四级](https://www.bilibili.com/video/BV1uMUizWENU/)

> 为什么不让它做完再把正确选项放上去？

这是读者选中的三条主评。前两条保留原稿，四级用的是读者的改稿。都没有发到视频下面。

## 按圈子找梗

| 视频里是谁 | 这一页能借什么 |
| --- | --- |
| [王者荣耀 · 磊哥、德华](skills/chuanzi-writer/references/circles/wangzhe.md) | 磊门拜师、鸡爪流怕高分、牢玩家找真人、号主查信誉分 |
| [无畏契约 · 康康、CXY](skills/chuanzi-writer/references/circles/valorant.md) | 康神开播了、同龄人、挑战者和手势、康学做题、队内语音 |
| [AI 圈](skills/chuanzi-writer/references/circles/ai.md) | 拼尸块、发过程自证、碳基小模型、眩晕瘫坐、模型说话的腔调 |
| [小约翰可汗](skills/chuanzi-writer/references/circles/xiaoyuehan.md) | 通辽量面积、按周算工期、给小约翰同志定指标、电子榨菜、勋宗传 |

两版都带这四页。给视频链接就能按场景查，也可以点名想玩的梗。每页有原楼、适合开口的时机和能换词的句式。看到「〈 〉」就把里面的提示换成本期的细节。

[看四个圈子的 14 道试写](corpus/2026-12-30-circles.md)　两轮 WorkBuddy DeepSeek 原稿、另写的版本和网友主评分开放。

[12 月 30 日新试稿](corpus/2026-12-30.md)　从花钱假装上班，到上班假装很忙。七条都附了原视频和网友主评。

给一个视频，默认只看热门主评，再写一句能独立发在视频下面的新评论。[逐条看 26 个视频的热评](corpus/2026-12-29-main.md) · [原稿和改稿](corpus/2026-12-29.md) · [怎么看主评](skills/chuanzi-writer/references/blind-review.md) · [哪些稿子该扔](skills/chuanzi-writer/references/anti-ai-checklist.md)

## 装给 AI

两个版本可以单独安装，也能并排使用。按实际使用的模型选一个，同一次写作只加载一版。

| 用哪个 | 适用场景 | WorkBuddy 里输入 |
| --- | --- | --- |
| [通用版](skills/chuanzi-writer/SKILL.md) | 想查原楼、翻文案库、试不同写法，或使用还没有专版的模型 | `/chuanzi-writer` |
| [DeepSeek 版](skills/chuanzi-deepseek/SKILL.md) | 针对 WorkBuddy 的 DeepSeek-V4.1-Flash 试写调整，重点练直接开口、少编剧情和及时收尾 | `/chuanzi-deepseek` |

两个版本共用读取 B 站主评的脚本，写作指令各自维护。专版不会替你切换模型。[看 DeepSeek 同题试写](corpus/deepseek-flash.md)。

安装通用版

```bash
npx skills add Inginnng/chuanzi-skills --skill chuanzi-writer
```

安装 DeepSeek 版

```bash
npx skills add Inginnng/chuanzi-skills --skill chuanzi-deepseek
```

也可以[下载仓库](https://github.com/Inginnng/chuanzi-skills/archive/refs/heads/main.zip)，把 [skills](skills) 下选中的整个文件夹复制到工具目录。WorkBuddy 可放在 `~/.workbuddy/skills/`，Codex 可放在 `~/.codex/skills/`，Claude Code 可放在 `~/.claude/skills/`。新开会话试用。直接给场景或贴评论就能写，不需要 Python。要看实时热评，需要能访问作品评论区的工具。

### 复制一句试试

```text
/chuanzi-deepseek 磊哥打鸡爪流，评分刚压下去，结算拿了团队之光。用磊门弟子的口气发一条主评，只给文案。
```

```text
用 $chuanzi-writer 看看 https://www.bilibili.com/video/BV1FnC2ztE2V/ 现在的热评，给视频另写一条主评。只给文案。
```

```text
用 $chuanzi-writer 串一句。AI 用鼠标把自己生成的图临摹了一遍，你坚持说它没拿到原画师授权。
```

```text
用 $chuanzi-writer 给“六位厨师做 1100 份学校午餐”写一条主评。大家都在羡慕小学生这顿饭。
```

```text
用 $chuanzi-writer 写个固定句式。寝室球赛遇上校队，地上摆了两只拖鞋当球门。用“你才是挑战者”。
```

## 去哪看的

12 月 30 日整理圈内梗时，采到 50 条 B 站视频的公开文字主评，另复用了早前记下的 B 站和抖音例子。四页里的链接指向现场，尖括号句式是按语境提炼的写法。[试写记录](corpus/2026-12-30-circles.md)附了题面和取样限制。

12 月 29 日复查 26 条 B 站视频，六道试写题最多翻三页，另 20 条看首批。置顶和配图分开看。[采样记录](corpus/2026-12-29-main.md)里能回到每条视频的原评论。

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
python scripts/chuanzi_cli.py search 磊门
python scripts/chuanzi_cli.py search 通辽周
python scripts/chuanzi_cli.py search B08
python scripts/chuanzi_cli.py stats
python scripts/chuanzi_cli.py random --intensity 3
```

从仓库目录读取 B 站热门主评。两条命令都不显示楼中楼。`--hot` 最多读三页，主评按当时的赞数排，带图和置顶另列。`--roots-only` 只看平台首批的原顺序。[脚本说明和抖音读法](skills/chuanzi-writer/references/blind-review.md)。

```bash
python skills/chuanzi-writer/scripts/read_bilibili.py BV1Xa27zTEh9 --hot
python skills/chuanzi-writer/scripts/read_bilibili.py BV1b42FzmEsU --roots-only
```

## 更新

先看视频的独立主评在聊什么，再挑要写的角度。只会概括视频、纠正玩笑或者换词复读的稿子不收。有值得看的楼、没写出满意的回复，就只更新观察。对照试写单独留档。文案库和 Skill 的参考页从同一份数据生成，提交后 [GitHub Actions](https://github.com/Inginnng/chuanzi-skills/actions/workflows/validate-corpus.yml) 检查两边是否一致。欢迎带原视频和上下文来[投稿](CONTRIBUTING.md)。

玩梗可以拿自己的操作、作品和公开场面开玩笑。别把臆测写成当事人黑料，也别组织刷屏。这个 Skill 只写稿，不会替你发评论。

[MIT](LICENSE) · 原视频与评论的权利归各自权利人。
