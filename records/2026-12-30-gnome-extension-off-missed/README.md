# put.gd sometimes misses that its GNOME extension was turned off

put.gd 26.1230.12360-nightly (RPM) on a Fedora 45 GNOME 51 Wayland container desktop, 2026-12-30. The same session, with put.gd's extension turned off several times with `gnome-extensions disable putgd@put.gd` and on again in between. No account and no real content.

- `expected-warning.png`: the first time. The notification "Desktop setup" and the warning in the window say that the extension is turned off.
- `no-warning.png`: the seventh time, four seconds after the extension was turned off. The window shows no warning.
- `capture-after.png`: then Capture region was clicked. The message says that the extension is not running yet.
