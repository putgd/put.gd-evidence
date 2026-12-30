# The check for "Capture window" picks a window on Hyprland

For https://github.com/putgd/test-harness/pull/130, taken on 2026-12-30 in lab containers with nightly 26.1230.12579.

"Capture window" was chosen in put.gd's tray menu with the real mouse while two test windows were open. put.gd froze the screen and asked for a click. The mouse rests on the test window, and put.gd outlines it. The check clicks right after this picture, and the saved picture showed that window.

- `omarchy.png`: Omarchy
- `nixos-hyprland.png`: NixOS Hyprland
