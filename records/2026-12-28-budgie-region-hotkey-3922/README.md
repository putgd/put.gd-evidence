# The region shortcut while the Budgie tray menu is open

[put.gd-desktop issue #3922](https://github.com/putgd/put.gd-desktop/issues/3922) on a disposable Fedora 45 Kubernetes desktop with Budgie 10.10.4, labwc 0.20.2, Qt Wayland 6.12.1, and a 1920 × 1080 Wayland session. Both runs used native Fedora RPMs and Intel GPU rendering. These still-image checks used no video encoder.

- **Before** (`before-budgie-menu.png`): `26.1228.11890-dev+gfe8b6bf60891`, commit `fe8b6bf60891f4b25b15225a83dfaf901f302e59`. The hotkey shows the selection hint over the open tray menu. The first drag dismissed the menu, and 30 seconds later the capture was still waiting for a selection.
- **After** (`after-budgie-guidance.png`): `26.1228.11893-dev+g4ce40d69d1f7`, commit `4ce40d69d1f791dc1a5bb85f3cc3e8d0d31178e1`. Budgie still owns the open menu. put.gd ended the blocked selection and its notification shows the complete instruction, “Close the open menu, then try again.”
