# Scrolling capture at 125%: a text editor's lines move by 22.5 px, and no single offset fits

Recordings for putgd/put.gd-desktop#2832. Kate on Plasma at 125%, a test document with numbered lines, region 1275×790 px.

- `auto/`, `auto.txt`: 39 frames of an auto-scroll run and the milliseconds of each.
- `by-hand/`, `by-hand.txt`: 44 frames, scrolled by hand with the wheel, three lines a notch.
- `replay.cpp`: plays such a folder through the scroll tracker and prints where every frame was put. How to build it is in the file.
- `lines.py`: compares two frames row by row at the offsets you give it.
- `auto-placed.txt`, `by-hand-placed.txt`: what `replay` prints for the two, on nightly.

Where the tracker goes wrong first:

| Recording | Frames | Lines moved | Real step | Joined at |
| --- | --- | --- | --- | --- |
| `auto` | `00007` to `00008` | 13 | 292.5 px down | 630 px up (28 lines) |
| `by-hand` | `00004` to `00005` | 3 | 67.5 px down | 360 px up (16 lines) |

`python3 lines.py auto/00007.png auto/00008.png 292 293 -630`:

| Offset | Text rows in both frames | The same in every pixel |
| --- | --- | --- |
| 292 | 375 | 187 |
| 293 | 374 | 187, exactly the other lines |
| -630 | 119 | 17 |

The line number at the start of every line gives the real position: line number times 22.5 px.
