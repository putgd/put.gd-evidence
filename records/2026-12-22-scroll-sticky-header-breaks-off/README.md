# Scrolling capture: an MDN page breaks off when its header starts to stick

A replay for issue #2819. It scrolls MDN's `position` article (Firefox, Kubuntu 26.04, 1500x860 region, 100% scale) down its first screens 150 times, each time with slightly different frame times. Nightly 5632f808a breaks off in 20 of them, and the builds of #3005 (973cf2577, dbe261f86) give the same result in every run.

- `page.png`: the whole article, 1500x9968, as nightly 26.1222.9554 saved it in a capture that went right.
- `steps.txt`: where the page stood over time in three captures that went right (milliseconds, page row). A line with `#` starts a capture.
- `replay.cpp`: builds each frame from the page. Up to row 90 everything scrolls. After that the header (38 rows) and the side bars (left of column 338, from column 1160 on) stay put. Then it feeds the frames to the tracker.
- `breaks-nightly.txt`: the 20 runs that break off. The first number is the run's seed.
- `broken-off-silently.png`: a real capture that broke off at 991 px and gave no warning.

To run it, in this folder and with put.gd's source in `$SRC`:

```
python3 -c "
from PIL import Image
i = Image.open('page.png').convert('RGBA'); r, g, b, a = i.split()
open('page.raw', 'wb').write(b'%d %d\n' % i.size + Image.merge('RGBA', (b, g, r, a)).tobytes())"
g++ -std=c++20 -O2 -I$SRC/src replay.cpp $SRC/src/core/ScrollTracker.cpp -o replay
./replay page.raw steps.txt 0 150 110
```

Arguments: page, steps, first seed, last seed (not included), frames per run. A run is broken off when `image` ends more than 50 rows before `page`. Differences of up to 28 rows are a smaller fault of the same frame: the tracker moves on by a few rows too little.
