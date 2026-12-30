# Apply effects to a pasted picture

[Desktop PR #4245](https://github.com/putgd/put.gd-desktop/pull/4245) for [#2513](https://github.com/putgd/put.gd-desktop/issues/2513). Both screenshots use the same synthetic delivery details on disposable Ubuntu 26.04 container desktops with Plasma 6.6.7, X11 and Qt 6.10.2 at 1920 × 1080.

- **light-before.png** shows [build 52660006464](https://github.com/putgd/put.gd-desktop/actions/runs/52660006464), commit `ad01f1a1ba53cca8069da7e4dfdaaea4d83f579b`. All three marked areas still look like the original picture.
- **light-after.png** shows [build 52665942016](https://github.com/putgd/put.gd-desktop/actions/runs/52665942016), commit `e68b4ef5d775f7b99161e939259412cab3543f45`. Blur softens the name, Pixelate breaks up the station name and Highlight marks the delivery status.
- **covered.png** shows Quick redact covering the synthetic email address on the same build.

The picture was inserted from a local PNG. The check compared each marked area in the saved file with its original pixels. No upload was requested.
