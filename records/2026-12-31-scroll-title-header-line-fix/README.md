# Scrolling captures: page title and header line, before and after

For #4373 and #4376. Real captures of the public user guide in Firefox on Kubuntu Wayland (Kubernetes container, Intel HD 530) were recorded frame by frame. "Before" is nightly's tracker and "After" the fixed one, both run on the same recorded frames.

- `title.png`: the page title, cut before and whole after (2x).
- `header-line.png`: the line under the page's header (2x).
- `scrap.png`: the one known way a capture can be worse afterwards, a piece of the left menu on blank page (2x, #4374).
- `strip-before.png`, `strip-after.png`: whole images. The gray scroll bar strip at the right edge is 79 rows longer after the fix.
