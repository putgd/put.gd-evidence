# Before and after screenshots for #4597 (PR #4601)

- **Issue / PR:** put.gd-desktop#4597 / put.gd-desktop#4601
- **Desktop / session:** Fedora 45 GNOME Wayland (headless lab container; synthetic window only)
- **Before build:** `26.1231.13002-nightly`
- **After build:** commit `937b3a4fca` (identical production code to PR head `27d3be0462`)

## Images

- `before-gnome-recording-no-frame.png`: After `gnome-extensions disable/enable putgd@put.gd` during a region recording, the dimming and region border are gone while recording continues.
- `after-gnome-recording-restored.png`: After `gnome-extensions disable/enable putgd@put.gd` during an active region recording with click highlights, dimming and region border are automatically restored (outside RGB `(21.9, 33.5, 145.0)` before and after vs undimmed `(38.6, 59.0, 255.0)`).
- `after-gnome-paused-restored.png`: After `gnome-extensions disable/enable putgd@put.gd` while the recording is paused, dimming and region border are automatically restored (outside RGB `(21.9, 33.5, 145.0)` before and after).
