# CLAUDE.md – SugiGames

Static portal, no build step: `index.html`, `style.css`, `icons/`. To add a game, copy its 192px icon into `icons/` and add a card to the matching shelf in `index.html` (and the README list).

## Workflow
- Work on a branch, open a PR, and merge it yourself (squash) once checks pass. Don't wait for approval.

## Land pictures
Each shelf opens with its land from the trailer (`lands/<shelf>.webp`, 2000x900, and `lands/<shelf>-tall.webp`, 900x900, for phones); the header uses `hero`. They are rendered by `trailer/stills.js` (cameras in `SHOTS`), then saved as webp; phone pictures without a shot of their own (little, school, puzzles) are cropped from the middle of the wide one. In `style.css` each shelf fades from the colour the one above ended in (`--from`) to the next one's (`--to`): keep that chain when adding or moving a shelf.

## Video demos
Optional short silent clips live in `videos/` (`<name>.mp4` 576x720 H.264, no audio, plus `<name>-poster.jpg`). To give a card a "▶ Watch" button, use the title-link card pattern (`div.card` + `a.card-link` in the h3) and add `<p class="card-actions"><button type="button" class="watch-btn" data-video="videos/<name>.mp4" data-poster="videos/<name>-poster.jpg" data-cta="Play it">▶&#xFE0E; Watch</button></p>`. `video.js` opens it in a dialog and loads the video only then.

## Trailer intro
`videos/trailer-portrait.mp4` (720x1280) and `videos/trailer-landscape.mp4` (1280x720), both with music, play full screen on a visitor's first visit, in place of the splash (`intro.js` picks one by screen shape; remembered in localStorage, skipped for reduced motion and Save-Data). Skip appears after 3 s; "▶ Trailer" in the header replays it with sound.

The trailer is generated from code in `trailer/` (Three.js flight over a world shaped like the 杉 logo, plus the score); see `trailer/README.md`. To add a game, add one line to its land in `trailer/plan.json` and run `python3 trailer/build.py`: it renders only that land and reuses the rest of the current videos. Then bump the number in `KEY` in `intro.js` so everyone sees the new one once, and commit both videos with `trailer/build.json`.
