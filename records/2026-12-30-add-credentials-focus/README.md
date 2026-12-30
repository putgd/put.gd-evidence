# "Add credentials…" goes to each destination's own field

Issue putgd/put.gd-desktop#4299, pull request putgd/put.gd-desktop#4314. Ubuntu 26.04, GNOME on Wayland, in a fresh lab container, with the installed DEB. All names are made up.

The same script ran on both builds. It added a Google Cloud Storage and a Catbox (with a userhash) destination, pressed **Add credentials…** through the accessibility interface, then typed six letters on the desktop's keyboard.

| Picture | Build | What it shows |
| --- | --- | --- |
| before-gcs.png | 26.1230.12459-nightly | Service account key stays empty. The letters went to Bucket, which still had the cursor from the step before. |
| before-catbox.png | 26.1230.12459-nightly | Userhash stays empty and has no focus. |
| after-gcs.png | 8ff16259a2b31a22d3a99f73d37eedbda415391f | Service account key has focus and holds the letters, masked. |
| after-catbox.png | 8ff16259a2b31a22d3a99f73d37eedbda415391f | Userhash has focus and holds the letters, masked. |

The pull request was rebased after these pictures were taken. Its own change to the app stayed the same. Not covered here: a mouse click on the link, other desktops, and Nextcloud, Google Drive and Dropbox, which the unit test covers.
