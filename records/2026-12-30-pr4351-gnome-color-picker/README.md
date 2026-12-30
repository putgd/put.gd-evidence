# PR #4351: GNOME Color Picker on-demand 64x64 tile

Sanitized live GNOME Shell 50.1 (Ubuntu 26.04 Wayland) before/after Color Picker magnifier screenshots for [`putgd/put.gd-desktop#4351`](https://github.com/putgd/put.gd-desktop/pull/4351), verified at exact head `570dac086359466604424bce8167f533cf537312` against `origin/nightly` (`putgd` extension v34 vs v35).

All images show synthetic test patterns only.

## Images

- `before_1.0x_magnifier.png` / `after_1.0x_magnifier.png`: Color Picker 9x9 magnifier, swatch, and `#E84A27` `(480, 540) px` readout at `1080p @ 1.0x` over a synthetic pixel-art target (v34 full-frame vs v35 64x64 tile).
- `before_1.5x_magnifier.png` / `after_1.5x_magnifier.png`: Same synthetic pixel-art target at `1080p @ 1.5x` HiDPI (`#E84A27`, `(480, 540) px`, `(320, 360) logical px`).
- `before_dual_mon1_br_corner.png` / `after_dual_mon1_br_corner.png`: Bottom-right corner of Monitor 1 in a mixed-DPI dual-monitor layout (`1080p @ 1.0x` + `1080p @ 1.5x`, `#E58611`, `(1918, 1078) px`, `(3199, 719) logical px`). All 36 in-monitor cells and 27 right-edge out-of-stage cells match; the strip below `y = 1080` is unrendered L-shaped dead space beneath the shorter `1.5x` monitor (`0` RGB and `0` RGBA diffs when comparing full-frame vs 64x64 crop on the same `frozen.texture`).
