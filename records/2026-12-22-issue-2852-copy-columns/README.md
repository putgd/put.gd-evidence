# Copy text on a tall page with two columns (issue #2852, PR #3007)

22 December 2026. The change under test is commit ea384bad26eb4cc23782e915abb52a67442ecc6c.
Everything here uses the default text engine.

![Before and after](copy-columns.png)

## Desktop run

Linux Mint 22.3, Cinnamon on X11, AppImages, the published two-column test page
(45 lines on each side). Copy text was run and the clipboard read back.

| Build | Runs | Result |
| --- | --- | --- |
| Nightly 26.1222.9395, commit 8e84091b328a76efe9a3d12876bed54a5269509b | 1 | Mixed: the text switches column 89 times |
| CI package of the PR, 26.1222.9568, merge commit 486351c4a98f15a31785e9497455b32398b02aad | 3 | All 90 lines, left column and then right, in every run |

Copying took 4.2 s with the nightly and 4.2 to 4.3 s with the PR.

`copied-before.txt` is the clipboard from the nightly. `copied-after.txt` is the
clipboard from the PR; the three runs gave the same text. Both builds read a few
zeros as the letter O.

## Test pictures

- `corpus-default-engine.txt`: the 184 pictures of the text-recognition set, before
  and after the change. The recognized words are the same in all 184. The copied text
  changed in five. The one error is in both runs.
- `pages-order.txt`: 15 pages at 4K, drawn by `pages.py`. MOVED means the copied text
  changed order. `table-long-cells.png` is the known limit: a table with three or more
  words in every column is copied column by column.

## Time

Recognition with 4 threads, in seconds.

| Picture | Before | After |
| --- | --- | --- |
| Largest, 24 megapixels | 24.6, 25.4 | 26.9, 25.4 |
| The two-column page | 3.46, 3.64, 3.52 | 3.61, 3.55, 3.56 |

Runs of the same build differ by more than the change costs. Timed by itself, the
step after recognition takes about 0.14 s longer on the largest picture (0.6%) and
about 0.1 s longer on the two-column page (3%).
