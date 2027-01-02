# Plasma Wayland live region captures, issue #4697

[Issue #4697](https://github.com/putgd/put.gd-desktop/issues/4697) and [PR #4719](https://github.com/putgd/put.gd-desktop/pull/4719). Synthetic content in disposable Debian 13 Plasma Wayland containers, KWin 6.3.6, Intel OpenGL, 1920 × 1080 at 100%. Native Debian packages, live selection with the hotkey and a simulated pointer drag. No live destination.

- `before.png` and `rapid-before.png` show Copy image from region on 27.101.13313-nightly, commit 5459cf11ada979489b7df16683bc33cd41170c0a. The first includes a 360 ms KWin pause after release. The second has no imposed pause.
- `after.png` shows a locally saved region with the same blue source and 360 ms pause, 27.102.13357-dev+g63b63291f61d, commit 63b63291f61d75ff32dd9276888912c47b583f6e. Every pixel matched the source.
- `windows-before.png` and `windows-after.png` show a synthetic pinned picture over History in copied regions on the nightly and the same 13357 branch package respectively. Both windows remain visible.
- `timeout.png` shows the limit of the ten-second fallback on an intermediate build, 27.102.13356-dev+gad5d016b6bfb, commit ad5d016b6bfb156405448045b9becc615c5061c1. KWin was stopped for 11 seconds just after release. The capture completed but the outline remained.

These images document the appearance of the captures. They do not measure timing or certify a release.
