# Fix #4101: History Gallery status and timestamp separation at 100% and 150% scale

Sanitized Before/After screenshots from disposable Kubuntu 26.04 (KDE Plasma Wayland, Light theme) desktop runs for [PR #4128](https://github.com/putgd/put.gd-desktop/pull/4128) (Fixes [#4101](https://github.com/putgd/put.gd-desktop/issues/4101)).

- **Before build:** `26.1228.11926-nightly` (`eb17206518fbcc0549790f30efe5526450b1138a`)
- **After build:** `26.1229.11975-dev+gb0344b380c46` (`b0344b380c467d63995aedcee3eb3cc6af94b33e`)
- **Cards shown left to right:**
  1. Long scrolling capture status note (`Stopped at the maximum length after capturing twenty full screens`)
  2. Local-only capture whose file was deleted outside put.gd (`Saved previously · Local file unavailable`)
  3. Normal local-only capture (`Full desktop · Copied to clipboard`)

## Images

- `before-100.png`: Nightly at 100% scale — cards 1 and 2 paint status text directly over `Just now`.
- `after-100.png`: Fixed branch at 100% scale — cards 1 and 2 elide cleanly with a gap before `Just now`.
- `before-150.png`: Nightly at 150% scale — cards 1 and 2 paint status text directly over `Just now`.
- `after-150.png`: Fixed branch at 150% scale — cards 1 and 2 elide cleanly with a gap before `Just now`.
