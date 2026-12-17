#!/usr/bin/env python
"""复刻素材清洗：从出片抽取一条可拿去声线复刻的干净人声（原 media_ops.sh clean_voice）。

处理链：切首尾各 0.15s → 高通 85Hz → 低通 9.5kHz → 降噪 afftdn nr=8 → 响度归一
输出：单声道 48kHz PCM。

用法:
    python voice_clean.py 段4.mp4 声线参考_段4.wav
    python voice_clean.py 段4.mp4 out.wav --trim 0.15 --nr 8
    python voice_clean.py 段4.mp4 out.wav --no-loudnorm

已知缺陷：视频模型输出的 BGM 与人声是一起生成的，伴奏剥不干净属正常；
复刻前若要更干净，先过 UVR / Demucs 类人声分离，或在文档里写明退路。
导出后建议跑一次 ASR 核对逐字内容，确认全程只有一个人说话。
"""

import argparse
import os
import shutil
import subprocess
import sys


def build_filter(args):
    parts = []
    t = args.trim
    if t > 0:
        parts += [
            f"atrim=start={t:g}",
            "asetpts=PTS-STARTPTS",
            "areverse",
            f"atrim=start={t:g}",
            "areverse",
            "asetpts=PTS-STARTPTS",
        ]
    parts += [f"highpass=f={args.highpass:g}", f"lowpass=f={args.lowpass:g}"]
    if args.nr > 0:
        parts.append(f"afftdn=nr={args.nr:g}")
    if not args.no_loudnorm:
        parts.append("loudnorm")
    return ",".join(parts)


def main():
    ap = argparse.ArgumentParser(
        description="复刻素材清洗：切头尾 + 滤波 + 降噪 + 归一 → 48k 单声道 wav"
    )
    ap.add_argument("input")
    ap.add_argument("output")
    ap.add_argument(
        "--trim", type=float, default=0.15, help="首尾各切掉的秒数，默认 0.15"
    )
    ap.add_argument("--highpass", type=float, default=85, help="高通截止 Hz，默认 85")
    ap.add_argument(
        "--lowpass", type=float, default=9500, help="低通截止 Hz，默认 9500"
    )
    ap.add_argument(
        "--nr", type=float, default=8, help="afftdn 降噪强度，默认 8；0 表示不降噪"
    )
    ap.add_argument("--no-loudnorm", action="store_true", help="不做响度归一")
    args = ap.parse_args()

    ff = shutil.which("ffmpeg")
    if not ff:
        sys.exit("找不到 ffmpeg，请先安装并加入 PATH")
    if not os.path.exists(args.input):
        sys.exit(f"找不到输入文件：{args.input}")

    af = build_filter(args)
    cmd = [
        ff,
        "-y",
        "-v",
        "warning",
        "-i",
        args.input,
        "-af",
        af,
        "-vn",
        "-ac",
        "1",
        "-ar",
        "48000",
        "-c:a",
        "pcm_s16le",
        args.output,
    ]
    print(" ".join(cmd))
    rc = subprocess.run(cmd, check=False).returncode
    if rc != 0:
        sys.exit(f"ffmpeg 失败，退出码 {rc}")
    print(f"已写出 {args.output}（单声道 48k）")
    print("下一步：跑一次语音识别核对逐字内容，确认全程只有一个人说话")


if __name__ == "__main__":
    main()
