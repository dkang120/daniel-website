"""Links each result on the résumé to its case page. Run after every new export from the Google Doc:
    python3 tools/resume_links.py export.pdf assets/Daniel-Kang-Resume.pdf
Then raise the ?v= number of CV in tools/open/build.py and run that. Needs: pip install pymupdf
The words don't change. Linked words turn the navy the résumé already uses for its links."""
import sys
import pymupdf

SITE = "https://hidanielkang.com/work/{}/?utm_source=resume"
LINKS = [
    ("0 to 1,000+ members in nine months", "tmu-business-network"),
    ("35 memberships in December 2026", "fitness-19"),
    ("155K+ in 90 days", "jc-in-me"),
    ("3.2% click-through rate", "paid-social"),
    ("166 TikToks and Reels", "video-research"),
    ("13-week Klaviyo email series", "email"),
]

src, out = sys.argv[1:3]
doc = pymupdf.open(src)
page = doc[0]
if any("utm_source=resume" in l.get("uri", "") for l in page.get_links()):
    sys.exit("already linked: start from a fresh export")
text = page.get_text()

navy = next(s["color"] for b in page.get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"] if "modellab.hidanielkang.com" in s["text"])
rgb = " ".join(f"{(navy >> k & 255) / 255:.4f}" for k in (16, 8, 0))

# Screen blend: black letters turn navy, white paper stays white, the text underneath is untouched.
page.wrap_contents()
gs = doc.get_new_xref()
doc.update_object(gs, "<</Type/ExtGState/BM/Screen>>")
kind, res = doc.xref_get_key(page.xref, "Resources")
owner, pre = (int(res.split()[0]), "") if kind == "xref" else (page.xref, "Resources/")
kind, ext = doc.xref_get_key(owner, pre + "ExtGState")
if kind == "xref": owner, pre = int(ext.split()[0]), ""
else: pre += "ExtGState/"
doc.xref_set_key(owner, pre + "GSlink", f"{gs} 0 R")

ops = ["q /GSlink gs", rgb + " rg"]
for words, slug in LINKS:
    hit = page.search_for(words)
    assert len(hit) == 1, f"{words!r} found {len(hit)} times: update LINKS to match the résumé"
    r = hit[0]
    page.insert_link({"kind": pymupdf.LINK_URI, "from": r, "uri": SITE.format(slug)})
    ops.append(f"{r.x0:.2f} {page.rect.height - r.y1:.2f} {r.width:.2f} {r.height:.2f} re f")
ops.append("Q")
new = doc.get_new_xref()
doc.update_object(new, "<<>>")
doc.update_stream(new, "\n".join(ops).encode())
refs = [*page.get_contents(), new]
doc.xref_set_key(page.xref, "Contents", "[" + " ".join(f"{x} 0 R" for x in refs) + "]")
doc.save(out, garbage=3, deflate=True)

check = pymupdf.open(out)[0]
assert check.get_text() == text, "text changed"
print("linked", len(LINKS), "results")
