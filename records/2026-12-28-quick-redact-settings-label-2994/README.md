# Quick redact keeps the next settings row readable (#2994)

Synthetic, offscreen OCR and Quick redact mask replay for putgd/put.gd-desktop#2994.

Baseline: `732bbb089edc8a6624485bb76dd3845ba0271484`.
Changed build: `528b5a7b29682a8168d28601fec037962d6d0918`.

Environment: disposable Ubuntu 26.04 Kubernetes build container; Qt 6.10.2 with the offscreen platform; PaddleOCR/ONNX Runtime 1.23.2 and Tesseract 5.5.0. The screenshots below show the PaddleOCR result with Keys and tokens selected, using the production matcher and mark-box calculation. There is no compositor or desktop session; these are OCR/matcher checks, not desktop acceptance. Rendering and encoding acceleration were not exercised.

- `before-router.png`: the baseline covers the synthetic password and the next row's Router address label.
- `after-router.png`: the changed build covers the password and keeps Router address readable.
- `after-stacked.png`: the changed build still covers a password directly below its label.

All image content is made up. The IP is from the documentation range. No user capture or raw lab log is included.
