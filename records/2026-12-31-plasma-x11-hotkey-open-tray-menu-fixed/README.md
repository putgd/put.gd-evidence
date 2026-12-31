# Plasma X11: put.gd asks to close an open tray menu (#4443, #4446)

Kubuntu 26.04 with Plasma on X11, in a lab container. put.gd was built from
`de2187d6539ebdd503a3ea76452aeb4145c9b875` (pull request #4446).

- `put-gd-asks-to-close-the-menu.png`: the Capture region hotkey was pressed while put.gd's tray menu
  was open, and a click then closed the menu. put.gd's notice says that a menu was in the way.

Without the change, tried with the menu of Plasma's own panel, put.gd showed no notice, and the first
drag only closed the menu.
