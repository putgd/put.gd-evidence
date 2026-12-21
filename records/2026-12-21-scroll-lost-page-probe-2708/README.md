# Finding a lost page again at a fractional scale (#2708)

An offline probe of put.gd's scrolling tracker, run on 2026-12-21. It draws a page as GTK 4 draws it at 100%, 125%, 150% and 175%, follows a few steps, jumps far enough to lose the page, then scrolls back. It compares each position the tracker reports with the true one. No desktop, browser or put.gd process is involved.

**Correction, 2026-12-21.** The position table below leaves out the frames of the jump itself, so it understates 8716's errors. The saved image is the better measure and is scored in the next section.

## The saved image, after Done

`done.cpp` runs the same 64 cases through the real `ScrollSession` to Done and compares every saved row with the page. A row is wrong when more than 1% of its pixels differ from the page within half a pixel of where the row says it is, or when that part of the page was never on screen.

| Scale | 8716: images with wrong rows | #2805: images with wrong rows |
|---|---|---|
| 100% | 3 of 16 | 0 of 16 |
| 125% | 5 of 16 | 0 of 16 |
| 150% | 8 of 16 | 1 of 16 |
| 175% | 6 of 16 | 0 of 16 |
| All | 22 of 64 | 1 of 64 |

The one case on #2805 is the `labels` page at 150%, scrolled back 1 logical px a frame. 8716 saves a wrong image there too:

| Done pressed | 8716 | #2805 |
|---|---|---|
| Right after losing the page | 845 of 1,344 rows wrong | none of 830 wrong |
| Up to 41 frames back | 564 to 879 wrong | none wrong |
| After all 61 frames back | 534 of 1,344 wrong | 1,167 of 1,905 wrong |

8716 accepts two frames of the jump at the wrong place before it loses the page. #2805 refuses them, then joins wrongly from the 42nd frame back. At the end the bar state is `following` on both, and both count the page as lost and found once.

At 125% the same pattern saves a correct image on #2805 wherever Done is pressed, although one frame was placed 1.25 px off.

- `saved-8716-9a54244a0.txt`, `saved-revert-263d3d6fa.txt`: all 64 cases.
- `done-at-each-frame-*.txt`: the 150% and 125% cases with Done pressed after each of 0 to 61 frames back, at 700 ms and 40 ms a frame.
- `saved-150-8716.png`, `saved-150-revert.png`: the two images at 150% after 61 frames.

To build `done.cpp`, compile it with `probe.cpp` beside it, together with the revision's `ScrollTracker.cpp`, `ScrollSession.cpp`, `Log.cpp`, `Strings.cpp` and the generated string catalog, against Qt 6 Core. `./done all` runs the 64 cases.

## Positions after the loss

It covers 64 cases: 2 pages x 4 scales x 8 scroll patterns. The `ruler` page has a unique bar code, swatches and label on every row. The `labels` page has near-identical rows that differ only by a three-digit number. A position more than 1 px from the true one counts as wrong.

- `probe.cpp`: the fixture, page drawing and scroll patterns.
- `results-8716-9a54244a0.txt`: stable 8716's tracker.
- `results-revert-263d3d6fa.txt`: the tracker at the head of #2805, which removes #2747. The file is identical to 01152cbb3, before #2747.
- `tally.py`: totals from the two result files.

| | 8716 | #2805 |
|---|---|---|
| Cases with a wrong position | 15 of 64 | 2 of 64 |
| Frames placed wrong | 86 | 7 |

The two cases on #2805 are both the `labels` page, scrolled back 1 logical px a frame:

- 125%: 1 frame wrong by 1.25 px. 8716 has 12 frames wrong by the same amount.
- 150%: 6 frames wrong, by up to 995 px. 8716 has none wrong here.

To run it on another revision, put that revision's tracker beside the probe:

```sh
mkdir core
git show <revision>:src/core/ScrollTracker.cpp > core/ScrollTracker.cpp
git show <revision>:src/core/ScrollTracker.h > core/ScrollTracker.h
g++ -std=c++20 -O2 -I. probe.cpp core/ScrollTracker.cpp -o probe && ./probe
```

These runs used GCC 16.2.1. A tracker that takes the scale as an option, as #2747's did, needs `FracPage::options()` to set it.

In each line, `followed` counts frames placed before the jump, `foundAfter` is the first frame back that was placed (-1 is never), and the brackets list each wrong frame with its reported and true position.
