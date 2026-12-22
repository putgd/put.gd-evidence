# Rows left out after the mouse stops the way to the top

Seen on 2026-12-22 with the published put.gd 26.1222.9554 AppImage (commit 2fe45ccb3f4d979d49913a43010a3dfcf2768b41) on Kubuntu 26.04, Plasma on Wayland, 1920x1080 at 100%, in Firefox. Belongs to put.gd-desktop#2829.

The page has 700 numbered rows of 40 px. The capture area is 1000x720, and "start from the top" is on. The capture began at the end of the page and scrolled up by itself. The mouse was moved right after a step of 40 wheel notches, so the capture paused. Then Done was clicked.

- `saved.png`: the picture put.gd saved, 1000 px tall. Rows 320 to 326 are followed by rows 527 to 544. On the screen were 720 px, down to row 337.
- `row-527-after-326.png`: the place where they meet, with a mark.
- `scroll.log`: put.gd's log of this capture.

Seen in one capture. The frames themselves were not recorded.
