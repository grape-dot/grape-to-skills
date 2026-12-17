import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit import audit
from build import build
from PIL import Image
from pptx import Presentation

with tempfile.TemporaryDirectory() as temp:
    root = Path(temp)
    for i, size in enumerate([(400, 200), (200, 400), (300, 300), (200, 300)]):
        Image.new("RGB", size, ("green", "orange", "blue", "red")[i]).save(
            root / f"{i}.png"
        )

    def test(pages):
        f = root / "test.json"
        out = root / "test.pptx"
        f.write_text(json.dumps({"slides": pages}), encoding="utf8")
        build(f, out)
        audit(f, out)
        return Presentation(out)

    def page(n, k="auto"):
        return {
            "type": k,
            "images": [f"{j}.png" for j in range(n)],
            "title": "城市生态调查",
            "items": [["观察点", "保留现场照片。"]] * 3,
        }

    p = test([page(1, "cover"), page(1), page(3), page(4), page(1, "end")])
    a = page(1)
    a["images"] = [{"file": "1.png", "focus": [0.5, 1]}]
    q = test([a])
    pic = next(x for x in q.slides[0].shapes if x.name.startswith("换图"))
    assert pic.crop_top > 0 and not pic.crop_bottom
    a["images"][0]["fit"] = "contain"
    pic = next(x for x in test([a]).slides[0].shapes if x.name.startswith("换图"))
    assert not pic.crop_top and not pic.crop_bottom
    for bad in [page(0), dict(page(1), title="过长" * 200)]:
        try:
            test([bad])
        except ValueError:
            pass
        else:
            raise AssertionError("invalid plan accepted")
    test([dict(page(0), allow_no_image=True)])

    photos = [a for a in p.slides[2].shapes if a.name.startswith("换图")]
    assert photos[0].width < photos[1].width < photos[2].width
    assert "alphaModFix" in photos[0]._element.xml
    twin = page(2, "twin")
    twin["items"].append(["监测点", "以实测为准"])
    twin["anchors"] = [[0.1, 0.2], [0.2, 0.8], [0.9, 0.2], [0.9, 0.8]]
    slides = test([twin, dict(page(3), depth=False)]).slides
    assert sum(a.name == "技术引线" for a in slides[0].shapes) == 4
    assert len({a.width for a in slides[1].shapes if a.name.startswith("换图")}) == 1
    assert all(a.rotation == 0 for s in slides for a in s.shapes if a.has_text_frame)
