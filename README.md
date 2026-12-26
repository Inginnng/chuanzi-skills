# 🌶️ chuanzi-skills — 中文互联网「串子文学」文案库 & Agent Skill

> **先串带动后串，最终实现共同串裕。**
>
> 别让你的 AI 还在那儿端着公关腔写“好的，总而言之，希望这能帮到您”了——直接给它挂上这个 Skill，先比一个**以下犯上的手势**，让别的 AI 成为挑战者。

[![Validate Corpus](https://github.com/Inginnng/chuanzi-skills/actions/workflows/validate-corpus.yml/badge.svg)](https://github.com/Inginnng/chuanzi-skills/actions/workflows/validate-corpus.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)

这是一个**持续更新的中文互联网串子文学文案库 + 通用 Agent Skill** 仓库：
- 📚 **结构化串子文案库（`corpus/`）**：收录「康神开播了（`kskbl`/`zdjd`）」「以下犯上的手势」「你才是挑战者」「何意味」「真没招了」「先串带动后串」「5分钟资深精神股东」「小红书精装阴阳」等热梗词典、流派模板与黑话词库。
- 🤖 **即插即用 Agent Skill（`skills/chuanzi-writer/`）**：内置**串学五律**、**串度分级（L1–L5）**、**平台语气适配器**（B站 / 抖音 / 贴吧 / 小红书 / 技术开源圈）与**去 AI 味自检表**，兼容 Antigravity、Claude Code、Codex、Cursor 等主流 Agent。
- 🔄 **单源自动同步（`scripts/`）**：每次往 `corpus/*.json` 加新梗，一条命令即可自动校验并同步更新 Skill 参考文档与总览表。

---

## 🚀 30 秒让你的 AI 开始串起来

### 方式一：使用 Agent Skills CLI（通用推荐）
```bash
npx skills add Inginnng/chuanzi-skills
```

### 方式二：安装到 Antigravity（全局生效）
将仓库中的 `skills/chuanzi-writer` 复制或链接到 `~/.gemini/config/skills/chuanzi-writer`：

```powershell
# Windows PowerShell（克隆仓库后直接建目录联接，以后 git pull 自动同步最新热梗）
git clone https://github.com/Inginnng/chuanzi-skills.git
cmd /c mklink /J "$env:USERPROFILE\.gemini\config\skills\chuanzi-writer" "$(Resolve-Path .\chuanzi-skills\skills\chuanzi-writer)"
```

```bash
# macOS / Linux
git clone https://github.com/Inginnng/chuanzi-skills.git
mkdir -p ~/.gemini/config/skills
ln -s "$(pwd)/chuanzi-skills/skills/chuanzi-writer" ~/.gemini/config/skills/chuanzi-writer
```

### 方式三：安装到 Claude Code / Codex / Cursor
将 `skills/chuanzi-writer/` 复制或软链接到对应工具的 Skills 目录：
- **Claude Code**：`~/.claude/skills/chuanzi-writer`（或项目内 `.claude/skills/chuanzi-writer`）
- **Codex / 通用 `.agents` 规范**：`.agents/skills/chuanzi-writer`
- **Cursor**：`.cursor/skills/chuanzi-writer`

安装完成后，直接对你的 AI 说：
- “用 `chuanzi-writer` 给我写三条吐槽甲方临时改需求的 B 站评论区串子文案，L2 到 L4 各来一条。”
- “把‘康神开播了’和‘以下犯上的手势’缝进一条开源项目发布文案里，不要有 AI 味。”
- “写一条小红书温柔阴阳风文案，吐槽某 App 开屏摇一摇广告。”

---

## 🗂️ 仓库结构

```text
chuanzi-skills/
├── corpus/                                # 【文案库源文件】随时更新
│   ├── memes.json                         # 热梗、暗号与名场面词典
│   ├── templates.json                     # 多流派文案模板库（L1–L5）
│   ├── lexicon.json                       # 起手式、括号补刀、收尾词、AI味黑名单
│   ├── schema.json                        # JSON 结构规范
│   └── INDEX.md                           # 自动生成的文案库速查总览
├── skills/
│   └── chuanzi-writer/                    # 【标准 Agent Skill】
│       ├── SKILL.md                       # 核心指令：串学五律、L1-L5、工作流、安全边界
│       ├── references/
│       │   ├── memes-catalog.md           # 自动同步自 corpus/memes.json
│       │   ├── templates-library.md       # 自动同步自 corpus/templates.json
│       │   ├── platform-styles.md         # B站/抖音/贴吧/小红书/技术圈 平台语气适配
│       │   └── anti-ai-checklist.md       # 去 AI 味诊断表（一眼AI vs 真老串）
│       └── scripts/
│           └── pick_inspiration.py        # 轻量抽签脚本：随机组合热梗+模板
└── scripts/                               # 零依赖 Python 维护工具
    ├── sync_skill.py                      # 校验并同步 corpus -> INDEX.md & Skill references
    ├── validate_corpus.py                 # CI 校验脚本（支持 --check-sync）
    └── chuanzi_cli.py                     # 本地搜索、抽签、一键添加新梗 CLI
```

---

## 📖 文案库速览

完整词条请直接查看 **[corpus/INDEX.md](./corpus/INDEX.md)**，当前首批收录涵盖：

| 类别 | 代表词条 / 流派 |
| :--- | :--- |
| **暗号团建** | `康神开播了`（`kskbl` / `zdjd` / `wkzkbl`）、万物皆可查房 |
| **反差与立 Flag** | `以下犯上的手势`（以下范上）、`你才是挑战者`（会赢的） |
| **解构与虚无** | `何意味`、`真没招了`、`如绷似串`、`先串带动后串` |
| **经典人设** | `假路人理中客`、`低级红极端捧杀`、`玩了5分钟的资深精神股东`、`瓦学弟鄙视链`、`小红书精装温柔刀`、`AI 圈特供串子` |

---

## 🛠️ 日常更新与本地 CLI

本仓库所有脚本仅依赖 Python 3.8+ 标准库，零第三方依赖：

```bash
# 1. 查看文案库统计
python scripts/chuanzi_cli.py stats

# 2. 搜索已有梗或模板
python scripts/chuanzi_cli.py search 康神

# 3. 随机抽签一组灵感（支持 --intensity 1..5）
python scripts/chuanzi_cli.py random --intensity 3

# 4. 校验并同步 corpus/*.json 到 INDEX.md 和 Skill references/
python scripts/sync_skill.py
python scripts/validate_corpus.py --check-sync
```

> 欢迎提交 Issue 或 PR 投稿最新热梗、经典模板与神级语录！详见 [CONTRIBUTING.md](./CONTRIBUTING.md)。

---

## ⚠️ 玩梗红线

串子文学的精髓是**幽默解构、反差自嘲与赛博整活**：
- 请仅用于娱乐创作、公共文化梗二创、产品/技术自嘲与无伤大雅的幽默互动。
- **严禁**用于针对普通个人的网络暴力、人肉开盒、恶意诽谤或违法违规引战。乐子可以整，底线不能穿。

---

## 📄 License

[MIT](./LICENSE) — 随便 Fork，随便串，先串带动后串。
