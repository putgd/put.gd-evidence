# Live scrolling capture at 125%: #2805 against stable 8716

Run on 2026-12-21 (UTC) in one Fedora 44 GNOME Wayland guest at 1920x1080 and 125%. Each build was installed from its package, and the guest was restarted after each install.

| Label in the files | Build | Commit |
| --- | --- | --- |
| base | Stable 26.1216.8716 | 9a54244a0 |
| head | CI package of #2805 | c2c592109 (PR head 263d3d6fa merged with nightly daafdb531) |
| n8990 | Nightly 26.1220.8990, which includes #2747 | daafdb531 |

## Result

The GTK ruler scrolled by hand is the only case where #2805 did worse than 8716. Every run on a build gave the same result.

| GTK ruler by hand, five runs each | 8716 | #2805 | 8990 |
| --- | --- | --- | --- |
| Whole rows saved, of 120 | 30 | 20 | 120 |
| Wrong rows | 0 | 0 | 0 |
| Image height | 1,531 px | 996 px | 6,005 px |
| Page lost / found again | 2 / 1 | 1 / 0 | 0 / 0 |
| Bar at the end | Lost the page | Lost the page | Following |

![The three builds side by side](ruler-three-builds.png)

The last saved row on #2805 is cut through the middle. 8716 also saves part of a 31st row. 8990 ran only this case.

The other cases ran twice by auto-scroll and twice by hand on 8716 and #2805: a Firefox row page, a Chromium row page, Papers, and a list with a fixed sidebar. The heights match in every pair and the scorer found no wrong row. The ruler by auto-scroll stops at 996 px on both builds.

## How it was run

- By hand means wheel events sent to the guest's tablet by QEMU, in uneven bursts with short rests. Every run used the same pattern. The browser pages and the ruler logged their own wheel events and scroll position; Papers can't, so its runs rely on the capture's own counts and the pictures.
- A screen picture was taken every 3 seconds and one at the end.

## Runs that were thrown out

- The first set of second by hand runs, on both builds. The wheel never reached the page.
- One Papers run on each build. Papers reopened the file part way down, where the previous run had left it. Later runs used a new copy of the file.
- One Firefox run on #2805, which stopped at once because of a stop file left by an earlier run.
- Earlier by hand runs on 8716, made before the pages logged their own scrolling.

## Scoring

`score_ruler.py` reads the ruler's barcodes from the first position that works, which is the edge of the cells. That made it count 56 to 79 rows of 8990's images as missing although they are there. `rescore.py` reads the middle of the cells instead and was run on all 15 images; its output is in `ruler-by-hand-rescored.txt` and is what the table shows. `results-*.json` and `all-runs.txt` hold the original scores.

For the other pages the scorer reads text, so it checks only the rows it can read.
