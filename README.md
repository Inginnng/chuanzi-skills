# 串子写手 · chuanzi-writer

> 先串带动后串，最终实现共同串裕。

[直接翻文案](skills/chuanzi-writer/references/comment-library.md)　·　[回原楼看看](skills/chuanzi-writer/references/field-notes.md)　·　[给 AI 读的 SKILL.md](skills/chuanzi-writer/SKILL.md)　·　[投稿](CONTRIBUTING.md)

**AI 一笔一笔画完了，楼上问这还怎么拼尸块。**

> 拼慢点就不叫拼了？

**人家把绘画全过程也发出来了。**

> 我说从学画开始

**楼上说表哥不到二十五。**

> 包邮吗

**AI 又把今年的考研卷做满分了。**

> 怎么又是它 去年没录吗

上面是试写。这个 Skill 默认只给一句。想套固定句式，就接这一楼还没说的半句。想装傻反串，就站在那个死活不服的人那边，留个地方给楼下纠正。接龙、长串和改稿也可以点。

[看 47 个视频的盲写对照](corpus/2026-12-27.md)　·　[看如何辨串](skills/chuanzi-writer/references/blind-review.md)　·　[看删稿前后](skills/chuanzi-writer/references/anti-ai-checklist.md)

## 装给 AI

```bash
npx skills add Inginnng/chuanzi-skills --skill chuanzi-writer
```

也可以[下载仓库](https://github.com/Inginnng/chuanzi-skills/archive/refs/heads/main.zip)，把整个 [chuanzi-writer](skills/chuanzi-writer) 文件夹复制到支持 Agent Skills 的工具目录。Codex 可放在 `~/.codex/skills/`，Claude Code 可放在 `~/.claude/skills/`。保留 `references/`，新开会话试用。写作本身无需 Python，也不依赖平台账号。

### 复制一句试试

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

首轮于 2026 年 12 月 26 日整理。12 月 27 日加了一轮先写再看的测试，保留了错例、存疑发言和认真讨论作对照。B 站读了公开主评和楼中楼，抖音读了原视频页面实际显示的「全部评论」区域。旧切片用来理解上下文，近期视频用来看变化。只记录能看见的内容，不推断账号身份或全网热度。

| 看哪一楼 | 里面发生了什么 | 怎么用 |
| --- | --- | --- |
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

## 更新

新视频先留一两句盲稿，再看主评和楼中楼。先判断哪一层在演，再比较试写，改完换题复测。没看到新接法就不凑数。文案库和 Skill 的参考页从同一份数据生成，提交后 [GitHub Actions](https://github.com/Inginnng/chuanzi-skills/actions/workflows/validate-corpus.yml) 检查两边是否一致。欢迎带原视频和上下文来[投稿](CONTRIBUTING.md)。

玩梗可以拿自己的操作、作品和公开场面开玩笑。别把臆测写成当事人黑料，也别组织刷屏。这个 Skill 只写稿，不会替你发评论。

[MIT](LICENSE) · 原视频与评论的权利归各自权利人。
