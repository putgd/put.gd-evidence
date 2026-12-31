# Quitting or logging out deletes a finished recording that waits in the review

put.gd 26.1231.12966 nightly (5c1d62b1a04fc7926835a1ed622b09ee34034403), Ubuntu 26.04 package in a lab container, GNOME on Wayland, 2026-12-31. The picture content is made up.

1. `1-recording-waits-in-review.png`: a finished recording waits in the review. Nothing has been saved or uploaded.
2. `2-right-after-quit.png`: 1.5 seconds after Quit put.gd in the tray menu. put.gd asked nothing.
3. `3-next-start.png`: put.gd runs again (icon in the top bar). No review and no notice; the recording is gone.

Tray Quit: 2 of 2 on GNOME, 2 of 2 on KDE Plasma (Wayland). Log out: 2 of 2 on GNOME.
