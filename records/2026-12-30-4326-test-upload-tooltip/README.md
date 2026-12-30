# Test upload and link no longer crashes the put.gd window

Issue putgd/put.gd-desktop#4326. Linux Mint 22.3, Cinnamon, X11, in a lab container, with a made-up custom uploader on the same computer. In both runs the window was paused for about 0.15 s around the click, so that put.gd handles the press and the release in one go, and freed memory was filled so that using it fails.

- `before-1-tooltip.png`: put.gd 26.1230.12486-nightly (`7b7bc1ecef`), the pointer resting on Test upload and link right before the click.
- `before-2-crashed.png`: the same build after the click. The window is gone and put.gd says it couldn't open it.
- `after-test-passed.png`: a build of the fix, source tree `2a958dc7010ba4e367788164df5214fdca553863`, after the same click. The window is open and the test passed.
