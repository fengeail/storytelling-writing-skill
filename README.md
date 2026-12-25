# 故事力写作技能包 · Storytelling Writing Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)](scripts/check_copy.py)

> 一套从 10 本故事写作与传播经典中提炼的**通用写作方法论 + AI 提示词 + 文案体检脚本**。
> 不绑定行业、不绑定平台，写文章、品牌文案、演讲稿、短视频脚本、销售页、邮件都能用。

**English:** A practical, platform-agnostic writing skill distilled from 10 classic books on storytelling, memory, and virality — with ready-to-copy AI prompts and a copy-check script.

---

## 为什么做这个

网上流传的「10 本书提升写作能力」书单很火，但大多数人卡在两步：找不到靠谱的中文版信息，也没时间逐本读完再内化。

这个仓库把 10 本书的**核心模型、操作步骤、原书著名案例和落地用法**整理成一份可直接执行的工作流，并配好提示词和自检工具。它不是书摘合集，更不是原书替代品——是让你今天就能写出第一稿的「操作手册」。

## 核心心法：10 本书其实只教了 3 件事

| 层级 | 解决的问题 | 对应模型 |
|---|---|---|
| **抓变化** | 读者为什么愿意往下看？ | 5 秒时刻、钟摆原则、神圣缺陷、英雄之旅 |
| **给具体** | 读者为什么记得住？ | SUCCESs、一英寸画框、论点型故事 |
| **藏信息** | 读者为什么愿意转述？ | SB7、STEPPS、特洛伊木马 |

一句话：**从「不确定」开篇，让一个具体的人撞上一件具体的事，带着能带走的东西回来。**

## 快速开始

### 用法 1：当作 Agent Skill 使用
把本仓库的 `SKILL.md` 放进你的 Agent Skills 目录（如 `~/.workbuddy/skills/storytelling-writing-skill/` 或 Claude Code 的 `.claude/skills/`），之后直接说「用故事写作法帮我改这篇稿子」即可。

### 用法 2：一键复制 AI 提示词
打开 [`references/ai-prompt.md`](references/ai-prompt.md)，复制「完整版」或「精简版」到任意大模型，再粘贴你的选题/原文。已附 English version。

### 用法 3：给现成稿子做体检
```bash
python scripts/check_copy.py draft.md
# 或
cat draft.txt | python scripts/check_copy.py
```
检查铺垫腔、抽象词、转折线索、行动召唤、说教句与绝对化用语，并给出 6 条人工确认项。可通过 `scripts/custom_words.example.json` 扩展自定义词表（复制为 `custom_words.json` 后编辑）。

## 10 本书速览

| # | 原书 | 中文版 | 一句话模型 |
|---|---|---|---|
| 01 | Storyworthy | 暂无简体版 | 5 秒改变时刻 + 钟摆原则 |
| 02 | Building a StoryBrand | 《你的顾客需要一个好故事》 | SB7：顾客是英雄，品牌是向导 |
| 03 | Made to Stick | 《让创意更有黏性》 | SUCCESs 六原则 |
| 04 | Wired for Story | 《你能写出好故事》 | 情节是发生了什么，故事是内心怎么变 |
| 05 | Contagious | 《疯传》 | STEPPS + 特洛伊木马 |
| 06 | Bird by Bird | 《一只鸟接着一只鸟》 | 一英寸画框 + 允许烂初稿 |
| 07 | The Science of Storytelling | 《写作好故事的科学原理》 | 神圣缺陷 + 控制理论 + 戏剧问题 |
| 08 | Long Story Short | 《长话短说》 | 论点型故事 + 普世主题 + 分层 |
| 09 | The Storytelling Animal | 《讲故事的动物》 | 故事是人生的飞行模拟器 |
| 10 | The Hero with a Thousand Faces | 《千面英雄》 | 单一神话：启程—启蒙—归来 |

详细出版档案、合法阅读渠道与分阶段阅读路线见 [`references/reading-guide.md`](references/reading-guide.md)，逐本深度笔记见 [`references/books-full-notes.md`](references/books-full-notes.md)。

## 目录结构

```text
.
├── SKILL.md                        # Agent Skill 总纲：6 步工作流 + 速查表 + 12 条自检清单
├── README.md
├── LICENSE                         # MIT
├── CONTRIBUTING.md
├── references/
│   ├── books-full-notes.md         # 10 本书逐本深度笔记
│   ├── reading-guide.md            # 中文版 / 原版 / 合法渠道 / 阅读路线
│   └── ai-prompt.md                # 可复制给 AI 的提示词（中英）
├── scripts/
│   ├── check_copy.py               # 文案启发式体检脚本
│   └── custom_words.example.json   # 自定义词表示例
└── docs/
    └── SHARE.md                    # 发布与分享文案模板
```

## 写作伦理

本技能包只提供叙事方法，不对任何专业领域作结论。使用时请遵守：

1. 真实优先，虚构内容明确标注，不冒用他人身份；
2. 尊重隐私，涉及他人时匿名化或取得同意；
3. 不滥用恐惧，落点是「可以做的一件小事」；
4. 不夸大承诺，数据与引用可溯源；
5. 医疗、金融、法律等专业领域遵循当地法规与平台规范，本工具不构成专业建议。

## 来源与免责声明

- 灵感来源于网络上流传的一份「10 本书写作技巧」书单，本仓库对其做了逐本核实、结构化整理与本地化改写。
- 笔记中的模型名称、概念术语与著名案例均来自公开资料（出版社目录与样章、作者官网、官方工作手册、公开书评与摘要），仅作**学习索引与方法提炼**，不复制原书大段内容。
- 上述 10 本书的**文字版权归各自作者、译者与出版社所有**。本仓库不提供、不链接任何盗版电子资源；如需深入阅读，请通过 [`references/reading-guide.md`](references/reading-guide.md) 中的正规渠道购买或借阅。
- 如权利方认为某处引用不当，请提交 Issue，我们会及时调整。

## 贡献

欢迎补充新书的模型笔记、改进词表、提交翻译或案例。详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## License

[MIT](LICENSE) © Storytelling Writing Skill Contributors
