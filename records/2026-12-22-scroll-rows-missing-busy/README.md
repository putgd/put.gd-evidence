# Auto-scroll saved a picture with two rows missing

Omarchy (Hyprland), 1920×1080 at 100% scale, two processors, software drawing, 2026-12-22. put.gd 26.1221.9027 (AppImage), scrolling capture started from the command line over a ruler page in fullscreen Chromium. Four idle loops kept both processors busy for 6 seconds, from just before the start. The misplaced frame came about 2 seconds after they had ended, so the load may have nothing to do with it.

- `saved-rows-067-090.png` is a part of the saved picture. Row 078 follows row 075: rows 076 and 077 are missing, and some cells in the rows above are mixed.
- `saved-wrong.png` is that whole picture, and `saved-right.png` is a correct one of the same page part, 4,920 px tall. The other five captures in this setup (two with this build, three with 26.1222.9563-dev) all saved exactly this file. With the positions in the log it can stand in for the page when the frames are rebuilt.
- `trace.log` is put.gd's own log of that capture. At `t=327566` a frame was placed at 19 px, outside the 99±39 px that the wheel step allowed, with confidence 1.00. The right place was 99 px.

The saved picture is 4,840 px tall. The page part is 4,920 px. One of three captures with this build was wrong.
