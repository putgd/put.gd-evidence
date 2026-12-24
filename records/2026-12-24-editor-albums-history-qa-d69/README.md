# Image editor, albums, and History manual QA on Debian 13 Plasma Wayland

Manual exploratory QA run on 2026-12-24 UTC using real mouse and keyboard input on physical Debian 13 (trixie) KDE Plasma Wayland (KWin 6.3, Qt 6.8.2) at 100% and 150% display scaling, in both dark and light themes, plus a keyboard-only pass.

## Environment and build

- **Host:** Debian 13 (trixie), Linux 6.12.121+deb13-amd64, KDE Plasma Wayland (`1920x1080`, tested at 100% and 150% scale)
- **Build:** `putgd 26.1223.11098-nightly` (`putgd-26.1223.11098-nightly-debian13-x86_64.deb`, SHA-256 `677c6010bd8c93f80be7b3f298d874b7a92abe3bd70f863aed14d76a0b08c9cf`), run in an isolated private config/data/runtime directory in local-only mode with made-up test content only.

## Pictures

- `pictures/01-16bit-png-refused.png` — Static 16-bit PNGs over ~524K pixels refused with `Edit failed · The editor opens static PNG or JPEG files`.
- `pictures/02-transparent-blur-canvas-vs-saved.png` — Blur and Pixelate on a transparent PNG: sharp original text bleeds through in the editor canvas and semi-transparent areas double-composite, unlike the exported PNG.
- `pictures/03-emoji-text-editor.png` and `pictures/03b-emoji-text-saved.png` — Emoji (`🚀 🎉 🔥 👍 ✅`) in editor Text marks render as tofu boxes in IBM Plex Sans / DejaVu Sans and disappear completely when Noto Color Emoji is selected.
- `pictures/04-clear-history-leaves-failed-rows.png` — `Clear history records` reports `History cleared.` while 10 failed `Region & edit capture` entries remain permanently.
- `pictures/05-local-only-says-upload.png` — Editor configured for `Save to the local archive` (`Not uploaded`) still labels the primary button `Upload`.
- `pictures/06-clear-style-transparent-grey-box.png` — Capture style `Clear` preset fills the transparent interior of a transparent PNG with a solid translucent grey shadow box.
- `pictures/07-style-tool-mixed-panel.png` — Style tool active with a Text mark selected mixes Style controls directly into the `Text` inspector panel with no heading or divider.
- `pictures/08-text-placeholder-truncated.png` — Editor inline text box truncates `"Type, then press Enter"` to `"Type, then press..."` at the default 28 px font size.
- `pictures/09-filmstrip-text-icon-on-failed-edits.png` — History Filmstrip view shows a text (`T`) icon for failed image edits without thumbnails.
