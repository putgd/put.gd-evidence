# GNOME login: put.gd says the extension couldn't start, although it did

Ubuntu 26.04, GNOME Shell 50.1 Wayland, put.gd 26.1222.9066-nightly AppImage with Launch at login on.
`login.png` is the desktop a few seconds after an ordinary login. At that moment
`gnome-extensions show putgd@put.gd` said `State: ACTIVE`.

What GNOME Shell answered to `GetExtensionInfo` for `putgd@put.gd` during one login, asked again and again:

| Time | state | error |
| --- | --- | --- |
| 20:12:00.4 | 3 (error) | empty |
| 20:12:03.0 | 1 (active) | empty |
