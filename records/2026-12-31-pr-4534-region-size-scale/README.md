# Issue #4519 / PR #4534 — Region size label on scaled displays

Sanitized desktop verification captures for [put.gd-desktop#4519](https://github.com/putgd/put.gd-desktop/issues/4519) / [PR #4534](https://github.com/putgd/put.gd-desktop/pull/4534).

- **Before (`before-4519-kde-150.png`)**: Nightly `26.1231.12896` on Kubuntu 26.04 KDE Wayland at 150% scale. Dragging a 500x240 logical box shows `500 x 240` in the size pill while saving a `751 x 361` PNG.
- **After (`after-4519-kde-150.png`)**: Fix build (`59fde786b2`, package `dev/putgd:4b68fc625fc6-ubuntu26.04`) on Kubuntu 26.04 KDE Wayland at 150% scale. The size pill shows `751 x 361`, matching the saved PNG.
- **After recording selector (`after-4519-kde-150-record-select.png`)**: Recording region selector on Kubuntu 26.04 KDE Wayland at 150% scale shows `751 x 361`.
- **After GNOME (`after-4519-gnome-150.png`)**: Ubuntu 26.04 GNOME Wayland at 150% scale shows `750 x 360`, matching the saved `750 x 360` PNG.
- **After X11 (`after-4519-x11-100.png`)**: KDE X11 at 100% scale shows `500 x 240`, matching the saved `500 x 240` PNG.
