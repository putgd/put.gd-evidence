# Issue 3960: Plasma 6.3 and 6.6 notification list buttons

- Date: 2026-12-24
- Desktops:
  - Debian 13, KDE Plasma 6.3.6 on Wayland, 1920 × 1080 (disposable VM guest, DEB)
  - Kubuntu 26.04.1 LTS, KDE Plasma 6.6.6 on Wayland, 1920 × 1080 (disposable VM guest, DEB)
- Before build: nightly 26.1224.11604 (DEB)
- After build: candidate DEBs built from PR #3963 (`fix/plasma63-notification-buttons-3960`)

| Picture | What it shows |
| --- | --- |
| `1-debian13-before-list.png` | Debian 13 (Plasma 6.3.6), before (nightly 26.1224.11604 DEB): after the "Local save failed" popup closes at 10 s, the entry in Plasma's notification list has no button. |
| `2-debian13-after-list.png` | Debian 13 (Plasma 6.3.6), after: the popup closed by itself at 10 s, one ordinary capture succeeded ("Saved locally"), and "Local save failed" in Plasma's notification list still has its "Save diagnostics for this capture" button. Clicking that button saved the diagnostics archive (16,533 bytes) and removed the entry from the list. |
| `3-debian13-after-quit.png` | Debian 13 (Plasma 6.3.6), after quitting put.gd: the unused "Local save failed" entry and its button are removed from Plasma's list so no dead button stays behind; the buttonless "Saved locally" entry stays in history. |
| `4-kubuntu2604-after-list.png` | Kubuntu 26.04 (Plasma 6.6.6), after (`2b521110d` DEB): the popup closed by itself at 10 s, "Local save failed" stayed in Plasma's notification list with its "Save diagnostics for this capture" button, clicking it saved the diagnostics archive (14,895 bytes) and removed the entry, and quitting put.gd left no dead button behind. |
