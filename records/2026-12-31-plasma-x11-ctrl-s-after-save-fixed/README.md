# Plasma X11: Ctrl+S works right after the file window closes (#4437, #4440)

Kubuntu 26.04 with Plasma on X11, in a lab container. put.gd was built from
`a1475e4352fa5736421df8946e2b8f22d1800ac5` (pull request #4440). The picture in the editor is made up.

- `after-ctrl-s-opens-again.png`: a copy was just saved with the desktop's file window (it is in the
  list). Ctrl+S, pressed without a click in between, opened the file window again.

The state before the change is in `records/2026-12-31-plasma-x11-ctrl-s-after-save/`.
