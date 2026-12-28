// The story clock. Every scene is drawn from "story time", in bars, which never changes: land k's title is always at
// STORY.title[k]. When a land has more (or fewer) apps than it had when the story was written, real time runs longer
// (or shorter) while the camera is inside that land, and the story clock simply eases slower (or faster) there.
// So everything outside that land gives exactly the same frames, only later. clock.py is the same thing in Python.
export const STORY = { title: [2, 8, 15, 22, 28], apps: [4, 5, 5, 4, 2], hit: 33, end: 36.75, cuts: [7.35, 14.3, 21.35, 27.35, 32.25] };
export function makeClock(counts) { // counts: apps per land now
  const extra = counts.map((n, k) => n - STORY.apps[k]), before = extra.map((_, k) => extra.slice(0, k).reduce((a, b) => a + b, 0)), total = extra.reduce((a, b) => a + b, 0);
  const title = STORY.title.map((t, k) => t + before[k]);
  // real bar -> story bar. In whole frames outside the lands, so reused parts are identical to the last bit.
  const story = (f, fps = 60) => { let shift = 0; for (let k = 0; k < counts.length; k++) { const a = (title[k] + 1) * fps, n = counts[k]; if (f <= a) break; if (f < a + n * fps && extra[k]) { const u = (f - a) / (n * fps), r = STORY.apps[k]; return (STORY.title[k] + 1) + n * u * (1 - u) * (1 - u) + r * u * u * (3 - 2 * u) - n * u * u * (1 - u); } if (f >= a + n * fps) shift += extra[k]; } return (f - shift * fps) / fps; };
  return { title, extra, total, story, end: STORY.end + total, hit: STORY.hit + total };
}
