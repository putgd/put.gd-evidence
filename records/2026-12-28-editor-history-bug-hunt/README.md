# Image editor, History and 150% scale bug hunt (26.1228.11926-nightly)

Sanitized screenshots from disposable Kubuntu 26.04 (KDE Plasma Wayland) and Ubuntu 26.04 (GNOME Wayland) containers running `26.1228.11926-nightly` (commit `eb1720651`).

- `editor-highlight-turns-red-kubuntu.png` / `editor-highlight-turns-red-ubuntu.png`: Highlight tool (yellow) draws a red highlight after clicking an existing red rectangle.
- `editor-arrow-turns-yellow-kubuntu.png`: Arrow tool (red) draws a yellow arrow after clicking an existing yellow highlight.
- `editor-arrow-turns-black-kubuntu.png`: Arrow tool (red) draws a black arrow after clicking an existing redaction box.
- `gallery-unavailable-overlap-kubuntu-100.png` / `gallery-unavailable-overlap-kubuntu-150.png` / `gallery-unavailable-overlap-ubuntu-100.png`: In History Gallery view, `Saved previously · Local file unavailable` overlaps the right-aligned timestamp.
- `mainwindow-overflow-ubuntu-150-after-scale.png` / `mainwindow-overflow-ubuntu-150-fresh.png`: On Ubuntu 26.04 GNOME at 150% scale (1920x1080), the main window opens wider than the work area beside the dock, pushing the Close (`×`) button off the right edge of the screen.
