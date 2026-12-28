# Late pictures and media boxes in scrolling capture

For [#3944](https://github.com/putgd/put.gd-desktop/issues/3944), a synthetic illustration replaces a grey placeholder in one step. In the second example a white rectangle turns black as a player would when it opens. The 1360 × 480 rectangle starts at (280, 1480) on a 1920 × 3600 page. These are the saved PNGs cropped to the rectangle and two adjacent lines on each side.

| Firefox Auto-scroll, middle of selection | Nightly | Branch |
| --- | --- | --- |
| Picture | [249,968 grey pixels](before-picture.png) | [0 wrong pixels](after-picture.png) |
| Player | [278,488 white pixels](before-player.png) | [0 wrong pixels](after-player.png) |

Both examples reached the end with no skips or warnings. The test compared the entire saved image from local History with an independently assembled reference from the fully loaded page. All four match outside the rectangle.

The first run covered three load positions, two kinds of content, independent wheel input and Auto-scroll, in Firefox 162.0.2 and Google Chrome 159.0.8154.112. All 24 nightly images mixed in old pixels without a warning. On the branch 23 matched the loaded page exactly. One manual Firefox picture in the middle lost track and stopped at 2,075 rows with the entire placeholder still grey, 146 skipped frames and a truncation warning. That case failed.

- Nightly DEB 26.1228.11914-dev+gcbb2cc8b7e67 from cbb2cc8b7e6776cc418895b3fdf23306ced6eec8.
- Branch DEB 26.1228.11915-dev+g2f92eddc5fc1 from 2f92eddc5fc16ffc3be2813c4a6497cc4c0ab126.
- Private harness f3f47e49b583eaabf00d642689bd83146f603d22. The pictured cases are from scroll_pane.autofox3944.
- Disposable Kubuntu 26.04 Plasma Wayland containers at 1920 × 1080 and 100% scale. KDE screencast captured a 1920 × 892 pane. Auto-scroll used KWin fake input.

All labels and pictures are synthetic. Pictures that fade in over multiple frames are tracked separately in [#4078](https://github.com/putgd/put.gd-desktop/issues/4078).
