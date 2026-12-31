# ModelLab ads, redesigned

Two 4:5 Meta ads for the paid social page. They have not run. The originals and their results stay as they were.

- Same room, plinth, wall and footer in both, so only the message changes.
- No fake notifications or buttons: https://transparency.meta.com/policies/ad-standards/deceptive-content/non-existent-functionality/
- The market line is down 10% from its high, not "today". A 10% drop in one day is rare; a 10% fall in a year is not.
- 3D is code (Blender's `bpy`), no AI images. Type: EB Garamond, Instrument Sans, IBM Plex Mono.

Rebuild: copy these files to /tmp/w, install `bpy` with pip and the three @fontsource packages in /tmp/w/f, make is700.ttf from Instrument Sans 700, then `node tex.js`, `python3 sc.py dip|bf 6b100c 100 96 /tmp/w/r/<dip|bf>_f.png`, `node ov.js _f`.
