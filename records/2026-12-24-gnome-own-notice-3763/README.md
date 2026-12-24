# GNOME own notification banner dismissal before capture (#3763)

Live verification for issue #3763 and PR #3847 (`fix/gnome-own-notice-3763`, head `3cbb1810fc98cd57c1f3abd3fb0f03c9a1aa3f55`, CI package `26.1224.11282~dev+g88906de80a88`).

## Environments tested

- **Fedora 44 GNOME 50.0 Wayland VM** (`fedora-gnome-wayland`, fresh overlay on `f44`, 1280x800, AppIndicator tray host active)
  - Baseline: `v26.1224.11201-nightly` RPM with GNOME extension v31 loaded.
  - After (before next login): PR #3847 RPM (`26.1224.11282~dev+g88906de80a88`) with GNOME extension v31 still loaded.
  - After (after next login): PR #3847 RPM with GNOME extension v32 loaded.
- **Physical Fedora 45 GNOME 51.2 Wayland desktop** (`f44`, 1920x1080, existing GNOME extension v30 loaded):
  - Nightly (`26.1222.9760~nightly`): `58,239` changed banner pixels at `(698, 33)-(1220, 144)` in 2nd desktop capture.
  - PR #3847 AppImage (`26.1224.11282-dev+g88906de80a88`): `0` changed banner pixels (`bbox=None`) via `CloseNotification` fallback.

## Pictures

- `before-gnome50-desktop-2nd.png`: 2nd desktop screenshot 750 ms after the 1st on Fedora 44 GNOME 50 nightly + v31 (`59,012` changed pixels in the top-center banner band — put.gd's "Saved locally" banner covers the toolbar).
- `after-gnome50-v32-desktop-2nd.png`: 2nd desktop screenshot 750 ms after the 1st on Fedora 44 GNOME 50 PR #3847 + v32 (`0` changed pixels — banner hidden cleanly before grab).
- `after-gnome50-v32-notification-list.png`: GNOME notification list (`Super+V`) opened right after the 2nd screenshot on v32 (`0` `NotificationClosed` signals emitted — put.gd's "Saved locally" notice remains in the notification list alongside `OtherApp`'s untouched external notice).
