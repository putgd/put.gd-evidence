# The simulation behind #3226, #3241 and #3242

Written by Claude Opus 5.6 on behalf of Patrick Hudson. These programs give frames to put.gd's own scroll tracker (`src/core/ScrollTracker.cpp`). They need no Qt and no desktop.

## Set up

Put these files in a folder `rig/`. Beside it, make two folders with put.gd's source: `nn/` (nightly) and `pr/` (the changed version). Then, in `rig/`:

```sh
gunzip page.raw.gz
ffmpeg -i film2.webm -f rawvideo -pix_fmt rgba film.raw
g++ -std=c++20 -O2 -w films.cpp -o films.bin && g++ -std=c++20 -O2 -w films2.cpp -o films2.bin
mkdir films && ./films.bin && ./films2.bin
```

`page.raw` is the test page: 33 rows of 40 px, 1000 px wide. `film2.webm` is the video of the desktop captures. The two programs write the nine videos to `films/`.

## Short captures, frame by frame: `all.cpp`

One tracker per program. Run it in `rig/`:

```sh
g++ -std=c++20 -O2 -w -I../pr/src all.cpp ../pr/src/core/ScrollTracker.cpp -o all
./all real 6 0 1            # video, stride, part, number of parts
SC=2 ./all soft 20 0 1      # the page and the video at twice the size
```

Each line is one capture: `RIGHT`, `MISSED` (a frame is left out), `STOPPED` (the last frame is left out) or `WRONG` (a frame at a wrong place), with the wrong frames after it. Stride 6 gives 794 captures per video, stride 20 at twice the size gives 363. `ONLY="page28 24"` runs one capture and prints its distances.

## Finished pictures: `pics.cpp`, `caret.cpp`, time: `t4k.cpp`

These compare two trackers in one program. The second one is compiled with another namespace. Run them in the folder above `rig/`:

```sh
g++ -std=c++20 -O2 -c nn/src/core/ScrollTracker.cpp -o a.o
g++ -std=c++20 -O2 -Dputgd=putgd_b -c pr/src/core/ScrollTracker.cpp -o b.o
g++ -std=c++20 -O2 -w -I. rig/pics.cpp a.o b.o -o pics
./pics 2 720 soft           # 200%: scale, height of the area at normal size, video or none
./pics 4 540 none           # 3840 by 2160
```

`caret.cpp` takes 0 to 3: nothing, a blinking caret, a picture of 24 px, one of 96 px. At 4K, `pics` needs up to 1.6 GB of memory.

`../simulated-200-percent/` and `../simulated-4k/` hold what `pics` printed.
