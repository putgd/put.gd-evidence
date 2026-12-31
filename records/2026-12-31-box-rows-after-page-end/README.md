# Auto-scroll added a code box's hidden rows after the page's end

For issue #4526 and pull request #4532 in put.gd-desktop. Omarchy in a disposable lab desktop, the AppImage of each commit, a 1,720 x 900 px area, Firefox.

The page is Prism's public documentation of its line-highlight plugin (prismjs.com). It ends with a 512 px tall code box with its own scrollbar. Each capture starts 900 px above the page's end, with the box put back to its start, so the right picture is 1,800 px tall.

- `before-firefox.png`: nightly `06bcfd6f5c`, Auto-scroll. The picture is 9,636 px tall. This is a part of it, rows 700 to 2,700, made smaller: the page's footer is torn and the box's hidden code goes on over it. put.gd said only "Saved locally".
- `after-firefox.png`: the pull request's build `e1ef744b4a`, Auto-scroll. Rows 700 to 1,800, the end of the picture: the box, then the footer, whole.
