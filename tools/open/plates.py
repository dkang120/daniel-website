"""Home pictures for the campaign rows and the closing billboard. Run once from the repo root; needs Pillow.
The billboard face is painted blank here; its words are real text set on top in the page (css .bb, js/open.js)."""
from PIL import Image, ImageDraw, ImageFilter
I = "images/"
def cut(src, out, y, q=80):
    i = Image.open(I + src).convert("RGB"); h = round(i.width * 860 / 1880); t = round((i.height - h) * y)
    i.crop((0, t, i.width, t + h)).resize((1880, 860), Image.LANCZOS).save(I + out, quality=q, method=6)
cut("sc8-station.webp", "open-solidcore.webp", .55); cut("bloom-eye.webp", "open-bloom.webp", .62, 66); cut("fn2-hero.webp", "open-fieldnote.webp", .5)
r = Image.open(I + "sc8-roof.webp").convert("RGB")
face = Image.new("L", r.size, 0); ImageDraw.Draw(face).polygon([(630, 522), (1694, 194), (1709, 848), (621, 1139)], fill=255)
r.paste((14, 24, 46), (0, 0), face.filter(ImageFilter.GaussianBlur(1)))
r.save(I + "board.webp", quality=80, method=6)
# phone: the part with the sign, and more sky above it
c = r.crop((585, 0, 1835, 1400)); up = 395
sky = c.crop((0, 0, 1250, 60)).resize((1250, 8)).resize((1250, up + 120), Image.BICUBIC).filter(ImageFilter.GaussianBlur(30))
p = Image.new("RGB", (1250, 1400 + up)); p.paste(sky, (0, 0))
fade = Image.new("L", (1250, 1400), 255); fade.paste(Image.linear_gradient("L").resize((1250, 120)), (0, 0)); p.paste(c, (0, up), fade)
top = Image.new("RGB", p.size, (6, 16, 38)); g = Image.new("L", p.size, 0); g.paste(Image.linear_gradient("L").rotate(180).resize((1250, 560)).point(lambda v: int(v * .8)), (0, 0)); p.paste(top, (0, 0), g)
p.save(I + "board-m.webp", quality=80, method=6)
