# Orca 46.1 reads the Settings and Destinations status line on Linux Mint (#3009)

Cropped layout captures from a disposable Linux Mint 22.3 (Cinnamon, X11, Orca 46.1) guest running build `be2199ecbefaa798465835fac52b8dc872a3ff05` (`ubuntu24.04` DEB) in light theme:

- `settings-without-message.png`: Bottom of Settings -> Save & share with a valid folder path. The status row collapses to zero height with no top hairline or empty strip.
- `settings-with-message.png`: Bottom of Settings -> Save & share after typing `not/a/full/path` and leaving the field. The red status line appears and Orca 46.1 reads it in flat review.
- `destinations-without-message.png`: Bottom of Destinations with no error. The status row collapses to zero height with no empty strip.
- `destinations-with-message.png`: Bottom of Destinations while the invalid folder error is active. The red status line appears and Orca 46.1 reads it in flat review.
