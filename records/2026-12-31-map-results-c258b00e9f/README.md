# Results of automated runs for map.put.gd, 2026-12-31

Written by `tools/lab/surface_map/evidence_results.py` in putgd/test-harness. The map at
https://map.put.gd/ reads the JSON files here; their format is described in `automated.py` beside it.

| File | Desktop | Build | Passed | Failed | Couldn't run | Made to go wrong on purpose |
|---|---|---|---|---|---|---|
| 2026-12-31-k8s-001.json | fedora-budgie-wayland | v26.1231.12831-nightly | 10 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | fedora44-budgie-wayland | v26.1231.12823-nightly | 1 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | fedora45-kde-wayland | v26.1231.12831-nightly | 10 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | mint-cinnamon-x11 | v26.1231.12831-nightly | 10 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | neon-kde-wayland | v26.1231.12831-nightly | 10 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | nixos-hyprland-wayland | v26.1231.12823-nightly | 2 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | nixos-hyprland-wayland | v26.1231.12831-nightly | 10 | 0 | 0 | 0 |
| 2026-12-31-k8s-001.json | ubuntu-gnome-wayland | v26.1231.12831-nightly | 10 | 0 | 0 | 0 |

Note (correction to `records/2026-12-31-map-results-10b82a147b`): `settings_more.scroll_from_top` on `ubuntu-budgie-x11` had two different causes. On `26.1231.12790-nightly` (1067 of 4000 px), put.gd paused and the check then pressed Done — tracked as put.gd bug https://github.com/putgd/put.gd-desktop/issues/4473 (fix in PR #4474). On `26.1231.12657-nightly` (3997 of 4000 px), Budgie X11's screen stayed a few pixels behind the page (check updated in putgd/test-harness#160).
