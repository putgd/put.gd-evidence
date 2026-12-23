# Kate's line numbers in a scrolling capture (#3263): before and after #3569

**Tested on 2026-12-23.** Before: v26.1223.10659-nightly, the AppImage from the releases page, SHA-256 `8a04ea8e7be472e3ee6d0f3454c641506d0a420ff8c2e7acd32df5a861b28896`. After: 26.1223.10734, the AppImage CI built from #3569's final commit `f6e5d423da9baf325244f41c4702127fdb8ce4a6`, SHA-256 `f9c5213f13fe83334e06cbda12eeb8b8219b9ed79df67a451ac93d6a9ed72e9e`. The captures in Dolphin and Chromium used 26.1223.10922, a test build of nightly with #3611 (33fca8eaf) and #3569 together, commit `07d0f953c4b49d522aaeace0bc70cf4cc75b52d1`, SHA-256 `07cbd7898aa0eb018ad6bfbe435ed5537cd13b9c6cbee74b5603b709646effde`. All content is made up.

**Where.** Kate: a real Kubuntu 26.04 desktop (Plasma on Wayland, 1920×1080). Dolphin and Chromium: a real Aurora 45 desktop (Plasma on Wayland, 1920×1080). Each capture had a window of its own, and the two builds took turns.

## Kate (#3263)

The whole screen, a file of 110 numbered lines. "By hand" is a real wheel device turned one notch at a time. Every line of every picture was compared with screenshots of the same window in pieces 8 px wide (`scripts/kate_strict.py`). `kate-live.txt` has the result of each capture.

Six captures of each kind and build. Within a kind they are all alike.

| Capture | Before | After |
| --- | --- | --- |
| 100%, by hand | numbers and first characters missing in 40 lines (47–86) | all right |
| 100%, auto-scroll | numbers and first characters missing in 40 lines (47–86), text damaged in 9 (51–59) | all right |
| 125%, auto-scroll | numbers missing in 59 lines (36–92, 95–96), first characters in 60 (17–18, 35–92), text damaged in 8 (39–41, 57–59, 75–76) | numbers missing in 10 lines (39–41, 57–59, 76–77, 95–96), first characters in 9 (39–41, 57–59, 75–77), text all right |
| 125%, by hand | numbers missing in 76 lines (35–110), first characters in 58 (35–92) | not repaired: numbers missing in the same 76 lines, first characters in 31, between 53 and 92 |

put.gd warned in none of the 48 captures.

`kate-live-earlier.txt` has 48 more, of the version before the last change (26.1223.10732). Only 100% with auto-scroll was different there: one or two letters were missing in 7 lines (52–58).

The pictures show the same lines before (left) and after (right): `kate-100-by-hand.png`, `kate-100-auto-scroll.png`, `kate-125-auto-scroll.png` and `kate-125-by-hand.png`. The files `kate-<scale>-<h|a><n|m>7.png` are whole pictures: `h` by hand, `a` auto-scroll, `n` before, `m` after. The bar with the file's path is painted over in all of them.

## What is left at 125% by hand

`steps-125-by-hand` has every step of the real window, one wheel notch each. Played through the tracker in this order, with put.gd's bar left out at 1158,995 757×80, both versions lose the numbers in lines 35 to 110, as they do live. Kate rounds the line numbers to whole pixels separately from the text: on every other step the text moves 68 px and the numbers 67.

## Other bugs in the same code, before and after

- **Dolphin, scrolled by hand (#2822).** `dolphin.txt` has six captures each of nightly 26.1223.10743, #3569 alone and #3569 with #3611. 10743 has the same scrolling code that #3569 starts from. All 18 lose their place and warn. The pictures are 1,249 to 4,285 px high on nightly, 1,226 to 2,309 with #3569 and 1,217 to 2,413 with both. The middle is about 1,410, 1,410 and 1,600.
- **A wrong step in Dolphin, not from these changes.** In one capture of nightly and one with both changes, 14 rows are drawn twice. The first step of the list goes 14 rows too far. A recorded capture has the same step, and all versions repeat it exactly. `dolphin-replay.txt` has that and the other replays of 40 recorded captures: #3569 gives the same output as the nightly it starts from.
- `dolphin-earlier.txt` has 34 captures from before: 16 of 26.1223.10659, which is older than #3486, and 18 of builds with #3569. The pictures of that nightly were longer (middle about 2,150 px). What made the difference is not known. It isn't #3569: nightly 10743 stops as early without it.
- **Header colour in a browser pane (#2706).** `header.txt` has three captures each of 26.1223.10659 and of #3569 with #3611. Every capture's steps were played through the versions before and after each change, and the pictures are identical. One capture of the old nightly is 38 px short without a warning, which is #3416. `header-earlier.txt` has three more of each, with 26.1223.10732 as the build with #3569.

## Recordings and cost

- `recordings.txt`: 213 recordings of real pages, at normal speed (`x1`) and with every third frame (`x3`), by hand (`hand`) and with auto-scroll's hint (`hint`). Only pixels differ from nightly. Height, skipped frames, warnings and wrong steps are the same everywhere. The file also has the four recordings that the last change altered, checked against the recorded frames.
- `cost.txt`: instructions per frame on twelve recordings, 0 to 2.7% more.

## Together with #3611

#3611 changes the same tracker and is in nightly now (75dbb3144). The merge of #3569 into that nightly was compared with each change alone:

- 213 recordings by hand, every third frame: 213 of 213 are identical to #3569 alone.
- The five recorded Kate windows come out identical to #3569 alone, and the steps of the six header captures identical to all other versions.
- All 11 groups of scroll unit tests pass.
- 480 drawn lists and 220 drawn jumps behave exactly as in the nightly with #3611 but without #3569.
- The live captures used 26.1223.10922. It has #3611 at 33fca8eaf, one small commit before the version that was merged.

The Kate captures compare with 26.1223.10659, but that is no problem there. The five recorded Kate windows come out the same, pixel for pixel, with that nightly and with the one #3569 starts from.
