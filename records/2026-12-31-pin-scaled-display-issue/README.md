# Pin from editor opens enlarged and blurry on scaled displays

Synthetic 400x220 test image (160x80 magenta rectangle + 1 px vertical black/white stripes) pinned from the image editor on scaled X11 desktops:

- `mint-200-pin-before.png`: Linux Mint (Cinnamon X11) at 200% (`26.1231.12934-nightly`, Qt 6.4.2). The 400x220 image opens at 400x220 logical pixels (800x440 physical pixels, 2x enlarged).
- `kde-x11-150-pin-before.png`: KDE Plasma X11 at 150% (`Xft.dpi: 144`, nightly `8207790f64`, Qt 6.10). The 400x220 image opens at 400x220 logical pixels (600x330 physical pixels, 1.5x enlarged with blurry stripes).
