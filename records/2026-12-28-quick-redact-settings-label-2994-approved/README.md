# Quick redact keeps the next settings row readable (#2994)

Synthetic, offscreen OCR and Quick redact mask replay for putgd/put.gd-desktop#2994 and PR #4065.

Baseline: `732bbb089edc8a6624485bb76dd3845ba0271484`.
Changed and independently code-reviewed build: `ac06cf5221ebd9deefc354091bb4cbc930de5806`.

Environment: disposable Ubuntu 26.04 Kubernetes build container; Qt 6.10.2 with the offscreen platform; PaddleOCR/ONNX Runtime 1.23.2 and Tesseract 5.5.0. These screenshots show the PaddleOCR result with Keys and tokens selected, using the production matcher and mark-box calculation. Both engines preserve the password and next-row label in this table at the changed head. There is no compositor or desktop session; these are OCR/matcher checks, not desktop acceptance. GPU rendering and encoding were not exercised.

- `before-router.png`: baseline covers the synthetic password and the next row's Router address label.
- `after-router.png`: changed build covers the password and keeps Router address readable.
- `after-stacked.png`: changed build still covers a password directly below its label.

The exact changed head passed 1,552 focused Quick redact checks with no failures or skips and received Gemini 4 Neon High approval in round 4. The larger replay used 25 synthetic scenes with each engine (50 real OCR reads), plus baseline/current matcher comparisons on identical OCR candidates. No new exposed secret pixels were found across 252 tested probes. Four baseline OCR profile gaps remain separate: Paddle splits one additional wrapped Password label (Keys and All), and Tesseract duplicates an IP digit on two additional passphrase scenes (All). These gaps are not passes. Full verification and review results are on PR #4065.

All image content is made up. The IP is from the documentation range. No user capture or raw lab log is included.
