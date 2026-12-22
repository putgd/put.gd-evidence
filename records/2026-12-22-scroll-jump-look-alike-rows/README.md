# Scrolling capture: a scrollbar jump down a page of rows that look alike

Pictures for pull request #3005 and the issue about half-drawn frames, from Firefox on Kubuntu 26.04 (Plasma Wayland), 1000x720 region, 100% scale, 2026-12-22. The page has 100 numbered rows, 40 px each.

- `before-after.png`: the picture put.gd saved, with nightly 26.1222.9554 on the left and with the branch (01c71285e, the same source as the pull request's dbe261f86) on the right. On nightly, row 38 is followed by row 99 and nothing warned about it.
- `half-drawn-frame-spots.png`: the branch, rows 200 to 519 of the saved picture. Firefox showed one frame whose top 159 rows were still blank. The frame was put in its right place, but some of its blank spots (magenta) ended up in the picture.
- `half-drawn-frame-joined.png`: an earlier build of the branch (8357771b8), rows 440 to 759 of the saved picture. The top 509 rows of this frame were blank, and it was joined above the page's first row. dbe261f86 does the same when the capture is played again.
