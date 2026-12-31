# Results of automated runs for map.put.gd, 2026-12-31

Written by `tools/lab/surface_map/evidence_results.py` in putgd/test-harness. The map at
https://map.put.gd/ reads the JSON files here; their format is described in `automated.py` beside it.

| File | Desktop | Build | Passed | Failed | Couldn't run | Made to go wrong on purpose |
|---|---|---|---|---|---|---|
| 2026-12-31-k8s-001.json | aurora-kde-wayland | v26.1231.12790-nightly | 17 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | debian-kde-wayland | v26.1231.12790-nightly | 9 | 0 | 1 | 0 |
| 2026-12-31-k8s-001.json | fedora-gnome-wayland | v26.1231.12790-nightly | 2 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | fedora45-kde-wayland | v26.1231.12790-nightly | 16 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | kubuntu-kde-wayland | v26.1231.12790-nightly | 16 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | mint-cinnamon-x11 | v26.1231.12790-nightly | 12 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | nixos-hyprland-wayland | v26.1231.12790-nightly | 61 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | nixos-kde-wayland | v26.1231.12790-nightly | 40 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | omarchy-hyprland-wayland | v26.1231.12790-nightly | 13 | 3 | 0 | 0 |
| 2026-12-31-k8s-001.json | ubuntu-budgie-x11 | v26.1231.12790-nightly | 12 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | ubuntu-gnome-wayland | v26.1231.12790-nightly | 16 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | ubuntu-gnome-x11 | v26.1231.12790-nightly | 10 | 0 | 0 | 0 |

Failures that nobody has explained yet, of which only the check, the place, the build and the time are here: 1

Note: `scroll.auto_midway` on `omarchy-hyprland-wayland` failed 1 of 3 runs on `26.1231.12790-nightly` (a frame that moved 160 px was taken for no movement, leaving torn bars and 12640 px height instead of 12800 px).
