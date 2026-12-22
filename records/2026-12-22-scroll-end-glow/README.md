# Auto-scroll breaks the last lines of a GTK 4 page

A GTK 4 text view shows a glow at its lower edge when the wheel turns on after the end of the page. The page's last rows first appear together with that glow, or just before it, and the saved picture keeps them damaged. 2026-12-22, 1920×1080 at 100% scale, virtual machines with software drawing, a text view of 150 or 1,500 numbered lines.

| Desktop | put.gd | Auto-scroll | By hand |
| --- | --- | --- | --- |
| Omarchy (Hyprland) | 26.1221.9027 AppImage, released | 3 of 3 damaged | 0 of 2 |
| Omarchy (Hyprland) | 26.1222.9563-dev AppImage | 3 of 3 damaged | 0 of 2 |
| Budgie (labwc) | 26.1221.9027 rpm | never reaches the end (issue 2820) | 0 of 1 |
| Budgie (labwc) | 26.1222.9563-dev rpm | 7 of 7 damaged | 0 of 3 |

Both builds have the same scroll tracker. The dev build has the change for issue 2820, which lets auto-scroll reach the end on Budgie. Two Qt text views on Budgie, captured twice each, have a right end. So have the six GTK pictures of earlier Kubuntu runs.

- `last-line-omarchy-released.png` and `last-lines-budgie.png` show the last lines of the same page, scrolled by hand and by auto-scroll. The Budgie picture is from the dev build.
- `omarchy-gtk-text-view.log` and `budgie-gtk-text-view.log` are put.gd's own logs of one capture each, both with the dev build. After the last movement the frames keep changing at the same position, then stay the same until the end.
- `edge-glow-simulation.cpp.txt` does the same with the scroll tracker alone. It needs a correct saved picture of the page as input. Tail of 39 px, a glow of 72 px that fades over 12 frames, then 25 clean frames:

| Case | Wrong rows |
| --- | --- |
| no glow | 0 |
| the last rows arrive with the glow | 71 |
| one clean frame first, then the glow | 39 |
| tail of 111 px or 241 px, arriving with the glow | 72 |
