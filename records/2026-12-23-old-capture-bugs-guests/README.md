# Old capture bug retried on nightly 10101: auto-scroll that pauses itself

Retest of [#2730](https://github.com/putgd/put.gd-desktop/issues/2730), and a new bug found on the way.

- **Build:** published nightly 26.1223.10101, checked against `SHA256SUMS`: the DEB on Ubuntu, the AppImage on Budgie. `setup.json` has the build the running put.gd reported.
- **Machines:** fresh guests on `f44`, 2026-12-23, 10:48Z to 11:17Z (04:48 to 05:17 CST), 100% scale, nobody touching the mouse during a capture.

## Ubuntu 26.04, GNOME 50.1 on Wayland (`ubuntu/`): 6 of 6 right, no pause

The issue's own GTK 4 list of 500 rows (`scripts/gtk4_ruler.py`). Every capture ended with `end_of_content` after about 35 to 40 seconds, skipped no frame and saved 1037 x 20000. The bar code of every row and its colours are right. The text beside them was not compared separately.

`first-guest-run1.json` is from a first guest. Its next runs do not count: put.gd's own Settings window, which opens at its very first start, had covered the list. The five others are from a second guest, where put.gd was started again first and the list was checked to be visible.

## Fedora 45, Budgie 10.10.3 on labwc 0.20.2 (`budgie/`): no pause in 5 of 5, but rows repeated in 5 of 5

Dolphin 26.08.2, icon view, 240 files with three-word names in 3 columns, so 80 rows of files. No capture paused. Each ended as `done` with `reachedEnd`, not lost and not truncated.

| Run | Height | Rows of files in the picture (80 is right) | Skipped frames | Found its place again |
| --- | ---: | ---: | ---: | ---: |
| 1 | 10283 | 85 | 19 | 15 |
| 2 | 10647 | 88 | 37 | 22 |
| 3 | 10647 | 88 | 33 | 18 |
| 4 | 10286 | 85 | 18 | 15 |
| 5 | 11372 | 94 | 38 | 20 |

The repeats are all in the same part of the list, near "ember fjord umber". `repeated-rows.png` is a piece of run 5. `scripts/rows.py` counts the rows. Whether a file is missing was not checked. There is no debug log of these runs.
