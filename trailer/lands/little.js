// First steps: a toy island at sunrise. Metres along the island, metres to the side (+ is right).
export default {
  si: 0, rev: false, stops: [37, 71, 105, 139], maxStop: 143, lines: ['First', 'steps'],
  road: 'sand', grass: ['#f0b850', '#ffd070', '#e0a045', '#ffe59a'], drift: null,
  trees: (P) => [[P.leafy('#e8862f', '#ffc061', 21), 4, 'big'], [P.leafy('#cf5f33', '#f59a4e', 22), 3, 'big'], [P.leafy('#f0a83a', '#ffd97a', 23), 3, 'big'], [P.flower('#ff5e8a'), 8], [P.flower('#fff6e0'), 7], [P.flower('#ffd83c'), 5], [P.rock('#b98f72'), 1.2, 'rock']],
  build({ P, lm, gB, TOY, BOW, bubbles }) {
    const L = 0, toy = { mat: TOY };
    lm(P.rainbow(), L, 54, 0, { free: true, gate: true, dl: .2, mat: BOW });
    lm(P.blocks(gB), L, 44, -13.5, { ...toy, ry: .5 }); lm(P.blocks(gB), L, 112, -13, { ...toy, s: .85, ry: -.4 });
    lm(P.xylo(), L, 82, 14, { ...toy, ry: -.6 }); lm(P.xylo(), L, 24, 13.5, { ...toy, s: .8, ry: .5 });
    for (const [c, s, l, k] of [['#ff5e8a', 77, -10.5, 1], ['#3fb8f0', 81, -12.8, 1.2], ['#ffc93c', 73, 12.8, .95], ['#46c47c', 144, 12, 1.15], ['#9b6bff', 149, 10, .9]]) lm(P.crayon(c), L, s, l, { ...toy, s: k, clr: 2 });
    [['#ff5e8a', 30, -22, 15], ['#ffc93c', 38, 25, 18], ['#3fb8f0', 62, -24, 20], ['#46c47c', 92, 23, 17], ['#9b6bff', 100, -21, 21], ['#ff8a3c', 128, 22, 16], ['#ff5e8a', 134, -23, 19], ['#3fb8f0', 165, 14, 21], ['#ffc93c', 172, -10, 16], ['#ff8a3c', 14, -20, 19]].forEach(([c, s, l, y], i) =>
      lm(P.balloon(c), L, s, l, { ...toy, y, eph: 1, s: 1.5, an: (g, t) => { g.position.y = y + Math.sin(t * 1.1 + i) * 1.2; g.rotation.z = Math.sin(t * .8 + i) * .08; } }));
    bubbles(2.3, 7.3);
  },
};
