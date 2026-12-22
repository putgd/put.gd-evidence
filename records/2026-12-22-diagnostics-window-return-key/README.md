# Diagnostics package window: Return cancels when the window is opened again

Seen with the published AppImage 26.1222.9395 on Fedora 45 KDE Plasma Wayland, with a new, empty profile. The folder was looked at after every Return.

| Opening | Tries | Keyboard focus | After Return |
|---|---|---|---|
| First after a start | 4 | not on a button | window stays open, package saved |
| Again, after Cancel was clicked | 4 | Cancel | window closes, nothing saved |
| Again, after a save and a click on Close | 4 | Cancel | window closes, nothing saved |
| Again, after closing it with Esc | 1 | not on a button | window stays open, package saved |

The focus was read in every try except the first one of the first three rows.

- `return-key.png`: before and after Return, on the first opening and when opened again after Cancel.
- `taller-window.png`: after a save the window reopens 530 pixels tall instead of 483, with its rows spread out. This happened every time. It doesn't happen after Cancel, and it doesn't grow further.
