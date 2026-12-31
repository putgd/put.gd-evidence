# Scrolling capture of Dolphin's file list at 125%, 150% and 175%, final version (#2708)

Hand-scrolled captures of the same list of 171 made-up files, made on 2026-12-31 in Fedora 45
container desktops with Plasma 6.8.4 on Wayland and Dolphin 26.12.0. The screen was drawn by an AMD
Radeon 740M, not by software. Frames came from KDE's screencast and the wheel from KWin's test input.

- Left in the first three pictures: nightly at commit 008c1c1460.
- Right in the first three pictures, and both halves of the last: pull request putgd/put.gd-desktop#4458 at commit 016e6ac010.

| Picture | Shows |
| --- | --- |
| `before-after-125.png` | The whole saved picture at 125%. Nightly lost its place at 1303 of 4738 rows and warned. The pull request saved the whole list. |
| `before-after-125-dates.png` | Sizes and dates from the top of two captures at 125%. Nightly cut into many dates; the pull request did not in this capture. |
| `before-after-175-names.png` | File names at 175%. Nightly left short grey pieces of the edge of Dolphin's floating status bar in the names; the pull request did not in this part. |
| `remaining-flaws-150.png` | The worst that is left, at 150%. On the left, grey pieces of the status bar's edge in file names, from the capture with the most of them. On the right, dates with small cuts, from the capture with the most of them. |

The pictures are cropped and placed side by side, not scaled or retouched. This replaces the record
`2026-12-31-2708-dolphin-fractional`, which shows an earlier version of the pull request.
