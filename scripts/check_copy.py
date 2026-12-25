#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""文案体检脚本：按 10 本故事写作经典提炼的规则做启发式自检。

用法：
    python check_copy.py draft.md
    python check_copy.py draft.txt
    cat draft.txt | python check_copy.py

词表可通过同目录下的 custom_words.json 扩展（见 README）。
注意：这是启发式提醒，不替代人工判断；绿勾不等于好文案，红叉建议修改。
"""

import json
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except AttributeError:
    pass

DEFAULT_WORDS = {
    "bad_openings": ["大家好", "随着", "众所周知", "今天我们来聊聊", "今天给大家", "近年来"],
    "abstract_words": [
        "高效", "赋能", "闭环", "抓手", "沉淀", "打造", "极致", "颠覆",
        "提升体验", "降本增效", "很有价值", "非常不错", "深度", "全面",
    ],
    "change_cues": ["后来", "那天", "原来", "才发现", "直到", "于是", "那一刻", "从那以后", "之前", "以前"],
    "action_cues": ["第一步", "第二步", "可以试试", "先做", "试试看", "今天就能", "马上", "清单"],
    "cta_cues": ["收藏", "转发", "关注", "留言", "分享给", "试试", "评论"],
    "preachy": ["由此可见", "这个故事告诉我们", "道理是", "综上所述", "总而言之"],
    "overclaim": ["100%", "绝对", "保证", "根治", "包治", "永久", "彻底解决", "零风险", "一定成功"],
}


def load_words():
    words = dict(DEFAULT_WORDS)
    custom = Path(__file__).with_name("custom_words.json")
    if custom.exists():
        try:
            data = json.loads(custom.read_text(encoding="utf-8"))
            for key in words:
                if key in data and isinstance(data[key], list):
                    words[key] = list(dict.fromkeys(words[key] + data[key]))
        except (ValueError, OSError) as exc:
            print(f"[!] 词表扩展文件读取失败，使用默认词表：{exc}", file=sys.stderr)
    return words


def count(text, words):
    return [(w, text.count(w)) for w in words if text.count(w) > 0]


def report(text, name, words):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    body = "\n".join(lines)
    first = lines[0] if lines else ""
    chars = len(re.sub(r"\s+", "", body))

    print("=" * 56)
    print(f"文案体检报告：{name}")
    print(f"字数（不含空白）：{chars} ｜ 段落/行块：{len(lines)}")
    print("=" * 56)

    bad_open = count(first, words["bad_openings"])
    print(f"[X] 开头是铺垫腔，建议改为「不确定/反常」的反面开场：{bad_open}"
          if bad_open else "[V] 开头未见常见铺垫腔（仍需人工确认是否一上来就有人、有事、有不对劲）")

    has_person = any(k in body for k in ["我", "你", "他", "她", "这位", "朋友"])
    print("[V] 有具体人物代词" if has_person else "[!] 没检测到「我/你/他/她」，容易写成泛泛而谈")

    changes = count(body, words["change_cues"])
    print(f"[V] 检测到变化/转折线索：{changes}"
          if changes else "[!] 没检测到转折线索，可能缺少「5 秒改变时刻」")

    abstracts = count(body, words["abstract_words"])
    print(f"[!] 抽象词 {abstracts} —— 建议至少把其中一半换成可看见的具体画面"
          if abstracts else "[V] 未见常见抽象词（仍建议人工检查其他抽象表达）")

    actions = count(body, words["action_cues"])
    ctas = count(body, words["cta_cues"])
    print(f"[V] 行动线索 {actions} ｜ 召唤线索 {ctas}" if (actions and ctas)
          else f"[!] 行动线索 {actions} / 召唤线索 {ctas} —— 建议补 2–3 步小动作和明确 CTA")

    preachy = count(body, words["preachy"])
    print(f"[X] 出现说教句 {preachy}，建议把结论压进最后一个画面"
          if preachy else "[V] 未见显性说教句")

    overclaim = count(body, words["overclaim"])
    print(f"[RED] 命中绝对化/夸大承诺表述：{overclaim} —— 建议删除或改为有依据的表述"
          if overclaim else "[V] 未命中常见绝对化用语")

    print("-" * 56)
    print("需人工确认（脚本判不了）：")
    print("  1. 有没有一个清晰的「5 秒改变时刻」？")
    print("  2. 是不是「一个观点 + 一个讲透的故事」而非例子清单？")
    print("  3. 删掉主张/产品/建议后，故事还成立吗？（不成立 = 特洛伊木马成功）")
    print("  4. 标题与首段是否自然埋入目标读者会在意的关键词？")
    print("  5. 落点是不是「马上能做的一件小事」，而不是制造焦虑？")
    print("  6. 涉及他人隐私、专业领域合规的地方是否已处理？")
    print("=" * 56)


def main():
    words = load_words()
    if len(sys.argv) > 1:
        p = Path(sys.argv[1])
        if not p.exists():
            print(f"文件不存在：{p}", file=sys.stderr)
            sys.exit(1)
        text = p.read_text(encoding="utf-8", errors="replace")
        name = str(p)
    else:
        text = sys.stdin.read()
        name = "标准输入"
    if not text.strip():
        print("内容为空，无稿可检。", file=sys.stderr)
        sys.exit(1)
    report(text, name, words)


if __name__ == "__main__":
    main()
