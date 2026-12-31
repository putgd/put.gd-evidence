# Results of automated runs for map.put.gd, 2026-12-31

Written by `tools/lab/surface_map/evidence_results.py` in putgd/test-harness. The map at
https://map.put.gd/ reads the JSON files here; their format is described in `automated.py` beside it.

| File | Desktop | Build | Passed | Failed | Couldn't run | Made to go wrong on purpose |
|---|---|---|---|---|---|---|
| 2026-12-31-k8s-001.json | aurora-kde-wayland | v26.1231.12790-nightly | 2 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | fedora45-gnome-wayland | v26.1231.12790-nightly | 15 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | kubuntu-kde-x11 | v26.1231.12790-nightly | 9 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | mint-cinnamon-x11 | v26.1231.12790-nightly | 6 | 0 | 1 | 0 |
| 2026-12-31-k8s-001.json | neon-kde-wayland | v26.1231.12790-nightly | 3 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | nixos-kde-wayland | v26.1231.12790-nightly | 3 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | ubuntu-budgie-wayland | v26.1231.12790-nightly | 13 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | ubuntu-budgie-x11 | v26.1231.12790-nightly | 15 | 0 | 1 | 0 |
| 2026-12-31-k8s-001.json | ubuntu-gnome-wayland | v26.1231.12790-nightly | 1 | 0 | 0 | 0 |

Failures that nobody has explained yet, of which only the check, the place, the build and the time are here: 1

Note: `settings_more.scroll_from_top` on `ubuntu-budgie-x11` failed twice (on `26.1231.12657-nightly` and `26.1231.12790-nightly`): put.gd stopped at the top and saved only the first screen; being looked into.
