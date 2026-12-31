# Four wrong statements in the destination form (#4498, #4500, #4504, #4507)

Kubuntu 26.04, KDE Plasma on Wayland, in a lab container on 2026-12-31, with real mouse and key input. The app is the package CI built for pull request 4516 at b97222440f; only a test changed after that. Names and logins are made up. Addresses of the local test servers and the bucket name are covered.

- `after-new-s3.png`: a new S3 destination right after it was added. No red line at the bottom.
- `after-corrected-folder.png`: a WebDAV test failed because of a mistyped folder address, then the address was corrected. The **Missing folder** row is gone.
- `after-custom-endpoint.png`: a destination with its own endpoint, opened after put.gd was restarted. The box is ticked.
- `after-sftp-password.png`: an SFTP destination right after a password was stored, on a desktop whose SSH agent holds no keys. The line says "with a password". Before that it said "with the agent's keys".

The pictures from before the change are in two records of the hand test, taken on other desktops: [small problems](../2026-12-31-hand-try-12831-small-problems) (`new-s3-red-line.png`, `sftp-agents-keys.png`) and [more small problems](../2026-12-31-hand-try-12831-more-small-problems) (`missing-folder-stays.png`, `custom-endpoint-unticked.png`).

Not tried by hand: signing in to a real SFTP server, a new Backblaze B2 or Google Cloud Storage destination, and other desktops.
