# On Omarchy, Capture window from the tray menu takes the window under the menu

put.gd nightly 26.1230.12518, Omarchy, Hyprland 0.57.2, in a lab container with made-up content. The terminal on the left was clicked last and had the focus until the pointer moved onto the menu.

- `menu-open.png`: the pointer on "Capture window". Hyprland has moved the focus (blue border) to the window under the menu.
- `saved-picture.png`: what put.gd saved, the window under the menu instead of the terminal.
- `settings-under-menu.png`: the same with put.gd's Settings under the menu. The capture fails.
