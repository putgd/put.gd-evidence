# Diagnostics saved although the folder for saved files is broken (#4449, #4451)

Kubuntu 26.04 with Plasma on X11, in a lab container, with a made-up user and text. The folder for saved files was set
to a path where a file already has that name, so the local save failed. The button on that notice was then clicked.
The package was built from `3d07e4d148ac0ae40870fbad9ac07b867e35cb2d` (pull request #4451).

- `1-notice-names-the-folder.png`: "Diagnostics saved" names the file and put.gd's data folder.
- `2-show-in-folder.png`: **Show in folder** opened that folder with the file selected.

The failure before the change is in the record `2026-12-31-diagnostics-not-saved-broken-folder`.
