#!/usr/bin/env python
"""抽"上一段出片末帧"，供下一段当首帧接片。

为什么要它：接片靠末帧，但直接 -sseof -0.4 常常抽到黑场或运动模糊。
本脚本会抽帧、量亮度、黑帧自动往前退，直到拿到可用的一帧。

用法:
    python last_frame.py 段1.mp4 参考图/首帧/D1_段1末帧.png
    python last_frame.py 段1.mp4 out.png --seek 0.4 --max-try 5 --black 8

退出码 0 表示拿到非黑帧；2 表示全部尝试仍为黑帧（会保留最后一张，需手工判断）。
"""

import argparse
import os
import re
import shutil
import subprocess
import sys


def ffmpeg():
    exe = shutil.which("ffmpeg")
    if not exe:
        sys.exit("找不到 ffmpeg，请先安装并加入 PATH")
    return exe


def run(cmd):
    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="ignore",
        check=False,
    )


def duration(path):
    exe = shutil.which("ffprobe")
    if not exe:
        return None
    p = run(
        [
            exe,
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=nw=1:nk=1",
            path,
        ]
    )
    try:
        return float(p.stdout.strip())
    except ValueError:
        return None


def grab(src, out, seek):
    p = run(
        [
            ffmpeg(),
            "-hide_banner",
            "-v",
            "error",
            "-y",
            "-sseof",
            f"-{seek}",
            "-i",
            src,
            "-frames:v",
            "1",
            "-update",
            "1",
            out,
        ]
    )
    return p.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 0


def yavg(path):
    """平均亮度（0-255）。黑场一般 < 10。"""
    p = run(
        [
            ffmpeg(),
            "-hide_banner",
            "-v",
            "error",
            "-i",
            path,
            "-vf",
            "signalstats,metadata=mode=print:file=-",
            "-f",
            "null",
            "-",
        ]
    )
    m = re.search(r"YAVG=([\d.]+)", p.stdout + p.stderr)
    return float(m.group(1)) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--seek", type=float, default=0.4, help="距片尾秒数（起步值）")
    ap.add_argument("--max-try", type=int, default=5)
    ap.add_argument("--black", type=float, default=8.0, help="低于此亮度视为黑帧")
    args = ap.parse_args()

    d = duration(args.src)
    if d:
        print(f"时长 {d:.2f}s")

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)

    seek = args.seek
    for i in range(args.max_try):
        if d and seek >= d - 0.05:
            seek = max(0.0, d * 0.5)
        if not grab(args.src, args.out, seek):
            print(f"  第 {i + 1} 次：-sseof -{seek} 抽帧失败")
        else:
            y = yavg(args.out)
            print(
                f"  第 {i + 1} 次：-sseof -{seek} → YAVG={y if y is not None else '?'}"
            )
            if y is None or y >= args.black:
                print(f"OK → {args.out}")
                if seek > 0.8:
                    print(
                        f"注意：退了 {seek:.1f}s 才拿到可用帧，说明片尾有黑场/淡出，接片前先看这张。"
                    )
                return 0
        seek = round(seek * 3, 2)

    print(
        f"警告：{args.max_try} 次尝试仍为黑帧，已保留最后一张 {args.out}，请手工判断。"
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
