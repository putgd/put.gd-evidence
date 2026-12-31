# PR #4404: Recording click rings, microphone-lost tooltip, and blur slider after Undo (#4381, #4382, #4380)

- **Before build:** `origin/nightly` commit `83cb57cedcc1cd230cecac5da11dc6607f5bc0e5` (`26.1231.12682-dev+g83cb57cedcc1`)
- **After build:** PR #4404 (`fix/4223-recording`) commit `533c6afb5399a816291fe7d6769dad4c4b14513c` (`26.1231.12672-dev+g533c6afb5399`)
- **Environment:** Disposable Kubernetes container desktop `kde-x11` (KDE Plasma, X11 backend) on `lab74`, synthetic PipeWire virtual microphone (`module-remap-source`) and synthetic recording region only

## Images
- `before-mic-lost-tooltip.png` / `after-mic-lost-tooltip.png` (#4382): Before, hovering `Microphone disconnected` in the recording bar shows the generic summary tooltip (`Region 800×520 · Microphone disconnected · Compatible video — MP4 (H.264) · Recommended`). After, it preserves the disconnect explanation (`The microphone disconnected. The rest of the recording has no microphone audio.`).
- `before-blur-slider-after-undo.png` / `after-blur-slider-after-undo.png` (#4380): Before, dragging the compact blur radius slider from `16 px` to `55 px` and undoing resets the button and spinbox to `16 px` while leaving the popup slider thumb stuck at `55 px`. After, the slider thumb returns to `16 px` in sync with the spinbox.
- `before-doubleclick-frame.png` / `after-doubleclick-frame.png` (#4381): Real-app X11 MP4 double-click frames showing concentric amber click highlights rendered without regression (live X11 capture did not buffer frames behind the second click; buffered-frame flicker itself is proved by `recording_image_copy_start_integration`).
