# Auto-scroll loses a long Qt text view on Aurora (#3121)

put.gd 27.101.13313-nightly (commit 5459cf11ada979489b7df16683bc33cd41170c0a), AppImage, Aurora 45 with KDE Plasma (KWin 6.8.4, Wayland) in a lab container, 2027-01-01.

`lost-the-page-at-4200.png` is the screen when auto-scroll had stopped: the bar says "Lost the page" after 4,200 px of a page that is 31,500 px tall. The page is a made-up text of 1,500 numbered lines.

The check `scroll.text_views` failed this way in 2 of 2 runs. 26.1221.9027, the current stable, stops at the same place in 1 of 1 run.
