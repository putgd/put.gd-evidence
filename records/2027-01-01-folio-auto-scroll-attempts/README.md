# Auto-scroll in Omarchy's Folio: what three attempts at a fix gave

Issue putgd/put.gd-desktop#4644. Branch `fix/4644-first-step` at `174c59e62b` (not merged), AppImage, Omarchy container (Hyprland, Wayland), 150 made-up files, a 250 x 920 region over the file list. The right image is 4,766 px tall.

- `right.png`: one of 3 right images out of 12.
- `doubled-rows-with-warning.png`: rows 118 to 144 are there twice, 12 px apart. put.gd warned. 4,754 px.
- `garbled-rows-no-warning.png`: rows 36 to 38 are damaged and put.gd gave no warning. The height is right.
