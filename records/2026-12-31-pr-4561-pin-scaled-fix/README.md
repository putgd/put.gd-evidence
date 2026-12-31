# PR #4561 (#4557): Pin from editor at 1:1 screen pixels across 100%, 150%, and 200%

Synthetic 400x220 test image (160x80 magenta box + 1 px vertical black/white stripes) pinned from the image editor on commit `a08947d1ce` vs before (`26.1231.12934-nightly` / `8207790f64`):

- `kde-x11-100-after.png`: KDE Plasma X11 at 100% (`ubuntu26.04`, Qt 6.10) — 400x220 logical, 160x80 box, 255/255 stripe contrast.
- `kde-x11-150-before.png`: KDE Plasma X11 at 150% (`Xft.dpi: 144`, `8207790f64`) — opened at 400x220 logical (600x330 physical, 1.5x enlarged with blurry stripes).
- `kde-x11-150-after.png`: KDE Plasma X11 at 150% (`Xft.dpi: 144`, `a08947d1ce`) — opened at 267x147 logical (400x220 physical, exact 160x80 box, 255/255 stripe contrast).
- `mint-200-before.png`: Linux Mint Cinnamon X11 at 200% (`26.1231.12934-nightly`, Qt 6.4.2) — opened at 400x220 logical (800x440 physical, 2x enlarged).
- `mint-200-after.png`: Linux Mint Cinnamon X11 at 200% (`a08947d1ce`, Qt 6.4.2) — opened at 200x110 logical (400x220 physical, exact 160x80 box, 255/255 stripe contrast).
- `kde-wayland-150-after.png`: Kubuntu KDE Plasma Wayland at 150% (`a08947d1ce`, Qt 6.10) — opened at 267x147 logical (400x220 physical, exact 160x80 box, 255/255 stripe contrast).
