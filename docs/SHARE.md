# 发布与分享材料包

> 把本目录整体推到 GitHub 后，可直接复制下面的文案发到各平台。

## 一、GitHub 建仓步骤

1. 打开 <https://github.com/new>，填写：
   - **Repository name**：`storytelling-writing-skill`（或 `10-books-writing-skill`）
   - **Description**：`10 本故事写作经典提炼的通用写作技能包：6 步工作流 + AI 提示词 + 文案体检脚本`
   - **Public**，勾选 Add a README（若本地已有 README，可不勾，避免冲突）
   - **License**：MIT（本地已含 LICENSE，可不选）
2. 本地推送（在 `storytelling-writing-skill-oss/` 目录执行）：
   ```bash
   git init
   git add .
   git commit -m "feat: initial release of storytelling writing skill"
   git branch -M main
   git remote add origin https://github.com/fengeail/storytelling-writing-skill.git
   git push -u origin main
   ```
3. 建议 Topics（Repository → About → Add topics）：
   `writing` `storytelling` `copywriting` `prompt-engineering` `ai-writing` `skill` `chinese` `content-creation` `books`
4. 发一个 Release：标签 `v1.0.0`，标题 `v1.0.0 · 10 本书方法论 + AI 提示词 + 文案体检脚本`，正文复制下方「GitHub Release 说明」。
5. 可选：在 GitHub Settings → Pages 开启 README 展示；把 `SKILL.md` 同时放进你的 Agent Skills 目录自用。

## 二、GitHub Release 说明（v1.0.0）

```markdown
## 故事力写作技能包 v1.0.0

把 10 本故事写作与传播经典，整理成一套今天就能用起来的通用写作工具。

### 包含内容
- `SKILL.md`：6 步写稿工作流、10 本书速查表、12 条发布前自检清单、通用写作伦理
- `references/books-full-notes.md`：逐本深度笔记（出版档案、核心模型、原书案例、实战用法）
- `references/reading-guide.md`：中文版 / 原版与合法渠道、分阶段阅读路线
- `references/ai-prompt.md`：一键复制给 AI 的提示词（完整版 / 精简版 / 超短版 / English）
- `scripts/check_copy.py`：文案启发式体检脚本，支持 `custom_words.json` 扩展词表

### 核心心法
10 本书归结为 3 件事：抓变化（5 秒时刻 / 神圣缺陷）、给具体（SUCCESs / 一英寸画框）、藏信息（SB7 / 特洛伊木马）。

### 适用
文章、品牌文案、演讲稿、短视频脚本、销售页、邮件——不绑定行业与平台。

### 说明
本仓库只做方法提炼与学习索引，不涉及任何行业特定合规约束，不提供原书全文或盗版链接；原书版权归各自作者与出版社所有。MIT 协议，欢迎 PR。
```

## 三、各平台分享文案

### X / Twitter（适合配 1 张仓库截图或书单图）

```text
把 10 本故事写作经典啃完，整理成了一个开源技能包 📚

不是书摘，是今天就能用的操作手册：
· 6 步写稿工作流
· 10 本书逐本模型笔记 + 中文版找书指南
· 一键复制给 AI 的提示词（中英）
· 文案体检脚本

核心就 3 件事：抓变化、给具体、藏信息。
从「不确定」开篇，让一个具体的人撞上一件具体的事，带着能带走的东西回来。

MIT 开源，欢迎 Star / PR 👇
https://github.com/fengeail/storytelling-writing-skill
```

### 小红书（干货向，适合配 3–5 页笔记图）

```text
标题：10 本写作神书，我替你啃完了｜整理成一套提示词直接抄

把网上很火的那份「10 本书提升写作力」书单逐个核实、逐本读透，
发现它们其实只讲了 3 件事👇

1️⃣ 抓变化：读者追的是「有人变了」，先写结尾再写开头（5 秒时刻 / 钟摆原则）
2️⃣ 给具体：抽象词全换成能看见的画面（SUCCESs / 一英寸画框）
3️⃣ 藏信息：把要卖的东西编进情节里，删掉就散架才算合格（特洛伊木马）

顺手做了 3 个能直接用的东西：
✅ 6 步写稿工作流 + 12 条自检清单
✅ 一键复制给 AI 的中文提示词
✅ 文案体检脚本（查铺垫腔、抽象词、说教句）

9 本有中文版，1 本只有英文原版，找书渠道也整理好了
完整材料已开源在 GitHub，自取～
#写作技巧 #文案写作 #AI提示词 #书单 #自媒体干货 #开源
```

### 公众号 / 掘金 / 知乎（长文引言）

```text
网上流传的「10 本书让 AI 写出爆款文案」书单，很多人收藏了，但真正读完的没几个。

我把这 10 本逐一核实了出版信息、中文版渠道，扒了作者官网、出版社工作手册和公开书评，把每本书最核心的模型、操作步骤和原书案例整理成了一套可执行的写作工作流，并配上了可以直接复制给 AI 的提示词和一个文案体检脚本。

最意外的发现是：这 10 本书讲的其实只有三件事——抓变化、给具体、藏信息。

完整材料已按 MIT 协议开源，不绑定任何行业，写文章、做品牌、写脚本都能用。
仓库地址：https://github.com/fengeail/storytelling-writing-skill
```

### 一句话简介（用于 GitHub About / 名片 / 签名）

```text
10 本故事写作经典 → 6 步工作流 + AI 提示词 + 文案体检脚本｜MIT 开源
```

## 四、配图建议

| 平台 | 建议配图 |
|---|---|
| GitHub README 顶部 | 一张 3 层心法图（抓变化 / 给具体 / 藏信息 → 10 本书） |
| 小红书 | 3–5 页卡片：P1 书单总览、P2 三层心法、P3 6 步工作流、P4 提示词截图、P5 仓库二维码/链接 |
| X | 仓库页面截图 + 6 步工作流图 |

## 五、发布前自查

- [ ] README 中的仓库地址已替换成自己的用户名
- [ ] 分享文案中的 `https://github.com/fengeail/...` 已替换
- [ ] LICENSE 中的版权人信息按需修改
- [ ] `python scripts/check_copy.py README.md` 跑通无报错
- [ ] 确认没有把自用版里的行业特定约束、私人素材带进开源仓库
