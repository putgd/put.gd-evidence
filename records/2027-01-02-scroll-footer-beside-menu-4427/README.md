# Scrolling capture footer beside sticky side menu (#4427)

Synthetic HTML fixture (`toc.html`: shrinking sticky left navigation menu, highlighted sticky right table of contents, and full-width footer) captured with Auto-scroll in disposable Kubernetes desktop containers.

- `before-wayland.png`: Nightly `27.102.13383-nightly` on Plasma Wayland (`kubuntu`, `kde-screencast` + `kwin-fake-input`). Footer words (`Acme Docs 2.4.0 · MIT License`) and the top footer rule have blank gaps where the left side menu stood.
- `after-wayland.png`: Commit `ef37d24571a6dbc7f72cd84a7fc04e52fb8562e6` on Plasma Wayland (`kubuntu`, `kde-screencast` + `kwin-fake-input`). All footer words and the top footer rule are intact (`0` wrong pixels).
- `before-x11.png`: Nightly `27.102.13383-nightly` on Plasma X11 (`kde-x11`, `ximagesrc` + `xtest`). Large blank rectangle missing across the left side of the footer where the side menu stood.
