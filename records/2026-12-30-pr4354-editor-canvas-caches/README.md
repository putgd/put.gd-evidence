# PR #4354: Image editor canvas caches before/after visual verification

Sanitized synthetic before/after crops captured on live Kubuntu 26.04 Plasma Wayland (`QT_QPA_PLATFORM=wayland`, Qt 6.10.2, Release `-O3 -DNDEBUG`, default render caches ON) comparing:

- **Before:** `9d78783263822b54ad3199c22c9e1759f35c1c54` (`nightly` base)
- **After:** `a0e4df73b9b2729e37c435638cc33d410a07b177` (PR #4354 head, `perf/10wh-editor-canvas-caches-clean`)

All images use synthetic test content only and verify `maxDiff <= 6` and `gt8 == 0` across `1.0×`, `1.25×`, and `1.5×` DPR.

## Files

- `before-4k-dark-1.0x.png` / `after-4k-dark-1.0x.png` — 4K fitted canvas (Dark theme, `1.0×` DPR) with text labels, speech bubbles, redaction mask, arrow, and drop shadow (`maxDiff = 5`, `gt8 = 0`).
- `before-4k-dark-1.25x.png` / `after-4k-dark-1.25x.png` — 4K fitted canvas (Dark theme, `1.25×` DPR, `maxDiff = 6`, `gt8 = 0`).
- `before-4k-dark-1.5x.png` / `after-4k-dark-1.5x.png` — 4K fitted canvas (Dark theme, `1.5×` DPR, `maxDiff = 4`, `gt8 = 0`).
- `before-small-text-dark-1.0x.png` / `after-small-text-dark-1.0x.png` — 16px/18px/22px crisp text labels on dark base (`1.0×` DPR, `maxDiff = 4`, `gt8 = 0`).
- `before-small-text-dark-1.25x.png` / `after-small-text-dark-1.25x.png` — 16px/18px/22px crisp text labels on dark base (`1.25×` DPR, `maxDiff = 1`, `gt8 = 0`).
- `before-small-text-dark-1.5x.png` / `after-small-text-dark-1.5x.png` — 16px/18px/22px crisp text labels on dark base (`1.5×` DPR, `maxDiff = 4`, `gt8 = 0`).
