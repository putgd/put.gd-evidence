# Omarchy at 150 %: no grey block beside the text any more

[#4679](https://github.com/putgd/put.gd-desktop/issues/4679). Scrolling captures of 260 made-up lines in Foot and Ghostty, on Omarchy (Hyprland) in a lab container, screen 1920×1080 at 150 %. The upper part of each saved picture, taken with Auto-scroll. Left: put.gd 27.101.13251-nightly. Right: an AppImage with the fix (3ea85367a6).

- `before-and-after-foot.png`: Foot.
- `before-and-after-ghostty.png`: Ghostty.

| Terminal | Grey block before | After |
| --- | --- | --- |
| Foot, Auto-scroll | 2 of 2 | 0 of 2 |
| Foot, by hand | 2 of 2 | 0 of 2 |
| Ghostty, Auto-scroll | 2 of 2 | 0 of 2 |
| Ghostty, by hand | 2 of 2 | 0 of 2 |

All of these captures, before and after, end with the usual warning. It is for the last corner under put.gd's bar ([#4667](https://github.com/putgd/put.gd-desktop/issues/4667)), which neither build had fixed yet.
