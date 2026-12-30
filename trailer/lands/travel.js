// Distant shores: cherry blossom, stone lanterns and a lighthouse at first light.
export default {
  si: 4, rev: true, stops: [44, 92], maxStop: 98, lines: ['Distant', 'shores'],
  road: 'gravel', grass: ['#5cc98a', '#7bdc9f', '#48b276', '#a5e6b0'], drift: { from: 28.2, to: 31.9, colors: ['#ffb3cf', '#ffd0e0', '#ff9cc0', '#ffe6ee'], n: 190, s: .22, fall: 1.1, wind: 3 },
  trees: (P) => [[P.leafy('#ff8fb8', '#ffd3e2', 41), 4, 'big'], [P.leafy('#ff9fc4', '#ffe4ec', 42), 3, 'big'], [P.fir('#2fa870', '#66d79b', 43), 2, 'big'], [P.flower('#fff6e0'), 4], [P.flower('#ff9cc0'), 4], [P.rock('#a9b7bd'), 1.2, 'rock']],
  build({ STONE, P, lm, LAMPS, beam }) {
    const L = 4;
    lm(P.torii(), L, 67, 0, { s: 1.15, eph: 1, gate: true, free: true, an: (g, t) => { if (t > 60.6) g.scale.setScalar(1e-4); } }); lm(P.torii(), L, 28, -13, { s: .5, ry: .6 });
    lm(P.pagoda(), L, 110, -10.5, { clr: 6 }); const lh = lm(P.lighthouse(), L, 122, 9.5, { s: 1.05, clr: 3 }); lh.add(beam()); LAMPS.push({ g: lh, o: [0, 13.7, 0], c: [1, .8, .45], i: 5, r: 26, f: 0, day: 1 });
    lm(P.mountain(), L, 390, 45, { y: -14, s: 1.75, eph: 1, tr: 55 });
    [[14, 8.4], [24, -8.2], [36, 8.8], [52, -8.6], [60, 8.6], [76, -8.4], [84, 8.6], [100, -7.6]].forEach(([s, l]) => LAMPS.push({ g: lm(P.stoneLantern(), L, s, l, { clr: 1.4, mat: STONE }), o: [0, 2.05, 0], c: [1, .6, .26], i: 3.2, r: 14, f: .05, day: 1 }));
    [[30, 36], [74, -34], [140, 34], [160, -26], [108, 44]].forEach(([s, l], i) => lm(P.boat(), L, s, l, { y: -8.6, eph: 1, s: 1.5, ry: 1.2 + i, an: (g, t) => { g.rotation.z = Math.sin(t * 1.4 + i) * .07; g.position.y = -8.6 + Math.sin(t * 1.1 + i) * .5; } }));
    [[['#ff5e8a', '#fff3dc'], 60, 34, 26], [['#ffc93c', '#ff8a3c'], 96, -36, 32], [['#3fb8f0', '#ffffff'], 176, 16, 30], [['#8a6bf0', '#ffd0e0'], 210, -34, 40]].forEach(([c, s, l, y], i) => lm(P.hotAir(c), L, s, l, { y, eph: 1, s: 1.5, an: (g, t) => { g.position.y = y + Math.sin(t * .8 + i) * 1.5; g.rotation.y = t * .15; } }));
  },
};
