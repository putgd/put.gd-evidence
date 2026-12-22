# Copy text and Copy image on a real desktop

What was tested: the driver recipes `text.x11_hotkey`, `text.three_ways` and `text.copy_image`.

- Build: 26.1221.9027 (`0dddb5d091ae16a0d9a7a04959e8435c7e762d68`), the published Ubuntu 24.04 .deb, checked against the release's SHA256SUMS.
- Desktop: Linux Mint 22.3, Cinnamon on X11, a physical lab machine, real keyboard and pointer input.
- Date: 2026-12-22 (UTC).

| Recipe | Run | Red run (one digit or one square changed on screen after it was written down) |
| --- | --- | --- |
| `text.x11_hotkey` | passed | failed, as it must |
| `text.three_ways` (hotkey, main window, tray menu) | passed | failed, as it must |
| `text.copy_image` (main window, tray menu) | passed | failed, as it must |

`copy-text.png` shows the tray route and the red run. All text is made up.
