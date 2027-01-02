# Budgie shows an envelope for put.gd AppImage notifications

I uploaded a synthetic picture to an isolated loopback receiver in disposable containers. I read each banner and then opened the desktop's list of past notifications. The AppImage was the published 27.101.13331 (8d5cb4bf6742b4644ba65253d99169e339f80384). Both Budgie sessions reported the server name Budgie Notification Server.

| Desktop | Package | Banner | List |
| --- | --- | --- | --- |
| Ubuntu 24.04 Budgie 10.9.1 X11 | AppImage | [Envelope](budgie-x11-app-banner.png) | [Missing icon](budgie-x11-app-list.png) |
| Ubuntu 26.04 Budgie 10.10.2 Wayland | AppImage | [Envelope](budgie-wayland-app-banner.png) | [Missing icon](budgie-wayland-app-list.png) |
| Ubuntu 24.04 Budgie X11 | DEB | [Logo](budgie-x11-deb-banner.png) | [Logo](budgie-x11-deb-list.png) |
| Ubuntu 26.04 Budgie Wayland | DEB | [Logo](budgie-wayland-deb-banner.png) | [Logo](budgie-wayland-deb-list.png) |
| Ubuntu 24.04 GNOME X11 | AppImage | [Logo](gnome-x11-app-banner.png) | [Logo](gnome-x11-app-list.png) |
| Kubuntu 26.04 Plasma X11 | AppImage | [Logo](kde-x11-app-banner.png) | [Logo](kde-x11-app-list.png) |

The DEB screenshots use 27.101.13331 except for the X11 DEB list, which uses 27.102.13357-dev+g025198554e1d from the notification link check. GLX reported llvmpipe on X11 and Intel UHD Graphics 770 on the Wayland desktop. No encoding was involved.

## Fix for [issue 4729](https://github.com/putgd/put.gd-desktop/issues/4729)

In both sessions, the logo appeared and Raven grouped two notifications under put.gd.

| Budgie | Banner | Raven |
| --- | --- | --- |
| X11 | [Logo](budgie-x11-fixed-banner.png) | [Two uploads](budgie-x11-fixed-list.png) |
| Wayland | [Logo](budgie-wayland-fixed-banner.png) | [Two uploads](budgie-wayland-fixed-list.png) |

These were local test AppImages assembled with the resident and CLI from 37137dff6898e0a2ac81aab4544a7337900bdd80 (27.102.13367-dev+g37137dff6898), built on Ubuntu 24.04. The runtime, bundled libraries and remaining helpers came from the stable image. On X11 the first click exposed a UI version mismatch in that assembly. With the matching branch UI included, the click opened the uploaded item in History as expected on this base. On Wayland the portal launched Firefox without a display. Once the test desktop supplied the display variables to Firefox, clicking the banner fetched the exact uploaded picture. On both desktops the button in a failed upload notification saved a local diagnostics archive.
