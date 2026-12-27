(() => {
  "use strict";

  // First visit: the trailer plays full screen in place of the splash. It starts muted (browsers block autoplay
  // with sound), with a "Tap for sound" button; Skip appears after 3 seconds. "▶ Trailer" in the header replays it.
  const intro = document.getElementById("intro");
  if (!intro) return;
  const video = document.getElementById("intro-video");
  const skip = document.getElementById("intro-skip");
  const sound = document.getElementById("intro-sound");
  const replay = document.getElementById("trailer-btn");
  const KEY = "sugigames-intro-seen-3"; // bump the number when a new trailer should play once for everyone
  let skipTimer = 0;

  function seen() {
    try { return localStorage.getItem(KEY) === "1"; } catch (e) { return false; }
  }
  function markSeen() {
    try { localStorage.setItem(KEY, "1"); } catch (e) { /* private mode */ }
  }
  function updateSound() {
    sound.classList.toggle("is-on", !video.muted);
    sound.setAttribute("aria-pressed", String(!video.muted));
    sound.querySelector(".intro-sound-label").textContent = video.muted ? "Tap for sound" : "Sound on";
  }

  function open(withSound) {
    intro.hidden = false;
    intro.classList.remove("is-hidden");
    document.documentElement.classList.add("intro-open");
    skip.classList.remove("is-visible");
    // Two renders of the same flight: pick the one that fits the screen's shape.
    const wide = window.matchMedia("(min-aspect-ratio: 1/1)").matches;
    const src = wide ? video.dataset.srcWide : video.dataset.src;
    if (video.getAttribute("src") !== src) video.src = src;
    video.classList.toggle("is-wide", wide);
    video.currentTime = 0;
    video.muted = !withSound;
    updateSound();
    clearTimeout(skipTimer);
    skipTimer = setTimeout(() => skip.classList.add("is-visible"), 3000);
    video.play().catch(() => {
      // Sound refused: try muted. Video refused altogether: don't trap anyone behind it.
      if (!video.muted) {
        video.muted = true;
        updateSound();
        video.play().catch(close);
      } else {
        close();
      }
    });
  }

  function close() {
    if (intro.hidden) return;
    clearTimeout(skipTimer);
    markSeen();
    intro.classList.add("is-hidden");
    document.documentElement.classList.remove("intro-open");
    setTimeout(() => {
      intro.hidden = true;
      video.pause();
    }, 500);
  }

  skip.addEventListener("click", close);
  video.addEventListener("ended", close);
  sound.addEventListener("click", () => {
    video.muted = !video.muted;
    updateSound();
    if (video.paused) video.play().catch(() => {});
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !intro.hidden && skip.classList.contains("is-visible")) close();
  });
  if (replay) replay.addEventListener("click", () => open(true));

  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const saveData = navigator.connection && navigator.connection.saveData;
  if (!seen() && !reduceMotion && !saveData) {
    // The trailer ends on the same painted logo, so it replaces the splash this time.
    const splash = document.getElementById("splash");
    if (splash) splash.remove();
    open(false);
  }
})();
