# History after fixing quit-interrupted uploads (#4115 / PR #4123)

Build: `putgd 26.1229.11964-dev+g67ec5fb97796` (commit `67ec5fb97796025c3013e115b938cd3b66ee84b6`)
Desktop: Kubuntu 26.04 Plasma Wayland container, loopback S3 fixture (`tests/fixtures/s3_server.py`), `Keep a local copy` turned off.

- `after-interrupted-capture.png`: History after quitting put.gd via `☰ → Quit put.gd` during a desktop screenshot upload and restarting. Shows `Failed (1)` and `Today 1 item` matching the visible row, plain reason `Upload to Local S3 failed · put.gd quit during this upload.`, and `Retry upload`.
- `after-retry-capture.png`: The same screenshot after clicking `Retry upload`, confirming the retained artifact uploads with `Keep a local copy` off (`202,827` PNG bytes verified on S3) and `Failed` clears to `0`.
- `after-batch-and-manual-cancel.png`: History after quitting during a 3-file batch (`b1-ok.txt` uploaded, `b2-mid.bin` and `b3-wait.txt` interrupted) plus a separate upload cancelled by hand. Shows `Failed (2)`, `Today 3 items`, and `Retry 2 uploads` matching the 3 visible rows while the manually cancelled upload stays hidden and excluded from Failed.
