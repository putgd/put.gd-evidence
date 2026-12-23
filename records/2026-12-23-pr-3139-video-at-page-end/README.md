# A playing video at a page's end, nightly against PR #3139

Checks put.gd-desktop [PR #3139](https://github.com/putgd/put.gd-desktop/pull/3139) (issue [#3068](https://github.com/putgd/put.gd-desktop/issues/3068)) on a real desktop: does a scrolling capture save a video near a page's end without holes?

**Result:** with the change every video is complete, 8 of 8. Nightly leaves holes in 7 of 11.

![The ends of three pages, saved by nightly and with the change](page-ends.png)

- **Date:** 2026-12-22, 23:48 UTC to 2026-12-23, 00:03 UTC.
- **Desktop:** Omarchy 4.6.0 (Hyprland), Chromium in kiosk mode, in a lab guest.
- **Nightly:** 26.1222.9898 (`b452be0fc`), the AppImage from the release.
- **Change:** 26.1222.9899-dev (`6b037d1f2`), the AppImage of CI run [51184816236](https://github.com/putgd/put.gd-desktop/actions/runs/51184816236). It is nightly's commit plus the change.

## What was captured

Twelve pages of 22 to 33 rows, 40 px each, in a region of 1000 by 720 px, scrolled by put.gd's auto-scroll. A WebM video of 432 by 240 px ([film.webm](film.webm)) plays in a loop and ends 40 px above the page's end. Every page was captured once with each build.

White lines run through the video at uneven distances. A spot of 8 by 8 px that should hold a piece of a line and has none is empty: put.gd filled it with a colour from beside it. Each video has 860 such spots.

The page around the video is known to the pixel, so it is compared with what the page shows.

## Results

| Page | Nightly: empty spots in the video | Nightly: wrong pixels beside the video | Change: empty spots | Change: wrong pixels |
| --- | --- | --- | --- | --- |
| 22 rows | not judged | | not judged | |
| 23 rows | 62 | 150 | not judged | |
| 24 rows | 0 | 0 | 0 | 0 |
| 25 rows | 0 | 0 | not judged | |
| 26 rows | 51 | 1,440 | 0 | 0 |
| 27 rows | 375 | 5,528 | 0 | 0 |
| 28 rows | 0 | 0 | not judged | |
| 29 rows | 44 | 1,368 | 0 | 0 |
| 30 rows | 126 | 2,700 | 0 | 0 |
| 31 rows | 0 | 0 | 0 | 0 |
| 32 rows | 94 | 4,062 | 0 | 0 |
| 33 rows | 291 | 5,506 | 0 | 0 |

- **Not judged** are 5 pictures with the wrong height, where put.gd lost its place on the page. That is a different fault ([#3152](https://github.com/putgd/put.gd-desktop/issues/3152)): the rows look alike and a picture plays among them.
  - With the change, 4 pages have a frame that was placed 159 to 636 px off.
  - On nightly, 1 capture lost the page and stopped 52 px before its end. An earlier run of nightly with another video had a frame placed 640 px off on 2 of 6 pages.
  - The change can't be the cause, because it only runs once all frames are placed.
- **More than one picture of the video** is in some of the saved videos, on both builds. The change doesn't address that.

## Files

- `nightly/`, `change/`: the saved pictures. `frames.log` is put.gd's log of all twelve captures, one after the other.
- `page-ends.png`: the ends of three pages from both builds, with a red frame round what is empty.
