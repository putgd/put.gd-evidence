# GNOME Wayland screenshots during recording (#4564)

Synthetic test-screen captures comparing put.gd before (`26.1231.12934-nightly`, GNOME extension v35) and after (`fix/4564-gnome-recording-clear-screen`, GNOME extension v36) taking a monitor screenshot while a 640x360 region recording is active on GNOME Wayland.

## Ubuntu 26.04 (GNOME Wayland)

- `ubuntu-before.png`: Monitor screenshot during region recording before the fix; grey dimming, recording frame ring, and the recording control bar appear in the screenshot.
- `ubuntu-after.png`: Monitor screenshot during region recording after the fix; clean synthetic desktop with no dimming, frame ring, or recording bar.
- `ubuntu-after-restored-vnc.png`: Live compositor VNC frame captured immediately after `ubuntu-after.png`, showing the dimming, recording frame ring, and recording control bar back on screen while the recording continues.

## Fedora 45 (GNOME Wayland)

- `fedora45-before.png`: Monitor screenshot during region recording before the fix; grey dimming, recording frame ring, and the recording control bar appear in the screenshot.
- `fedora45-after.png`: Monitor screenshot during region recording after the fix; clean synthetic desktop with no dimming, frame ring, or recording bar.
- `fedora45-after-restored-vnc.png`: Live compositor VNC frame captured immediately after `fedora45-after.png`, showing the dimming, recording frame ring, and recording control bar back on screen while the recording continues.
