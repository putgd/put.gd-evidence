# Words under a see-through header in a scrolling capture (#3842)

`before-after.png` is the same part of two saved pictures of one made-up feed page. The page has a blurred,
see-through header that stays on the screen, and posts that light up under the pointer. All names and texts are
made up.

- Source: 169 pictures of Chromium scrolling the page down, given to the scroll tracker in both builds.
- Left: `nightly` at 4c4f13e02. Right: the change for #3842.
- Host: aurora-amd, in an Ubuntu 26.04 container. This is a replay, not a live desktop run.
- Result: 854 wrong 8-pixel pieces of text before, 0 after.
