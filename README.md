# SugiGames

The home page for the Sugi family of games, sharing the "Sugi" (杉, Japanese for cedar) brand mark with [SugiPaint](https://github.com/net13200/SugiPaint).

It opens with the kanji-painting splash animation, then shows a portal with every game, grouped into five categories:

- **For little ones** (ages 3–5): SugiPaint, Tune Town, אחת שתיים שלוש, קטנטנים
- **School skills** (grades 1–2): אלף, אינסוף, חשבון, המילה הסודית, מבוך הדרקון (a 3D dungeon that opens by thinking)
- **Puzzles & strategy**: Sugi Chess, Six Sided Knight, Dancing Chess, Quiver, Ultimate Tic-Tac-Toe (vs computer, 2 players or online)
- **Game night**: Commander Tracker (web app, plus an Android APK from its latest GitHub release), Kingdom Ledger (a Kingdom Legacy: Feudal Kingdom companion), Avalon (the hidden-role party game, one phone per player), Apocalypse Dragon Trainer (rules lessons and quizzes for the Mage Knight expansion)
- **Travel tools**: ryōgae 両替 (currency converter for NIS, USD, EUR, GBP, SGD, THB, KRW and JPY, with live camera price reading), SugiTalk 話 (live Japanese → English transcript and spoken translation)

The home-screen icons (`icon-*.png`, `apple-touch-icon.png`) are the 杉 mark only, rendered from `icon.svg` and `icon-maskable.svg`.

Game icons are copied into `icons/` so the portal doesn't depend on the other sites. To add a game, copy its 192px icon there and add a card to the matching section in `index.html`.

Static site, no build step — just open `index.html`.
