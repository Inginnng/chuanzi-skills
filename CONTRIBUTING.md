# 投稿与更新指南（Contributing）

欢迎一起把这座中文互联网串子文学博物馆越建越大——**先串带动后串**！

## 一、如何新增一条热梗（Meme）

### 方法 A：用 CLI 一键添加（推荐）
```bash
python scripts/chuanzi_cli.py add-meme \
  --id "example-new-meme" \
  --title "新梗名称" \
  --aliases "缩写1,别名2" \
  --origin "梗的出处与名场面简述" \
  --vibe "这个梗的核心气质和情绪张力" \
  --call-and-response "上联|下联" \
  --usage-tips "什么时候用最有节目效果" \
  --examples "示范文案1|示范文案2" \
  --intensity 3 \
  --platforms "bilibili,douyin" \
  --tags "标签1,标签2"
```
命令会自动写入 `corpus/memes.json` 并调用 `scripts/sync_skill.py` 同步生成 Markdown 文档。

### 方法 B：直接编辑 JSON
1. 打开 `corpus/memes.json`（新增热梗）、`corpus/templates.json`（新增模板）或 `corpus/lexicon.json`（补充起手式/补刀/黑话）。
2. 确保 `id` 为小写字母、数字和短横线组成（如 `he-yi-wei`），且不重复。
3. 运行同步与校验脚本：
   ```bash
   python scripts/sync_skill.py
   python scripts/validate_corpus.py --check-sync
   ```
4. 提交 PR 即可，GitHub Actions 会自动验证格式与同步状态。

## 二、收录标准

- ✅ **有真味**：确实在中文互联网流行过或正在流行，示范文案读起来像真人随手敲的，没有翻译腔和 AI 味。
- ✅ **可复用**：写清楚出处、核心气质和用法要点，让完全没刷过这个梗的 AI 看了也能精准拿捏分寸。
- ❌ **不越界**：不收录针对现实普通个人的网暴、隐私曝光、仇恨歧视或违法敏感内容。
