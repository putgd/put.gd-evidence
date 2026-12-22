# Scrolling capture: the jump on the way to the top, replayed

A replay of the capture in `records/2026-12-22-scroll-to-top-look-alike` (issue #2829): put.gd was scrolling to the top, the mouse stopped it, and the page moved 8,040 px between two frames.

- `page.png`: the page of that capture, 1000x28000, put together again from its bars, cells and labels. Rows 400 to 499 and 600 to 699 have no label.
- `replay.cpp`: plays the capture's three different frames (page rows 21070, 13030 and 12790) with the logged times. Then it plays 816 other jumps up the page, all further than the screen shows, leaving out the rows without a label.
- `nightly.txt`: the result on nightly 5632f808a. `pr3005.txt`: the result on dbe261f86 (#3005).

How close it is: the second and third frame have the checksums in the log (29983 and 66456). In the first one, the "5" in the row numbers is shaded slightly differently. Nightly places all three as in the log, and its picture differs from the saved one in 450 of 1,000,000 pixels, 9 of them by more than 16 levels.

To run it, with put.gd's source in `$SRC`:

```
python3 -c "
from PIL import Image
i = Image.open('page.png').convert('RGBA'); r, g, b, a = i.split()
open('page.raw', 'wb').write(b'%d %d\n' % i.size + Image.merge('RGBA', (b, g, r, a)).tobytes())"
g++ -std=c++20 -O2 -I$SRC/src replay.cpp $SRC/src/core/ScrollTracker.cpp -o replay
./replay page.raw
```
