import json
import sys
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Pt

src = Path(sys.argv[1])
data = json.loads(src.read_text(encoding="utf-8-sig"))
deck = Presentation()
u = lambda x: Pt(x * 0.75)
deck.slide_width, deck.slide_height = u(1280), u(720)
navy, blue, gold, white = "0C2350", "006BE5", "D7A447", "FFFFFF"
rgb = RGBColor.from_string


def box(x, y, w, h, c):
    b = s.shapes.add_shape(1, u(x), u(y), u(w), u(h))
    b.fill.solid()
    b.fill.fore_color.rgb = rgb(c)
    b.line.fill.background()
    b.shadow.inherit = False


def label(x, y, w, h, t, size, c=navy, bold=True):
    f = s.shapes.add_textbox(u(x), u(y), u(w), u(h)).text_frame
    f.margin_left = f.margin_right = f.margin_top = f.margin_bottom = 0
    f.word_wrap = True
    f.auto_size = None
    r = f.paragraphs[0].add_run()
    r.text = t
    r.font.name = "Microsoft YaHei"
    r.font.size = u(size)
    r.font.bold = bold
    r.font.color.rgb = rgb(c)
    ea = OxmlElement("a:ea")
    ea.set("typeface", "Microsoft YaHei")
    r._r.get_or_add_rPr().append(ea)


def photo(i, x, y, w, h):
    path = src.parent / pics[i]
    with Image.open(path) as im:
        a, b = im.size
    scale = min(w / a, h / b)
    a, b = a * scale, b * scale
    s.shapes.add_picture(str(path), u(x + (w - a) / 2), u(y + (h - b) / 2), u(a), u(b))


if not data["slides"]:
    raise ValueError("缺少页面")
for n, d in enumerate(data["slides"], 1):
    k = d["type"]
    pics = d.get("images", [])
    count = {"cover": 1, "end": 1, "split": 1, "focus": 1, "three": 3, "steps": 3}[k]
    if len(pics) != count or len(set(pics)) != count:
        raise ValueError(f"第{n}页需要{count}张不同的配图")
    s = deck.slides.add_slide(deck.slide_layouts[6])
    s.notes_slide.notes_text_frame.text = d.get("note", "")
    box(0, 0, 1280, 720, "F5FAFF")
    if k in ("cover", "end"):
        photo(0, 0, 0, 1280, 720)
        box(0, 162, 586, 340, white)
        box(48, 207, 76, 5, gold)
        label(48, 235, 520, 160, d["title"], 56, blue if k == "end" else navy)
        label(48, 410, 515, 80, d["subtitle"], 25, blue)
        continue
    if len(d["items"]) != 3:
        raise ValueError(f"第{n}页需三项")
    box(37, 21, 6, 24, blue)
    label(55, 17, 220, 34, d["section"], 21)
    box(275, 33, 785, 1, "B9CDE0")
    label(1080, 17, 190, 34, data.get("brand", ""), 20, blue)
    label(36, 68, 1210, 72, d["title"], 42)
    for i, (title, body) in enumerate(d["items"]):
        if count == 1:
            x = 610 if k == "split" else 42
            y = 166 + i * 155
            if not i:
                photo(0, 36 if k == "split" else 710, 150, 535, 480)
            w = 625
        else:
            x, w = 36 + 409 * i, 390
            y = 167 + (2 - i) * 38 if k == "steps" else 165
            photo(i, x, y + 50, w, 228)
            box(x, y + 282, w, 3, blue)
        label(x, y, 58, 44, f"{i + 1:02}", 30, gold)
        label(x + 60, y, w - 60, 46, title, 26, blue)
        label(x, y + (53 if count == 1 else 300), w, 100, body, 20, navy, False)
    box(0, 657, 1280, 63, navy)
    label(38, 672, 1110, 42, d["summary"], 22, white)
    label(1170, 677, 106, 32, f"{n:02}/{len(data['slides']):02}", 17, white)
deck.save(sys.argv[2])
