# Scrolling capture warns when an advert pushes lines down (#3659)

The pictures show the same part of a synthetic article saved by put.gd while auto-scrolling in Google Chrome on Kubuntu 26.04, Plasma Wayland, KDE screencast, 1920 × 1080 at 100%. The captions below the crops report the capture result from scroll.inspect. They are annotations, not screenshots of a notification.

- before.png shows nightly cbb2cc8b7e6776cc418895b3fdf23306ced6eec8, DEB 26.1228.11914-dev+gcbb2cc8b7e67. Lines overlap the box and one another. There was no warning.
- after.png shows e17f22f5f5ca82ff8ff7e455265ca1598c30af5c, DEB 26.1228.11915-dev+ge17f22f5f5ca. The same damage remains. The caption quotes the warning returned with the image.

At 800 px of scrolling a 130 px box opened 450 px below the top of a 1620 × 892 selection. Both saved images were 3330 px tall and differed from the browser reference at 56,743 pixels. The change warns about a risky join. Repairing the join remains open.

The private browser check also opened the box at 250 and 700 px and closed the middle box again after another 300 px of scrolling. Across Chrome 159.0.8154.112 and Firefox 162.0.2, by hand and with auto-scroll, nightly had 14 differing images without a warning, one with a warning and one exact match. On the branch all 15 differing images had a warning and the exact match had none. A pixel difference can be as small as a few marks at an edge.
