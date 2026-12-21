# Settings copies before put.gd replaces a file it can't load (#2803, PR #2807)

Packages built by CI run 50715313537 from `528d030401bdf7532b7893f53b9f0f9b1829525e` (26.1221.8994-nightly), tested in an Ubuntu 26.04 GNOME Wayland guest on 2026-12-21 UTC. All settings, destinations and credentials are made up.

- AppImage SHA-256 `885e66b2efcbe9857af363c9815487b09cb172c8b69a72a7e4d9983ca4167793`
- DEB SHA-256 `c8f788621b350ba12ac68f13d8acd783e0e67d7d4fba910be725b8d4ab3a483d`

## Results

| Run | Result |
| --- | --- |
| DEB: 8716, this build, 8716, change a setting, this build | Six destinations, hotkeys and History kept at each step. Uploads to two authenticated receivers worked at each step. The change made on 8716 was still there. |
| DEB: broken JSON, unknown root key, unknown preference, unknown action, each saved over through the CLI | Each copy identical to the original, mode 600. Nothing from the copies in the logs or the diagnostics package. |
| DEB: unknown action, saved over with a checkbox in Settings | Copy identical, and Settings shows its path. |
| AppImage, no shortener set: this build, stable 8716, nightly 8990, this build, with the buttons and dropdown in Settings | 8716 loaded the settings. Nothing lost at any step. |
| AppImage, shortener and its hotkey set: the same route | 8716 refused the file. Choosing Nightly there replaced it with defaults. The copy made before the switch was unchanged. Renaming it to `config.json` brought back all six destinations, the hotkeys and the shortener. Uploads and a real hotkey capture worked. The channel came back as Stable, which was chosen before the copy was made. |
| AppImage: settings folder not writable | The switch stopped, Settings said why, and the AppImage and `config.json` were unchanged. |

In both AppImage runs this build was put back by hand after 8990, because no published nightly has the change yet.

`results/deb-round-trip.txt` holds two round trips. In the first, the change on 8716 set a value that was already there; the second changes 78 to 64. `results/control-unfixed-8990.txt` is the same route with the published 8990, which loses the destinations. `tools/qsavefile-full-disk.cpp` shows Qt 6.4.2 reporting success for a file cut short.

The pictures were annotated with put.gd's own image editor.
