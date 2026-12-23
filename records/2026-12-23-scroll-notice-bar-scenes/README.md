# A notice bar opens during a scrolling capture: drawn scenes, nightly and #3569

**Made on 2026-12-23.** These are drawings fed to the tracker, not captures of a real desktop. No recording and no live capture has shown this fault so far.

A drawn page scrolls under a header in steps that are all equally long and a whole number of lines, as with auto-scroll. After the sixth step a notice bar opens above the header and pushes everything down (or closes, or nothing happens, or the header hides, or a footer appears). Then the page scrolls on for six steps.

"Silent wrong place" means put.gd placed a frame where it doesn't belong and didn't skip it. The saved picture is then too short.

Steps of 252 to 504 px in a window of 800 px:

| What happens | Fixed parts in the page | Scenes | Silent wrong place, nightly | Silent wrong place, #3569 |
| --- | --- | ---: | ---: | ---: |
| Notice bar opens | header only | 54 | 1 | 6 |
| Notice bar closes | header only | 54 | 1 | 1 |
| Nothing, header hides, or footer appears | header only | 158 | 0 | 0 |
| Notice bar opens | header and a box | 83 | 1 | 1 |
| Notice bar closes | header and a box | 84 | 4 | 3 |
| Nothing, header hides, or footer appears | header and a box | 243 | 0 | 0 |

Of the six with #3569 in the first row, two end without any sign that something is wrong. Four end on two frames put.gd couldn't place, so a longer capture might end with its "lost the page" warning. Nightly's one ends without a sign.

Nightly is commit `2825d10d4`. #3569 is commit `f6e5d423d`.

**Why.** The tracker takes a push of the whole view for what it is only when at least two fixed parts move together. With a header alone it has one. Nightly often wrongly holds back a piece of the page too, and that counts as the second part. #3569 no longer makes that mistake.

## Files

- `results/one-fixed-part-*.txt` and `results/two-fixed-parts-*.txt`: one line for each scene. `python3 kinds.py results/one-fixed-part nightly s2-s3` counts them.
- `scenek.cpp`: draws those scenes. Build it with the `src` folder of the version to test and its `ScrollTracker.cpp` and `UnevenLines.cpp`, and run `PLAIN=1 LONG=1 ./scenek 0 500`. For the box, run `TWO=1 PLAIN=1 LONG=1 ./scenek 0 800`.
- `results/grid-*.txt`, `scene.cpp`, `grid.py`: 240 more scenes on a fixed grid of sizes, used to judge three findings of the review of #3569 (S2, S3 and S4).
- `edge-counts.txt`, `edge-counter.patch`: whether #3569 reads outside the picture (S1 of the review).
