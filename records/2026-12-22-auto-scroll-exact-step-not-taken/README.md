# Auto-scroll lost 240 px although the page moved exactly as far as the wheel asked

Omarchy (Hyprland) in a virtual machine with two processors and software drawing, 1920×1080 at 100% scale, 2026-12-22. Scrolling capture of a ruler page in fullscreen Chromium, started from the command line. Idle loops kept both processors busy for the whole capture. The build was nightly 9d59db7c1 with #3012, #3051 and #3060 merged into it.

- `trace.log` is put.gd's own log of the capture. At `t=239861` the page had moved 240 px (page row 1,099 after 859) and the wheel estimate was 240±88 px. The tracker took the frame for standing still. Every later row is off by 240 px.
- `saved-wrong.png` is the picture it saved, 4,680 px tall. `saved-right.png` is another capture of the same round, 4,920 px tall, with every row right.
- `log.py` makes `page.raw` and `frames.txt` from the right picture and the log. `replay.cpp` finds each frame's place on the page by the checksum in the log and runs the frames through `ScrollTracker`. All 54 frames are found.

```sh
python3 log.py
g++ -std=c++20 -O2 -I<checkout>/src replay.cpp <checkout>/src/core/ScrollTracker.cpp -o replay
./replay page.raw frames.txt
```

Nightly 9d59db7c1, #3060 (31d1f8c77) and nightly with all three pull requests give the same result: 4,680 of 4,920 rows, with this one wrong step.
