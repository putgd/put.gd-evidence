# Insert a second image in the editor

[Desktop PR #4227](https://github.com/putgd/put.gd-desktop/pull/4227) for [#2513](https://github.com/putgd/put.gd-desktop/issues/2513), commit `0019cfb15bfcf1a403fe0501bf6fc28fb3f50dd4`. The Ubuntu 24.04 package from [build 52656460457](https://github.com/putgd/put.gd-desktop/actions/runs/52656460457) ran on a disposable Linux Mint container desktop with Cinnamon 6.6.9, X11 and Qt 6.4.2 at 1920 × 1080. All data is synthetic.

- **dark-before.png** shows the delivery report before adding the badge.
- **dark-after.png** shows a PNG inserted from a local file. The handles resize the selected badge. The banner refers to a separate JPEG orientation and metadata check in the same session.
- **light-after.png** shows a clipboard paste with Ctrl+V. The arrow keys moved and resized the badge before the position was set in the editor session.

The check compared the copied and saved images, then reopened each saved PNG and compared the preview with the file. All comparisons passed. No upload was requested.
