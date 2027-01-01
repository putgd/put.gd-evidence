# Whole-screen scrolling capture on KDE: pieces of letters missing

put.gd nightly 27.101.13251, AppImage, in a lab container with Kubuntu 26.04 (KDE Plasma on Wayland), screen 1920x1080 at 200 %. Konsole is maximized and shows 260 made-up lines. The whole screen is selected, so put.gd's bar sits inside the area, at its bottom.

`auto-scroll-and-by-hand.png`: the same lines of the saved picture. Left with Auto-scroll: in "unused variable" and "roadmap.cpp.o" parts of the letters are gone. Right scrolled by hand: whole.

Seven of seven Auto-scroll captures lost the same pieces, in 12 places of 8,160 rows, and none had a warning.
