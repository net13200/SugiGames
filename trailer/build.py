#!/usr/bin/env python3
"""Builds the trailer in parts and joins them. Only the parts whose land, apps, clips or icons changed are rendered.

  python3 build.py status            what would be rendered, and how long the film is
  python3 build.py                   render the changed parts, rebuild the score, join, replace videos/trailer-*.mp4
  python3 build.py --preview         the same at half size, only the changed parts, into .work/preview/ (nothing is replaced)
  python3 build.py --only school     render this part even if nothing changed (or skip others that did)
  python3 build.py --all             render everything
  python3 build.py --out DIR         write the finished videos to DIR and leave videos/ and build.json alone
  python3 build.py accept            keep the current pictures as they are after a change that does not matter
  python3 build.py prep              only gather fonts, three.js and clips; then serve .work to look at single frames

Needs node with playwright + chromium, ffmpeg, python3 with numpy scipy mido, fluidsynth and fluid-soundfont-gm.
"""
import argparse, functools, hashlib, http.server, json, os, re, shutil, subprocess, sys, threading, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import clock

HERE = Path(__file__).resolve().parent; REPO = HERE.parent; WORK = Path(os.environ.get('WORK', HERE / '.work'))
PLAN = json.loads((HERE / 'plan.json').read_text()); FPS = PLAN['fps']; COUNTS = clock.counts(PLAN)
NAMES = [l['key'] for l in PLAN['lands']] + ['finale']; RANGES = clock.sections(COUNTS)
SCENE = ['engine.js', 'props.js', 'clock.js', 'index.html', 'traveller.js', 'creatures.js', 'world.js']; SHAPES = {'p': 'portrait', 'l': 'landscape'}
X264 = ['-c:v', 'libx264', '-preset', 'slow', '-crf', '26', '-maxrate', '2600k', '-bufsize', '5200k', '-pix_fmt', 'yuv420p', '-x264-params', 'open-gop=0:keyint=150', '-video_track_timescale', '15360']
run = lambda *a, **k: subprocess.run([str(x) for x in a], check=True, **k)
sha = lambda *parts: hashlib.sha256(b'\0'.join(p.read_bytes() if isinstance(p, Path) else p.encode() for p in parts)).hexdigest()[:16]

def signatures():
    scene = sha(*[HERE / f for f in SCENE]); out = {}
    for l in PLAN['lands']:
        files = [REPO / 'videos' / f'{a[0]}.mp4' for a in l['apps']] + [REPO / 'icons' / f'{a[3]}.png' for a in l['apps']]
        out[l['key']] = sha(scene, HERE / 'lands' / f"{l['key']}.js", json.dumps(l, sort_keys=True), *files)
    out['finale'] = sha(scene); return out

def prep():
    (WORK / 'lands').mkdir(parents=True, exist_ok=True)
    for f in [*SCENE, 'plan.json', 'music.py', 'clock.py', 'render.js']: shutil.copy(HERE / f, WORK / f)
    for f in (HERE / 'lands').glob('*.js'): shutil.copy(f, WORK / 'lands' / f.name)
    if not (WORK / 'icons').exists(): (WORK / 'icons').symlink_to(REPO / 'icons')
    if not (WORK / 'node_modules/three').exists(): run('npm', 'i', '--no-save', '--silent', '--prefix', '.', 'three@0.170', cwd=WORK)
    for name, fam in (('baloo1', 'Baloo+2:wght@600'), ('baloo2', 'Baloo+2:wght@800'), ('hebrew', 'Noto+Sans+Hebrew:wght@800')):
        f = WORK / f'{name}.ttf'
        if not f.exists() or not f.stat().st_size:
            css = urllib.request.urlopen(urllib.request.Request(f'https://fonts.googleapis.com/css2?family={fam}', headers={'User-Agent': 'Mozilla/4.0'})).read().decode()
            f.write_bytes(urllib.request.urlopen(re.search(r'https://[^)]*', css)[0]).read())
    def clip(a):
        src = REPO / 'videos' / f'{a[0]}.mp4'; d = WORK / 'clips' / a[0]; key = sha(src, str(a[1]))
        if (d / 'key').exists() and (d / 'key').read_text() == key: return
        shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
        crop = 'crop=432:540:0:0,' if a[0] == 'katantanim' else ''  # that clip has a grey margin baked in
        run('ffmpeg', '-loglevel', 'error', '-y', '-ss', a[1], '-i', src, '-vf', f'fps=30,{crop}scale=576:720:flags=lanczos', '-frames:v', 96, '-q:v', 3, d / '%03d.jpg')
        n = len(list(d.glob('*.jpg'))); assert n == 96, f'{a[0]}: only {n} frames after second {a[1]}; start the clip earlier in plan.json'
        (d / 'key').write_text(key)
    list(ThreadPoolExecutor(4).map(clip, [a for l in PLAN['lands'] for a in l['apps']]))

def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(WORK))); threading.Thread(target=s.serve_forever, daemon=True).start(); return s.server_port

def frames(f): return int(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', str(f)]).decode().strip().strip(','))
def join(files, out, *extra):
    l = Path(f'{out}.txt'); l.write_text(''.join(f"file '{Path(f).resolve()}'\n" for f in files)); run('ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', 0, '-i', l, *extra, out); l.unlink()

def render(parts, sig, scale, jobs):
    """Every part is rendered in short pieces, so an interrupted build carries on where it stopped."""
    d = WORK / 'pieces'; d.mkdir(exist_ok=True); port = serve(); todo = []; made = {}
    for o in SHAPES:
        for p in parts:
            a, z = RANGES[NAMES.index(p)]; n = max(1, round((z - a) / 105)); made[o, p] = []
            for i in range(n):
                x, y = a + (z - a) * i // n, a + (z - a) * (i + 1) // n; f = d / f'{p}-{sig[p]}-{o}-{scale}-{x - a}-{y - a}.mp4'; made[o, p].append(f)
                if not f.exists(): todo.append((o, x, y, f))
    total = sum(y - x for _, x, y, _ in todo); done = 0; t0 = time.time(); lock = threading.Lock()
    def one(j):
        nonlocal done; o, x, y, f = j; tmp = f.with_suffix('.tmp.mp4')
        run('node', 'render.js', o, x, y, tmp, scale, cwd=WORK, env={**os.environ, 'PORT': str(port)}, stdout=subprocess.DEVNULL); assert frames(tmp) == y - x, f'{f.name}: wrong number of frames'; tmp.rename(f)
        with lock: done += y - x; s = time.time() - t0; print(f'  {done}/{total} frames, about {s / done * (total - done) / 60:.0f} min left', flush=True)
    list(ThreadPoolExecutor(jobs).map(one, todo)); return made

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('do', nargs='?', default='build', choices=['build', 'status', 'accept', 'prep'])
    ap.add_argument('--only', nargs='+', choices=NAMES); ap.add_argument('--all', action='store_true'); ap.add_argument('--preview', action='store_true'); ap.add_argument('--out', type=Path); ap.add_argument('--jobs', type=int, default=4); o = ap.parse_args()
    mf = HERE / 'build.json'; old = json.loads(mf.read_text()) if mf.exists() else {}; sig = signatures(); done = old.get('parts', {})
    changed = [p for p in NAMES if done.get(p, {}).get('sig') != sig[p]]; parts = NAMES if o.all else o.only or changed
    for p, (a, z) in zip(NAMES, RANGES): print(f"{p:9}{(z - a) / FPS:5.1f} s  {'render' if p in parts else 'changed, but skipped' if p in changed else 'reuse'}")
    print(f'film {RANGES[-1][1] / FPS:.1f} s')
    lost = [p for p in NAMES if p not in parts and done.get(p, {}).get('frames') != RANGES[NAMES.index(p)][1] - RANGES[NAMES.index(p)][0]]
    if lost and not o.preview: sys.exit(f"cannot reuse {', '.join(lost)}: not in the current film at this length")
    if o.do == 'status': return
    if o.do == 'accept': mf.write_text(json.dumps({'parts': {p: {'sig': sig[p], 'frames': done[p]['frames']} for p in NAMES}}, indent=1) + '\n'); return
    prep()
    if o.do == 'prep': return
    made = render(parts, sig, .5 if o.preview else 1, o.jobs)
    if o.preview:
        d = WORK / 'preview'; d.mkdir(exist_ok=True)
        for (s, p), fs in made.items(): join(fs, d / f'{p}-{SHAPES[s]}.mp4', '-c', 'copy'); print(d / f'{p}-{SHAPES[s]}.mp4')
        return
    out = o.out or REPO / 'videos'; out.mkdir(parents=True, exist_ok=True); run(sys.executable, 'music.py', cwd=WORK, stdout=subprocess.DEVNULL)
    def finish(s):
        d = WORK / f'join-{s}'; shutil.rmtree(d, ignore_errors=True); d.mkdir(); reuse = [p for p in NAMES if p not in parts]
        if reuse:  # every part starts with a key frame, so the old film can be cut exactly there without touching the pictures
            cuts = [sum(done[q]['frames'] for q in NAMES[:i]) for i in range(1, len(NAMES))]
            run('ffmpeg', '-loglevel', 'error', '-y', '-i', REPO / f'videos/trailer-{SHAPES[s]}.mp4', '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_frames', ','.join(map(str, cuts)), '-reset_timestamps', 1, d / 'old-%d.mp4')
        files = []
        for i, p in enumerate(NAMES):
            f = d / f'old-{i}.mp4'
            if p in parts: f = d / f'{p}.mp4'; join(made[s, p], f, *X264)
            a, z = RANGES[i]; assert frames(f) == z - a, f'{p}: {frames(f)} frames instead of {z - a}'; files.append(f)
        v = d / 'film.mp4'; join(files, v, '-c', 'copy'); assert frames(v) == RANGES[-1][1]
        end = d / 'out.mp4'; run('ffmpeg', '-loglevel', 'error', '-y', '-i', v, '-i', WORK / 'score.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', end)
        return end
    ends = dict(zip(SHAPES, ThreadPoolExecutor(2).map(finish, SHAPES)))
    for s, f in ends.items(): t = out / f'trailer-{SHAPES[s]}.mp4'; shutil.copy(f, t); print(t, f'{t.stat().st_size / 1e6:.1f} MB'); joints(t)
    (mf if not o.out else out / 'build.json').write_text(json.dumps({'parts': {p: {'sig': sig[p] if p in parts else done[p]['sig'], 'frames': z - a} for p, (a, z) in zip(NAMES, RANGES)}}, indent=1) + '\n')

def joints(film):
    """How much the picture changes across each join, against the frames around it. About 1 means it cannot be seen."""
    import numpy as np
    for p, (a, _) in list(zip(NAMES, RANGES))[1:]:
        raw = subprocess.check_output(['ffmpeg', '-loglevel', 'error', '-ss', f'{(a - 4) / FPS - .001:.4f}', '-i', str(film), '-frames:v', '8', '-vf', 'scale=160:160', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'])
        f = np.frombuffer(raw, np.uint8).reshape(-1, 160 * 160).astype(float); d = abs(np.diff(f, axis=0)).mean(1); r = d[3] / np.median(np.delete(d, 3)); print(f'  join before {p}: {r:.2f}' + ('  <-- look at this one' if r > 1.6 else ''))

if __name__ == '__main__': main()
