# Dolphin's numbered list: 26.1221.9027 and nightly 26.1223.10101 side by side

Live captures for [issue 2822](https://github.com/putgd/put.gd-desktop/issues/2822): scrolling by hand through 200 numbered files in Dolphin's Details view.

**Result:** both builds lose the page in all 9 captures each, and both warn. The nightly loses it earlier. Its place is first lost after 32 to 468 px (middle value 116 px), with 9027 after 220 to 1,092 px (middle value 624 px). Of the 81 possible pairs of one capture from each build, the nightly is worse in 76, equal in 2 and better in 3.

## Setup

- A real desktop: Aurora (Fedora 45), Plasma on Wayland, 1920x1080 at 100%, 23 December 2026, 09:10 to 09:32 UTC. The two published AppImages, in turn, each with a new private profile.
- 200 files, `0000 Test file.txt` to `0199 Test file.txt`. The list starts at its top in every capture.
- The selection is 1418 x 905 px at 300,101: the file list with its column headings and the status area. The right picture is 1418 x 10,460 px.
- The same recorded wheel movements every time (`dolphin-wheel-replay.json`: seconds, direction). They were sent on time to within a millisecond, and Dolphin reached file 0199 in every capture.
- **Order and windows differ between two parts.** Captures 1 to 3 of each kind ran in pairs: a new Dolphin window, then 9027, then the nightly in the same window. Captures 4 to 6 (old dates only) each had a new window, and the order was swapped from pair to pair. This second part is the fairer one, and it shows the same direction with a smaller gap: 1,092, 468 and 1,082 px for 9027, against 171, 468 and 291 px.
- **All files get the same date before each pair**, because Dolphin shows it in every row: `touch -d "-12 minutes"` ("fresh", three captures per build) or `touch -d "2026-12-21 12:42:39"` ("old", six captures per build). Without this, two series on different days compare different lists.

## Numbers

| Dates | Build | Place first lost after (px) | Files saved of 200 |
| --- | --- | --- | --- |
| fresh | 9027 | 624 · 1,092 · 220 | 28 · 40 · 37 |
| fresh | 10101 | 116 · 156 · 72 | 29 · 43 · 18 |
| old | 9027 | 344 · 468 · 624 · 1,092 · 468 · 1,082 | 23 · 82 · 28 · 52 · 40 · 37 |
| old | 10101 | 72 · 32 · 72 · 171 · 468 · 291 | 18 · 17 · 18 · 23 · 25 · 61 |

"Place first lost" is the position in the list when the first frame is skipped. The number of files saved depends a lot on whether put.gd happens to find its place again, so it is the weaker measure.

What the logs show: one wheel step of the list often arrives as moves of 8, 24, 40, 44, 28 and 12 px. 9027 placed all six wherever it got them. In three of its nine captures the nightly placed the first three and then skipped the next frame as `ambiguous`.

What this doesn't say: which change between the two builds made it worse. Feeding the same pictures only to the matching code (`ScrollTracker`) of both versions gave the same results, so that test can't show the difference.

## Files

- `comparison.txt`: one line for each capture, made by `dolcmp.py` from the logs.
- `captures.jsonl`: the results as put.gd reported them.
- `dol-*.log.gz`: put.gd's capture logs.
- `saved-10101-old-1.png`, `saved-9027-old-4.png`: one saved picture of each build.
- `dol.py`, `doldates.sh`, `dolall.sh`, `dolmore.sh`: the scripts. They also use small helpers for the lab's mouse and screen, which are not here.
