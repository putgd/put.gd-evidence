# Stable-to-nightly upgrade verification screenshots (`v26.1221.9027` -> `v26.1231.13071-nightly`)

Sanitized screenshots captured in disposable lab containers using synthetic test data and local loopback fixture servers only (`127.0.0.1`), comparing stable `v26.1221.9027` (`0dddb5d091ae`) with candidate nightly `v26.1231.13071-nightly` (`4496b7189088`) on Ubuntu 26.04 GNOME Wayland and Kubuntu 26.04 KDE Plasma Wayland.

## Images

- `sxcu-destinations-ubuntu.png` — Ubuntu 26.04 GNOME (`v26.1231.13071-nightly`): Destinations showing an `.sxcu`-imported custom HTTP uploader as `Needs credentials` / `Not stored yet` while an S3 destination in the same profile shows `Locked in the system keychain`.
- `sxcu-history-error-ubuntu.png` — Ubuntu 26.04 GNOME (`v26.1231.13071-nightly`): History comparing the upload errors for both locked destinations (`No secret values are entered for this destination` vs `Credentials for this destination are locked or missing`).
- `sxcu-destinations-kubuntu.png` — Kubuntu 26.04 KDE (`v26.1231.13071-nightly`): Same `.sxcu` `Needs credentials` / `Not stored yet` symptom reproduced on KDE Plasma Wayland.
- `editor-toolbar-stable-kubuntu.png` — Kubuntu 26.04 KDE (`v26.1221.9027` stable control): Image Editor top toolbar fits cleanly on a single row at its default width.
- `editor-toolbar-nightly-kubuntu.png` — Kubuntu 26.04 KDE (`v26.1231.13071-nightly`): Image Editor top toolbar wraps `Undo`, `Redo`, and `Fit · 100%` onto a second row at its default width.
- `editor-toolbar-nightly-ubuntu.png` — Ubuntu 26.04 GNOME (`v26.1231.13071-nightly`): Same Image Editor toolbar wrapping reproduced on GNOME Wayland.
- `hotkeys-stable-kubuntu.png` — Kubuntu 26.04 KDE (`v26.1221.9027` stable control): Settings → Hotkeys fits cleanly in two balanced columns without scrolling.
- `hotkeys-nightly-kubuntu.png` — Kubuntu 26.04 KDE (`v26.1231.13071-nightly`): Settings → Hotkeys pushes `Copy to clipboard` below `Screen capture` on the left, clipping it off the bottom while leaving the right column half empty.
- `hotkeys-nightly-ubuntu.png` — Ubuntu 26.04 GNOME (`v26.1231.13071-nightly`): Same Hotkeys column imbalance reproduced on GNOME Wayland.
