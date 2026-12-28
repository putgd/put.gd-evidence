# Pressing Done after a picture loads at rest

In [#3944](https://github.com/putgd/put.gd-desktop/issues/3944), a grey rectangle on a synthetic page turns into a landscape. These crops show the same area in the PNG saved to local History.

| Firefox with manual wheel input | Nightly | Branch |
| --- | --- | --- |
| Picture after scrolling stopped | [652,800 grey pixels](before.png) | [0 wrong pixels](after.png) |

Six wheel events moved the page down 1,242 pixels. The entire 1,360 × 480 rectangle was in view. The picture loaded 800 ms after scrolling stopped. The test pressed Done another 800 ms later, without scrolling again. Both images measured 1,920 × 2,134. Both matched the fully loaded reference everywhere outside the rectangle. Neither run skipped a frame or warned. Nightly placed 61 frames and the branch placed 63.

- Nightly DEB 26.1228.11914-dev+gcbb2cc8b7e67 from cbb2cc8b7e6776cc418895b3fdf23306ced6eec8.
- Branch DEB 26.1228.11917-dev+g7176242cfc71 from 7176242cfc71d38c5db7b2fd71cc93f43196b338.
- Private harness 69d4e9a069432a43ceb1641afb52ecdf8de01f98, scroll_pane.rest3944.
- Disposable Kubuntu 26.04 Plasma Wayland containers, Firefox 162.0.2, 1,920 × 1,080 at 100% scale. KDE screencast captured a 1,920 × 892 pane. Independent wheel input used libei.
