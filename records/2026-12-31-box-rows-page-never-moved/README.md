# Auto-scroll adds a box's hidden rows although the page never moved

Omarchy in a disposable lab desktop, Chromium, the AppImage of nightly `06bcfd6f5c`, a 1,510 x 720 px area. The page is made up: two log boxes, 340 px tall and each with its own scrollbar, lie in the first screen. All text is random words.

- `the-page.png`: the top 1,200 rows of the page as they are, made smaller.
- `before-chromium.png`: an Auto-scroll capture. The page never moved, but the picture is 1,200 rows tall instead of 720: 480 hidden rows of the first box were added inside it. put.gd said only "Saved locally".
