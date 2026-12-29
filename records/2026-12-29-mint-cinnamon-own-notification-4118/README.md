# Cinnamon screenshots exclude put.gd's save notification

Issue [#4118](https://github.com/putgd/put.gd-desktop/issues/4118) and pull request [#4122](https://github.com/putgd/put.gd-desktop/pull/4122).

Linux Mint 22.3 with Cinnamon 6.6.9 on X11, using the Ubuntu 24.04 DEB and the Cinnamon X11 capture backend. The disposable 1920 × 1080 desktop used software rendering. The images show the top-right corner of saved desktop captures of a synthetic GTK fixture.

- `before.png` is the second desktop capture on `26.1228.11926-nightly` (`eb17206518fbcc0549790f30efe5526450b1138a`). It shows the save banner from the first capture.
- `after.png` is the second desktop capture on `26.1229.11965-dev+g3433830c026e` (`3433830c026e96355729e2306abffbb777226446`). The notification area matches the first desktop capture.
- `other-app.png` shows a synthetic calendar reminder in the second desktop capture on the fixed build. The first capture had also sent a put.gd banner while the calendar reminder was visible.

| Check | Nightly | Fixed build |
| --- | --- | --- |
| Second captures that included the save banner | 5 of 5 | 0 of 5 |
| Changed pixels in the notification crop | 41,700 each | 0 each |
| Median time for a whole-desktop capture with no banner, 3 trials | 308.7 ms | 282.8 ms |

The five trials included desktop, maximized window and screenshot-first region captures. The fixed build also captured a monitor, a live region and the last region again while the save banner was still entering. All three crops matched their reference without the banner. There were 41,581 changed pixels from the calendar reminder in both builds. The fixed build logged no banner waits for captures with an empty screen, including after natural expiry. Other workloads shared the test worker during the timing runs.

The fixed Ubuntu 24.04 DEB SHA-256 is `d433b5f2a1415512ec0b72eafcf552cdcc33b56c5f5912316683a91e5926e421`.
