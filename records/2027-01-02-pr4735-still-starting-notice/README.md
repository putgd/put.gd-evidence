# PR #4735 (#4709) — "put.gd is still starting" notice on GNOME Wayland

Evidence for [putgd/put.gd-desktop#4735](https://github.com/putgd/put.gd-desktop/pull/4735) (issue [#4709](https://github.com/putgd/put.gd-desktop/issues/4709)).

- **Build:** `27.102.13388~dev+g5e2e2ae5a1f2` (commit `5e2e2ae5a1f2a2ffc4ffb8e1d21827505197fd2f`, CI package run `53249049690`)
- **Desktop:** `ubuntu` container (Ubuntu 26.04, GNOME Wayland)
- **Content:** Synthetic container desktop and made-up history database only; no credentials or personal data.

## Screenshots

- `still-starting-notice.png`: Desktop notification shown after pressing the `Capture desktop` hotkey (`Ctrl+Alt+Shift+D`) while put.gd was still initializing and startup took longer than the 3-second replay window (`gap_ms = 4856.5`). The queued press is dropped at 3.000 s and put.gd shows the normal-urgency `"Capture desktop"` / `"put.gd is still starting. Try again in a moment."` notice instead of failing silently or capturing late.
