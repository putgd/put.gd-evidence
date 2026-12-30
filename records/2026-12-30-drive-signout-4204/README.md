# Google Drive sign-out during an upload

For putgd/put.gd-desktop #4204, following #4231 and #4243. The Settings window ran in a fresh Kubuntu 26.04.1 container with KDE Plasma 6.6.7, native Wayland, Qt 6.10.2 and 100% scale. Both development builds used the same temporary test in the Settings destinations suite. The fixture supplied a synthetic destination, held the sign-out reply and returned the busy error from the English catalog. It used no account, live upload or credentials.

- before.png shows the timeout on 00f4872f173fb8b64c7b0f2266e59b8fb2fcbfb4.
- waiting.png shows the pending request on 742222e890a4ae5db2d55d138add884e6c90c8c9. The window remained enabled and processed a timer event while Sign out was disabled.
- after.png shows the timeout on 742222e890a4ae5db2d55d138add884e6c90c8c9. It names uploads and tells the reader when to retry. Sign out is available again.

These window captures show how Settings handles feedback. The separate Google Drive integration suite covers the actual wait with a local server.
