# Auto-scroll leaves out a row of an ordinary table

put.gd 26.1231.12790-nightly (AppImage), Aurora container desktop, KDE Plasma on Wayland, Firefox. The page is a made-up table of 320 rows, 40 px each. One of eight Auto-scroll captures of it lost a row without a warning.

- `row-missing.png`: the saved picture. Row 10261 is not there, and stray pixels are left in the text of rows 10259 and 10260.
- `expected.png`: the same place in another capture of the page, which is whole.
- `stray-pixels.png`: more stray pixels in the faulty picture, about 640 px higher.
