# Fractional-scale region crop before and after (#4745)

Synthetic test-pattern verification on Kubuntu 26.04 (KDE Plasma Wayland, KWin 6.6.7), comparing nightly `27.102.13383` (`a2babd702ef007879ae0da44bcc14093d03f8462`) against `fix/4745-fractional-region-crop` (`f39669eb798da72821378b498c6c48775cd9419b`).

The synthetic pattern places a dark navy box with a cyan inner border inside an orange surround, so any one-pixel overshoot shows as a bright orange edge.

## 1920 × 1080 at 175% (drag 508,268 → 588,348; expected 140 × 140)
- `before-1080p-175-crop.png` — Nightly saved `141 × 141` with a 1 px orange stripe along the right and bottom edges.
- `after-1080p-175-crop.png` — Fixed saved exact `140 × 140` with clean cyan borders on all four edges.
- `before-1080p-175-pill.png` — Nightly live size label showing `141 × 141`.
- `after-1080p-175-pill.png` — Fixed live size label showing `140 × 140`.

## 2560 × 1440 at 150% (drag 800,400 → 880,480; expected 120 × 120)
- `before-1440p-150-crop.png` — Nightly saved `121 × 120` with a 1 px orange stripe along the left edge.
- `after-1440p-150-crop.png` — Fixed saved exact `120 × 120` with clean cyan borders on all four edges.
- `before-1440p-150-pill.png` — Nightly live size label showing `121 × 120`.
- `after-1440p-150-pill.png` — Fixed live size label showing `120 × 120`.
