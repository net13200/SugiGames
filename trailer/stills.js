// The portal's pictures: each land without titles, screens or motion blur, from a camera of its own.
//   node stills.js <outdir> [name ...]      (needs node_modules, fonts and clips next to it, as in build.py's WORK folder)
// x = metres along the island from its start, l = metres to the right of the road, y = height. `bar` is story time, `sky` the hour of day.
const { chromium } = require('playwright'), fs = require('fs'), http = require('http'), path = require('path');
const SHOTS = {
  hero: { bar: 1.62, sky: 2.5, w: 2000, h: 1100 }, 'hero-tall': { bar: 1.62, sky: 2.5, w: 1080, h: 1400, tall: 1 },
  little: { li: 0, bar: 7.0, sky: 4, cam: [-43, 4, 12.5], look: [20, 1, 8.4], who: [0, .5], fov: 37 },
  school: { li: 1, bar: 13.6, sky: 9.5, cam: [-43, -4, 12.5], look: [20, -1, 8.4], who: [0, .5], fov: 37 },
  puzzles: { li: 2, bar: 20.4, sky: 16.2, cam: [-43, 4, 12.5], look: [20, 1, 8.4], who: [0, .5], fov: 37 },
  night: { li: 3, bar: 26.4, sky: 23.5, cam: [-43, 7, 12.5], look: [20, -4, 9.4], who: [0, .5], fov: 38, dragon: [34, 24, 19, .35] },
  'night-tall': { li: 3, bar: 26.4, sky: 23.5, cam: [-43, 9, 12.5], look: [20, -12, 15.5], who: [0, .5], fov: 56, dragon: [30, 4, 22, .35], w: 900, h: 900 },
  'travel-tall': { li: 4, bar: 31.0, sky: 29.2, cam: [-43, 6, 12.5], look: [20, 5, 14.5], who: [0, .5], fov: 47, w: 900, h: 900 },
  travel: { li: 4, bar: 31.0, sky: 29.2, cam: [-43, 6, 12.5], look: [20, 8, 8.8], who: [0, .5], fov: 37 },
};
const swap = (s, a, b) => { if (!s.includes(a)) throw Error('engine.js changed, not found: ' + a); return s.replace(a, b); };
function engine() { let s = fs.readFileSync(path.join(__dirname, 'engine.js'), 'utf8');
  s = swap(s, 'T.g.visible = on;', 'T.g.visible = false;'); s = swap(s, 's.g.visible = k > .002 &&', 's.g.visible = false && k > .002 &&'); s = swap(s, ' hud(b, i);\n', '\n'); s = swap(s, 'cu.mb.value = .55;', 'cu.mb.value = 0;'); s = swap(s, 'cu.vg.value = lerp(.34, .06, sm((b - 32) / 1));', 'cu.vg.value = 0;');
  s = swap(s, 'D = tod(b);', 'D = tod(STILL.sky ?? b);'); s = swap(s, 'AU.foc.value = st ?', 'AU.foc.value = STILL.cam ? 60 : st ?'); s = swap(s, 'AU.cocM.value = st ?', 'AU.cocM.value = STILL.cam ? 0 : st ?');
  s = swap(s, 'cam.rotateZ(roll[a]);', 'if (STILL.cam) { const P = spot(STILL.cam), Q = spot(STILL.look); cam.position.copy(P); cam.lookAt(Q); cam.fov = STILL.fov; cam.updateProjectionMatrix(); } else cam.rotateZ(roll[a]);');
  s = swap(s, 'const VPof = ', 'const STILL = window.SHOT, spot = ([x, l, y]) => { const L = plan.lands[STILL.li], a = along(L.si, L.rev, x); return a.p.clone().addScaledVector(a.r, l).setY(y); };\nconst VPof = ');
  s = swap(s, '  pg.attributes.position.needsUpdate =', `  for (let j = 0; j < 230; j++) pS[j] = 0; if (STILL.cam) { for (const g of trav) g.visible = false; for (const m of feet) m.visible = false; const L = plan.lands[STILL.li], a = along(L.si, L.rev, STILL.who[0]), g = trav[STILL.li * 2 + 1], p = a.p.clone().addScaledVector(a.r, STILL.who[1]); p.y = ground(p); pose(g, p, a.t, t, 1, 1); shade(feet[0], g); feet[0].visible = true;
    if (STILL.dragon) { const [x, l, y, r] = STILL.dragon, q = spot([x, l, y]); dragon.visible = true; dragon.position.copy(q); dragon.rotation.set(0, Math.atan2(-a.r.z, a.r.x) + r, 0); dragon.rotateX(.25); wl.rotation.x = -.5; wr.rotation.x = .5; dgM.uW.set(1.2, 1, 1); dwM.uW.set(1.2, .6, 1); } }
  pg.attributes.position.needsUpdate =`); return s; }
const T = { js: 'text/javascript', html: 'text/html', json: 'application/json', jpg: 'image/jpeg', png: 'image/png', svg: 'image/svg+xml' };
(async () => { const [, , out, ...only] = process.argv, names = only.length ? only : Object.keys(SHOTS); fs.mkdirSync(out, { recursive: true });
  const srv = http.createServer((q, r) => { const f = path.join(__dirname, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': T[f.split('.').pop()] || 'application/octet-stream' }); r.end(d); }); }).listen(0); await new Promise((r) => srv.once('listening', r));
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), src = engine(), queue = [...names], K = +(process.env.SCALE || 1);
  const work = async () => { for (let n; (n = queue.shift());) { const S = SHOTS[n], w = Math.round((S.w || 2000) * K), h = Math.round((S.h || 900) * K), p = await b.newPage(); p.on('console', (m) => { if (m.type() === 'error') console.log(n, m.text().slice(0, 400)); }); p.on('requestfailed', (q) => console.log(n, q.url())); p.on('pageerror', (e) => console.log(n, 'ERR', e.message)); await p.addInitScript((s) => { window.SHOT = s; }, S); await p.route('**/engine.js', (r) => r.fulfill({ contentType: T.js, body: src })); await p.goto(`http://localhost:${srv.address().port}/?o=${S.tall ? 'p' : 'l'}&w=${w}&h=${h}`); await p.waitForFunction(() => window.ready, null, { timeout: 40000 }); const d = await p.evaluate((f) => window.frame(f, .97), Math.round(S.bar * 60)); fs.writeFileSync(path.join(out, n + '.jpg'), Buffer.from(d.split(',')[1], 'base64')); await p.close(); } };
  await Promise.all([work(), work(), work()]); await b.close(); srv.close(); })();
