# put.gd's windows on small screens

put.gd's main window, image editor and recording review, opened on a virtual X11 screen (Xvfb, no window manager) of 1280×720, 1366×768 and 1920×1080 at 100%, 125% and 150% scaling. "Before" is nightly at `39c1e906c`. "After" is the same build with the change for put.gd-desktop issue 3042. Everything shown is made-up catalog data.

Sizes are in logical pixels, so 1280×720 at 150% is 853×480.

| Screen | Room | Main window before | Main window after |
| --- | --- | --- | --- |
| 1280×720, 100% | 1280×720 | 1440×880, not on the screen | 1256×672 |
| 1366×768, 100% | 1366×768 | 1440×880, not on the screen | 1342×720 |
| 1280×720, 125% | 1024×576 | 1440×880, not on the screen | 1000×528 |
| 1366×768, 125% | 1093×614 | 1440×880, not on the screen | 1069×566 |
| 1280×720, 150% | 853×480 | 1440×880, not on the screen | 829×432 |
| 1366×768, 150% | 911×512 | 1440×880, not on the screen | 887×464 |
| 1920×1080, 100% | 1920×1080 | 1440×880 | 1440×880 |

The editor and the recording review stayed on the screen in every case, before and after, with the same sizes.

- `before-1280x720.png`, `after-1280x720.png`: the main window at 100%.
- `before-1280x720-150.png`, `after-1280x720-150.png`: the main window at 150%.
- `editor-footer-1280x720-150.png`: the editor's bottom row is squeezed at 150%. The same before and after.
- `review-video-1280x720-150.png`: the recording review shows only part of the video at 150%. The same before and after.
