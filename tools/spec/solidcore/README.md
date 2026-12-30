# [solidcore] spec: You go here

Every photo is real and free to use under the Unsplash License (https://unsplash.com/license). Two tops were recoloured to brand blue. The reformer studio was relit blue and the shorts made black. The subway seats were recoloured to brand blue and the rest of the car is nearly black and white.

| Name | Used for | Photographer | Photo |
|---|---|---|---|
| arms | Opening | Scott Goodwill | https://unsplash.com/photos/a-dancer-in-a-black-outfit-with-arms-outstretched-8yoSYu1TbRM |
| torso | Bus stop | Vanishing Point Images | https://unsplash.com/photos/fit-woman-in-sports-bra-and-shorts-on-black-background-JGtzv8T43ck |
| star | Poster | Roxana Popovici | https://unsplash.com/photos/woman-performs-pilates-on-a-reformer-machine-lKe5jm-Sypw |
| back | Poster | Sasun Bughdaryan | https://unsplash.com/photos/woman-with-muscular-back-holding-onto-a-bar-c-JMOtXYJak |
| bend | Poster | Jade Stephens | https://unsplash.com/photos/woman-bending-forward-in-sports-bra-N21356amsyw |
| back2 | Billboard artwork | Scott Webb | https://unsplash.com/photos/woman-wearing-black-sports-bra-facing-front-selective-focus-photography-5IsdIqwwNP4 |
| led | Billboard | Pawel Czerwinski | https://unsplash.com/photos/turned-off-signage-_9dSF0Hwitw |
| car | Subway | Chris Linnett | https://unsplash.com/photos/an-empty-subway-car-with-orange-seats-vFBx9xRMunM |
| stop | Bus stop | Patrick Robert Doyle | https://unsplash.com/photos/blank-billboard-at-night-bus-stop-csDVMvtsS50 |

To rebuild: save the photos as `<name>.jpg`, 3000px wide. Make body masks with rembg (isnet-general-use; u2net_human_seg for star) at 2000px wide, saved as `<name>-m.jpg` and `<name>-mask.png`. Then `prep.py` (cutouts, recolouring), `render.js` (posters.html and mat.html), `scenes.py` (billboard, subway, bus stop, opening), and save as WebP.

## The system
- Logo bottom left, STRONGER FOR IT bottom right, same size and margins on every poster. The opening and the bus stop poster have no headline, so they sign off with YOU GO HERE. The billboard carries only the headline and logo.
- Headline: Heros Condensed Bold, caps. Stacked, or one line inside brackets.
- Blue is #036CFF. Brackets are blue on light grounds and white on photos (the bus stop poster is blue on black).
- Skin is slightly desaturated, shadows lean blue. No one looks at the camera.
