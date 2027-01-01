# PR #4648 (#4646): After screenshots for AppImage update busy reasons

Captured on Kubuntu 26.04 (Plasma Wayland container) running PR #4648 (`a9fe10c043268eeb438710452037eb210e5faac0`) built with `PUTGD_PACKAGE_TARGET=appimage` and synthetic test images only.

- `after-install-editor-busy-kubuntu.png`: Clicking **Download and install** while an image editor is open (with an unsaved edit) shows `"An image editor is open. Save, upload or close it before installing the update."` (`putgd-cli update.install` returned the exact same message).
- `after-restart-editor-busy-kubuntu.png`: Clicking **Restart put.gd** after an AppImage update is installed while an image editor is open shows `"An image editor is open. Save, upload or close it before restarting put.gd."` (`putgd-cli update.restart` returned the exact same message).
