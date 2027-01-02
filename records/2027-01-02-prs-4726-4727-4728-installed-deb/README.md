# Installed Ubuntu 26.04 `.deb` Verification for PRs #4726 (#4676), #4727 (#4677), and #4728 (#4678)

Verified inside disposable **Kubuntu 26.04 Plasma Wayland** and **Ubuntu 26.04 GNOME Wayland** containers using CI-built `ubuntu26.04` `.deb` packages launched via `/usr/share/applications/putgd.desktop`, with made-up local HTTP/Shlink loopback servers and synthetic images only.

## Packages tested
- **PR #4726** (`Fixes #4676`, head `b8351e295545c56ffd3c6fbdb25f13b641de58de`): `putgd 27.102.13367~dev+gb8351e295545` (CI `package_only=ubuntu26.04` run `53227144420`)
- **PR #4727** (`Fixes #4677`, head `73008f8fbe8ba7f70313c566365c66b1a94c7b67`): `putgd 27.102.13369~dev+g73008f8fbe8b` (CI `package_only=ubuntu26.04` run `53228085592`)
- **PR #4728** (`Fixes #4678`, head `92cca9c78df50d89abee07c9d89242ee19117db5`): `putgd 27.102.13367~dev+g92cca9c78df5` (CI `package_only=ubuntu26.04` run `53227150267`)

## Screenshots
- `{kubuntu,ubuntu}-after-4726-delete-uploaded.png`: Pressing `Delete` on an uploaded History row opens **Delete from destination** with Cancel default.
- `{kubuntu,ubuntu}-after-4726-delete-mixed.png`: Pressing `Delete` on a mixed selection (uploaded + local-only) opens **Delete from destination** explaining that the skipped item stays in History and on this computer.
- `{kubuntu,ubuntu}-after-4727-ctrl-c-image.png`: Pressing `Ctrl+C` on a local-only History image copies the image (pasted 420×240 into Notes target, not the bare filename).
- `{kubuntu,ubuntu}-after-4727-multi-local-notice.png`: Pressing `Ctrl+C` with two local-only items selected shows `"2 selected items have no link"` and leaves the existing clipboard intact.
- `{kubuntu,ubuntu}-after-4728-connection-test.png`: Custom uploader **Test upload and link** cleanup failure shows `"Check or delete the test file on the server."` without mentioning **Retry deletion**.
