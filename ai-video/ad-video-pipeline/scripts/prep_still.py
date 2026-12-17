#!/usr/bin/env python
"""AI 出图 → 1080×1440（3:4）首帧，顺手裁掉底部水印 / 去中部水印。

出图模型的 size 只认 1024x1024 / 1024x1536 / 1536x1024，要竖版必须出 1024x1536，
再裁到目标比例。ffmpeg 直接"边缘延伸"会留明显模糊带，所以正确顺序是：
先裁到目标比例（居中），再缩放。

用法:
    python prep_still.py in.png out.png
    python prep_still.py in.png out.png --w 1080 --h 1440 --trim-bottom 85
    python prep_still.py in.png out.png --delogo 895:952:126:68 --trim-bottom 90
    python prep_still.py in.png out.png --trim-top 40 --trim-bottom 40

--delogo 可重复，格式 x:y:w:h（原图像素坐标），用于去掉画面中部的水印。
"""

import argparse
import os
import shutil
import subprocess
import sys


def ffprobe_size(path):
    exe = shutil.which("ffprobe")
    if not exe:
        sys.exit("找不到 ffprobe")
    p = subprocess.run(
        [
            exe,
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=width,height",
            "-of",
            "csv=s=x:p=0",
            path,
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    try:
        w, h = p.stdout.strip().split("x")
        return int(w), int(h)
    except ValueError:
        sys.exit(f"读不到图片尺寸：{p.stdout}{p.stderr}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--w", type=int, default=1080)
    ap.add_argument("--h", type=int, default=1440)
    ap.add_argument(
        "--trim-top", type=int, default=0, help="先裁掉顶部像素（水印/多余天空）"
    )
    ap.add_argument(
        "--trim-bottom",
        type=int,
        default=0,
        help="先裁掉底部像素（AI 水印带常用 85-90）",
    )
    ap.add_argument("--delogo", action="append", default=[], help="x:y:w:h，可重复")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    sw, sh = ffprobe_size(args.src)
    avail_w = sw
    avail_h = sh - args.trim_top - args.trim_bottom
    if avail_h <= 0:
        sys.exit("裁剪参数过大")

    # 在可用区域里居中裁到目标比例
    target_ratio = args.w / args.h
    if avail_w / avail_h > target_ratio:
        crop_h = avail_h
        crop_w = round(avail_h * target_ratio)
    else:
        crop_w = avail_w
        crop_h = round(avail_w / target_ratio)
    crop_x = (avail_w - crop_w) // 2
    crop_y = args.trim_top + (avail_h - crop_h) // 2

    filters = [
        f"delogo=x={s.split(':')[0]}:y={s.split(':')[1]}:w={s.split(':')[2]}:h={s.split(':')[3]}"
        for s in args.delogo
        if len(s.split(":")) == 4
    ]
    filters.append(f"crop={crop_w}:{crop_h}:{crop_x}:{crop_y}")
    filters.append(f"scale={args.w}:{args.h}:flags=lanczos")
    vf = ",".join(filters)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        sys.exit("找不到 ffmpeg")
    cmd = [
        ffmpeg,
        "-hide_banner",
        "-v",
        "error",
        "-y",
        "-i",
        args.src,
        "-vf",
        vf,
        "-frames:v",
        "1",
        args.out,
    ]
    print(
        f"输入 {sw}×{sh} → 裁 {crop_w}×{crop_h} @({crop_x},{crop_y}) → {args.w}×{args.h}"
    )
    if args.dry_run:
        print(" ".join(cmd))
        return
    p = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if p.returncode != 0:
        sys.exit(f"失败：{p.stderr.strip()}")
    print(f"OK → {args.out}")


if __name__ == "__main__":
    main()
