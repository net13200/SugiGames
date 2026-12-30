// Gather your party: a night camp under the moon, with a castle, campfires and a dragon (its flight is in engine.js).
export default {
  si: 5, rev: false, stops: [37, 72, 107, 142], maxStop: 145, lines: ['Gather', 'your party'],
  road: 'cobbles', grass: ['#46b36a', '#5cc47a', '#8fcf6a'], drift: null,
  trees: (P) => [[P.fir('#2fae64', '#5fd08a', 3), 7, 'big'], [P.fir('#278f56', '#48b878', 8), 4, 'big'], [P.rock('#9db5ab'), 2, 'rock']],
  build({ P, THREE, lm, LM, LAMPS, CLOTH, flame }) {
    const L = 3;
    lm(P.castle(), L, 84, -58, { y: -4, s: 1.7, eph: 1, ry: .7 }); lm(P.merge([P.part(new THREE.CylinderGeometry(26, 12, 26, 11), '#3d6f63', [0, -13, 0])]), L, 84, -58, { y: -4, eph: 1 });
    [[26, 12.5], [60, -12.5], [66, 13], [98, 12.5], [130, -12.5], [150, 12]].forEach(([s, l], i) => LAMPS.push({ g: lm(P.pavilion(['#d6493f', '#3f7fd6', '#8a52d6'][i % 3], '#f6e6cc'), L, s, l, { mat: CLOTH, s: 1.15, ry: l > 0 ? -.7 : .7 }), o: [0, 2.7, 0], c: [1, .56, .24], i: 3.4, r: 16, f: .06 }));
    [[32, -11], [77, 12], [122, -10.5]].forEach(([s, l], i) => { const g = lm(P.fire(), L, s, l, { s: 1.2, clr: 3 }); LAMPS.push({ g, o: [0, 1.7, 0], c: [1, .42, .12], i: 13, r: 32, f: .22, fire: 1 }); g.add(flame(i)); });
    for (let i = 0; i < 18; i++) LAMPS.push({ g: lm(P.lamp(), L, 10 + i * 8.2, (i % 2 ? 1 : -1) * (i % 4 < 2 ? 9.6 : 10.4), { ry: i % 2 ? Math.PI : 0, clr: 1.2, s: 1.05 }), o: [1, 3.42, 0], c: [1, .6, .24], i: 4.2, r: 17, f: .05 });
    lm(P.roundTable(), L, 111, 11.2, { s: .95 });
  },
};
