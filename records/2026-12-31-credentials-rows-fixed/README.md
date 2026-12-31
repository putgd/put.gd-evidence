# Credentials rows no longer cover each other on Linux Mint 22

For put.gd-desktop pull request 4471 and issue 4470. Package 26.1231.12830-dev+g79a68d0d2646 (commit 79a68d0d2646a331ce501c8f1b422b30c2b8e067), container desktops, made-up destinations and logins.

Linux Mint 22, Cinnamon on X11, `ubuntu24.04` package, Qt 6.4.2:

- `webdav-fixed-mint.png`, `nextcloud-fixed-mint.png`, `gcs-fixed-mint.png`: Destinations opened for the first time, nothing stored. Every row of the Credentials card has its own place.
- `webdav-login-saved-mint.png`: a WebDAV login after its password was changed and saved again.
- `nextcloud-app-password-changed-mint.png`: a Nextcloud app password changed and saved again.

Kubuntu 26.04, Plasma on Wayland, `ubuntu26.04` package, Qt 6.10.2:

- `webdav-fixed-kubuntu.png`: the same page. Pictures of WebDAV, Nextcloud, Google Cloud Storage and its Advanced connection settings are identical to those of 26.1231.12790-nightly.
