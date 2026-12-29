# History keeps waiting while an expired link is renewed

Package built by GitHub from put.gd-desktop pull request #4201 at `27483bad07125e10278307ddc68e4d4a26fa56c1` (Ubuntu 26.04) on a fresh Kubuntu 26.04 Plasma Wayland container, 2026-12-29. The file, the destination, the login and the storage server are made up. The server answers read requests after 20 seconds.

Steps: upload a picture to an S3 destination that makes expiring links, let the link expire, open History, select the picture and press **Refresh and copy link**. A script pressed the button through the desktop's accessibility interface.

- `after-1-no-error-at-17-seconds.png`: 17.6 seconds after the press. No error. The clipboard still held the old text.
- `after-2-link-copied.png`: the new link was on the clipboard 20.4 seconds after the press, and History says so. The error never appeared, also not in the 12 seconds after that.
