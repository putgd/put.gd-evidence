# Old capture bug retried on nightly 10101: scrolling Firefox by hand on Linux Mint

Retest of [#1558](https://github.com/putgd/put.gd-desktop/issues/1558).

- **Build:** published nightly 26.1223.10101 (`v26.1223.10101-nightly`), AppImage, checked against `SHA256SUMS`. Every run checked commit count 10101 and a clean tree through `diagnostics`.
- **Host and session:** `m74`, the real desktop, Linux Mint 22.3, Cinnamon 6.6.9 on X11, 1920x1080, Firefox 162.0.1 in a new profile, signed in nowhere.
- **When:** 2026-12-23, 08:42Z to 09:31Z (02:42 to 03:31 CST).
- **Input:** a real `uinput` wheel: groups of one to five notches with pauses at the usual pace, five notches every 0.25 seconds when fast, and one short scroll back up. The capture is 1,896 x 917 px and put.gd's limit is 30,000 rows.

## Result: no capture ended early, 39 of 39

| Page | Captures | Lost its place at the end | Picture |
| --- | ---: | ---: | --- |
| GitHub pull request 1398, usual pace, rows 0 to 30,000 | 5 | 0 | every compared strip right |
| the same, fast | 3 | 0 | every compared strip right |
| the same, rows 10,200 to 40,200 | 2 | 0 | right; the first strip holds GitHub's sticky title |
| the same from the top, at 30 frames a second | 5 | 0 | every compared strip right |
| Stack Overflow 11227809, rows 0 to 30,000 | 6 | 0 | see below; run 3 was not compared |
| the same, at 30 frames a second | 3 | 0 | see below |
| Stack Overflow, row 25,000 to the end | 6 | 0 | see below |
| Made-up page of tall scaled diagrams, usual pace, fast, and at 30 frames a second | 9 | 0 | every compared strip right |

One Stack Overflow run (`web-so-25000-usual-1`) lost its place for 0.4 seconds near row 48,460 and found it again by itself; its picture reaches the end of the page.

"At 30 frames a second" (`web30-*`): put.gd asks for 60 and goes down to 30 when the machine cannot keep up. The script stopped and continued its own capture process for four seconds before the page moved, until that had happened. `sourceRate` in `inspect.json` shows it.

## How the pictures were compared

The page was also read screen by screen from plain screen pictures. Strips of 64 rows of the text column were then compared with the saved picture (`judge` in `scripts/web.py`; `right` of `bands` in `result.json`).

Stack Overflow moves its own text while it is read: advertisements open and close. `weblay-so-25000-usual-1/layouts.json` has the position of every paragraph during a capture: the text moved by -67, +50, -50 and +17 rows, once at row 48,460. The strips that differ in the Stack Overflow runs come from such moves as far as they could be checked. In `web-so-0-usual-8` the text is 350 rows lower from row 3,136 on while the sidebar in the same rows is exactly in place, which a wrong join of whole frames cannot do. In `web-so-25000-usual-2` seven rows are gone near row 830; there is no record of the page for that run, so the cause is not proven. Three more runs with the record did not repeat it.

## Files

`summary.txt` has one line per run. Per run: `result.json`, `inspect.json`, `trace.log.gz` and, for some, `artifact.png`. Pictures of Stack Overflow are left out because of the advertisements in them. `web-so-0-usual-1` and `-2` and the first `web-so-25000-usual-1` in the summary are failed starts of the test script.
