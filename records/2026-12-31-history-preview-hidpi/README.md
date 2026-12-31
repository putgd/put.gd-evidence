# History Preview HiDPI Sharpness (100%, 150%, and 200% Scale)

Sanitized before/after captures showing History inspector preview rendering on a GNOME 50.1 Wayland desktop container (`ubuntu:c7d763024cca`) using synthetic 3840x2160 calibration content (zero real user data or secrets).

- **Before (`origin/nightly` `7db4d61feb`):** `HistoryPreview::refit()` scaled into a 1x logical-pixel `QPixmap`, causing visible softness at 150% and 200% display scales.
- **After (`fix/history-preview-hidpi` `1cf066ca90`):** Scales directly to physical pixels with matching `devicePixelRatio()`.

## Images

- `before_200.png` / `after_200.png`: Full History window at 200% scale (`3840x2160 @ 2.0`).
- `crop_before_100.png` / `crop_after_100.png`: 1:1 physical-pixel preview crop at 100% (`1920x1080 @ 1.0`, identical).
- `crop_before_150.png` / `crop_after_150.png`: 1:1 physical-pixel preview crop at 150% (`2880x1620 @ 1.5`, +117.6% 1px contrast).
- `crop_before_200.png` / `crop_after_200.png`: 1:1 physical-pixel preview crop at 200% (`3840x2160 @ 2.0`, 6.00x 1px contrast, parity 0.203 -> 0.941).
