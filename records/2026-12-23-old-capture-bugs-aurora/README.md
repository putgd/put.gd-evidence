# Old capture bugs retried on nightly 10101: Dolphin and pinned headers on Aurora

Retest of [#2822](https://github.com/putgd/put.gd-desktop/issues/2822) and
[#2706](https://github.com/putgd/put.gd-desktop/issues/2706).

- **Build:** published nightly 26.1223.10101 (`v26.1223.10101-nightly`), AppImage, checked against `SHA256SUMS`. Every run checked commit count 10101 and a clean tree through `diagnostics`.
- **Host and session:** `aurora-amd`, the real desktop, Aurora testing-45.20261215.8 (Fedora 45), KWin 6.8.4 Plasma Wayland, 1920x1080 at 100%. Frames come from `kde-screencast`, input from `kwin-fake-input`.
- **Apps:** Dolphin 26.12.0, Chromium 159.0.8154.112 and Firefox 162.0.2 (both Flatpak).
- **When:** 2026-12-23, 07:36Z to 07:53Z (01:36 to 01:53 CST).
- **Isolation:** own configuration, state, cache and archive per run, and a runtime folder of its own; no upload destination.
  The runs shared one data folder (history and previews), the account's default one, which was empty before.

## Dolphin, numbered file names (#2822): still there, 6 of 6

`dol-files-N`: 200 files `0000 Test file.txt` to `0199 Test file.txt`, Details view, manual capture. The
wheel movements are the recording of the original report (`scripts/dolphin-wheel-replay.json`), sent through a
real `uinput` wheel. The whole list is 1,418 x 10,460 px. Every run lost its place and saved 937 to 1,381 px.
`dol-varied-N` is the control with varied names: 3 of 3 saved all 10,460 px without a warning.

`missing` in `result.json` comes from text recognition. In the varied runs it lists names that were misread, not
names that are gone. `dol-files-1` was read before a fix to that check, so use its picture and height, not its list.

## Pinned header and footer (#2706)

`pin-BROWSER-pane-N`: automatic capture of a made-up chat page with 240 numbered rows, with the header, footer and
side panes in the selection. `pin-BROWSER-body-N`: only the scrolling part. `pinbr-*/reference.png` is the page put
together from plain screen pictures. `result.json` has the counts: `pinRows` and `pinPixels` are header-coloured
pixels where the page has something else, `wrongPixels` is every pixel that differs by more than 24.

| Run | Header-coloured pixels in the rows | Rows of pixels touched | Numbered rows readable | Size (right size) |
| --- | ---: | ---: | --- | --- |
| chromium-body-1 | 0 | 0 | 240/240 | 1210 x 9600 (x 9600) |
| chromium-body-2 | 0 | 0 | 240/240 | 1210 x 9600 (x 9600) |
| chromium-pane-1 | 3,210 | 9 | 240/240 | 1620 x 9718 (x 9718) |
| chromium-pane-2 | 2,460 | 8 | 240/240 | 1620 x 9718 (x 9718) |
| chromium-pane-3 | 3,474 | 10 | 240/240 | 1620 x 9718 (x 9718) |
| chromium-pane-4 | 5,410 | 19 | 240/240 | 1620 x 9718 (x 9718) |
| chromium-pane-5 | 3,474 | 11 | 240/240 | 1620 x 9718 (x 9718) |
| firefox-body-1 | 0 | 0 | 240/240 | 1225 x 9600 (x 9600) |
| firefox-body-2 | 0 | 0 | 240/240 | 1225 x 9600 (x 9600) |
| firefox-pane-1 | 7,452 | 25 | 240/240 | 1620 x 9718 (x 9718) |
| firefox-pane-2 | 6,058 | 15 | 240/240 | 1620 x 9718 (x 9718) |
| firefox-pane-3 | 7,153 | 23 | 240/240 | 1620 x 9718 (x 9718) |
| firefox-pane-4 | 8,281 | 26 | 240/240 | 1620 x 9718 (x 9718) |
| firefox-pane-5 | 7,760 | 25 | 240/240 | 1620 x 9718 (x 9718) |

Still there in both browsers, 5 of 5 each. The body-only pictures have none. In Firefox a few pixels per row differ at the
right edge as well (about 2,000 in all); that is its scrollbar, which fades in and out.

## Files

Per run: `artifact.png` (what put.gd saved), `start.png` and `after.png` (the desktop), `inspect.json`,
`result.json`, `trace.log.gz` (the capture log). `scripts/` has what drove the runs.

Two earlier Chromium attempts are not in the record: put.gd's own window covered the page before the capture
started, so they tested nothing. Two Firefox attempts are left out too: its sandbox could not open the page, so
no capture started.
