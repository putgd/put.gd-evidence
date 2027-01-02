# KDE Open dialog at 175 % scrolling capture (#4483 / PR #4754)

Before and after scrolling captures of KDE's Open dialog (`kdialog --getopenfilename` in `DetailTree` view, 171 synthetic files) on Kubuntu Wayland at 175 % display scale (`1596×506` capture region, user wheel scroll).

- `before-open-175.png` — Nightly `27.102.13383`: stops after 2 steps (`lost_track`, `789` px tall, 16 rows ending at `Broken painter.csv`).
- `after-open-175.png` — PR #4754 head `079a23b74d0a61f25a711c12f2ba18d6656c9f7a` (Ubuntu 26.04 package CI run `53282245027`): captures to the bottom (`done`, `7739` px tall, 0 skips; all 169 visible rows from `Ancient basket.csv` to `Windy pigeon.md` are present; some file icons are still cut or missing, which is #4481; scaled to 900 px width for GitHub preview).
