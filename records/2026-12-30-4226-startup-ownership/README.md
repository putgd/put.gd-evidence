# A second put.gd session and a damaged data lock

[Desktop PR #4226](https://github.com/putgd/put.gd-desktop/pull/4226) for #4204. Native Ubuntu 26.04 packages in a disposable Kubuntu 26.04 container with Plasma 6.6.7, KWin 6.6.4, X11 and Qt 6.10.2 (xcb). The display was 1920 × 1080 and GLX reported llvmpipe. Only the application window or dialog was captured. All paths are from temporary synthetic profiles.

- Base is 26.1230.12402-nightly, `3f6f52018568684be94cdd13d3bddaf65848487f`.
- Final is 26.1230.12403-dev+g4f8247559b04, `4f8247559b04d2b0d077f0d404ce464d136cea37`.

In `history-base.png` the waiting session suggests repairing the lock file even though another session is using it. In `history-final.png` it tells the user to quit put.gd in the other session.

In `diagnostics-base.png` a damaged lock allowed the dialog to open History and try a synthetic upload destination. In `diagnostics-final.png` the dialog explains why upload is unavailable. Save package produced a valid local ZIP without creating the History database.
