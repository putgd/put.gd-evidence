# PR #4681 (#4673) — Installed Ubuntu 26.04 `.deb` Proof on Kubuntu 26.04 Plasma Wayland Container

- **PR:** https://github.com/putgd/put.gd-desktop/pull/4681 (Fixes #4673)
- **Exact commit:** `d47fdfb6a344e71a4da9c5f91374d382dc8cb3ae`
- **Package:** `putgd 27.101.13262~dev+gd47fdfb6a344` (`putgd_27.101.13262~dev+gd47fdfb6a344_amd64.deb`, CI `package_only=ubuntu26.04` run `53172561073`)
- **Environment:** Disposable Kubuntu 26.04 Plasma Wayland container, launched via `/usr/share/applications/putgd.desktop`, using a made-up local loopback S3 server and synthetic content only.

## Screenshots

- `after-01-history-capture-and-recording.png`: With unfinished `"Unused Draft S3"` in Destinations, both a region capture (12 KB PNG, saved locally and uploaded) and a short recording (13 KB MP4, saved locally and uploaded) completed and appear in History with `"Upload complete"`.
- `after-02-unused-draft-preserved.png`: Reopening Destinations afterwards shows `"Unused Draft S3"` (`Needs a bucket`) with `Folder in bucket` (`draft/prefix`) intact word for word.
- `after-03-typed-secret-stops.png`: After typing a made-up unsaved secret in `"Unused Draft S3"`, clicking Capture region stops with a single dialog naming `"Unused Draft S3"` and offering `"Open Unused Draft S3"`; clicking the button returns to `"Unused Draft S3"` with the typed secret intact.
- `after-04-single-named-dialog.png`: With default destination `"Lab S3"` missing its bucket, clicking Capture region twice shows one single dialog naming `"Lab S3"` with `"Open Lab S3"`.
- `after-05-button-opens-bucket.png`: Clicking `"Open Lab S3"` switches to Destinations on `"Lab S3"` with the **Bucket** field focused.
