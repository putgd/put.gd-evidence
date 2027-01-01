# PR #4626 (#4621): Image Editor default single-row toolbar

Before (`26.1231.13071-nightly`, commit `4496b7189088`) and after (`27.101.13170-dev+gd52cd5fab685`, commit `d52cd5fab685b250d63e8266243dad74aa4c23f0`) screenshots on synthetic 320x200 test images in disposable container desktops (1920x1080 display).

## Kubuntu 26.04 (KDE Wayland)
- `kubuntu-before-100.png`: baseline nightly (900 px wide) wraps Undo, Redo, and Fit · 100% onto a second row.
- `kubuntu-after-100.png`: 100% scaling, normal text (1064 px wide) — single row.
- `kubuntu-after-large-text.png`: 100% scaling, 1.25x larger text (`PUTGD_TEXT_SCALE=1.25`, 1306 px wide) — single row.
- `kubuntu-after-scale-125.png`: 125% scaling (`QT_SCALE_FACTOR=1.25`, 1064 px logical / 1330 px physical) — single row.
- `kubuntu-after-scale-150.png`: 150% scaling (`QT_SCALE_FACTOR=1.5`, 1064 px logical / 1596 px physical) — single row.
- `kubuntu-after-scale-150-large-text.png`: 150% scaling + 1.25x larger text (capped at 90% of screen = 1152 px logical / 1728 px physical) — wraps cleanly onto two rows without clipping.

## Ubuntu 26.04 (GNOME Wayland)
- `ubuntu-before-100.png`: baseline nightly (900 px wide) wraps Undo, Redo, and Fit · 100% onto a second row.
- `ubuntu-after-100.png`: 100% scaling, normal text (1064 px wide) — single row.
- `ubuntu-after-large-text.png`: 100% scaling, 1.25x larger text (`PUTGD_TEXT_SCALE=1.25`, 1306 px wide) — single row.
- `ubuntu-after-scale-125.png`: 125% scaling (`QT_SCALE_FACTOR=1.25`, 1064 px logical / 1330 px physical) — single row.
- `ubuntu-after-scale-150.png`: 150% scaling (`QT_SCALE_FACTOR=1.5`, 1064 px logical / 1596 px physical) — single row.
- `ubuntu-after-scale-150-large-text.png`: 150% scaling + 1.25x larger text (Mutter expanded to 1235 px logical) — fits cleanly without clipping.
