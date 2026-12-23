# Old capture bug retried on nightly 10101: early drags on Omarchy's second monitor

Retest of [#2319](https://github.com/putgd/put.gd-desktop/issues/2319).

- **Build:** published nightly 26.1223.10101 (`v26.1223.10101-nightly`), pacman package, checked against `SHA256SUMS`; `rows.jsonl` has the build the running put.gd reported.
- **System:** a fresh guest from the stable Omarchy image on `nixos66`: Omarchy 4.6.0-1, Hyprland 0.57.2-12, monitors 1280x800 at 0,0 and 1024x768 at 1280,0.
- **When:** 2026-12-23, 09:43Z to 09:44Z (03:43 to 03:44 CST).
- **Steps:** the shortcut is pressed and the drag starts before put.gd's selector is open. `scripts/cases.sh` has every case; `driver` uses a pointer inside the guest, `qmp` the virtual machine's tablet with 60, 250 or 600 ms between key and press.

## Result: 13 of 13 drags right

- Second monitor: 11 of 11 early drags were carried into the selection, with no second drag. The first position Hyprland gave was right 11 of 11 times (for example 220,300 for global 1500,300).
- First monitor: 2 of 2. Escape right after the shortcut closed the selector.
- Every saved picture has the size of the drag and is identical to the screen (`meanDiffVsFrame` 0.0).

`enters.py` prints `wrong=1` for most cases. It compares every later position with the start of the drag; these entries are the end of the drag (for example 520,500 for global 1800,500) and are right too.

The pictures of repeated cases with the same name overwrote each other, so there are fewer pictures than cases; `rows.jsonl` and `enters.json` have all of them.
