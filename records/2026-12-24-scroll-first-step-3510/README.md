# Issue #3510 — Hand-scrolled look-alike list joins (before and after)

Live alternating captures on Aurora Fedora 45 (KDE Plasma Wayland) in a Dolphin Details-view folder of 200 numbered files (`0000 Test file.txt` through `0199 Test file.txt`, identical size and timestamp on every file), using quick hand-wheel flicks.

- **Before (`26.1224.11523-nightly`, `2977741379`)**: `before-nightly-fast-02.png` — silent 10-row (520 px) wrong join repeating rows `0007` through `0016` with `mismatched=0` and `orderUnsure=0`.
- **After (PR #3955, `43c697f92afa`)**: `after-fix-fast-01.png` — rows `0000` through `0024` in exact order with 0 wrong joins, 0 duplicates, and 0 off-grid rows across all 6 alternating pairs.
- **Side-by-side**: `before-after-dolphin-live.png`.
