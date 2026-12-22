# The warning that a scrolling capture may not match the page, on Kubuntu and Aurora

Pictures and results for [put.gd-desktop#3012](https://github.com/putgd/put.gd-desktop/pull/3012), taken on 2026-12-22 with the built package 26.1222.9572-dev (commit `e58a8994718c`).

Both desktops run Plasma on Wayland at 1920x1080 and 100% scale. The page is the test page of [#2819](https://github.com/putgd/put.gd-desktop/issues/2819): 60 rows of 40 px with a header and a footer that stay in place, 2,480 px in all, captured in a 1152x720 region while a wheel scrolls it.

- `kubuntu.png`: the capture kept only the first 720 px. Three of three captures did, and all three warned.
- `aurora.png`: the capture kept 1,558 px, with rows missing and torn. Six of six captures did, and all six warned.

Each picture shows the page, the image put.gd saved, the notification and the note in History. The orange frames were added afterwards.
