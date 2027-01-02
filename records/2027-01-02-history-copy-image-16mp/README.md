# History Copy image above 16 megapixels (#4755 / #4756)

Sanitized container desktop screenshots for [issue #4755](https://github.com/putgd/put.gd-desktop/issues/4755) and [PR #4756](https://github.com/putgd/put.gd-desktop/pull/4756), captured on Omarchy Hyprland (Wayland, Qt 6.12.1) with synthetic content only and default resource limits (`limits.imagePixels = 100000000`, `limits.imageBytes = 512 MiB`, `limits.pendingImageBytes = 64 MiB`).

- `before-history-copy-16mp-error.png` — Before fix (`27.102.13408-dev+g60f3f4d845ff`): pressing **⋯ → Copy image** in History on a real `1880 × 9440` (17.75 MP) scrolling capture shows the error toast *"The image exceeds the image size limit."*
- `after-history-copy-16mp-copied.png` — After fix (`27.102.13416-dev+ga57fbf87b51e`, commit `a57fbf87b5`): pressing **⋯ → Copy image** in History on a real `1880 × 9440` (17.75 MP) scrolling capture succeeds with *"Original image copied."* and places the `1880 × 9440` PNG on the clipboard.
- `after-firefox-paste-40mp.png` — After fix (`27.102.13416-dev+ga57fbf87b51e`): pasting a 40 MP (`4000 × 10000`, 8.93 MB) put.gd PNG copied from History into Firefox via `Ctrl+V` delivers and renders the full `4000 × 10000` `image/png`.
