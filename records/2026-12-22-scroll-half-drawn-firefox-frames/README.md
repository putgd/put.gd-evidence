# Half-drawn Firefox frames after a fast drag of the scrollbar

For [putgd/put.gd-desktop#3037](https://github.com/putgd/put.gd-desktop/issues/3037): Firefox shows the page at its new place while its upper or lower part isn't drawn yet, and scrolling capture joined such frames.

`before-after.png` is one of 18 captures of the scrollbar test on Kubuntu (Plasma Wayland, Firefox, 1000x720), played again from its log. Left: the frame. Middle: the picture that the tracker of nightly `d5dc98c45` makes. Right: the picture with the change.

The logs hold when each frame came and a checksum of every 16th row, which gives the place of the page. Only proven half-drawn frames were rebuilt from the page: those shown by the saved picture itself, and those whose checksum fits at a place where the whole page was seen within a few frames. By chance that would happen less than once in all captures together. Frames without a proven shape were left out.

The proven frames, with the way the page had moved:

| Not drawn yet | After a jump down | After a jump up |
| --- | --- | --- |
| the top | 10 | 4 |
| the bottom | 4 | 0 |

One more with the top blank comes from the issue. The way it moved isn't known.

- `replay.cpp` plays one capture through a tracker and compares the picture with the page.
- `half-drawn.cpp` puts half-drawn frames into a recorded scroll path, at the top or at the bottom.
- `blank-pages.cpp` makes random pages with blank parts of 64 to 330 rows and scrolls them by hand, up to a given number of rows a frame. It counts whole pictures and wrong pixels.
- `random-half-drawn.cpp` does the same on such a page or on a recorded one (`PAGE`, 1000x4000 RGBA), and leaves the top or the bottom of one frame in 25 blank while the page moves.

All build against `src/core/ScrollTracker.cpp`.
