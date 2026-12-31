# A screenshot during a recording no longer shows put.gd's frame, dimming and bar

For put.gd-desktop #4497 and pull request #4546. Made-up content, real mouse and keyboard input, disposable lab containers. In every picture a region of 940×600 is being recorded.

"Before" is nightly 26.1231.12934. "After" is build 26.1231.12951-dev, which contains the pull request at 6081e94e7b together with four other fixes. The Debian picture is from an earlier build, 26.1231.12943-dev, with the pull request at 5e229b9, before the changes from the review.

- `gnome-x11-before.png`, `gnome-x11-after.png`: Ubuntu 24.04, GNOME on X11 (.deb), the monitor captured by hotkey.
- `gnome-x11-region-across-the-bar-after.png`: the same desktop, a captured region that crosses the frame and the bar.
- `omarchy-before.png`, `omarchy-after.png`: Omarchy, Hyprland on Wayland (AppImage), the monitor captured by hotkey.
- `omarchy-frame-back-after-screenshot.png`: the Omarchy screen two seconds after the screenshot. Frame, dimming and bar are back and the recording goes on.
- `debian-kde-wayland-after.png`: Debian 13, KDE Plasma on Wayland (.deb), the monitor captured by hotkey.
