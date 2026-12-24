# Issue #3942 — Returning top header in scrolling captures

Before and after live captures on Plasma 6.6.6 Wayland (Firefox, alternating `origin/nightly` `64d875dbc` vs fix `ce47a18b8`):

- `logitech-dark-before.png` / `logitech-dark-after.png`: Logitech MX Mechanical dark section (live pair 2)
- `logitech-reviews-before.png` / `logitech-reviews-after.png`: Logitech MX Mechanical reviews section (live pair 3)
- `headroom-before.png` / `headroom-after.png`: Headroom.js demo CSS section (live pair 3)

Differences across all 213 saved recordings (426 runs = 213 recordings x hand + hint; 420/426 bit-identical, 4 Chrome MDN recordings differ by 4–11 px along a 1 px sidebar border, top = baseline, bottom = fix):

- `r213-chrome-mdn-continuous.png` (8 px at `x=1375`)
- `r213-chrome-mdn-notch.png` (4 px at `x=279`)
- `r213-chrome-mdn-notch-downupdown.png` (8–11 px stray tick removed at `x=1375`)
- `r213-chrome-mdn-notch-splice.png` (4 px at `x=279`)
