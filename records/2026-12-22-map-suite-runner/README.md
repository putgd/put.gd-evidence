# Map suite runner, first results on Aurora

The runner's first checks on a real Aurora KDE Wayland desktop, 22 December 2026, with the published
AppImage of `v26.1221.9025-nightly` (commit `b1a45d2eb0b22da9b4b5c2067f5098c54309cdd2`).

| File | What it shows |
| --- | --- |
| `editor-copy-image.png` | `editor.copy_image` after Copy image. The image read back from the clipboard matched, pixel by pixel. |
| `review-discard.png` | `review.discard`: the question before a recording is thrown away. |
| `region-selector.png` | `selectors.region_cancel`: the region selector before Esc. |

Three checks were also run while the lab broke the real thing on purpose. All three failed, as they should:
another image put on the clipboard, a saved upload with its redaction removed, and changed bytes on the
server after a retried upload.

The pictures hold only synthetic test content and the machine's default wallpaper.
