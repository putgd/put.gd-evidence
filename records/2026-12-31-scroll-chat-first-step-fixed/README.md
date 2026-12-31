# First step beside a changing chat: before and after

For putgd/put.gd-desktop#4430 and the fix in putgd/put.gd-desktop#4433. Both pictures are the upper left 1,050 × 355 pixels of a saved scrolling capture of a made-up Firefox page. Kubuntu 26.04 container, Plasma X11, 100% scale, software rendering, 31 December 2026.

The page moved by 41 pixels in the same frame in which the chat beside it got a message. After that a manual wheel scrolled down, up and down again.

- before.png: package 26.1231.12739-dev+g491257334125 (commit 491257334125505061313e7600c3bae540407488), whose scroll tracker chooses steps as nightly does. The first line is there twice. The image is 2,297 pixels high instead of 2,280 and put.gd gave no warning.
- after.png: private package from commit 05fb4c72dd6d67e897c9948c094ee11da4f36c58, CI run 52923219717. The image is 2,280 pixels high and matches the page pixel by pixel.
