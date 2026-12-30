# Visual parity and live Plasma proofs for 10WH UI split (PR a & PR b)

Sanitized screenshots (100% synthetic test content only, zero credentials or private paths) captured in disposable Kubernetes desktop containers comparing the shared merge-base commit against both split PRs from #4278 (Part of #4221):

- **Before (shared merge-base `nightly`):** `1d7f6fb855bc1ea5e65d07b52f116a49cd021679`
- **PR (a) `perf/10wh-ui-lazy-settings` (lazy Settings pages & gated recording probes):** `7b9115801912369674479c4a35e7d5ede764a8c2`
- **PR (b) `perf/10wh-ui-skip-plasma-theme` (skip Plasma platform theme in `putgd-ui`):** `f314529f268009cea1e60b100bfbfd7f252754be`

## Desktops covered

1. **Kubuntu 26.04 KDE Plasma Wayland** (`kubuntu`, `XDG_CURRENT_DESKTOP=KDE`, `XDG_SESSION_TYPE=wayland`, 1920x1080)
2. **Kubuntu 26.04 KDE Plasma X11** (`kde-x11`, `XDG_CURRENT_DESKTOP=KDE`, `XDG_SESSION_TYPE=x11`, 1920x1080)
3. **Ubuntu 26.04 GNOME Wayland** (`ubuntu`, `XDG_CURRENT_DESKTOP=ubuntu:GNOME`, `XDG_SESSION_TYPE=wayland`, 1920x1080)

## Contents

- `{before,pr-a,pr-b}/{kubuntu,kde-x11,ubuntu}/`: History and all 8 Settings pages (`general`, `capture`, `output`, `shorteners`, `text`, `shortcuts`, `advanced`, `errors`) in both Dark and Light themes.
- `{before,pr-b}/kubuntu/plasma_*.png`: Live Plasma dynamic Light/Dark theme switch while open (`plasma_dyn_theme_{initial,light,dark}.png`), Plasma `kdeglobals` 10pt to 14pt font change while open and on reopen (`plasma_dyn_font_{10pt_open,14pt_live}.png`, `plasma_font_14pt_reopen.png`), and 125% KWin Wayland compositor scale + 14pt font (`plasma_hidpi_125_14pt_{settings,history}.png`).
