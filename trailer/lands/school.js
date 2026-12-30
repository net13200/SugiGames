// The learning road: a long autumn road of letters, books and numbers. It is the trunk of the logo.
const HE = /[א-ת]/;
export default {
  si: 1, rev: false, stops: [42, 84, 146, 194, 240], maxStop: 248, lines: ['The learning', 'road'],
  road: 'lane', grass: ['#eeaa48', '#fdc560', '#d89040', '#ffdc88'], drift: { from: 8.3, to: 14.2, colors: ['#e8862f', '#d1502f', '#f3b53f', '#b8622f'], n: 150, s: .30, fall: 1.5, wind: 2.2 },
  trees: (P) => [[P.fir('#b8622f', '#ec9a4d', 11), 5, 'big'], [P.fir('#a5502f', '#d67a42', 12), 4, 'big'], [P.leafy('#d1702c', '#ffb556', 24), 3, 'big'], [P.leafy('#c24a2c', '#ee8a45', 25), 2, 'big'], [P.rock('#b98f72'), 1.5, 'rock'], [P.flower('#ffd83c'), 3], [P.flower('#fff6e0'), 3]],
  trees2: (P) => [[P.fir('#b8622f', '#ec9a4d', 13), 6, 'big'], [P.fir('#a5502f', '#d67a42', 14), 6, 'big']], // the two side strokes
  build({ P, lm, gB, gH, TOY, MAT0, LM }) {
    const L = 1, letter = { mat: TOY };
    [['א', '#d6493f', 26, 13], ['ב', '#2f7fc4', 50, -13], ['1', '#f0b23c', 74, 13.5], ['ג', '#3a9e6a', 95, -13], ['+', '#ff5e8a', 137, -13.5], ['2', '#7a55c0', 158, 13], ['ש', '#d6493f', 186, -13], ['3', '#2f7fc4', 205, 13.5], ['=', '#3a9e6a', 232, -12], ['ת', '#f0b23c', 262, 12], ['÷', '#ff5e8a', 300, -11.5], ['5', '#7a55c0', 330, 11.5]].forEach(([ch, c, s, l]) =>
      lm(P.monument((HE.test(ch) ? gH : gB)(ch, 6.4, 1.6, .18), c), L, s, l, { ...letter, ry: l > 0 ? -.35 : .35 }));
    lm(P.books(1), L, 38, -13, { mat: MAT0 }); lm(P.books(3), L, 88, 13.5, { ry: .8, mat: MAT0 }); lm(P.books(5), L, 200, -14, { mat: MAT0 });
    for (const [s, l] of [[62, 13.5], [150, -14], [314, 13]]) lm(P.pencil(), L, s, l, { ...letter, clr: 2 });
    lm(P.school(), L, 280, -13.5, { ry: 1.2, s: 1.15, clr: 8 }); lm(P.castle(), L, 252, 14, { s: .62, ry: -.6, clr: 9 }); // the castle belongs to Dragon's Dungeon
    for (let i = 0; i < 9; i++) lm(P.paperPlane(), L, 20 + i * 24, (i % 2 ? 1 : -1) * (12 + (i % 3) * 5), { y: 14 + (i % 4) * 2.5, eph: 1, s: 1.5, an: (g, t) => { const b = LM[g.userData.i].p; g.position.set(b.x + Math.sin(t * .7 + i) * 9, b.y + Math.sin(t * 1.6 + i) * 1.6, b.z + Math.cos(t * .7 + i) * 9); g.rotation.y = t * .7 + i; g.rotation.z = -.35; } }).userData.i = LM.length - 1;
  },
};
