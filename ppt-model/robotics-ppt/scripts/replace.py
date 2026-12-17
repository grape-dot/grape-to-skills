"""Replace a named photo in place, preserving the slide's layout and other images."""

import argparse
import io
from pathlib import Path

from PIL import Image, ImageOps
from pptx import Presentation
from pptx.oxml.ns import qn


def replace(slide, slot, path, fit="fill", x=0.5, y=0.5):
    if not (0 <= x <= 1 and 0 <= y <= 1):
        raise ValueError("focus")
    pic = next(a for a in slide.shapes if a.name.startswith("换图 " + slot + " "))
    with Image.open(path) as original:
        im = ImageOps.exif_transpose(original)
        a, b = im.size
        blob = io.BytesIO()
        if "A" in im.getbands():
            im.save(blob, "PNG")
        else:
            im.convert("RGB").save(blob, "JPEG", quality=95)
    _, rid = slide.part.get_or_add_image_part(blob)
    blip = pic._element.blipFill.blip
    old = blip.get(qn("r:embed"))
    blip.set(qn("r:embed"), rid)
    if old != rid and not any(
        t.get(qn("r:embed")) == old for t in slide._element.iter()
    ):
        slide.part.drop_rel(old)
    if fit == "contain":
        w, h = pic.width, pic.height
        z = min(w / a, h / b)
        pic.left += round((w - a * z) / 2)
        pic.top += round((h - b * z) / 2)
        pic.width = round(a * z)
        pic.height = round(b * z)
    ratio = (a / b) / (pic.width / pic.height)
    dx = max(0, 1 - 1 / ratio)
    dy = max(0, 1 - ratio)
    pic.crop_left = dx * x
    pic.crop_right = dx * (1 - x)
    pic.crop_top = dy * y
    pic.crop_bottom = dy * (1 - y)
    return pic


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("input", type=Path)
    cli.add_argument("slot")
    cli.add_argument("image", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("--fit", choices=["fill", "contain"], default="fill")
    cli.add_argument("--focus", nargs=2, type=float, default=[0.5, 0.5])
    a = cli.parse_args()
    if a.input.resolve() == a.output.resolve():
        cli.error("请指定新文件名")
    p = Presentation(a.input)
    replace(p.slides[int(a.slot.split("-")[0]) - 1], a.slot, a.image, a.fit, *a.focus)
    p.save(a.output)
