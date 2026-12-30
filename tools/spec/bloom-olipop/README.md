Bloom Pop spec, modeled on Olipop's city billboard takeovers. Live at work/bloom-spec and in the PDF Home links to; build.py makes both, deck.js prints the PDF.

- Current set (v7, "the pool"): Bloom turns a round hotel pool into a giant Shirley Temple. Lines: Shirley You Jest, Plus One, Three's Company. Art in pool/final; pool/images.py makes the WebP, then build.py and deck.js.
  - Real Pexels photos, recoloured: 4784478 round pool from above, 7294660 ripples, 26976846 swimmer, 14024791 hotel pool at eye level, 1426718 water behind the cans (free to use and edit, https://www.pexels.com/license/). The two pool shots are different hotels, graded to match.
  - Cherries, straw and cans are 3D; towels are drawn on. Scenes in pool/scenes, run from /tmp/w: p1 st, w2, p2, p3, p4 (above); e1-e3 (eye level); w2n, p5 (Plus One); w3, w4, t1, t2, chfix (cans in water); bb (billboard, bus stop); ty.js sets the type; fin.py exports.
  - Billboard and bus stop photos are 3dd25591083c56cd and 002b54a615993dca, credited below and on the page.
- Previous set (v6, live until v7 is approved): Shirley You Jest, Plus One, Three's Company. Built by art.py, comp.py, sheet.py from renders f1-f3. "Soda With Standards" was turned down.
- Turned down (v5): the roommate deck and its headlines (Kids' Menu Adult Money, Not for Roommates, Fine Two, 4 Whole Grams, No Seeds). It lives in art2.py, posts.py, deck.py, all.sh and renders f4-f9.
- scenes/: lib.py + r1-r9.py are the Blender (bpy 5.3) product shots (r9 is the fridge, add "gap" for the missing can), tex.py unwraps Bloom's own can photos, art2.py lays out each ad, comp.py puts ads in the street photos, posts.py makes the Instagram posts, deck.py makes the 12 slides and PDF, all.sh runs them in order. Paths point at /tmp/w (s/, tex/, r/, o/, oi/); copy src/ and renders/ there to rerun. src/*.webp were PNGs in tex/. The sticky note uses Covered By Your Grace (@fontsource).
- No AI images. Olipop's photos are reference only and are not in this repo.
- Street photos are CC BY 2.0 and edited; credit is required if published:
  - 68761aa68bcec000.jpg "billboard", Thure Johnson, https://www.flickr.com/photos/thure/1583199329
  - 3dd25591083c56cd.jpg "Life Really Is This", John (willow-monk), https://www.flickr.com/photos/willow-monk/207686572
  - 002b54a615993dca.jpg "La Vida de Pi", Nacho (gonmi), https://www.flickr.com/photos/gonmi/8937823882
  - 11859628261c6264.jpg "Billboards", Nacho (gonmi), https://www.flickr.com/photos/gonmi/6568231119
