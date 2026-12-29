# Scrolling capture recovery after a mid-scroll picture load (#4092, PR #4105)

Synthetic test page (`1920 x 3600`, numbered sample rows with a `1360 x 480` mid-page image replacing a grey placeholder while scrolling in Mozilla Firefox 162.0.2 on Kubuntu 26.04 Plasma Wayland).

- `before-nightly-05.png` (`1920 x 2070`): Base `origin/nightly` (`20cb3d20778abd2b81f516a96fd4e4bae4d03695`) replaying recorded failure stream `05.lz4`. When the mid-page image loads during motion, the tracker skips the changed frame as ambiguous, fails strict recovery on the remaining frames, leaves the grey placeholder unrepaired, and loses the rest of the page after row 2070 (`sample 51`).
- `after-fix-05.png` (`1920 x 3600`): Fix commit `04985379ede28144d3b36e175f872179245655ab` (PR #4105) replaying the same recorded stream `05.lz4`. The tracker skips the single changed frame, recovers on the next rigid moving frame once the flat placeholder box is excluded, repairs the placeholder with the loaded artwork, and captures the full `1920 x 3600` page (`sample 0` through `sample 89`) with `0` wrong pixels (`wrongBox=0`, `wrongOut=0`, `mismatched=0`, `orderUnsure=0`).
