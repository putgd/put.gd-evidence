# Scrolling capture checks on a real desktop

What was tested: the driver recipes in `tools/lab/surface_driver/recipes/scroll.py`.

- Build: 26.1221.9027 (`0dddb5d091ae16a0d9a7a04959e8435c7e762d68`), the published AppImage, checked against the release's SHA256SUMS.
- Desktop: Kubuntu 26.04, Plasma on Wayland, a physical lab machine at 100% scale, with a real mouse wheel and pointer.
- Date: 2026-12-22 (UTC).

`by-hand.png` shows one check: put.gd following the wheel, part of the picture it saved, and the same part of a red run in which the page itself lost three rows.

`full-screen-stripe.png` shows a failure. With a region that fills the screen, put.gd saved one row's colour as a 16 px wide stripe from 1,720 to 2,167 px (yellow frame). The page is redrawn on the left for comparison.

`scrollbar-jump-back.png` shows another failure, on Linux Mint 22.3 (Cinnamon, X11) and on Kubuntu. The page's scrollbar was dragged far down until put.gd said it had lost the page, then dragged back. The saved pictures have rows in the wrong place.

`scrollbar-jump-unnoticed.png` shows the same jump when put.gd does not notice it, in two runs on Kubuntu.

`black-first-frame.png` shows a capture on Kubuntu, started with the hotkey and a drag, that said it had lost the page before anything scrolled. The saved picture is black.

`touchpad-end-strip.png` shows the end of a picture on Kubuntu after two fingers on a touchpad scrolled to the page's end in Firefox. The browser bounces past the end, and the strip it shows then is in the picture.

`own-notifications.png` shows two of put.gd's notifications over the page on Kubuntu (left), and the same place just after the next capture started (right). put.gd took them off the page.

`pause-sign.png` shows put.gd's bar on Kubuntu: auto-scroll is on, its pause sign is clicked, and a moment later auto-scroll is on again.

`lost-at-start-tray.png` shows the same start with the published 26.1222.9395 AppImage on Kubuntu, this time from the tray menu: the bar says it lost the page, and nothing has been scrolled.

The page is made up: numbered rows, a bar code per row, and coloured squares.
