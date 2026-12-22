# How often put.gd's tray menu is in a saved capture (Mint, X11)

put.gd v26.1222.9658 (.deb) in a Linux Mint 22.3 virtual machine, Cinnamon on X11, 2026-12-22. **Other captures → Capture monitor** in the tray menu, with no capture delay and real clicks.

- `saved-with-menu.png`: a picture that put.gd saved during an automated check on this version. The red box, added afterwards, marks the open tray menu.
- `counts.json`: two counting loops, one row for each capture. "pixels that differ" compares the saved picture with the screen 1.5 seconds later, without the panel. It is 0 for a clean picture. Loop 2, captures 1 and 9, show the menu.
