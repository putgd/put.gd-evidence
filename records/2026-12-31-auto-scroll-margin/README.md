# Auto-scroll on a page whose boxes scroll by themselves

Issue: https://github.com/putgd/put.gd-desktop/issues/4583. Pull request: https://github.com/putgd/put.gd-desktop/pull/4595.

A made-up page with six log boxes that scroll by themselves and begin 10 px from the area's left edge. The captured area is 1510 x 720 px and the page is 2841 px high. Chromium on Omarchy (Hyprland, Wayland) in a lab container. Nobody touched the mouse: put.gd's Auto-scroll turned the wheel.

- `before-nightly-26.1231.13002.png`: nightly 26.1231.13002. The wheel turned the first box, the capture ended at the first 720 rows and said it was incomplete. The same in 5 of 5 captures.
- `after-3a30308.png`: the change at 3a30308f4f5594911c0f3649d8059ca51dc4eae0. All 2841 rows, equal to the page row by row, without a warning. The same in 5 of 5 captures.
