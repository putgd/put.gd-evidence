# NixOS Hyprland tray menu

The white tree at the top right is put.gd. The tray check matched its shape against the running app’s icon frames, then opened the menu at the matched location. The menu starts with **Capture region** and ends with **Quit put.gd**.

![Waybar shows the tree above the open put.gd menu](guest-menu.png)

The disposable guest ran the published v26.1219.8901-nightly AppImage (3f1f0b381) on nixos66. Its SHA-256 matched the published checksum `88023bc087ff4200915b2b5b821d120fb79cc8cc9ecc56932003c13d07584146`. The driver combined the History scrolling change (421d00ec6) and guest panel style (226228013) on d66e66e29. The pixel matcher was unchanged.
