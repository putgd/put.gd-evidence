# Recording preview, filmstrip, and poster colorspace fix (#3683)

- **Date (UTC):** 2026-12-23
- **Environment:** Disposable NixOS 26.11 Hyprland Wayland guest (1920x1080@60, `wlr-capture`) hosted on `nixos66`
- **Baseline vs Fix:** `origin/nightly` (`c7797da99`) vs `fix/recording-preview-colorspace-3683`

## Scenario

Recorded a fullscreen 1920x1080 colour chart (`#FF0000`, `#00FF00`, `#0000FF`, `#808080`) live through `putgd` / `putgd-record` (`x264enc`, BT.709 limited range) before and after the `FrameScaler` fix, then compared the Review window main preview, timeline filmstrip tiles, History video posters, and exported MP4.

## Measured RGB

| Surface | Before (BT.601 default) | After (`FrameScaler`) |
| --- | --- | --- |
| Live exported 1080p MP4 | R `(249,0,0)` G `(0,252,0)` B `(0,0,250)` Gr `(128,128,123)` | R `(249,0,0)` G `(0,252,0)` B `(0,0,250)` Gr `(128,128,123)` |
| Review window main preview | R `(230,0,0)` G `(18,255,5)` B `(1,0,240)` Gr `(128,128,125)` | R `(251,0,0)` G `(0,253,0)` B `(0,0,251)` Gr `(128,128,125)` |
| Timeline filmstrip tile | R `(228,0,0)` G `(16,255,3)` B `(1,0,240)` | R `(250,0,0)` G `(0,252,0)` B `(0,0,249)` |
| History poster (BT.709 recording) | R `(231,0,2)` G `(18,255,6)` B `(1,0,241)` Gr `(128,127,126)` | R `(253,0,0)` G `(0,253,0)` B `(0,0,252)` Gr `(128,127,126)` |
| History poster (exported untagged MP4) | R `(249,0,0)` G `(0,251,0)` B `(0,0,250)` Gr `(128,127,124)` | R `(249,0,0)` G `(0,251,0)` B `(0,0,250)` Gr `(128,127,124)` |

## Image

`before-after.png`: left column = before (`origin/nightly`), right column = after (`#3683` fix); top row = Review window with main preview and timeline filmstrip, bottom row = History BT.709 video poster (2x nearest-neighbour zoom).
