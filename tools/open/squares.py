"""Square crops for the work page's grid and the small copies in Home's circle. Run from anywhere: python3 tools/open/squares.py
The Fitness 19 report card and the research picture are drawn by tiles/make.js.
Each line: new name, picture in images/, left edge and top edge (0 to 1 of the free room), width of the crop (1 = as wide as it can be)."""
import pathlib
from PIL import Image
I = pathlib.Path(__file__).resolve().parent.parent.parent / "images"
S = [("jc1", "case-jc-3", .5, 1, 1), ("jc2", "case-jc-2", .5, .6, 1), ("jc3", "case-jc-6", .5, .5, 1), ("f191", "tile-f19-desk", .5, .5, 1),
     ("tm1", "case-tmu-4", .6, .5, 1), ("tm2", "case-tmu-1", .5, .5, 1), ("tm3", "case-tmu-2", .6, .5, 1),
     ("ml1", "tile-ml-buddy-still", .5, .5, 1), ("ml2", "case-paid-redday", .5, 0, 1), ("ml3", "case-paid-blackfriday", .5, 0, 1),
     ("sc1", "sc8-post1", .5, .3, .84), ("sc2", "sc8-post2", .5, .423, .84), ("sc3", "sc8-post3", .5, .423, .84),
     ("bl1", "bloom-pool", .5, .25, 1), ("bl2", "bloom-cherry", .5, .5, 1), ("bl3", "bloom-plus", .5, .25, 1),
     ("fn1", "fn2-three", .5, .5, 1), ("fn2", "fn2-set", .5, .6, 1), ("fn3", "fn2-label", .5, .7, 1),
     ("em1", "case-email-welcome", .5, 0, 1), ("em2", "case-email-drop", .5, .5, 1)]
for name, src, x, y, k in S:
    i = Image.open(I / f"{src}.webp").convert("RGB"); w, h = i.size; s = round(min(w, h) * k); l, t = round((w - s) * x), round((h - s) * y)
    i.crop((l, t, l + s, t + s)).resize((720, 720), Image.LANCZOS).save(I / f"sq-{name}.webp", quality=78, method=6)
i = Image.open(I / "spec-wide-stillwater.webp").convert("RGB").crop((664, 182, 1614, 716))   # one slide of the deck, whole, on its own blue
b = Image.new("RGB", (950, 950), i.getpixel((20, 20))); b.paste(i, (0, 208)); b.resize((720, 720), Image.LANCZOS).save(I / "sq-sw1.webp", quality=80, method=6)
print(len(S) + 1, "squares")
