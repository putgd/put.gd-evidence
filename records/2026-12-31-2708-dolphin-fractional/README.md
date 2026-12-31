# Scrolling capture of Dolphin's file list at 125% and 150% (#2708)

Hand-scrolled captures of the same list of 171 made-up files, made on 2026-12-31 in Fedora 45
container desktops with Plasma 6.8.4 on Wayland and Dolphin 26.12.0. The screen was drawn by an AMD
Radeon 740M, not by software. Frames came from KDE's screencast and the wheel from KWin's test input.

- Left in every picture: nightly at commit 008c1c1460.
- Right in every picture: pull request putgd/put.gd-desktop#4458 at commit aeb0bbf6b9.

| Picture | Shows |
| --- | --- |
| `before-after-125.png` | The whole saved picture at 125%. Nightly lost its place at 1303 of 4738 rows and warned. The pull request saved the whole list. |
| `before-after-125-dates.png` | Sizes and dates from the top of two other captures at 125%. Nightly cut into many dates; the pull request did not. |
| `status-bar-marks-150.png` | A known remaining fault at 150%. Short grey pieces of the edge of Dolphin's floating status bar stay in some file names. This is one of the captures with the most of them. The nightly capture beside it has none. |

The pictures are cropped and placed side by side, not scaled or retouched.
