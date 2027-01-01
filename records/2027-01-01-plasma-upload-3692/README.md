# Opening an upload from Show Desktop on Debian 13 KDE

Both images show a disposable Debian 13 KDE Plasma Wayland container (debian-kde-wayland, native DEB). The links.notification_open check used a private Firefox window, Show Desktop and one click on “Upload complete” for a synthetic PNG.

- Before, stable 27.101.13331. The notification closed immediately. Firefox did not gain focus within seven seconds.
- After, [package build 53217443414](https://github.com/putgd/put.gd-desktop/actions/runs/53217443414) at ccc6d6955de60dea3cf9e050d54582221f3e5402. Firefox gained focus and displayed the four-color image. The notification closed 2.4 seconds after the click.

These frames show the first click in each session. The harness could not find the next banner in either session. Neither session passed the full recipe. The change from this package source to 031035886528904f68347d50a6231fad4e05553e only removes changelog edits.
