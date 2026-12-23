# Old scrolling-capture bugs, tried again on nightly 26.1223.10437: Budgie and Omarchy

**Tested.** v26.1223.10437-nightly (`dfba76a1fddf652432d41ecf26d40020a3b43749`), the AppImage from the releases page. Where it says so, also the stable v26.1221.9027 and nightly v26.1223.10101. All content is made up.

**Where.** Fresh virtual machines on nixos66, 2026-12-23, 13:27Z to 14:43Z (07:27 to 08:43 CST), 1280×800 at 100%: Fedora 45 with Budgie on labwc 0.20.2, and Omarchy with Hyprland 0.57.2. The runs on real Plasma desktops are in the record `2026-12-23-old-capture-bugs-round-2`.

| Issue | Folder | What it shows |
| --- | --- | --- |
| #2821 | `budgie/plain60-*`, `omarchy/plain60-*` | The issue's own GTK 4 list with 60 rows, by hand. No stripe in 12 of 12 |
| #2821 | `budgie/plain100-*`, `omarchy/plain100-*` | The list with 100 rows. Stripe at columns 1112 to 1119 in 12 of 12. `stripe-100-rows.png` |
| #2821 | `omarchy-9027` | The same list with 9027: the same stripe in 2 of 2 |
| #2828 | `budgie/plain100-*`, `omarchy/plain100-*` | Nothing over the page: all 100 rows are saved in 12 of 12 |
| #2828 | `omarchy-card` | A notification with put.gd's old warning text over the page: only the first 720 of 4,000 px are saved, 6 of 6 with 10437 and 4 of 4 with 9027 |
| #2819 | `budgie/sticky60-*`, `omarchy/sticky60-*` | The issue's list with a fixed header and footer. Only the first 720 of 2,480 px are saved, 12 of 12 |
| #3447 | `dolphin` | Auto-scroll of 240 files in Dolphin on Budgie, 5 captures each with 10437 and 9027 in turns, then 1 with 10101. All 11 are wrong. `dolphin.txt`, `repeated-rows.png` |
| #3447 | `dolphin-first-set` | The captures that count from an earlier set: runs 2, 3, 7, 9 and 13. Run 1 began 39 px lower |

`*-reference.png` and `dolphin/reference.png` are the same pages put together from screenshots of the desktop. Each capture has put.gd's own result (`.json`), and the Dolphin captures also have its trace (`.log.gz`).

**What doesn't count as a difference.** put.gd's bar lies over the bottom right corner of the last screen, and put.gd fills that corner in. On Omarchy the mouse pointer is in the pictures, which is #2831.

**What was left out**

- Dolphin, first set: runs 4, 5, 6, 8, 10, 11 and 12. An old notification on the screen made the script select an area 101 px too far right, so it reached past Dolphin's window. The second set has a fixed area and starts only when it looks exactly like the page.
- Omarchy, a first run with the notification: this Omarchy hides notifications over a full-screen window, so nothing covered the page. The two 9027 captures of that run are the ones in `omarchy-9027`. In `omarchy-card` the list is an ordinary window, and the notification was sent with `notify-send`.

**How the Dolphin pictures were judged.** `scripts/judge.py` finds each row of files in the picture and looks for the same row in the reference, with at most 1% of its pixels clearly different. A row that's slightly damaged isn't recognised and is counted as "damaged or cut". Row numbers in the `.txt` files start at 0.
