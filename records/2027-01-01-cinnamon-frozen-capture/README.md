# Linux Mint Cinnamon X11 frozen capture — Color picker at 1080p and 4K

Synthetic screenshots captured on Linux Mint 22.3 Cinnamon X11 (`put.gd` commit `324ddf78db`, branch `perf/10wh-r7-cinnamon-frozen-capture`, `ubuntu24.04` package) showing the active Color picker (`pickcolor`) loupe over a frozen multi-window photo-rich desktop after skipping the discarded full-screen `org.Cinnamon.ScreenshotArea` PNG write.

- `after-pickcolor-1080p.png` — `1920×1080` (`pickcolor` median `435 ms → 134 ms`, `3.25×` faster)
- `after-pickcolor-4k.png` — `3840×2160` (`pickcolor` median `1,563 ms → 255 ms`, `6.12×` faster)

All windows, URLs (`atlas.example.test`), code, and images shown are 100% synthetic test fixtures.
