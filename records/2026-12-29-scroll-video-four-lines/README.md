# Auto-scroll repeats four numbered lines beside a playing video

Found while checking putgd/put.gd-desktop#4154 on the package from putgd/put.gd-desktop#4189, build `31b225df9037ac257ad2c559ec5cdd36365763d5`. Fedora 45 GNOME Wayland in a disposable container used Mutter screencast and Mutter remote desktop. The page, animation, text and color marks are synthetic.

Both pictures show the same 1,000 × 800 crop starting 240 pixels down the saved picture. The video can be at a different point in each picture.

- [Auto-scroll](duplicate.png) saved 4,160 pixels of height. After line 0020 it goes back to 0017 and repeats lines 0017 through 0020. The colored cells are torn.
- [Expected order](expected.png) comes from scrolling the same page by hand on the same build. It saved 4,000 pixels of height. Line 0021 follows 0020.
