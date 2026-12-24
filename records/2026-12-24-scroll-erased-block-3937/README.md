# Scrolling capture #3937 before/after evidence (Keychron Q1 Max)

Live before/after comparison on `aurora-amd` (Aurora Fedora 45, Plasma 6.8.2 Wayland, 1920x1080 @ 100%, Firefox) and replay of the saved `full2` capture, comparing `nightly` (`d67714f13`) against the fix for `putgd/put.gd-desktop#3937`.

- `fig-keychron-live-before-after.png`: live `p1_nightly` (320 px erased white block and tears at `x=640..959`) vs live `p1_fix` (`x=640..959` intact, `mismatched=0`, `skipped=0`, `59.7 fps`).
- `fig-keychron-reviews-before-after.png`: `full2` replay on `nightly` (`d67714f13`, `x=640..959` erased over Customer Reviews) vs live `p1_fix` (`1920x26230`, Customer Reviews intact, `59.7 fps`).
