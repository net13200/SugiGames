# The trailer

One unbroken 3D flight over seven islands that turn out, from above, to be the seven brush strokes of the 杉 logo. Everything is generated from code.

- `plan.json`: the lands, the apps in each, and their taglines (six words at most; `|` marks a preferred line break). Each app is `[clip in videos/, start second, name, icon in icons/, tagline]`. Times are in bars of 2 seconds.
- `world.js`: terrain, camera flight, light, time of day, titles, final reveal. `props.js`: the low-poly landmarks and creatures.
- `music.py`: the original score and sound effects, played with the FluidR3 GM orchestral samples (MIT licence).
- `build.sh`: renders both videos. `./build.sh prep` just prepares `.work/`.

## Adding a game
Add it to its land in `plan.json`, shift every later `titleBar`, `hit` and `end` by one bar, and add its position (metres along the island) to that land's `st` list in `LD` in `world.js`. The camera waypoints (`way(...)`, `put2(...)`), the light's path, the sky keyframes (`TOD`) and the bar tables in `music.py` (`H`, `M`, `land`, `sweeps`) are also in bars, so shift those too, with the crossings (whale, dragon, birds, lanterns), every other `b` comparison after the new stop, and the few times in seconds (die, torii). Then look at stills around the new stop and at every later scene before the full render. Replacing an app or changing a tagline needs only `plan.json`.
