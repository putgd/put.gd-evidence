# #3226: scrolling capture beside a playing video

Written by Claude Opus 5.6 on behalf of Patrick Hudson, 2026-12-23. Two separate things are in here: captures on a real desktop, and one simulated page with the same frames through both builds.

## On a real desktop

Omarchy (Hyprland, Wayland) in a virtual machine, Chromium, 1920 by 1080. The page has rows of 40 px that look alike and a WebM video of 432 by 240 px that plays near its end. Ten page heights (880 to 1,240 px), each captured once by auto-scroll and once by hand with a wheel.

| | Nightly 26.1222.9898 (b452be0fc) | #3226 (d4ad99dda, AppImage from CI) |
| --- | --- | --- |
| Auto-scroll: whole page, every row at its place | 9 | 9 |
| Auto-scroll: rows at a wrong place | 1 | 0 |
| Auto-scroll: too short, put.gd lost the page and paused | 0 | 1 |
| By hand: whole page | 4 | 2 |
| By hand: too short, put.gd says it lost the page | 6 | 8 |
| By hand: rows at a wrong place | 0 | 0 |

- **These captures don't prove the fix.** Nightly's wrong picture (`no-distance-page-of-1000-px.png`) went wrong at a frame for which auto-scroll had no distance yet (641 px instead of a few, `hint none` in `nightly/auto-frames.log`). #3226 only acts on frames with a distance, so it doesn't prevent that one.
- **The short auto-scroll capture** with #3226 (880 px) never got a distance either. put.gd lost the page at the first step and paused, and the test pressed Done.
- **By hand** put.gd never has a distance, so both builds decide the same way there. The difference between 6 and 8 is how the video and the wheel happened to fall together.
- **How often a distance is missing:** 36 of the 116 placed steps by auto-scroll, both builds together. The first step has none, and these pages are only 160 to 520 px longer than the captured area.

- **Empty spots in the video** (nightly: auto-scroll pages 26, 27, 30 and 31, by hand 26, 29 and 30) are #3068. The fix for that, #3139, isn't in nightly 26.1222.9898 but is in the build of #3226.

`nightly/` and `change/` hold the pictures and put.gd's log of every frame.

## The same frames through both builds

`same-frames-200-percent.png` is one simulated capture: the same page and video at twice the size, 80 px per step, every frame given to both trackers with auto-scroll's distance. Nightly puts rows 320 px too low and says nothing. With #3226 the picture is whole.

`simulated-200-percent/` lists all 342 captures with a video and 38 without. `RIGHT` is a whole and exact picture, `SHORT` lacks the end, `WRONG` has rows at a wrong place, and `WARNED` means put.gd says that something may be wrong. `nightly` is the tracker of 36ef08e90, `change` is d4ad99dda.
