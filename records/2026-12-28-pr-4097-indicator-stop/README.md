# Recording stop via GNOME Stop Screen Sharing indicator (#4097)

- Issue: putgd/put.gd-desktop#4097
- Before record: `records/2026-12-28-screen-recording-bug-hunt/` (`26.1228.11926-nightly`, `eb1720651`)
- After build: `26.1228.11959~dev+g7ed3d90a8f00` (`7ed3d90a8f000900ab97138d25d597707d49b816`)
- Desktop: Ubuntu 26.04 GNOME Wayland container (`mutter-screencast`, software renderer)

## Images

- `after-gnome-region-review.png` — Clicking Stop Screen Sharing while recording a region with system audio stops into Review (`stopReason: target_closed`, 6.13s, 184 frames, 6 audio beeps).
- `after-gnome-desktop-review.png` — Clicking Stop Screen Sharing while recording the whole desktop stops into Review (`stopReason: target_closed`, 5.37s, 161 frames, 1920x1080).
- `after-gnome-ready-stopped.png` — Clicking Stop Screen Sharing before recording starts (Ready state) shows a plain message (`"Screen sharing stopped before recording started."`) with no internal error code.
