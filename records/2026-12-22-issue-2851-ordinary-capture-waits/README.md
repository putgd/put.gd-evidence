# The wait on ordinary captures before and after full-size reading

More evidence for putgd/put.gd-desktop#2851. The accuracy numbers and the time to read dense pages are in the record `2026-12-22-issue-2851-full-size-reading`.

Whole app without a window, Intel Core i5-6500T (4 cores, 2015), nothing else running, median of three runs. "Before" is the published put.gd 26.1221.9027. "After" is the package that CI built from commit d048367c7 of putgd/put.gd-desktop#2873; the later commit only changes how lines are put together and matched. Both use PaddleOCR.

"Held" is how much longer the upload takes to reach a local server with the check on than with it off. Quick redact is the time from the command to the marks.

| Capture | Upload held, before | Upload held, after | Quick redact, before | Quick redact, after |
| --- | ---: | ---: | ---: | ---: |
| wiki-1920x1080 | 0.99 s | 1.68 s | 0.81 s | 1.33 s |
| news-1920x1080 | 0.76 s | 1.59 s | 0.59 s | 1.26 s |
| wiki-800x600 | 0.72 s | 0.79 s | 0.57 s | 0.64 s |
| wiki-2560x1440 | 1.05 s | 2.24 s | 0.83 s | 1.73 s |
| scr-2560x1440-14-light | 1.29 s | 3.48 s | 1.24 s | 3.13 s |

`runs-before.json` and `runs-after.json` hold every run: the capture (`f`), the step (`off`, `on` or `redact`), and the seconds with the result.

`wiki` is a public encyclopedia article, `news` a public page made mostly of links, and `scr` a made-up page full of 14 px text.

On a Ryzen 5 PRO 8500GE desktop computer, `wiki-1920x1080` holds the upload for 0.60 s after the change and `wiki-800x600` for 0.30 s.
