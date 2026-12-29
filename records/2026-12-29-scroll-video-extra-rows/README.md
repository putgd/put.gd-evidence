# Auto-scroll adds 13 rows to a full-window video in Firefox

Related to putgd/put.gd-desktop#3674. [The saved capture](oversized.png) shows a synthetic playing video followed by 56 numbered entries. The video should occupy rows 0 through 559. The first entry begins at row 573. The rest of the article matches the 2,240-row browser reference pixel for pixel.

This happened twice with Firefox 162.0.2, Kubuntu 26.04 Plasma Wayland in a disposable Kubernetes container, AMD Radeon 740M, KDE screencast and KWin fake input. The DEB was a diagnostic build at `e7836c2404c50394d63665f29afaf58592cd77b2` with the live tracker from nightly `a18e3b406ed90be39fec1cb15a1f6084649f4225`. The fixture was at `a5f25a2d994dff815227dc51ffdfc31d3386f466` in the private test harness checkout. The browser moved 207 pixels on the first wheel turn. The tracker placed 220. Neither capture warned.

A separate lab check reconstructed the motion with synthetic frames from the same animation. The published and newer trackers both placed a four-pixel move at 17 pixels. The original live frames were not retained.
