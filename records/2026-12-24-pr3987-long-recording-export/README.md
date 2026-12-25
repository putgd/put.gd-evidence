# PR #3987 — Long recording export stall-based deadline (#3981)

Live desktop verification on Linux Mint 22.3 Cinnamon X11 (`1920x1080`, 30 fps) for [issue #3981](https://github.com/putgd/put.gd-desktop/issues/3981) and [PR #3987](https://github.com/putgd/put.gd-desktop/pull/3987) at head `c9034b9f56f41a248aa76e3af9ca9cc51e52a225`.

## Pictures

- `before-nightly-600s-timeout.png` — Nightly (`26.1224.11668`) failing a 45:00.5 MP4 (H.264) save at exactly 600 s (`75.6%`) with `"Couldn't export the recording: The recording helper did not answer export in time"` (`recording_helper_timeout`, `timeoutMs: 600000`), leaving the progress bar visible and action buttons disabled while the helper keeps encoding.
- `after-past-600s-exporting.png` — Patched build (`c9034b9f56f4`) still exporting an MP4 (H.265, system audio) recording through `putgd` + `HelperSupervisor` + `ReviewWindow` at **10 min 32.8 s (632.8 s, 80.2%)**, past the old 600 s limit with no timeout banner and the progress bar advancing.
- `after-finished-save.png` — Patched build (`c9034b9f56f4`) after the H.265 save finished in **10 min 26.1 s (626.1 s)** with `"Saved h265-4m30s.mp4"`, no stuck progress bar, and `"Save a copy…"` / `"Upload"` re-enabled.
