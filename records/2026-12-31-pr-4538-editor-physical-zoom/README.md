# Issue #4522 / PR #4538 — Image editor 100% and Fit zoom in physical pixels

Sanitized desktop verification captures for [put.gd-desktop#4522](https://github.com/putgd/put.gd-desktop/issues/4522) / [PR #4538](https://github.com/putgd/put.gd-desktop/pull/4538).

Synthetic 900x500 PNG containing a 200x100 magenta target box, 1px vertical stripes, and a 1px checkerboard, viewed at `100%` (`actualSize`).

- **100% scale (Kubuntu 26.04 KDE Wayland):**
  - Before (`before-4522-kde-100-100.png`, nightly `26.1231.12896`): magenta box `200 x 100` physical px, `Fit = 75.6%`.
  - After (`after-4522-kde-100-100.png`, PR #4538 `f0b307af7f` / `dev/putgd:f0e710bcae2a-ubuntu26.04`): magenta box `200 x 100` physical px, `Fit = 75.6%`.
- **150% scale (Kubuntu 26.04 KDE Wayland):**
  - Before (`before-4522-kde-150-100.png`, nightly `26.1231.12896`): magenta box `300 x 150` physical px (1.5x enlarged, visible moire), `Fit = 75.2%`.
  - After (`after-4522-kde-150-100.png`, PR #4538 `f0b307af7f`): magenta box `200 x 100` physical px (crisp 1:1, zero moire), `Fit = 100%`.
- **200% scale (Kubuntu 26.04 KDE Wayland):**
  - Before (`before-4522-kde-200-100.png`, nightly `26.1231.12896`): 2x enlarged and clipped (`323 x 146` visible of `400 x 200`), `Fit = 42.8%`.
  - After (`after-4522-kde-200-100.png`, PR #4538 `f0b307af7f`): magenta box `200 x 100` physical px (crisp 1:1), `Fit = 85.6%`.
- **Ubuntu 26.04 GNOME Wayland 150% (`after-4522-gnome-150-100.png`):** magenta box `200 x 100` physical px, `Fit = 100%`.
- **KDE X11 100% (`after-4522-x11-100-100.png`):** magenta box `200 x 100` physical px, `Fit = 75.6%`.
- **Byte-for-byte saved PNG proof (arrow + text + blur + crop at 150% on Kubuntu):**
  - Nightly `26.1231.12896` at 150%: `c3c19eb0b5d04b03493ea4bacc617784a4c02744c31fc8f7a755197848a5cfda` (10,427 bytes).
  - PR #4538 `f0b307af7f` at 150% (and 100% KDE Wayland & X11): `c3c19eb0b5d04b03493ea4bacc617784a4c02744c31fc8f7a755197848a5cfda` (10,427 bytes) — byte-for-byte identical.
