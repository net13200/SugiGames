# The trailer

One unbroken 3D flight over seven islands that turn out, from above, to be the seven brush strokes of the 杉 logo. Everything is generated from code, in six parts that are rendered separately and join without a visible cut.

## Adding a game
1. Add one line to its land in `plan.json`: `[clip in videos/, start second, name, icon in icons/, tagline]`. Taglines are six words at most; `|` marks a preferred line break.
2. `python3 build.py --preview` renders just that land at half size into `.work/preview/`. Look at it.
3. `python3 build.py` renders that land in full, rebuilds the score to the new length, joins everything and replaces both videos.
4. Bump the number in `KEY` in `intro.js`.

Nothing else moves by hand: stops spread along the island, gates find a gap between them, and trees and props in the way step aside. Removing, replacing or reordering apps works the same way. A land holds up to about 6 apps (Distant shores: 4).

`python3 build.py status` shows what would be rendered. `--only LAND` picks parts by hand, `--all` renders everything, `--out DIR` writes the videos somewhere else first. A build that was interrupted carries on where it stopped.

## How the parts stay continuous
- `clock.js` (and `clock.py`, the same in Python) keeps a *story clock*. All scenery, light, weather and camera work outside the app stops is written in story time, which never changes. A land with more apps runs longer in real time, and the story clock slows down inside it.
- The parts meet high above the clouds between islands (`STORY.cuts`). There the camera is always on the same fixed route, screens are put away, and anything that depends on a land's app list is hidden, so the other parts' frames are the same whatever that land holds.
- Each part starts with a key frame, so `build.py` cuts the unchanged parts out of the current videos and joins them again without re-encoding. After joining, it measures every join.
- `build.json` records what each part was made from. Commit it with the videos.

## Files
- `plan.json`: the lands, their apps and taglines.
- `lands/*.js`: one file per island: its scenery, trees, grass colours, kind of road (`sand`, `lane`, `slabs`, `cobbles` or `gravel`, drawn in `ROADF` in `engine.js`) and usual stops (metres along the island). Changing one re-renders that land only; neighbours may still show its old scenery in the distance, so use `--all` after a big change.
- `engine.js`: terrain, camera flight, light, time of day, creatures, titles, final reveal. `world.js`: trees, rock, castle, school, torii, pagoda, lighthouse, boats and balloons, with their materials (masonry, slates, planks, worn paint; leaves are painted once into an atlas and used as cut-out cards). `props.js`: toys, letters and party things. `creatures.js`: the whales, the dragon and the cranes. `traveller.js`: the person walking the road, with one outfit per land in `OUTFITS`. Changing these marks every part as changed; if the change does not affect the existing pictures, `python3 build.py accept`.
- `music.py`: the original score and sound effects, played with the FluidR3 GM orchestral samples (MIT licence). An extra app plays one more bar of its land's tune.
- `render.js`: renders a range of frames.

To look at single frames: `python3 build.py prep`, serve `.work` with `python3 -m http.server`, and call `await window.frame(n)` in the page (`?o=p` portrait, `?o=l` landscape).
- `stills.js`: the portal's land pictures. Run it from the WORK folder of `build.py` (it needs the same fonts, clips and node_modules): `node stills.js out [name ...]`.
