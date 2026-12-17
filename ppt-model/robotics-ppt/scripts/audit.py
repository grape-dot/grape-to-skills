"""Verify editable objects and embedded assets against a plan."""

import json
import sys
import zipfile
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE as Shape


def audit(plan, ppt):
    pages = json.loads(Path(plan).read_text(encoding="utf-8-sig"))["slides"]
    deck = Presentation(ppt)
    if len(deck.slides) != len(pages):
        raise ValueError("页数不一致")
    results = []
    for i, (slide, page) in enumerate(zip(deck.slides, pages), 1):
        pics = [a for a in slide.shapes if a.shape_type == Shape.PICTURE]
        txt = [a.text for a in slide.shapes if a.has_text_frame and a.text]
        if page["title"] not in txt and page["title"] != "".join(txt[:1]):
            raise ValueError(f"{i} 标题缺失")
        if len(pics) != len(page.get("images", [])) or (
            not pics and not page.get("allow_no_image")
        ):
            raise ValueError(f"{i} 图数异常")
        if len({a.name for a in pics}) != len(pics):
            raise ValueError("图片重名")
        for a in pics:
            if not a.image.blob or not a.name.startswith("换图"):
                raise ValueError("图片未独立嵌入")
        charts = sum(a.has_chart for a in slide.shapes)
        tables = sum(a.has_table for a in slide.shapes)
        if page.get("chart") and not charts:
            raise ValueError("原生图表缺失")
        if page.get("table") and not tables:
            raise ValueError("原生表格缺失")
        for a in slide.shapes:
            if (
                min(a.left, a.top) < -15000
                or a.left + a.width > deck.slide_width + 15000
                or a.top + a.height > deck.slide_height + 15000
            ):
                raise ValueError(f"第{i}页越界 {a.name}")
        results.append([len(pics), len(txt), charts, tables])
    with zipfile.ZipFile(ppt) as z:
        if z.testzip():
            raise ValueError("包损坏")
    print(
        len(results),
        "slides; pictures, text, charts, tables:",
        list(map(sum, zip(*results))),
    )
    return results


if __name__ == "__main__":
    audit(*sys.argv[1:])
