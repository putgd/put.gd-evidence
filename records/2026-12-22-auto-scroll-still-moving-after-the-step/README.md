# Auto-scroll lost 80 px because the page still moved after the wheel step should have been over

Omarchy (Hyprland) in a virtual machine with two processors and software drawing, 1920×1080 at 100% scale, 2026-12-22. Scrolling capture of a ruler page in fullscreen Chromium, started from the command line. Four idle loops kept both processors busy for the first 4 seconds. The build was nightly 9d59db7c1 with #3012, #3051 and #3060 merged into it.

- `trace.log` is put.gd's own log of the capture. At `t=754691` a frame came 80 px further down than the one before it (page row 1,320 after 1,240). The wheel estimate was 0±4 px, and the tracker took the frame for standing still. Every later row is off by 80 px.
- `saved-wrong.png` is the picture it saved, 4,840 px tall. `saved-right.png` is another capture of the same round, 4,920 px tall, with every row right.
- `log.py` makes `page.raw` and `frames.txt` from the right picture and the log. `replay.cpp` finds each frame's place on the page by the checksum in the log and runs the frames through `ScrollTracker`. All 78 frames are found.

```sh
python3 log.py
g++ -std=c++20 -O2 -I<checkout>/src replay.cpp <checkout>/src/core/ScrollTracker.cpp -o replay
./replay page.raw frames.txt
```

| Tracker | Picture |
| --- | --- |
| nightly 9d59db7c1 | 4,760 of 4,920 rows: this step, and a second one of 80 px at `t=760110` that is #3036 |
| #3060 (31d1f8c77) | 4,840 of 4,920 rows: only this step |
| nightly with #3012, #3051 and #3060 | 4,840 of 4,920 rows: only this step |
