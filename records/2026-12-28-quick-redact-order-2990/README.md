# Quick redact keeps explicit order numbers readable (#2990)

Issue: https://github.com/putgd/put.gd-desktop/issues/2990
Pull request: https://github.com/putgd/put.gd-desktop/pull/4073

All content is synthetic. Each screenshot was visually inspected before publication. No raw lab logs or operational details are included.

Before: 298d3de0954a726d3c2ee51df117ec132c7ca8e7, build 26.1228.11906-dev+g298d3de0954a.
After: 0142089f8e58b2a35d2323ad08074ae1111dc30c, build 26.1228.11913-dev+g0142089f8e58.

Environment: disposable Ubuntu 26.04 x86-64 Kubernetes build containers; Qt 6.10.2 offscreen, CPU-only PaddleOCR/ONNX Runtime 1.23.2 and Tesseract 5.5.0. These are real-OCR matcher/mark replays, not compositor or interactive desktop checks. No GPU renderer or encoder was exercised. The frames shown use PaddleOCR, the default engine. Both engines passed the same target audit.

- before-sentences.png: seven-to-nine-digit order and invoice values are falsely covered alongside real phones.
- after-sentences.png: explicit order and invoice values remain readable; bare, labelled, international, parenthesized and dashed phones stay covered.
- before-table.png: Order number, Phone and Card columns are all covered.
- after-table.png: both order numbers remain readable while every phone and card stays covered.

The three paired synthetic source images were byte-identical before and after. A pixel-by-pixel union-of-marks audit passed all 92 target/control probes across All and Phone profiles and both OCR engines: order/invoice glyphs had zero covered pixels, all tested secret glyphs were fully covered, and no previously covered secret pixels became exposed.

Eight additional issue controls (#2994, #2993, #3782, #3841, #3240, #3669, #3220, #2921) produced 16/16 pixel-identical baseline-matcher/final masks on the same real OCR words. One Tesseract publishable-key false cover in the additional #3782 scene was identical on baseline; it is not counted as a successful readability check. The full Quick redact suite passed 1572 checks with no failures or skips on the after build.
