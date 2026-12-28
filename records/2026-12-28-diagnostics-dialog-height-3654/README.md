# Diagnostics package dialog height

Visual evidence for [put.gd-desktop #3654](https://github.com/putgd/put.gd-desktop/issues/3654). Both frames show the reopened dialog in the synthetic Settings GUI fixture on an Ubuntu 26.04 Kubernetes builder with Qt 6.10.2 offscreen. The upload-target reply was delayed until after the preview. The fixture applied the minimum height reported by each build after both replies.

- `before.png` shows the 560 × 534 dialog from baseline `c270d821c9ee8e6442ff87fb50abcb4b2afb9e6b`. Other reply timings produced 551 px on this build.
- `after.png` shows the 560 × 551 dialog from fixed commit `c462307880c32b1fe10199d0745eab4b0579d988`.
