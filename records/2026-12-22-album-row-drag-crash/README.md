# Dragging an album row closes the album window

- Build: 26.1221.9027, the published Ubuntu 24.04 .deb, checked against the release's SHA256SUMS.
- Desktop: Linux Mint 22.3, Cinnamon on X11, a physical lab machine, real pointer input.
- Date: 2026-12-22 (UTC).

`album-row-drag.png`: the album before the drag, and the desktop after it. It happened in both runs that tried it.
The window process ended with a segmentation fault (`QWidget::mapFromParent` called by `QWidget::mapFrom`).
All pictures and text are made up.
