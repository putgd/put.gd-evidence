# ClipExporter BT.709 to BT.601 neutral bar comparison

- **Change:** Use FFmpeg's `colorspace` filter for measured limited-range BT.709 `yuv420p` recording exports instead of `sws_scale` (`perf/10wh-r7-export-colorspace`, commit `6effab77a8`).
- **Content:** Synthetic color-bar test clip only (no personal content, no credentials).
- **Image:** `neutral-bars-original-nightly-new.png` shows enlarged White (`255/255/255`), Mid-Gray (`128/128/128`), and Dark-Gray (`64/64/64`) patches comparing the lossless original source, nightly (`sws_scale`, which drifted neutrals down by up to 5 levels on FFmpeg 6.1), and the new `colorspace` path (exact `255/128/64`, error `0`), with FFmpeg 8.0 summary metrics noted at the bottom.
