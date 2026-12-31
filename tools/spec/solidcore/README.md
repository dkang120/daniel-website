# [solidcore] spec: Has class

"Your core has class at 6:15." The muscle has the class; white brackets hold that muscle. Report behind it: brand study of Dec 30, 2026 (Claude Doc, private).

Every photo is real and free to use (Unsplash License, Pexels License). No AI images.

| Used for | Photographer | Photo |
|---|---|---|
| Plank: billboard, shoulders post | Roxana Popovici | https://unsplash.com/photos/woman-doing-pilates-on-a-reformer-machine-Zp4APUiwEsM |
| Legs: station screen, closing picture, Home tile | same shoot | https://unsplash.com/photos/woman-does-pilates-on-a-machine-in-a-studio-5JQxj-zc5ng |
| Hamstrings post | same shoot | https://unsplash.com/photos/woman-does-pilates-exercise-on-a-reformer-machine-aY5uOJ2o96g |
| Arms, subway posters | same shoot | https://unsplash.com/photos/woman-doing-pilates-workout-on-a-reformer-machine-hiHBILFNah4 |
| Back post | Scott Webb | https://unsplash.com/photos/5IsdIqwwNP4 |
| Rooftop | Sam | https://unsplash.com/photos/billboard-on-top-of-a-building-against-blue-sky-C3jmPfWIUEw |
| Station | jotapixels | https://www.pexels.com/photo/36828302/ |
| Subway | domenik-drz | https://www.pexels.com/photo/10573965/ |

## What was changed in the photos
The studio was cream and daylit. `relight.py` takes it down to near-black with brand blue strip lights, turns the machine black and steel, the top blue and the shorts and sock black. Body shapes and poses are untouched. The machine is a Pilates reformer standing in for solidcore's own.

## The system
- Near-black, one light, #036CFF only in the time, the top and the strip lights. One solid blue surface per scene at most.
- Headline: Bebas Neue caps, tight. solidcore's own font is a licensed condensed Nimbus Sans; Bebas is the closest free match. Time in blue on its own line.
- Brackets keep the logo's proportions: 7 high, stroke 1, arm 2.  They hold only the named muscle; everything outside them is dimmed.
- Logo is solidcore's own file (`logo.svg`). Every ad carries it with "50 minutes. Full body strength training.", their wording, so nobody needs to know the brand.
- Class times are examples inside their published 5:15 AM to 9:30 PM.

## Rebuild
The scripts use working folders under /tmp: photos in /tmp/rf (`B_<id>.jpg`, 3600px wide) and /tmp/w, art in /tmp/a. Order: `masks.py`, `relight.py plank|lunge|strap|kneel`, `grade-back.py`, `render-art.js`, `mask-man.py`, `scenes.py`, `render-phones.js`, `export.py`.
Older campaigns are in git history (8f5b56a and before).

## Touch-ups on the exported files (Dec 31, 2026)
Two small fixes were made straight on the WebP files in `images/`, after export. Run them again only after a fresh export, and raise the `?v=` on those four files in `work/solidcore/index.html` when a file changes.
- `soften-end.py`: the lit box behind the brackets on the closing picture (`sc8-end`, `sc8-end-tall`) now fades in from the dimmed area. It used to start on a hard line.
- `unname-station.py`: paints the station name out of the dark band on the subway scene (`sc8-subway`, `sc8-subway-tall`). solidcore has no studio in that city.
