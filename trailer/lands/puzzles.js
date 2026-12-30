// Into the labyrinth: hedges, chess pieces and glowing crystals in a teal mist that turns to sunset.
export default {
  si: 6, rev: true, stops: [37, 70, 103, 136, 169], maxStop: 171, lines: ['Into the', 'labyrinth'],
  road: 'slabs', grass: ['#4fb877', '#6bcf8c', '#3f9f66', '#93dba0'], drift: null,
  trees: (P) => [[P.fir('#2a9a68', '#58cf96', 31), 5, 'big'], [P.leafy('#3aa870', '#8fe3a4', 32), 3, 'big'], [P.rock('#9db5ab'), 1.6, 'rock'], [P.flower('#ffd83c'), 3], [P.flower('#cfd6ff'), 5]],
  build({ STONE, P, lm, TOY, LEAF, LAMPS, clamp }) {
    const L = 2, LTC = '#f6efe2', DKC = '#4b4176', hedges = [9, 12, 7].map((w) => P.leafHedge(w)), piece = { mat: TOY };
    for (let i = 0; i < 26; i++) lm(hedges[i % 3], L, 14 + i * 6.8, (i % 2 ? 1 : -1) * (11.6 + (i % 3) * 1.6), { mat: LEAF, ry: i % 5 < 2 ? Math.PI / 2 : i % 3 * .02, free: true });
    lm(P.arch(), L, 20, 0, { free: true, mat: STONE }); lm(P.arch(), L, 86.5, 0, { free: true, gate: true, mat: STONE });
    for (const [k, c, s, l, z] of [['queen', LTC, 44, -11, 1.35], ['rook', DKC, 52, 11.5, 1.2], ['pawn', LTC, 37, -9.5, 1.1], ['bishop', DKC, 110, -10.5, 1.3], ['queen', '#ff8fb0', 107, -13.5, 1.1], ['pawn', DKC, 118, 11, 1], ['rook', LTC, 180, 9, 1.1]]) lm(P.chess(k, c), L, s, l, { ...piece, s: z, clr: 2 });
    lm(P.die(), L, 78, 10.5, { ...piece, y: 3.4, s: 1.25, an: (g, t) => { const k = clamp((t - 33.2) / 1.6), e = 1 - (1 - k) ** 2; g.position.y = 2.3 + Math.abs(Math.sin(e * Math.PI * 3)) * 6 * (1 - k); g.children[0].rotation.set((1 - e) * 11, .5, (1 - e) * 7); } });
    lm(P.die('#ff5e8a', '#ffffff'), L, 64, 12, { ...piece, y: 1.6, ry: .6 });
    lm(P.bloch(), L, 142, 10.5, { y: 8, s: 1.25, an: (g, t) => { g.rotation.y = t * .9; g.position.y = 8 + Math.sin(t * 1.3) * .5; } });
    lm(P.ttt(), L, 175, -12, { ...piece, ry: .2 });
    [[12, -9], [26, 9.3], [48, 8.2], [57, -8.6], [82, -8], [92, 8.4], [114, 8], [124, -8.8], [147, -8.2], [156, 8.6], [178, -8]].forEach(([s, l], i) => LAMPS.push({ g: lm(P.crystal(i), L, s, l, { free: true, s: .85 + (i % 3) * .2, ry: i }), o: [0, 1.4, 0], c: i % 3 ? [.25, .62, 1] : [.72, .38, 1], i: 3.4, r: 15, f: .04, day: 1 }));
  },
};
