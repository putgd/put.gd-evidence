# Old capture bugs retried on nightly 10101: Firefox at 125% on Kubuntu

Retest of [#2710](https://github.com/putgd/put.gd-desktop/issues/2710) and [#2721](https://github.com/putgd/put.gd-desktop/issues/2721).

- **Build:** published nightly 26.1223.10101 (`v26.1223.10101-nightly`), AppImage, checked against `SHA256SUMS`; every run checked commit count 10101 and a clean tree through `diagnostics`.
- **Host and session:** `k72`, the real desktop, Kubuntu 26.04 Plasma on Wayland, 1920x1080 at 125% while testing, Firefox 162.0-1 (snap) in a new profile.
- **When:** 2026-12-23, 09:35Z to 09:47Z (03:35 to 03:47 CST).
- **Page:** the made-up chat page of the issues, 120 rows of 50 px (`scripts/fixture.html?mode=chat&seed=2698&n=120`), scrolled by put.gd (auto-scroll). A right picture is 5,996 px high.
- **How it was judged:** `scripts/ff125.py` reads the row number from the bar code in every line of the saved picture, and compares every pixel with the page as the desktop shows it (`reference-*.png`).

## Wide window (1280 x 900), #2710: 6 of 6 exact

`ff-1280-k2` and `k4` to `k8`: 1458 x 5996, no line with a wrong bar code, no wrong pixel, no skipped frame, `end_of_content`.

## Small window (1000 x 680), #2721: 4 of 7 wrong

| Run | Size | End | Skipped frames | Rows |
| --- | --- | --- | ---: | --- |
| s1 | 1108 x 5996 | done | 49 | all 120 |
| s2 | 1108 x 6497 | done | 64 | after row 23 comes row 14 again, no warning |
| s3 | 1108 x 5996 | done | 144 | all 120 |
| s4 | 1108 x 5219 | lost_track | 395 | rows 103 to 114 and 116 to 119 missing, truncated |
| s6 | 1108 x 6497 | done | 91 | after row 24 comes row 13, then 16, no warning |
| s7 | 1108 x 6497 | done | 71 | after row 34 comes row 25 again, no warning |
| s8 | 1108 x 5996 | done | 80 | all 120 |

In s1, s3 and s8 about the first 480 px sit one pixel too high; they are not exact either, but no row is missing or repeated. The run that repeats rows places one frame about 500 px too far, for example in s2: `placed offset 586 position 1211 added 0/586 confidence 0.72 hint 35±16`.

`repeated-rows.png` is a piece of s2. Two starts are not in the table: `k1`, where put.gd had a private data folder and Plasma refused the screen, and `s5`/`k3`, where put.gd answered too slowly at its start and the script gave up; no capture was made.
