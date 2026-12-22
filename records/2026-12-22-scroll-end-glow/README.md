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

## With the change to the scroll tracker

2026-12-22, the tracker of nightly `39c1e906c` with and without the change. These are not desktop captures. A headless compositor showed the pages, a virtual pointer turned the wheel, and every frame the screen showed was recorded and then played through both trackers. The pages are plain GTK 4, GTK 3 and Qt text views and a web page in Qt WebEngine, 200 to 800 px high.

`last-lines-replayed.png` is one GTK 3 recording, saved by both trackers.

| Recorded pages | Nightly | With the change |
| --- | --- | --- |
| GTK 4 and GTK 3, 100% and 125%, light and dark, page end reached under the glow | 17 to 61 wrong rows at the end in each | 0 in each |
| GTK 4, a text cursor blinks in the last line | 43 or 16 rows | 16 rows, the cursor itself |
| Qt, a text cursor blinks in the last line | half of the cursor | the whole cursor |
| Web page with an animation, a link's address or a highlight at the end | 16 to 48 rows | the same |

Earlier screen recordings, through both trackers:

| Recordings | Result |
| --- | --- |
| 160 from desktops, 28,165 frames | the same positions and the same pictures |
| 53 from GTK, Qt and web pages, most of them at 125%, 4,250 frames | 52 the same. Both trackers place the last one wrongly; there a piece of one row, 40 px wide, was filled with the background and now holds what the frame showed |

`record-frames.c.txt`, `pages.py.txt` and `record.sh.txt` record such frames, and `replay.cpp.txt` plays them.
