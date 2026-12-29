# Pin to screen in put.gd

[Issue #2511](https://github.com/putgd/put.gd-desktop/issues/2511) · [Desktop change #4124](https://github.com/putgd/put.gd-desktop/pull/4124)

These are cropped screenshots from disposable Kubernetes desktops with native DEB packages. All content is synthetic. The frames show a 408 × 192 selection around a timetable. Moving the pointer over it reveals Close, Copy and Opacity. Each dark and light pair shows the same selection after the page underneath changed.

| Desktop and session | Build and commit | Pictures |
| --- | --- | --- |
| Kubuntu Plasma Wayland | 26.1228.11914-dev+gcbb2cc8b7e67 · `cbb2cc8b7e6776cc418895b3fdf23306ced6eec8` | `nightly.png` shows the original Copy text menu. |
| Kubuntu Plasma Wayland | 26.1229.11979-dev+g5daaeb23762a · `5daaeb23762a8a42b33a6a6976f7e139b760608e` | `pin-menu.png` shows Pin to screen and Close all pins alongside the tools from #4125. |
| Kubuntu Plasma Wayland, layer shell | 26.1229.11980-dev+g5124c819ca2f · `5124c819ca2f06a82faaea5a0d261d5e7e4ca500` | `plasma-dark.png`, `plasma-light.png`, `opacity.png` at 120% zoom and 65% opacity, and `two-pins.png` with a second capture of the visible pin moved below the first. |
| Ubuntu GNOME Wayland, put.gd Shell extension | 26.1229.11972-dev+g432fdda2d718 · `432fdda2d71814d0618f6f0c48f1836f5cd8a607` | `gnome-dark.png` and `gnome-light.png`. |
| Ubuntu Budgie Wayland, labwc layer shell | 26.1229.11979-dev+g5daaeb23762a · `5daaeb23762a8a42b33a6a6976f7e139b760608e` | `budgie-dark.png` and `budgie-light.png`. |
| Linux Mint Cinnamon X11 | 26.1229.12017-dev+gbb2dad008f1a · `bb2dad008f1a58e6eb4247c125148e8b02c62228` | `mint-dark.png` and `mint-light.png`. |

All four desktops kept the pin visible above another maximized window. In the full-screen check, GNOME and Cinnamon kept the pin visible. On Plasma and Budgie the full-screen window covered it.
