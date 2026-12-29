# Auto-scroll past a video that fills the first screen

[Issue #3674](https://github.com/putgd/put.gd-desktop/issues/3674) and [pull request #4103](https://github.com/putgd/put.gd-desktop/pull/4103).

Both images are saved auto-scroll captures of a synthetic page in Firefox 162.0.2 on Kubuntu 26.04, Plasma Wayland in disposable Kubernetes containers. The capture used KDE screencast and KWin fake input. The Qt renderer probe reported AMD Radeon 740M.

- **Before.** Build 26.1228.11914-dev+gcbb2cc8b7e67, commit `cbb2cc8b7e6776cc418895b3fdf23306ced6eec8`. The picture stopped after the first 560 rows. Auto-scroll returned to the top and warned that it could not follow the video.
- **After.** Build 26.1228.11963-dev+gbac8443733ee, commit `bac8443733eea685abfc1c4a5bd050b637789762`. Auto-scroll reached the end, saved all 2,800 rows and warned once about a possible gap. All 2,240 rows below the moving picture matched the browser reference pixel for pixel. The video itself changes during capture and can show horizontal bands.

The changed build saved the full article in all three Firefox runs, all three Chrome runs and one Firefox run by hand. Five captures joined across a lost section and warned once. In two Firefox runs, ordinary tracking followed the page without losing it. The harness marked those two as failures because it expected a warning on every run.
