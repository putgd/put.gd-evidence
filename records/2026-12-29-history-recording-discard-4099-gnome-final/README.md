# History discards recordings only after confirmation on Ubuntu GNOME

Issue #4099 and pull request #4112. Both checks passed on an Ubuntu 26.04
GNOME Wayland container using the native DEB
`26.1228.11961-dev+g1c55b985eb68`, commit
`1c55b985eb68c3a5529e6b973f809d0bbbc8db2c`. Harness
`bc0140a009f95aa8fb8f2aec75425a1cd69b8263`.

The live recording check passed in 36 seconds. One real click on
**Discard…** in History opened the existing recording-bar question.
**Keep recording** preserved the recording. A separate click followed by
explicit confirmation cancelled it.

The covered Review check passed in 34 seconds. History covered the Review
window before the real click. The existing Review question and the Review
window came forward. A repeated request kept that question open. **Keep
reviewing** preserved the clip. A separate click followed by explicit
confirmation discarded it.

Both checks used the synthetic pattern with Mutter screencast and Intel
VA-API H.264 (`vah264lpenc`). The Qt OpenGL probe separately reported an Intel
hardware renderer.
