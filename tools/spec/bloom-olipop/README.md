Bloom Pop spec, modeled on Olipop's city billboard takeovers. Not on the site yet; preview only.

- Headlines: Kids' Menu Adult Money, Not for Roommates, Fine Two, 4 Whole Grams, No Seeds. "Soda With Standards" was turned down (corny, reads as AI).
- scenes/: lib.py + r1-r9.py are the Blender (bpy 5.3) product shots (r9 is the fridge, add "gap" for the missing can), tex.py unwraps Bloom's own can photos, art2.py lays out each ad, comp.py puts ads in the street photos, posts.py makes the Instagram posts, deck.py makes the 12 slides and PDF, all.sh runs them in order. Paths point at /tmp/w (s/, tex/, r/, o/, oi/); copy src/ and renders/ there to rerun. src/*.webp were PNGs in tex/. The sticky note uses Covered By Your Grace (@fontsource).
- No AI images. Olipop's photos are reference only and are not in this repo.
- Street photos are CC BY 2.0 and edited; credit is required if published:
  - 68761aa68bcec000.jpg "billboard", Thure Johnson, https://www.flickr.com/photos/thure/1583199329
  - 3dd25591083c56cd.jpg "Life Really Is This", John (willow-monk), https://www.flickr.com/photos/willow-monk/207686572
  - 002b54a615993dca.jpg "La Vida de Pi", Nacho (gonmi), https://www.flickr.com/photos/gonmi/8937823882
  - 11859628261c6264.jpg "Billboards", Nacho (gonmi), https://www.flickr.com/photos/gonmi/6568231119
