# AppImage update shows "An upload is running" when only the image editor is open

Captured during AppImage self-update testing on Linux Mint 22.3 (Cinnamon X11 container) using synthetic test images only.

- `nightly-editor-blocks-install-mint.png`: put.gd `v27.101.13227-nightly` (`459b37de52`) AppImage. An image editor with one unsaved edit is open on the left and no upload is running. Clicking **Switch to stable 26.1221.9027 (older)** in Settings -> General -> Updates refuses with `"An upload is running. Install the update after it finishes"`.
- `editor-blocks-restart-mint.png`: put.gd `v26.1221.9027` AppImage after downloading `v27.101.13227-nightly`. With only the image editor open and no upload running, clicking **Restart put.gd** refuses with `"An upload is running. Install the update after it finishes"`.
