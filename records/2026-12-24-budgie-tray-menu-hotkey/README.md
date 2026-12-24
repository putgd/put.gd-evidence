# The region hotkey while put.gd's tray menu is open, on Budgie

- Desktop: Fedora Budgie (Wayland) in a virtual machine, 1920 × 1080.
- Build: nightly 26.1224.11448, installed from its RPM.
- Date: 2026-12-24.

| Step | What happened |
| --- | --- |
| put.gd's tray menu is open, the hotkey for a region is pressed | put.gd waits for a selection. The menu stays open, and nothing on the screen says that a selection has begun (`1-hotkey-pressed-menu-still-open.png`, three seconds later) |
| First drag | Only the menu closes. No capture, no message in the next 11 seconds, and put.gd still waits (`2-after-the-first-drag.png`, one second later) |
| Second drag | The capture is made |
| The same again, with Esc in place of the first drag | Only the menu closes, and put.gd still waits |
| The same again, with a first drag beside the menu | Only the menu closes, and put.gd still waits |
