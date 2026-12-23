# GNOME outdated extension notification (#3663)

Fedora 44 GNOME 50.0 Wayland guest (1920x1080, 100% scale) running GNOME Shell extension v19 while the packaged extension is v30 (the state after an update before the next login).

Invoking `Capture monitor` produces a normal-urgency notification banner whose collapsed one-line preview now shows the title `GNOME extension updated` and the complete first sentence `Log out and back in once to load the updated GNOME extension.` without expanding the notification.

- `banner.png`: cropped top-centre notification banner as shown on GNOME 50.
- `desktop.png`: full 1920x1080 GNOME 50 desktop frame at the same instant.
