(() => {
  "use strict";

  // "▶ Watch" opens a short silent clip of the game. The video loads only then.
  const dialog = document.getElementById("video-dialog");
  const player = document.getElementById("video-player");
  const title = document.getElementById("video-title");
  const play = document.getElementById("video-play");
  if (!dialog || typeof dialog.showModal !== "function") {
    document.querySelectorAll(".watch-btn").forEach((b) => b.remove());
    return;
  }

  document.addEventListener("click", (e) => {
    const btn = e.target.closest(".watch-btn");
    if (!btn) return;
    // Title and link come from the card itself.
    const link = btn.closest(".card").querySelector(".card-link");
    title.innerHTML = link.innerHTML;
    play.href = link.href;
    play.textContent = `${btn.dataset.cta || "Open it"} →`;
    player.poster = btn.dataset.poster;
    player.src = btn.dataset.video;
    dialog.showModal();
    player.play().catch(() => { player.controls = true; });
  });

  dialog.querySelector(".video-close").addEventListener("click", () => dialog.close());
  // A tap on the dimmed backdrop closes it too.
  dialog.addEventListener("click", (e) => { if (e.target === dialog) dialog.close(); });
  dialog.addEventListener("close", () => {
    player.pause();
    player.removeAttribute("src");
    player.load();
  });
})();
