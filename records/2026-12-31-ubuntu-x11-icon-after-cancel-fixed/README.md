# The tray icon after a cancelled upload on Ubuntu X11, before and after the fix for #4445

put.gd-desktop issue #4445, pull request #4447. Ubuntu 24.04 with GNOME on X11 in a lab container. A made-up 60 MB file went to an S3 test server on the same desktop as one request, and was cancelled while it was on its way. This was done eight times in a row, and the icon was read from the screen ten seconds after each cancel. The upload was cancelled correctly every time.

| Build | Icon still completely green |
| --- | --- |
| Nightly 26.1231.12657, without the fix | 5 of 8 |
| Commit 4a2f04585aaea91d24f3f2565afeb3c3f47ac0a0, with the fix | 0 of 8 |

- `before-ten-seconds-after-cancel.png`: the icon after the first cancel, without the fix.
- `after-ten-seconds-after-cancel.png`: the same moment with the fix.

Both pictures are the icon on the top bar, twelve times enlarged. The tree is the holiday icon.

The check was `tray.uploading_icon`, changed for this to cancel eight times instead of once. One run of eight for each build. Other desktops were not tried.
