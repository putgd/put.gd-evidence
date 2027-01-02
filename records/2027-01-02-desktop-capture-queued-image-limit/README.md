# Capture desktop reaches the default queued-image limit on large desktops

The test used put.gd nightly 27.102.13383, commit
`a2babd702ef007879ae0da44bcc14093d03f8462`, AppImage SHA-256
`e57d7f1bbe223e1ecad6dbf85a31d585f976714f52cc6b4bdae80ed68b4a2cb9`.
The session was Omarchy Wayland with Hyprland 0.57.2 and virtual headless
outputs. The capture route was ext-image-copy-capture-v1. Only synthetic
test patterns and local saves were used.

- Three 3840 × 2160 outputs in a row at 100% produced a desktop of 11520 × 2160.
- A 3840 × 2160 output between two 2560 × 1440 outputs at 100% produced a desktop of 8960 × 2160.
- A 3840 × 2160 output at 200% beside a 1920 × 1080 output at 100% produced a desktop of 7680 × 2192 when the second output began 16 logical pixels lower.

Capture desktop refused each of these sizes with the default 64 MiB queued-image
limit. The screenshot shows the error log for the 4K output between two 1440p
outputs. Tests used one capture operation at a time. Monitor captures and
small regions saved correctly. Moving the lower-density output in the last
case up four logical pixels let the desktop capture save.

![Synthetic three-output desktop and the capture error](error.png)
