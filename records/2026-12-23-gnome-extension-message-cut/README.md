# GNOME cuts put.gd's message about its outdated extension

What was tested: the message that put.gd shows on GNOME when its Shell extension is older than put.gd itself, after a try to capture one monitor from the tray menu.

- Session: Fedora with GNOME on Wayland, a fresh virtual machine, one display of 1280 × 800 at 100%.
- Build: put.gd 26.1223.10743 nightly, commit `0c2818e198c7dba1671bf5626025015fcb90e064`, the published Fedora package.
- When: 2026-12-23, 19:04 UTC.

`banner.png` is the whole screen while the message is shown. GNOME shows one line of the text: "Update the put.gd GNOME extension to capture one monitor, repe…". The rest of put.gd's text, "Log out and back in once to load the new version", isn't visible. Opening the banner wasn't tried.
