# Finding a lost page again at a fractional scale (#2708)

An offline probe of put.gd's scrolling tracker, run on 2026-12-21. It draws a page as GTK 4 draws it at 100%, 125%, 150% and 175%, follows a few steps, jumps far enough to lose the page, then scrolls back. It compares each position the tracker reports with the true one. No desktop, browser or put.gd process is involved, and it does not check the saved image.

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
