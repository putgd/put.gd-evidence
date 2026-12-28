# Window size beside the Ubuntu dock

[Issue #4102](https://github.com/putgd/put.gd-desktop/issues/4102) and [PR #4111](https://github.com/putgd/put.gd-desktop/pull/4111) cover the main window extending past the right edge on Ubuntu GNOME Wayland.

The Kubernetes desktops used native Wayland with a 1920×1080 virtual output and Qt 6.10.2. Ubuntu 26.04 used GNOME Shell 50.1 and the left dock. Kubuntu 26.04 used Plasma and KWin 6.6.7. The Ubuntu main-window comparison used regular windows with Mutter's automatic maximization disabled.

| DEB | Source commit | Package SHA-256 |
| --- | --- | --- |
| Before, `26.1228.11914-dev+gcbb2cc8b7e67` | `cbb2cc8b7e6776cc418895b3fdf23306ced6eec8` | `158b92540d5396020d642b3cdf3ea7b7fe4aef1451862b27008cf53fba00f749` |
| After, `26.1228.11959-dev+g3745b3ab9a9d` | `3745b3ab9a9daf4fd05e253b3ff4a06b7fca0178` | `88b2e9075265fe76112fae3162a3c25ca09defec9d7fa5940f61884faaef52db` |

## Main window

At 150%, Qt reported a 1280×720 logical output as fully available. Mutter's 1213×688 work area started at (67, 32). Switching from 100% to 150% with the window open left 43 logical pixels off the right edge before the fix. The patched 1184×672 window fit, with Close and the Manage arrow visible. Dragging the frame to 1104×612, closing, and reopening kept that size. Clicking Close ended the reopened window.

| Desktop and action | Before | After |
| --- | --- | --- |
| Ubuntu 100%, fresh | [1440×880](ubuntu-100-before-fresh.png) | [1440×880](ubuntu-100-after-fresh.png) |
| Ubuntu 100%, same-scale reopen | [1440×880](ubuntu-100-before-reopened.png) | [1440×880](ubuntu-100-after-reopened.png) |
| Ubuntu 150%, live switch from 100% | [1256×672, clipped on the right](ubuntu-150-before-live-scale.png) | [1184×672, fits](ubuntu-150-after-live-scale.png) |
| Ubuntu 150%, fresh | [1213×672](ubuntu-150-before-fresh.png) | [1184×672](ubuntu-150-after-fresh.png) |
| Ubuntu 150%, remembered from 100% | [1213×672](ubuntu-150-before-remembered.png) | [1184×672](ubuntu-150-after-remembered.png) |
| Ubuntu 200%, fresh | [893×492](ubuntu-200-before-fresh.png) | [864×492](ubuntu-200-after-fresh.png) |
| Ubuntu 200%, remembered from 100% | [893×492](ubuntu-200-before-remembered.png) | [864×492](ubuntu-200-after-remembered.png) |
| Kubuntu 150%, fresh | [1256×666](kubuntu-150-before-fresh.png) | [1256×666](kubuntu-150-after-fresh.png) |
| Kubuntu 150%, remembered from 100% | [1256×666](kubuntu-150-before-remembered.png) | [1256×666](kubuntu-150-after-remembered.png) |

The [manually resized window](ubuntu-150-after-chosen-size.png) reopened with its chosen dimensions. The lab's dual-output GNOME VNC fixture could not provide a picture of an oversized remembered window returning to 100%. The 100% reopen in the table used the same logical screen size.

At a live switch straight from 100% to 200%, Mutter placed both builds at x = −223 logical pixels. The [baseline window](ubuntu-200-before-live-scale.png) was 936 pixels wide, and the [patched window](ubuntu-200-after-live-scale.png) was 864 pixels wide. The left side of both windows was off screen and Close stayed visible. On the patched build, dragging the visible title bar brought the whole window into the work area, and clicking Close closed it. [Window after dragging](ubuntu-200-after-title-bar-drag.png)

## Other views at 200%

Settings shares the main window and keeps its navigation and scrollable page visible. The editor shows its toolbar, canvas and lower actions. Recording review shows the preview, filmstrip, and lower actions at 864×492. Its short local recording used `vah264enc` and `vapostproc`.

- [Settings](ubuntu-200-after-settings.png)
- [Image editor](ubuntu-200-after-editor.png)
- [Recording review](ubuntu-200-after-review.png)
