"""Build editable slides from a UTF-8 project plan. Geometry in 960 x 540 points."""

import argparse
import io
import json
import math
import unicodedata
from pathlib import Path

from PIL import Image, ImageOps
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE as M
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Pt

N, B, G, W, D, L = "09234F", "006AD8", "C58B31", "FFFFFF", "324869", "E6F3FF"
rgb = RGBColor.from_string
MASTER = Path(__file__).resolve().parents[1] / "references/cover.xml"


def width(t):
    return sum(1 if unicodedata.east_asian_width(c) in ("W", "F") else 0.58 for c in t)


def box(x, y, w, h, c, kind=M.RECTANGLE):
    a = s.shapes.add_shape(kind, *map(Pt, [x, y, w, h]))
    a.fill.solid()
    a.fill.fore_color.rgb = rgb(c)
    a.line.fill.background()
    a.shadow.inherit = False
    return a


def text(
    x,
    y,
    w,
    h,
    v,
    z=16,
    c=N,
    bold=True,
    center=False,
    lines=1,
    face="Microsoft YaHei",
    accent="",
):
    if not v:
        return
    a = s.shapes.add_textbox(*map(Pt, [x, y, w, h]))
    a.name = str(v)[:28]
    f = a.text_frame
    f.auto_size = None
    f.word_wrap = lines > 1
    f.vertical_anchor = MSO_ANCHOR.MIDDLE
    f.margin_top = f.margin_bottom = f.margin_left = f.margin_right = 0
    p = f.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER if center else PP_ALIGN.LEFT
    p.space_before = p.space_after = Pt(0)
    v = str(v)
    while z >= 8:
        rows = sum(max(1, math.ceil(width(q) * z * 1.04 / w)) for q in v.split("\n"))
        if rows <= lines and rows * z * 1.36 <= h + 1:
            break
        z -= 0.5
    if z < 8:
        raise ValueError(f"第{num}页文字过长，请拆分：{v}")
    chunks = [(v, c)]
    if accent and accent in v:
        left, _, right = v.partition(accent)
        chunks = [(left, c), (accent, B), (right, c)]
    for t, color in chunks:
        if not t:
            continue
        r = p.add_run()
        r.text = t
        r.font.name = face
        r.font.bold = bold
        r.font.size = Pt(z)
        r.font.color.rgb = rgb(color)
        ea = OxmlElement("a:ea")
        ea.set("typeface", "微软雅黑")
        r._r.get_or_add_rPr().append(ea)
    return a


def photo(i, x, y, w, h, mode="fill", shape="rect", angle=0):
    cfg = imgs[i]
    cfg = {"file": cfg} if isinstance(cfg, str) else cfg
    path = base / cfg["file"]
    mode = cfg.get("fit", mode)
    with Image.open(path) as im:
        im = ImageOps.exif_transpose(im)
        a, b = im.size
        buf = io.BytesIO()
        if "A" in im.getbands():
            im.save(buf, "PNG")
        else:
            im.convert("RGB").save(buf, "JPEG", quality=95)
    if mode == "contain":
        z = min(w / a, h / b)
        x += (w - a * z) / 2
        y += (h - b * z) / 2
        w = a * z
        h = b * z
    elif mode != "fill":
        raise ValueError(mode)
    q = s.shapes.add_picture(buf, *map(Pt, [x, y, w, h]))
    q.name = f"换图 {num:02}-{i + 1:02} " + cfg.get("label", path.stem)
    fx, fy = cfg.get("focus", [0.5, 0.5])
    if not (0 <= fx <= 1 and 0 <= fy <= 1):
        raise ValueError("focus 取值为 0 到 1")
    ratio = (a / b) / (w / h)
    dx = max(0, 1 - 1 / ratio)
    dy = max(0, 1 - ratio)
    q.crop_left = dx * fx
    q.crop_right = dx * (1 - fx)
    q.crop_top = dy * fy
    q.crop_bottom = dy * (1 - fy)
    q._element.spPr.prstGeom.set("prst", shape)
    q.rotation = angle
    if angle:
        q.line.color.rgb = rgb(W)
        q.line.width = Pt(2.5)
    used.add(i)
    return q


def table(rows, x, y, w, h):
    n = len(rows[0])
    a = s.shapes.add_table(len(rows), n, *map(Pt, [x, y, w, h])).table
    for i, row in enumerate(rows):
        if len(row) != n:
            raise ValueError("表格列数不一致")
        for j, val in enumerate(row):
            cell = a.cell(i, j)
            cell.text = str(val)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_top = cell.margin_bottom = Pt(0)
            cell.margin_left = cell.margin_right = Pt(4)
            cell.fill.solid()
            cell.fill.fore_color.rgb = rgb(N if not i else W if i % 2 else L)
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            p.font.name = "Microsoft YaHei"
            p.font.bold = not i or not j
            p.font.size = Pt(min(13, h / len(rows) * 0.54))
            p.font.color.rgb = rgb(W if not i else N)


def graph(d):
    data = CategoryChartData()
    data.categories = list(d["chart"].keys())
    data.add_series(d["unit"], list(d["chart"].values()))
    c = s.shapes.add_chart(
        XL_CHART_TYPE.COLUMN_CLUSTERED, *map(Pt, [316, 148, 336, 157]), data
    ).chart
    c.has_legend = False
    c.has_title = False
    c.value_axis.visible = False
    c.value_axis.has_major_gridlines = False
    c.value_axis.maximum_scale = max(d["chart"].values()) * 1.15
    c.category_axis.tick_labels.font.size = Pt(8)
    p = c.plots[0]
    p.gap_width = 35
    p.has_data_labels = True
    p.data_labels.font.size = Pt(9)
    p.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
    fill = c.series[0].format.fill
    fill.solid()
    fill.fore_color.rgb = rgb(B)


def item(j, x, y, w, h):
    t, v = items[j]
    text(x, y, 34, 29, f"{j + 1:02}", 19, G)
    text(x + 38, y, w - 38, 29, t, 17, B)
    text(x, y + 30, w, min(66, h - 30), v, 15, D, False, False, 3)


def strip(labels, y):
    step = 900 / len(labels)
    for j, t in enumerate(labels):
        x = 30 + j * step
        box(x, y, step - 14, 31, "CEE7FF", M.CHEVRON)
        text(x + 5, y, step - 24, 31, t, 13, N, True, True)


def frame(d):
    fill = s.background.fill
    fill.gradient()
    fill.gradient_angle = 270
    for stop, col in zip(fill.gradient_stops, [L, W]):
        stop.color.rgb = rgb(col)
    box(26, 13, 5, 18, B)
    text(39, 8, 137, 27, d.get("section", ""), 16)
    box(177, 21, 610, 1, "A0C9EB")
    box(177, 21, 30, 2, G)
    text(796, 5, 144, 31, brand, 17, B, True, True, face="Arial Black")
    text(26, 39, 908, 48, d["title"], 31, accent=d.get("highlight", ""))
    text(27, 87, 906, 25, d.get("subtitle", ""), 15, D, False)
    box(0, 490, 960, 50, N)
    box(27, 504, 4, 21, G)
    text(42, 492, 816, 45, d.get("summary", ""), 16, W)
    text(871, 498, 78, 32, f"{num:02} / {total:02}", 12, W, False, True)


def perspective(slide, d):
    """Place scene photos from back to front. Captions remain in the slide plane."""
    from pptx.enum.shapes import MSO_CONNECTOR

    def axis(x1, y1, x2, y2, color="B8D2EB"):
        line = slide.shapes.add_connector(
            MSO_CONNECTOR.STRAIGHT, *map(Pt, (x1, y1, x2, y2))
        )
        line.line.width = Pt(0.9)
        line.line.color.rgb = rgb(color)
        line.name = "空间轴线" if color != G else "技术引线"

    def layer(index, bounds, opacity, fit="fill"):
        q = photo(index, *bounds, fit)
        if opacity < 100:
            alpha = OxmlElement("a:alphaModFix")
            alpha.set("amt", str(opacity * 1000))
            q._element.blipFill.blip.append(alpha)
        return q

    if d["type"] == "twin":
        if len(imgs) not in (1, 2) or len(items) != 4:
            raise ValueError("twin 需要一张模型、可选一张远景和四条标注")
        if len(imgs) == 2:
            layer(1, (265, 117, 430, 351), 14)
        for x in (251, 350, 610, 709):
            axis(x, 468, 480, 244)
        for y in (346, 374, 411, 460):
            t = (y - 244) / 224
            axis(480 - 229 * t, y, 480 + 229 * t, y)
        model = layer(0, (285, 137, 390, 305), 100, "contain")
        anchors = d.get("anchors")
        if anchors is not None and len(anchors) != 4:
            raise ValueError("anchors 须按四条标注提供四对坐标")
        for j in range(4):
            left = j < 2
            x = 25 if left else 710
            y = 144 + 163 * (j % 2)
            item(j, x, y, 225, 115)
            if anchors is not None:
                fx, fy = anchors[j]
                if not (0 <= fx <= 1 and 0 <= fy <= 1):
                    raise ValueError("锚点超出图片")
                axis(
                    254 if left else 706,
                    y + 14,
                    (model.left + model.width * fx) / 12700,
                    (model.top + model.height * fy) / 12700,
                    G,
                )
        return

    n = len(items)
    if not 2 <= n <= 5 or len(imgs) != n:
        raise ValueError("展廊需要 2 至 5 组图文，按由近到远排列")
    gap = 14
    weights = [0.78**j for j in range(n)]
    unit = (912 - gap * (n - 1)) / sum(weights)
    slots = []
    x = 24
    for j, weight in enumerate(weights):
        w = unit * weight
        h = 212 * (0.35 + 0.65 * weight)
        y = 138 + 40 * weight
        slots.append((x, y, w, h))
        x += w + gap
    for y in (129, 395):
        axis(24, y, 936, 191)
    for j in reversed(range(n)):
        x, y, w, h = slots[j]
        q = layer(j, (x, y, w, h), round(100 - 22 * j / (n - 1)))
        q.top = Pt(y + h) - q.height
        box(x, y + h, w, 2, G if not j else B)
        title, body = items[j]
        text(x, y + h + 5, w, 29, title, 19 if not j else 16, N if not j else B)
        text(x, y + h + 35, w, 54, body, 13, D, False, False, 3)


def render(d):
    k = d["type"]
    n = len(items)
    m = len(imgs)

    if n == 0 and k not in ["cover", "end", "auto", "company"]:
        raise ValueError(f"第{num}页缺少 items")
    if k == "auto":
        if not n or n > 5 or m > 6:
            raise ValueError("auto 需要 1–5 项、最多 6 图，请拆页")
        k = (
            "split"
            if m <= 1
            else ("depth" if d.get("depth", True) else "three")
            if n == m
            else "mosaic"
        )
    if k in ("steps", "three", "customers", "services", "roadmap") and n > 5:
        raise ValueError("请将超过五列的内容拆页")
    if k == "cover":
        if n not in (0, 3):
            raise ValueError("封面需要零或三项")
        title = d["title"]
        label = brand or title
        r = text(30, 68, 450, 98, label, 76, N, face="Arial Black")
        if len(label) > 4 and label.isascii():
            run = r.text_frame.paragraphs[0].runs[0]
            run.text = label[:4]
            for chunk, c in [
                (label[4:-2], B),
                (label[-2:] if len(label) > 6 else label[4:], G),
            ]:
                if chunk:
                    import copy

                    part = copy.deepcopy(run._r)
                    part.t.text = chunk
                    run._r.addnext(part) if c == B else run._r.getparent().append(part)
                    r.text_frame.paragraphs[0].runs[-1].font.color.rgb = rgb(c)
        text(36, 183, 448, 47, title if brand else d.get("subtitle", ""), 28)
        text(37, 232, 428, 44, d.get("subtitle", "") if brand else "", 22, B)
        text(517, 24, 422, 47, d.get("intro", ""), 13, D, False, True, 2)
        for j in range(3 if n else 0):
            x = 32 + 147 * j
            text(
                x + 45,
                291,
                42,
                42,
                ["◈", "◎", "▥"][j],
                22,
                N,
                False,
                True,
                face="Segoe UI Symbol",
            )
            if j < n:
                text(x, 339, 133, 22, items[j][0], 13, N, True, True)
                text(x, 360, 133, 22, items[j][1], 13, N, False, True)
        if not n:
            for a in list(s.shapes)[7:12]:
                a._element.getparent().remove(a._element)
        text(37, 460, 425, 34, d.get("tagline", ""), 10, D, False)
        if m:
            photo(0, 503, 101, 440, 337, shape="roundRect", angle=4)
        return
    if k == "end":
        if m:
            photo(0, 0, 0, 960, 540)
        text(738, 16, 196, 47, brand, 27, B, True, True, face="Arial Black")
        text(64, 99, 547, 70, d.get("lead", ""), 36)
        text(62, 165, 566, 86, d["title"], 56, B)
        text(65, 251, 533, 58, d.get("tail", ""), 36)
        text(126, 323, 470, 55, d.get("subtitle", ""), 18, D, False, False, 2)
        return
    frame(d)
    if m and k in ("depth", "twin"):
        perspective(s, d)
        return
    if m and k == "value" and d.get("returns"):
        for j, x in enumerate([25, 644]):
            box(x, 120, 291, 296, W)
            box(x, 120, 291, 40, B if not j else N)
            text(x, 120, 291, 40, d["groups"][j], 17, W, True, True)
            for ix, (label, body) in enumerate(items if not j else d["returns"]):
                y = 167 + ix * 80
                text(x + 16, y, 258, 26, label, 16, B)
                text(x + 16, y + 26, 258, 49, body, 13, D, False, False, 2)
        photo(0, 329, 121, 302, 197)
        text(326, 327, 307, 38, d["focus"], 21, B, True, True)
        text(326, 368, 307, 40, d["result"], 16, N, True, True)
        strip(d["flow"], 439)
        return
    if m and k == "business" and d.get("costs"):
        for j, (label, body) in enumerate(items):
            y = 120 + 102 * j
            box(24, y, 477, 95, W)
            photo(j, 361, y + 4, 135, 87)
            text(36, y + 4, 312, 31, label, 17, B)
            text(36, y + 35, 314, 54, body, 13, D, False, False, 2)
        for x, heading, vs in [
            (516, d["headings"][0], d["activities"]),
            (722, d["headings"][1], d["costs"]),
        ]:
            box(x, 120, 204, 36, N)
            text(x, 120, 204, 36, heading, 15, W, True, True)
            for j, v in enumerate(vs):
                y = 165 + j * 66
                box(x, y, 204, 58, W)
                text(x + 7, y, 31, 58, f"{j + 1:02}", 17, G)
                text(x + 42, y, 158, 58, v, 14, N, True, False, 2)
        strip(d["flow"], 442)
        return
    if not m:
        if not n:
            raise ValueError("无图正文需要 items")
        for j in range(n):
            item(j, 54, 126 + j * 350 / n, 835, 340 / n)
    elif k == "mosaic":
        cols = 2 if m <= 4 else 3
        rows = math.ceil(m / cols)
        for j in range(m):
            w = 520 / cols
            h = 350 / rows
            photo(j, 23 + j % cols * w, 122 + j // cols * h, w - 6, h - 6)
        for j in range(n):
            item(j, 559, 121 + 355 * j / n, 370, 350 / n)
    elif k == "market":
        for j, x in enumerate([25, 664]):
            box(x, 120, 272, 182, W)
            label, value = items[j]
            text(x + 10, 128, 253, 35, label, 17)
            text(x + 9, 163, 250, 76, value, 46, "AE2424" if j else N)
            text(x + 10, 242, 251, 45, d["details"][j], 14, D, False, False, 2)
        text(312, 114, 342, 34, d["unit"], 14, B, True, True)
        graph(d)
        for j in range(2):
            photo(j, 25 + j * 460, 315, 450, 117)
            text(26 + j * 460, 435, 450, 39, d["labels"][j], 15, N, True, True)
    elif k in ("split", "focus", "survey", "value", "funding"):
        left = k != "focus"
        x = 26 if left else 550
        if k == "funding":
            box(x, 122, 383, 353, N)
            photo(0, x + 16, 137, 350, 130)
            text(x + 12, 271, 359, 102, d["amount"], 58, W, True, True)
            text(x + 16, 386, 350, 47, d["method"], 20, W, True, True)
        else:
            photo(0, x, 122, 383, 352, shape="roundRect")
        height = 355 / n
        for j in range(n):
            item(j, 435 if left else 29, 121 + j * height, 496, height - 4)
    elif k in (
        "three",
        "customers",
        "services",
        "roadmap",
        "steps",
        "journey",
        "growth",
        "practice",
        "training",
    ):
        offset = int(k in ["journey", "growth", "training"])
        if offset:
            photo(0, 23, 126, 208, 327)
            text(22, 453, 210, 29, d["person"], 14, N, True, True)
        start = 249 if offset else 24
        step = (944 - start) / n
        rise = 0 if k in ["three", "customers", "services"] else 73
        top = 126
        bottom = 474 if "table" not in d else 306
        for j, (title, body) in enumerate(items):
            x = start + j * step
            w = step - 10
            y = top + rise * (n - 1 - j) / max(n - 1, 1)
            height = bottom - top - rise
            box(x, y, w, height, W)
            box(x, y, 35, 30, B)
            text(x, y, 35, 30, f"{j + 1:02}", 15, W, True, True)
            text(x + 39, y, w - 41, 30, title, 16)
            ph = height - (78 if height < 200 else 121 if not rise else 105)
            photo(j + offset, x, y + 35, w, ph)
            box(x, y + 36 + ph, w, 2, "81BBEF")
            text(
                x + 5,
                y + 40 + ph,
                w - 10,
                height - ph - 41,
                body,
                15,
                D,
                False,
                False,
                3,
            )
        if "table" in d:
            table(d["table"], 23, 318, 911, 156)
    elif k in ("overview", "architecture"):
        if k == "overview":
            for j in range(2):
                x = 25 + j * 617
                text(x, 117, 290, 34, d["labels"][j], 18)
                photo(j, x, 156, 290, 164)
            text(320, 157, 320, 66, brand, 32, B, True, True, face="Arial Black")
            for x, kind in [(318, M.RIGHT_ARROW), (611, M.LEFT_ARROW)]:
                box(x, 186, 31, 17, "A3D6FB", kind)
            for j, v in enumerate(d["core"]):
                text(337, 222 + 30 * j, 284, 29, v, 15, N, True, True)
            for j in range(3):
                x = 24 + 306 * j
                box(x, 344, 298, 121, W)
                item(j, x + 5, 354, 153, 100)
                photo(j + 2, x + 160, 353, 134, 103, "contain")
        else:
            photo(0, 280, 124, 400, 348, shape="roundRect")
            for j in range(4):
                x = 25 + 672 * (j // 2)
                y = 118 + j % 2 * 183
                box(248 if j < 2 else 681, y + 12, 15, 3, G if j >= 2 else B)
                item(j, x, y, 238, 65)
                photo(j + 1, x, y + 68, 238, 100, "contain")
    elif k in ("proof", "finance"):
        step = 916 / n
        for j, (value, label) in enumerate(items):
            x = 22 + j * step
            text(x, 115, step - 8, 53, value, 33, B, True, True)
            text(x, 170, step - 8, 35, label, 15, N, True, True)
            box(x + 12, 207, step - 32, 2, G)
        step = 916 / m
        for j in range(m):
            photo(j, 24 + step * j, 228, step - 9, 201, "contain")
            text(24 + step * j, 434, step - 9, 35, d["labels"][j], 14, N, True, True)
    elif k in ("team", "experts"):
        if k == "team":
            photo(0, 22, 125, 175, 246)
            text(210, 127, 195, 40, items[0][0], 20)
            text(210, 175, 193, 189, items[0][1], 13, D, False, False, 10)
            text(26, 381, 380, 87, d["lead"], 15, N, True, False, 3)
            for j in range(6):
                x = 419 + j % 2 * 262
                y = 121 + j // 2 * 121
                box(x, y, 254, 111, W)
                photo(j + 1, x + 4, y + 9, 89, 89, shape="ellipse")
                text(x + 99, y + 4, 152, 33, items[j + 1][0], 16)
                text(x + 99, y + 37, 150, 68, items[j + 1][1], 12, D, False, False, 4)
        else:
            step = 917 / n
            for j, (name, desc) in enumerate(items):
                x = 23 + j * step
                box(x, 123, step - 7, 290, W)
                photo(j, x + 6, 138, step - 19, step - 19, shape="ellipse")
                text(x, 260, step - 7, 35, name, 14, B, True, True)
                text(x + 6, 300, step - 19, 101, desc, 12, D, False, True, 6)
            strip(d["flow"], 433)
    elif k == "company":
        photo(0, 22, 120, 443, 348, "contain")
        table(d["table"], 480, 124, 452, 165)
        table(d["owners"], 480, 306, 452, 161)
    elif k in ("case", "management", "delivery", "business", "support", "gallery"):
        top = 123
        if d.get("flow"):
            strip(d["flow"], 119)
            top = 167
        if k == "case":
            photo(0, 567, top, 368, 471 - top)
            for j, (t, v) in enumerate(items):
                row = j // 3
                w = 531 / (3 if not row else 2)
                x = 25 + (j if not row else j - 3) * w
                y = top + row * 174
                text(x, y, w - 7, 29, t, 14, B)
                photo(j + 1, x, y + 31, w - 9, 132)
        elif k in ("management", "support", "gallery"):
            photo(
                0, 24, top, 483, 470 - top, "contain" if k == "management" else "fill"
            )
            step = (476 - top) / n
            for j, (t, v) in enumerate(items):
                y = top + j * step
                text(526, y, 404, 28, t, 15, B)
                photo(
                    j + 1,
                    526,
                    y + 29,
                    406,
                    step - 36,
                    "contain" if k == "management" else "fill",
                )
        else:
            step = 915 / n
            for j in range(n):
                x = 25 + j * step
                photo(
                    j,
                    x,
                    top,
                    step - 12,
                    198 if n == 2 else 169,
                    "contain" if n == 2 else "fill",
                )
                item(
                    j,
                    x,
                    top + (205 if n == 2 else 178),
                    step - 16,
                    94 if n == 2 else 112,
                )
    else:
        raise ValueError("未知版式 " + k)


def build(src, out):
    global s, brand, num, total, base, imgs, items, used
    plan = json.loads(src.read_text(encoding="utf-8-sig"))
    base = src.parent
    brand = plan.get("brand", "")
    from pptx.oxml import parse_xml

    deck = Presentation()
    deck.slide_width, deck.slide_height = Pt(960), Pt(540)
    cover = deck.slides.add_slide(deck.slide_layouts[6])
    canvas = parse_xml(MASTER.read_bytes())
    cover._element.cSld.insert(0, canvas.bg)
    for shape in list(canvas.spTree)[2:]:
        cover.shapes._spTree.insert_element_before(shape, "p:extLst")
    pages = plan["slides"]
    total = len(pages)
    if not pages:
        raise ValueError("缺少页面")
    for shape in deck.slides[0].shapes:
        if shape.top + shape.height > deck.slide_height:
            shape.height = deck.slide_height - shape.top
    if pages[0]["type"] != "cover":
        ref = deck.slides._sldIdLst[0]
        deck.part.drop_rel(ref.rId)
        deck.slides._sldIdLst.remove(ref)
    for num, d in enumerate(pages, 1):
        imgs = d.get("images", [])
        items = d.get("items", [])
        used = set()
        if not imgs and not d.get("allow_no_image"):
            raise ValueError(f"第{num}页缺图")
        if d["type"] == "cover" and num != 1:
            raise ValueError("封面只能位于第一页")
        s = (
            deck.slides[0]
            if num == 1 and d["type"] == "cover"
            else deck.slides.add_slide(deck.slide_layouts[6])
        )
        s.notes_slide.notes_text_frame.text = d.get("note", "")
        try:
            render(d)
        except IndexError as err:
            raise ValueError(f"第{num}页图片或字段不足") from err
        if len(used) != len(imgs):
            raise ValueError(f"第{num}页多余图片，请拆页")
    deck.save(out)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("plan", type=Path)
    cli.add_argument("output", type=Path, nargs="?")
    args = cli.parse_args()
    build(args.plan, args.output or args.plan.with_suffix(".pptx"))
