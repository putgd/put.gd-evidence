# Issue #4520 / PR #4536 — Recording review Fit percentage on scaled displays

Sanitized desktop verification captures for [put.gd-desktop#4520](https://github.com/putgd/put.gd-desktop/issues/4520) / [PR #4536](https://github.com/putgd/put.gd-desktop/pull/4536).

- **Before (`before-4520-kde-150-open.png`)**: Nightly `26.1231.12896` on Debian 13 KDE Wayland at 150% scale. Recording review opens showing `Fit · 111%` (computed from the initial integer ceiling DPR 2.0) and only corrects to `Fit · 83%` after a click.
- **After KDE (`after-4520-kde-150-open.png`)**: Fix build (`d26a0b25cb`, identical diff to rebased PR head `8d507ed543`, package `dev/putgd:1a164cd219ab-debian13`) on Debian 13 KDE Wayland at 150% scale. Recording review opens directly at `Fit · 83%`.
- **After GNOME (`after-4520-gnome-150-open.png`)**: Fix build (`dev/putgd:9df9d00c7722-ubuntu26.04`) on Ubuntu 26.04 GNOME Wayland at 150% scale. Recording review opens directly at `Fit · 132%` matching `viewer.percent`.
