# Hyprland on Intel: a window recorded at 150 % is garbled

For the put.gd-desktop issue "On Hyprland with an Intel graphics chip, some window recordings are garbled".

Build: put.gd 26.1231.12966-nightly, Omarchy (Hyprland 0.57.2) in a lab container, Intel graphics chip, one 1920x1080 display at 150 %. The window shows a synthetic test page.

- `nightly-window-recording-garbled.png`: a frame of the saved MP4 of a window beside another one, 621x670 in desktop units.
- `same-window-in-a-screenshot.png`: the same window taken with `grim -T`, 932x1005 pixels.
