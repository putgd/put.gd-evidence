# Scrolling capture footer beside sticky side menu (#4427, #4374)

Synthetic `toc.html` documentation fixture (made-up Acme Docs 2.4 content, 1920x1080 Firefox kiosk, Auto-scroll).

- `before-wayland.png`: nightly `27.102.13383` on Kubuntu 26.04 Plasma Wayland (`kde-screencast`, `kwin-fake-input`) — left footer words missing under the sticky left menu.
- `after-wayland.png`: PR #4747 head `9865939a65cb029fd3be802bcc112b10f6c66969` (`27.102.13400-dev+g9865939a65cb`, CI run `53280456193`) on Kubuntu 26.04 Plasma Wayland — footer and 1 px top border intact across the full width (0 wrong footer px).
- `before-x11.png`: nightly `27.102.13383` on KDE Plasma X11 (`ximagesrc`, `xtest`) — left footer words missing under the sticky left menu.
- `after-x11.png`: PR #4747 head `9865939a65cb029fd3be802bcc112b10f6c66969` (`27.102.13400-dev+g9865939a65cb`, CI run `53280456193`) on KDE Plasma X11 — footer and 1 px top border intact across the full width (0 wrong footer px).
