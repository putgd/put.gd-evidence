# Scrolling capture of KDE's Open dialog at 125%, 150% and 175%: holes in rows, and an early stop

Hand-scrolled captures of 171 made-up files in KDE's own Open dialog (details list), made on
2026-12-31 in Fedora 45 container desktops with Plasma 6.8.4 on Wayland. The screen was drawn by an
AMD Radeon 740M, not by software. Frames came from KDE's screencast and the wheel from KWin's test
input. The pointer rested over the list. put.gd was built from commit 016e6ac010. Nightly at
008c1c1460 saved the same pictures, byte for byte, in all three captures at each scale.

| Picture | Shows |
| --- | --- |
| `file-window-holes-150-125.png` | Holes in the text of rows that were highlighted under the pointer. Left and middle: names, sizes and dates at 150%. Right: sizes and dates at 125%. put.gd gave no warning. |
| `file-window-icons-175.png` | Two parts of a capture at 175%. Most file icons are missing or cut, and one name has a hole. |
| `file-window-stops-175.png` | The whole saved picture at 175%. It ends after 2501 rows, and put.gd warned. |

The first two pictures are cropped and placed side by side. Nothing is scaled or retouched.
