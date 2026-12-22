# Scrolling capture: jumps on a page with very small text

A replay for pages whose rows look alike and whose letters are only 7 px wide. put.gd still joins some far jumps there at a wrong place, also with #3005.

- `jumps.cpp`: draws a page of 100 numbered rows (40 px each), takes one 1000x720 frame at one place and one at another, and gives both to the tracker. It does that for 323 jumps, 207 of them further than the screen shows. It prints every jump that was joined at a wrong place, then the counts.
- `page-top.png`: the first six rows of the page with letters 7 px wide and 12 px high.
- `nightly-*.txt`: the result on nightly 5632f808a. `pr3005-*.txt`: the result on dbe261f86 (#3005). `7x12` means letters 7 px wide and 12 px high.

To run it, with put.gd's source in `$SRC`:

```
g++ -std=c++20 -O2 -I$SRC/src jumps.cpp $SRC/src/core/ScrollTracker.cpp -o jumps
./jumps 7 12
```

Arguments: letter width, letter height, and a file name if you want the page as a picture (`page.ppm`).
