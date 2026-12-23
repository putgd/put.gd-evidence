# Quick redact: addresses whose @ was misread, on a real Linux Mint desktop

Tested on 2026-12-23 for put.gd-desktop #3180 and pull request #3233, on Linux Mint 22.3 with Cinnamon (X11) and LibreOffice Calc with the red spelling lines on. All names and addresses are made up.

- **Before:** the CI package 26.1223.10028 nightly, built from `83a494ae8151f909b303eeb8a24f25afcb21b113`, the commit the fix started from.
- **After:** a test-only CI package, 26.1223.10031 nightly, built from `3e05b452be6f13981ca9c61bc73fdf868bdbbe77`, the head of the pull request. It was never published.

12 sheets with 58 addresses each were captured once per build and text engine with put.gd's own editor. Quick redact then covered the email addresses, and a copy was saved.

| Text engine | Addresses | Mostly readable before | After |
| --- | --- | --- | --- |
| Tesseract | 696 | 65 | 49 |
| PaddleOCR (default) | 696 | 74 | 72 |

No address had less of it covered after the change. One cell without an address had 7% more of it covered.

With PaddleOCR, 68 of the 72 addresses that stay mostly readable have a domain that was misread or split. That is not part of this fix (#3220, #2921).

- `mint-tesseract.png` is the sheet with the largest improvement. The outlined addresses are the ones that changed.
- `mint-paddleocr.png` is one of the two sheets where the default engine improved, by one address each.
- `counts.txt` has the counts per sheet. The test script first looked for the cells 27 pixels too high on this desktop. These counts were made again from the saved pictures, with the row positions taken from the grid lines.
