# Budgie X11: put.gd asks to close an open tray menu (#4443, #4446)

Ubuntu 24.04 with Budgie on X11, in a lab container. put.gd was built from
`d0d845b8654e51bc20159715f85529e79d2bf3e9` (pull request #4446). The wallpaper is Budgie's own.

- `1-put-gd-asks-to-close-the-menu.png`: the Capture region hotkey was pressed while put.gd's tray
  menu was open. put.gd shows no selection, and its notice says that a menu is in the way.

The state before the change is in `records/2026-12-31-budgie-x11-hotkey-open-tray-menu/`.
