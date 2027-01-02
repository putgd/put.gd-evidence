# Display wall multi-screen spatial layout

- Repository: `putgd/lab` (PR for multi-screen display wall)
- Desktop: Omarchy (Hyprland Wayland) with synthetic 4-monitor layout (`LAB` 1920x1080 at `0,0`, `LEFT` 1080x1920 portrait 90° at `-1080,-300`, `RIGHT` 1280x720 at 150% scale with 200 px horizontal gap at `2120,180`, `TOP` 1280x720 with 100 px vertical gap at `320,-820`).
- `wall-4screens.png`: Live display wall rendering all four VNC streams (`5900`–`5903`, discovered via `5909 /screens.json`) in one tile at their true spatial positions.
