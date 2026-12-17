#!/usr/bin/env python
"""台词 → 汉字数 / 语速 / 10 秒分段 / 节拍表。

关键用途：脚本文档里的"对白字符数"通常含逗号叹号（52 = 45 汉字 + 7 标点），
按它算语速会高一档，导致提示词里把动作排得太赶。本脚本只数汉字。

用法:
    python plan_segments.py 台词.txt
    python plan_segments.py 脚本.md --segment 10 --total 50 --cps 4.5
    python plan_segments.py 台词.txt --out 节拍表.md

输入格式（三选一，自动识别）:
    1) Markdown 表格：自动找表头含"对白"的列，按 <br> 拆分，识别"角色："前缀
    2) 纯文本：一句一行，可加 "镜1|" 前缀，可加 "# 段2" 分组行
    3) 纯文本无标记：按标点自动断句

语速参考: 生活对白 4.1-4.6 / 口播 4.5-5.5 / 悄悄话 3.0-3.6 / 上限约 5.8 字每秒
"""

import argparse
import re
import sys

HAN = re.compile(r"[\u4e00-\u9fa5]")
PUNCT = re.compile(r'[，。、；：！？…—·,.!?;:"\'“”‘’（）()《》<>\-]')
SENT_SPLIT = re.compile(r"(?<=[。！？!?；;])")
MIRROR = re.compile(r"^(?:镜|shot)?\s*(\d+)\s*[|｜]\s*")


def count(text):
    han = len(HAN.findall(text))
    pun = len(PUNCT.findall(text))
    return han, pun


def parse_md_table(raw):
    """从 markdown 表格里取对白列，返回 [(镜号, 说话人, 台词)]。"""
    lines = [l for l in raw.splitlines() if l.strip().startswith("|")]
    if not lines:
        return None
    header = [c.strip() for c in lines[0].strip().strip("|").split("|")]
    idx = None
    for i, h in enumerate(header):
        if "对白" in h or "台词" in h:
            idx = i
            break
    if idx is None:
        return None
    out = []
    for line in lines[1:]:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) <= idx or set(cells[idx]) <= set("-: "):
            continue
        shot = cells[0].strip() if cells[0].strip().isdigit() else "?"
        for part in re.split(r"<br\s*/?>|\\n", cells[idx]):
            part = part.strip()
            if not part:
                continue
            m = re.match(r"^([^：:]{1,8})[：:](.*)$", part)
            speaker, text = (m.group(1), m.group(2)) if m else ("", part)
            speaker = re.sub(r"(说道|说|道)$", "", speaker.strip())
            out.append((shot, speaker, text.strip()))
    return out or None


def parse_plain(raw):
    """纯文本：一句一行，支持 '镜N|' 前缀与 '# 段N' 分组。"""
    rows, shot, seg = [], "?", None
    for line in raw.splitlines():
        s = line.strip()
        if not s or s.startswith("//"):
            continue
        m = re.match(r"^#+\s*段\s*(\d+)", s)
        if m:
            seg = int(m.group(1))
            continue
        m = re.match(r"^#+\s*镜\s*(\d+)", s)
        if m:
            shot = m.group(1)
            continue
        if s.startswith("#"):
            continue
        m = MIRROR.match(s)
        if m:
            shot = m.group(1)
            s = MIRROR.sub("", s)
        if not HAN.search(s):
            continue
        m = re.match(r"^([^：:]{1,8})[：:](.*)$", s)
        speaker, text = (m.group(1), m.group(2)) if m else ("", s)
        speaker = re.sub(r"(说道|说|道)$", "", speaker.strip())
        for piece in SENT_SPLIT.split(text.strip()):
            piece = piece.strip()
            if HAN.search(piece):
                rows.append((shot, speaker.strip(), piece, seg))
    return rows


def fmt_tc(sec):
    m, s = divmod(sec, 60)
    return f"{int(m):02d}:{s:05.2f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--segment", type=float, default=10.0, help="单次生成上限秒数")
    ap.add_argument("--total", type=float, default=None, help="成片总时长，用于校核")
    ap.add_argument(
        "--cps",
        type=float,
        default=5.6,
        help="目标语速（字/秒），取对标 ASR 实测值，不要用经验值",
    )
    ap.add_argument(
        "--cps-max", type=float, default=6.6, help="语速硬上限（对标 p75 附近）"
    )
    ap.add_argument("--out", default=None, help="输出 markdown 路径；缺省打印")
    args = ap.parse_args()

    with open(args.src, encoding="utf-8-sig") as f:
        raw = f.read()

    rows = parse_md_table(raw) if "|" in raw else None
    if rows:
        rows = [(shot, sp, tx, None) for shot, sp, tx in rows]
    else:
        rows = parse_plain(raw)

    if not rows:
        sys.exit("没解析到台词：检查是否为 markdown 表格，或一句一行纯文本")

    # 逐句统计
    items, t = [], 0.0
    for i, (shot, sp, text, seg) in enumerate(rows, 1):
        han, pun = count(text)
        dur = han / args.cps if han else 0
        too_fast = dur and han / args.segment > args.cps_max
        items.append(
            {
                "no": i,
                "shot": shot,
                "seak": sp,
                "text": text,
                "han": han,
                "pun": pun,
                "dur": dur,
                "start": t,
                "end": t + dur,
                "seg": seg,
                "fast": too_fast,
            }
        )
        t += dur

    # 分段：有显式分组就尊重分组，否则按 segment 秒贪心累积
    segs, cur = [], []
    if any(it["seg"] for it in items):
        key = None
        for it in items:
            k = it["seg"]
            if k is not None and k != key:
                if cur:
                    segs.append((key, cur))
                cur, key = [], k
            cur.append(it)
        if cur:
            segs.append((key, cur))
    else:
        limit = args.segment * args.cps
        acc = 0.0
        for it in items:
            if cur and acc + it["han"] > limit:
                segs.append((None, cur))
                cur, acc = [], 0.0
            cur.append(it)
            acc += it["han"]
        if cur:
            segs.append((None, cur))

    out = [
        "# 台词节拍表",
        "",
        f"- 源文件：`{args.src}`",
        f"- 规划语速：{args.cps} 字/秒（硬上限 {args.cps_max}）",
        f"- 单段上限：{args.segment:g} 秒",
        "",
    ]

    out += [
        "## 逐句统计",
        "",
        "| # | 镜 | 说话人 | 台词 | 汉字 | 标点 | 建议时长 | 累计起点 | 备注 |",
        "| :-: | :-: | :-- | :-- | :-: | :-: | :-: | :-: | :-- |",
    ]
    for it in items:
        note = "**语速超上限**" if it["fast"] else ""
        out.append(
            f"| {it['no']} | {it['shot']} | {it['seak'] or '—'} | {it['text']} | "
            f"{it['han']} | {it['pun']} | {it['dur']:.2f}s | {fmt_tc(it['start'])} | {note} |"
        )

    total_han = sum(i["han"] for i in items)
    total_dur = t
    out += [
        "",
        (
            f"**合计：{len(items)} 句 / {total_han} 汉字 / 按 {args.cps} 字每秒约 {total_dur:.1f} 秒"
            f"（实际语速 {total_han / total_dur:.2f} 字/秒）**"
        ),
        "",
    ]

    out += [
        "## 分段建议",
        "",
        "| 段 | 时间码 | 镜 | 句 | 汉字 | 段内语速 | 判定 |",
        "| :-: | :-- | :-- | :-: | :-: | :-: | :-- |",
    ]
    for n, (label, grp) in enumerate(segs, 1):
        label = label if label is not None else n
        han = sum(i["han"] for i in grp)
        dur = grp[-1]["end"] - grp[0]["start"]
        cps = han / dur if dur else 0
        shots = ",".join(sorted({str(i["shot"]) for i in grp}))
        nums = f"{grp[0]['no']}–{grp[-1]['no']}" if len(grp) > 1 else str(grp[0]["no"])
        over = dur > args.segment + 1e-6
        verdict = (
            "超长，必须拆" if over else ("偏满" if dur > args.segment - 0.6 else "OK")
        )
        out.append(
            f"| {label} | {fmt_tc(grp[0]['start'])}–{fmt_tc(grp[-1]['end'])} | {shots} | {nums} | "
            f"{han} | {cps:.2f} | {verdict} |"
        )

    over_items = [i for i in items if i["dur"] > args.segment + 1e-6]
    if over_items:
        cap = args.segment * args.cps
        out += [
            "",
            "## 超长句处置",
            "",
            (
                f"单段最多容纳约 **{cap:.0f} 汉字**（{args.cps} 字/秒 × {args.segment:g} 秒）。下列句子超过一段，"
                "必须在语义停顿处（逗号/句号）拆成两段，并让第二段图一 = 第一段出片末帧："
            ),
            "",
        ]
        for i in over_items:
            out.append(
                f"- 句 {i['no']}（{i['han']} 汉字 / {i['dur']:.2f}s，{i['han'] / args.segment:.1f} 字/秒）："
                f"「{i['text'][:24]}{'…' if len(i['text']) > 24 else ''}」"
            )

    out += ["", "## 断点（按累计时间）", ""]
    acc, marks = 0.0, []
    while acc + args.segment <= total_dur + 1e-6:
        acc += args.segment
        marks.append(acc)
    for m in marks:
        near = min(items, key=lambda i: min(abs(i["start"] - m), abs(i["end"] - m)))
        near_end = abs(near["end"] - m) < abs(near["start"] - m)
        dev = min(abs(near["start"] - m), abs(near["end"] - m))
        where = "句尾" if near_end else "句首"
        if dev <= 0.8:
            verdict = "落在剪辑点，可直接切"
        elif dev <= 2.0:
            verdict = "略偏，切时以动作完成为准"
        else:
            verdict = "**落在句中**：必须靠末帧接片；若依赖模型原生音频，该句需重排"
        out.append(
            f"- `{fmt_tc(m)}`（{m:g}s）最近切点：句 {near['no']} {where}，偏差 {dev:.2f}s → {verdict}"
        )
    if args.total:
        out += [
            "",
            (
                f"- 成片目标 {args.total:g} 秒，当前台词量约 {total_dur:.1f} 秒，"
                f"余量 {args.total - total_dur:+.1f} 秒（负值需删字或提语速）"
            ),
        ]

    out += [
        "",
        (
            "> 提示：模型单段上限约 10 秒，一段 = 一次生成 = 一个连续镜头。"
            "断点优先落在句尾/动作完成处；靠模型原生音频时段内不得跨句。"
        ),
    ]

    text = "\n".join(out)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"已写入 {args.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()
