# Auto-scroll adds a scrolling box's rows to the end of the page

Made-up page in Firefox, captured with Auto-scroll on the lab's container desktops on 2026-12-31. The app was the AppImage built from 57bdb00de12c6b63000ef526b95eb20f6f95e81d, whose scrolling code is the same as nightly 34ec7d8f47.

The page is 3,852 px tall on Omarchy. Near its end is a table in a box with its own scrollbar, and that box lies in the middle of the capture area when the page has reached its end. Both pictures start 3,240 px down.

- `the-page.png`: the end of the page as the browser draws it.
- `saved-with-the-boxs-rows.png`: the same place in the saved capture (Omarchy, Hyprland). The table goes on past its frame, through the paragraphs below it, and the picture is 860 px too tall. put.gd only said "Saved locally".

| Desktop | Auto-scroll, wrong without a warning | Scrolled by hand, exact |
| --- | --- | --- |
| Omarchy (Hyprland) | 4 of 4 | 2 of 2 |
| Aurora (KDE Plasma) | 4 of 4 | 2 of 2 |

In 7 of the 8 wrong captures the picture was 860 px too tall. In the other it was 33 px too tall.
