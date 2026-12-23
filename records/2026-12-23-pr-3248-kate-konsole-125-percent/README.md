# #3248: scrolling capture of Kate and Konsole at 125%

**Tested.** Pull request #3248 at `27c8ec1b47e65e31d27b10c35f661a3fc5e2149a`, with CI's AppImage 26.1223.10070 (merge commit `d7127982eef3768405633656e3c8cc8dab064678`, SHA-256 `1255412c8fef9688f1577c880a5c50117afe8f978bb935d34e2e5d97777aa7be`). Compared with nightly 26.1222.9898 (`b452be0fce6058181dd4ad26236c370ceead77c2`).

**Where.** k72's own desktop, Kubuntu 26.04, Plasma on Wayland, 1920×1080 at 125%, on 2026-12-23. The text is made up. Its font is Noto Sans Mono 10, so a line is 22.5 px high. "By hand" is real wheel input, one notch (three lines) at a time. The reference for each picture is put together from still screenshots of the same page.

| Capture | Nightly | With #3248 |
| --- | --- | --- |
| Kate, 110 lines, by hand | 2,580 px, scrambled, "Lost track of the page" | 2,490 px as the reference, every line whole and in order |
| Kate, 110 lines, auto-scroll | gives up, page lost | 2,490 px as the reference, every line whole and in order |
| Kate, 300 lines, by hand | not run | 6,765 px as the reference, so no drift over 100 notches |
| Konsole, 145 lines, by hand | not in this record | 3,283 px (reference 3,282), every line whole and in order |
| Konsole, 145 lines, auto-scroll | not in this record | 3,283 px, every line in order; 11 lines miss their first digit (#3257) |
| Whole screen with Kate, by hand | 2,205 px, lines mixed up, page lost | 2,790 px, every line in order; line numbers and part of the first digit missing after the first screen (#3263) |
| Whole screen with Kate, auto-scroll | 2,790 px, first digit damaged on about half of the lines | the same as nightly |

`before-after.png` shows the top of the first row's two pictures. `line-numbers.png` shows #3263 by hand: nightly at 100%, the change at 100%, nightly at 125%, the change at 125% (the change's pictures there are from an earlier build of the pull request, `9ce36e3d5`).

`scores.txt` compares each picture with its reference line by line. Lines counted as "bad" there are the mouse pointer in the reference (Kate, every 24 lines), Konsole's blue mark at the left edge, and the missing digits above.

**Without a desktop**, on nixos66: `replay-and-simulation.txt` has the result of the ten test groups, of 213 recorded captures and of 7,628 simulated captures beside a video, all compared with nightly's tracker. `recordings-that-changed.txt` lists the 15 recordings that came out differently, nightly first.
