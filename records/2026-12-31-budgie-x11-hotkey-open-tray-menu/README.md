# The region hotkey over put.gd's open tray menu on Budgie X11 loses the first drag

put.gd 26.1231.12657-nightly, Ubuntu 24.04 with Budgie 10.9 on X11, in a lab container, December 31, 2026. All content is made up.

- `1-hotkey-over-the-open-menu.png`: 1.5 seconds after the hotkey. put.gd says "Drag to select · Esc to cancel", and its tray menu is still open.
- `2-after-the-first-drag.png`: 3 seconds after a drag on a free part of the screen. The menu is closed, nothing was captured, and put.gd is still waiting for a selection without saying so.
