# PR #3874: Split unspaced card numbers in small text (#2921 / #3240)

- **What:** Quick redact covering unspaced 16-digit synthetic test card numbers split in 10-13 px text (`pn1` set). Each strip shows Original (top), Before / nightly (middle), and After / fix (bottom).
- **Versions:** Before: nightly `c4cf72748`; After: PR #3874 (`667a60398`, merge commit `4a4748362`).
- **Desktop:** Synthetic small-text OCR renders (PaddleOCR dark/light and Tesseract dark).
