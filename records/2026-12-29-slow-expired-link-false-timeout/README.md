# History shows "put.gd didn't respond in time." while an expired link is still being renewed

Published nightly 26.1229.12315 (Ubuntu 26.04 package) on a fresh Kubuntu 26.04 Plasma Wayland container, 2026-12-29. The file, the destination and the storage server are made up. The server answers read requests after 20 seconds.

Steps: upload a picture to an S3 destination that makes expiring links, let the link expire, open History, select the picture and press **Refresh and copy link**.

- `before-error-after-15-seconds.png`: the error appeared 16.1 seconds after the press. The clipboard still held the old text.
- `before-link-copied-error-stays.png`: the new link was on the clipboard 20.2 seconds after the press. The error is still there.
