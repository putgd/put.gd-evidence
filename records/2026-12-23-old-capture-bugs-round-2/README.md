# Six old scrolling-capture bugs, tried again on nightly 26.1223.10437

**Tested.** v26.1223.10437-nightly (`dfba76a1fddf652432d41ecf26d40020a3b43749`), the AppImage from the releases page, SHA-256 `c8afce81a39ddeb3b494ad328f48cf16543c7442e54bfd65fd0c7f4cd278c9b5`, on 2026-12-23. All content is made up.

**Where.** Two real desktops: k72 (Kubuntu 26.04, Plasma on Wayland, 1920×1080) and aurora-amd (Aurora 45, Plasma on Wayland, 1920×1080). The simulations ran on f44 without a desktop.

"By hand" is a real wheel device turned one notch at a time. A name that starts with `h` is a capture by hand, `a` is auto-scroll, `c` is by hand with an old put.gd warning card over the page.

| Issue | Folder | What it shows |
| --- | --- | --- |
| #3263 | `kate-1-h1`, `kate-1-a7` (100%), `kate-1.25-h1` (125%) | Kate, whole screen, 110 lines. Line numbers and first digits are missing in all 25 captures. Results per line in `kate-100.txt` and `kate-125.txt` |
| #2819 | `sticky-h1`, `sticky-h2` | Firefox, 100 rows with a fixed header and footer, the map suite's page. 12 of 12 wrong, no warning. `firefox-sticky.txt` |
| #2819 | `sticky60-1-h1`, `aurora/sticky60-1-h11` | The issue's GTK 4 list with a fixed header and footer. Every picture stops after the first 720 px of 2,480 |
| #2821 | `full-h1` | Firefox, full screen, 100 rows. By hand 4 of 6 have the stripe; auto-scroll 0 of 3. `firefox-full-screen.txt` (difference over 4 of 255) |
| #2821 | `plain60-1-h1`, `plain60-1-a1` | The GTK 4 list with 60 rows, 1024×720. 9 of 9 match the page exactly |
| #2828 | `plain100-1.25-h1`, `plain100-1.25-c1`, `aurora/plain100-1.25-h11` | The GTK 4 list with 100 rows at 125%. Every picture has all 100 rows. All have #2821's stripe at columns 1392 to 1399 |
| #2828 | `aurora/plain100-1.25-c21` | The same with the old v26.1221.9027 (SHA-256 checked against its release) and a warning card. It is complete too, so this set-up doesn't bring the bug out |
| #3242, #3077, #2828 | `simulations` | See below |

`reference.png` and `still-*.png` are the same pages as the desktop itself showed them. Each capture has its result (`.json`) and put.gd's own trace (`.log.gz`). In the pictures that reach the lower right corner of the last screen, put.gd's own bar lay over the page. It fills in that corner plainly, so differences there don't count.

One auto-scroll capture of Kate at 100% (`a6`) is left out: the display's scale changed while it started. `a7` and `a8` replace it.

`scripts` has the programs that made and judged the captures.

## Simulations

- `4k.txt`: #3242's own `pics.cpp`, run as `4 540 none`. "nightly" there is the issue's 36ef08e90, "change" is 10437.
- `look-alike-*.txt`: #3077's program (`tab.cpp`, on the page of #3036), with `cd726cd5c` and with 10437. `look-alike-by-merge.txt` has the merges between them.
- `card-*.txt`: `card.cpp` plays #2828's list through the tracker with an old warning card over the page.
- `repeat-320-*.txt`: `rep.cpp`, a page that repeats every 320 px moved by 160.
