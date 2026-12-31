# GNOME Wayland recording loses dimming and region border after screen lock or extension reload

- Build: `26.1231.13002-nightly` (also reproduced on stable `26.1221.9027`)
- Desktop: Fedora 45 (GNOME 50, Wayland)
- Content: Synthetic document window only (no credentials, private paths, or real user data).

## Images

- `1-before-extension-disable.png`: Active 640x360 region recording on GNOME Wayland with normal screen dimming, region border, and recording bar (`0:01.716`).
- `2-after-extension-reenable.png`: After GNOME Shell disables and re-enables `putgd@put.gd` (as on screen lock and unlock), the recording continues (`0:06.322`) while the dimming and region border are gone.
- `3-after-pause-and-resume.png`: Pausing and resuming (`0:08.137`) restores the dimming and region border.
