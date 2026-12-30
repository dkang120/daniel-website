# [solidcore]: You go here

**Idea.** The brackets finish the sentence. YOU GO, then two brackets around the exact place: a spine, ten toes, two locked hands, the stairs, the door. HERE is never written, because the picture is the word.

## Art direction
- One shoot: one woman, one studio, one side light (cottonbro studio on Pexels). No other people in the campaign.
- One colour: the grey studio paper is recoloured to #036CFF and keeps its own light and shadows. Black kit, natural skin, white type.
- One line, one size, one position on every poster. Only the brackets move.
- Brackets are characters in the line, at the size of the type. In the street they take the size of the thing they hold.
- Three elements at most: line, brackets, logo. No tagline.
- A piece stays only if the brackets point at something exact. If the photo could be swapped, cut it.

## Photos (all real)
| file | used in | by | page |
|---|---|---|---|
| 6800692 | Opening, desktop | cottonbro studio | https://www.pexels.com/photo/6800692/ |
| 6800694 | Opening, phone | cottonbro studio | https://www.pexels.com/photo/6800694/ |
| 6800668 | Toes | cottonbro studio | https://www.pexels.com/photo/6800668/ |
| 6800674 | Locked hands | cottonbro studio | https://www.pexels.com/photo/6800674/ |
| 6800696 | Ribs | cottonbro studio | https://www.pexels.com/photo/6800696/ |
| stairs | Station | Lianhao Qu | https://unsplash.com/photos/white-and-brown-escalator-in-a-building-NggpN3IYCrA |
| door | Studio front | iridial | https://unsplash.com/photos/a-blue-building-with-a-black-door-and-a-white-fire-hydrant-MnfZtdTOKVM |

The wordmark is set in a matching font, not the official file.

## Rebuild, from the repo root
Save the shoot at 3200px wide and the two places at 3000px wide. Needs opencv, rembg, pymatting, Pillow, Playwright.
1. `python3 tools/spec/solidcore/grade.py <shoot> <graded> 6800692 6800694 6800668 6800674 6800696` (one photo at a time if memory is short)
2. `node tools/spec/solidcore/render.js <graded> <out>`
3. `python3 tools/spec/solidcore/scenes.py <places> <out>`
4. `python3 tools/spec/solidcore/export.py <graded> <out>`, then `python3 tools/bust.py`
