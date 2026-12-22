# Quick redact and the check before an upload read small text at full size

Evidence for putgd/put.gd-desktop#2851 and the change that fixes it. Every address, number, key and token in the pictures is made up.

"Covered" means that no letter pixel of the item is left in the saved or uploaded picture. "Before" is the published put.gd 26.1221.9027 with PaddleOCR, the default engine.

## Coverage

| Pictures | Items | Before | After | Tesseract |
| --- | ---: | ---: | ---: | ---: |
| The 28 published pages from #2851 | 439 | 255 | 435 | 432 |
| Ordinary screens, 1366x768 to 3840x2160, light and dark, 11 to 20 px, plus large text | 2,663 | 1,186 | 2,598 | 2,406 |
| 40 pages with one private item each | 40 | 30 | 40 | 40 |
| 24 pages with nothing private: false marks | | 2 | 0 | 0 |

The four items left on the 28 pages are the ends of a dash in the first or last line of a private key (at most 1.7% of the line's pixels).

## The check before an upload, set to Warn

The answer was always Redact and upload. The picture was judged as the server received it.

| Pages | Before | After | Tesseract |
| --- | ---: | ---: | ---: |
| One private item each, 1920x1080: went up without a question | 1 of 20 | 0 of 20 | 0 of 20 |
| One private item each, 2200x1400: went up without a question | 8 of 20 | 0 of 20 | 0 of 20 |
| Published pages at 1920x1080: items covered | 311 of 408 | 405 of 408 | 399 of 408 |
| Published pages at 2200x1400: items covered | 224 of 408 | 403 of 408 | 403 of 408 |

The items left on the published pages are again ends of a dash in private key lines, at most nine pixels each.

## Time and memory

Intel Core i5-6500T (4 cores, 2015), nothing else running, median of three runs (two for the dense pages). The limits are 16 s of reading, a 20 s deadline and 320 MiB.

| Page | Before | After | Tesseract | Memory before | Memory after |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1366x768, 12 px | 0.9 s | 1.4 s | | 127 MiB | 195 MiB |
| 1920x1080, 12 px | 1.1 s | 2.0 s | 2.1 s | 131 MiB | 176 MiB |
| 2560x1440, 12 px | 1.1 s | 3.9 s | | 132 MiB | 245 MiB |
| 3840x2160, 14 px, 23,000 characters | 0.4 s | 6.7 s | 5.4 s | 126 MiB | 233 MiB |
| 3840x2160, 14 px, wall to wall | 0.5 s | 13.8 s | 11.5 s | 114 MiB | 233 MiB |
| 3840x2160, 10 px, wall to wall | 0.5 s | 16.4 s, stopped at the limit | 15.4 s, stopped at the limit | 121 MiB | 233 MiB |

The old numbers are low because almost nothing was read: 341 of about 23,000 characters on the first 4K page, and none on the dense ones.

## When reading stops at its limit

The limit was lowered from 16 s to 1.5, 2.2 and 3 s in a test build.

- The check before an upload stopped and asked on all three 4K pages (an address near the top, one at the bottom, nothing private), with the reason that part of the image was not read. Nothing was uploaded.
- Quick redact kept the marks it had found: 8, 10 and 44 of 90 items as the limit rose. The editor doesn't say that it stopped early (putgd/put.gd-desktop#2880).

## Files

- `page.png`: a 3840x2160 page of ordinary 14 px text with 90 private items.
- `saved-before.png`: Quick redact and Save a copy with the published version. 3 of 90 covered.
- `editor-on-plasma.png`, `saved-after.png`: the same with the change, done with a real pointer and keyboard on a Plasma Wayland desktop. 85 of 90 covered. The five left are the same secret followed by a comma (putgd/put.gd-desktop#2877).
- `before-after.png`: part of both saved files. The outlines show where the private items are.
