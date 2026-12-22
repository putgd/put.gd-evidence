# Removing the only destination while settings can't be saved

One picture of put.gd's Destinations page, from a test that breaks saving on purpose.

- Build: put.gd 26.1222.9658-nightly, deb package
- Desktop: Ubuntu, GNOME on Wayland, in a disposable virtual machine
- Date: 2026-12-22
- What the test did: with one destination, it made put.gd's settings folder read-only, then chose Remove destination and confirmed with Remove.
- What it found: the destination was still in the settings file. The page shows "Where should captures go?", as if it were gone, and no message.

`destinations-after-remove.png` shows the desktop after that. The destination in the test was made up and used a local test server.
