#!/usr/bin/env bash
# Rebuilds videos/trailer-portrait.mp4 and videos/trailer-landscape.mp4 from code. About 25 minutes on 4 cores.
# Needs: node with playwright + chromium, ffmpeg, python3 with numpy scipy mido, fluidsynth and fluid-soundfont-gm.
# "./build.sh prep" only gathers fonts, three.js and gameplay frames; then `python3 -m http.server 8800` in .work shows the scene.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(dirname "$HERE"); WORK=${WORK:-$HERE/.work}; export PORT=${PORT:-8800}
mkdir -p "$WORK"; cp "$HERE"/*.{js,py,json,html} "$WORK"/; cd "$WORK"; ln -sfn "$REPO/icons" icons
[ -d node_modules/three ] || npm i --no-save --silent --prefix . three@0.170
font() { [ -s "$1" ] || curl -sf -o "$1" "$(curl -sf -A 'Mozilla/4.0' "https://fonts.googleapis.com/css2?family=$2" | grep -o 'https://[^)]*' | head -1)"; }
font baloo1.ttf 'Baloo+2:wght@600'; font baloo2.ttf 'Baloo+2:wght@800'; font hebrew.ttf 'Noto+Sans+Hebrew:wght@800'
python3 - "$REPO" <<'PY'
import json, os, subprocess, sys
for land in json.load(open('plan.json'))['lands']:
    for clip, start, *_ in land['apps']:
        d = f'clips/{clip}'; os.makedirs(d, exist_ok=True)
        # the katantanim clip has a grey margin baked in; use only its picture
        crop = 'crop=432:540:0:0,' if clip == 'katantanim' else ''
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(start), '-i', f'{sys.argv[1]}/videos/{clip}.mp4', '-vf', f'fps=30,{crop}scale=576:720:flags=lanczos', '-frames:v', '96', '-q:v', '3', d + '/%03d.jpg'], check=True)
PY
[ "${1:-}" = prep ] && exit
python3 music.py
python3 -m http.server "$PORT" >/dev/null 2>&1 & SRV=$!; trap 'kill $SRV' EXIT; sleep 1
pids=(); for o in p l; do node render.js $o 0 1102 $o-0.mp4 & pids+=($!); node render.js $o 1102 99999 $o-1.mp4 & pids+=($!); done; for p in "${pids[@]}"; do wait "$p"; done
for o in p l; do
  printf "file '%s'\n" $o-0.mp4 $o-1.mp4 > $o.txt; [ $o = p ] && name=portrait || name=landscape
  ffmpeg -loglevel error -y -f concat -safe 0 -i $o.txt -i score.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 27 -maxrate 2200k -bufsize 4400k -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart "$REPO/videos/trailer-$name.mp4"
done
