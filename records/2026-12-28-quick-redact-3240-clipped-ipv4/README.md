# Leading digit of an IPv4 address in 11 px text

[Issue #3240](https://github.com/putgd/put.gd-desktop/issues/3240) reports a leading digit left visible after Tesseract put the digit inside the neighbouring word's box.

- `baseline-clipped-start.png` and `candidate-clipped-start.png` show the same synthetic crop, enlarged four times. The seed is 2851 and the font is Fedora's Noto Sans at 11 px. A Kubernetes Ubuntu 26.04 container built each revision's Quick redact matcher and supplied the reported OCR box geometry directly. The baseline at `fe8b6bf60891f4b25b15225a83dfaf901f302e59` leaves 11 ink pixels from the leading digit. The candidate at `1ee91ea3dabc7523d88c9fe1dc8ee4db3d31637b` covers them and leaves the preceding word visible.
- `ordinary-control.png` is a crop from the baseline's live Fedora 45 GNOME Wayland upload check with PaddleOCR. The ordinary text uploaded without a prompt and was identical to the input.

The baseline's separate live Fedora check prompted and covered all 40 generated pages with both engines. The clipped-box comparison supplies the old geometry directly to reproduce the defect independently of the current engine's reading.
