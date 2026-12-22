# Copy text on a tall page with two columns (issue #2852, PR #3007)

22 December 2026. The change under test is commit 40760e0330238adb8d9963560879f81183cd42ab.
Everything here uses the default text engine.

![Before and after](copy-columns.png)

## Desktop run

Linux Mint 22.3, Cinnamon on X11, AppImages, the published two-column test page
(45 lines on each side). Copy text was run and the clipboard read back.

| Build | Runs | Result |
| --- | --- | --- |
| Nightly 26.1222.9395, commit 8e84091b328a76efe9a3d12876bed54a5269509b | 1 | Mixed: the text switches column 89 times |
| CI package of the PR, 26.1222.9570, merge commit d5991195dd1fcffa6c6a296bc45066626b673ed4 | 3 | All 90 lines, left column and then right, in every run |

Copying took 4.2 s with the nightly and 4.2 to 4.4 s with the PR. `desktop-receipt.json` holds the
three runs. An earlier build of the PR (ea384bad2) gave the same text in 3 of 3 runs.

`copied-before.txt` is the clipboard from the nightly. `copied-after.txt` is the
clipboard from the PR; the three runs gave the same text. Both builds read a few
zeros as the letter O.

## Test pictures

- `corpus-default-engine.txt`: the 184 pictures of the text-recognition set, before
  and after the change. The recognized words are the same in all 184. The copied text
  changed in five. The one error is in both runs.
- `pages-order.txt`: 28 pages at 4K, drawn by `pages.py`, `pages-side-lists.py` and
  `pages-top-bar.py`, compared with the engine's own order by `order.py`. MOVED means the
  copied text changed order. All tables kept their rows except `table-long-cells.png`, the
  known limit (issue #3020): wide gaps and three or more words in every column.
- The 184 pictures with Tesseract, nightly's code against ea384bad2: words and text the same
  in all 184. The two commits after it change only code that the default engine uses.

## Time

Recognition with 4 threads, in seconds, measured at ea384bad2.

| Picture | Before | After |
| --- | --- | --- |
| Largest, 24 megapixels | 24.6, 25.4 | 26.9, 25.4 |
| The two-column page | 3.46, 3.64, 3.52 | 3.61, 3.55, 3.56 |

Runs of the same build differ by more than the change costs. Timed by itself, the
step after recognition takes about 0.14 s longer on the largest picture (0.6%) and
about 0.1 s longer on the two-column page (3%). The two commits after ea384bad2
leave that step's time unchanged (0.16 to 0.18 s in all on the largest picture).
