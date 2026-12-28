# Okular at 150%: a PDF drawn a pixel to the side is followed to the end

For [#4091](https://github.com/putgd/put.gd-desktop/issues/4091). Scrolling captures of a made-up five-page PDF in Okular 26.12.0 at Fit Width, scrolled by hand with a mouse wheel on Fedora 45, Plasma 6.8.4 Wayland, 1920 × 1080 at 150%, in a container desktop in the lab.

* `before.png`: nightly 26.1228.11914 (`cbb2cc8b7`). The whole saved picture, 1566 × 849. The page was lost at the first step and put.gd said so.
* `after.png`: `a22cc940f`. The whole saved picture, 1566 × 11244, down to the last line of the PDF.
* `after-joins.png`: rows 700 to 1500 of the second picture at full size, across the first scroll steps.

`before.png` and `after.png` are shrunk to 40%. The pictures are otherwise as put.gd saved them.
