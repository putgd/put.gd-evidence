# Scrolling capture on Wayland leaves gaps in the line under the page header

Crops of two real scrolling captures of put.gd's public user guide on Kubuntu Wayland (KWin, Intel HD 530), 2026-12-31. The build is nightly `00d5e43357` plus code that records the frames.

- `header-line-gaps.png`: the page header in both captures, at its real size. The upper capture went down, back up to the top and down again. The lower one went down once.

6 of 7 captures that returned to the top had the gaps, and 0 of 10 that went down once.
