# A recording that cannot be saved on GNOME at 150 %, and pins lost on KDE

Version 26.1231.12896, tried by hand on 31 December 2026 in lab containers with two displays: 1920x1080 at 150 % and 1920x1080 at 100 %. All text on screen is made up.

- `gnome-150-bar-says-780x420.png`: Ubuntu 26.04, GNOME Wayland. The recording bar names 780x420 for an area that is 1170x630 on the screen.
- `gnome-150-export-fails.png`: the review of that recording after Keep in archive.
- `kde-pin-before-switching-off.png`: Debian 13, KDE Plasma Wayland. A pin on the first display. The thin lines are issue 4521, fixed since.
- `kde-pin-after-switching-off.png`: the same display right after the second display was switched off. The pin is gone.
