# The selection outline is in a copied picture on Debian 13 (#4697)

put.gd 27.101.13313-nightly (commit 5459cf11ada979489b7df16683bc33cd41170c0a), .deb, Debian 13 with KDE Plasma (KWin 6.3.6, Wayland) in a lab container, 2027-01-01.

`debian-copied-picture-with-outline.png` is the screen after Copy image from region (by hotkey) and a paste into a small test window. The pasted picture has a thin double frame along its edges. The page above it, which was copied, has none. The thick black bar to the right is the test window's own text cursor.

The check `text.copy_image` failed this way in 1 of 2 runs. 26.1221.9027, the current stable, passed in 1 of 1 run.
