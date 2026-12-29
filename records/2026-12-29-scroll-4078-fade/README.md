# Scrolling capture of fading pictures (#4078)

Sanitized crops from synthetic scrolling capture tests in disposable Kubuntu 26.04 Plasma Wayland containers (1920x1080 100%, `kde-screencast`, `kwin-fake-input`).

- **Before (`098b8afb0`, #4083 head):**
  - `before-firefox-auto.png`: Firefox 162.0.2 auto-scroll of a 300 ms ease-in-out fading picture keeps `#ccc` grey placeholder strips at both upper corners (7,080 wrong px, 0 warnings).
  - `before-chrome-hand.png`: Chrome 159.0.8154.112 hand scroll of the same fading picture keeps `#ccc` grey strips and mid-fade pixels at both sides (10,080 wrong px, 0 warnings).
- **After — fading pictures (`7d8a4da3d`, same fade pixels verified on `9258f31f4`):**
  - `after-firefox-auto.png`: Firefox 162.0.2 auto-scroll saves the finished picture with 0 grey pixels and 0 warnings.
  - `after-chrome-hand.png`: Chrome 159.0.8154.112 hand scroll saves the finished picture with 0 grey pixels and 0 warnings.
- **After — late player over `#ccc` placeholder (`9258f31f4`, known limit matching nightly `d1da0b28c`):**
  - `after-player-auto.png`: Firefox 162.0.2 auto-scroll of an animated canvas player loading over a `#ccc` placeholder. The grey upper-corner blocks and right-edge seam remain (`old=2,000`, `playerPx=593,672`, `outside=0`), now saved with a warning (`mismatched=1`) matching nightly `d1da0b28c` (`old=2,040`, `mismatched=1`).
