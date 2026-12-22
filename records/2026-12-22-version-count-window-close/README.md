# Settings closes after turning off the anonymous version count (#2844)

Same clicks in two builds on Debian 13, KDE Plasma Wayland, each with a new private profile: resize the window, turn off **Send an anonymous version count**, open **Advanced**, click the window's × button, open Settings again.

- **Before:** the published 26.1221.9025 nightly AppImage. The window stays and says the draft contains unsupported destination settings.
- **After:** the source of pull request #2847 at `08928c02029c647107b18d73735547c7195cf9aa` (tree `96dc8f79673dd2110c112bb4ab2ee485ea273375`), built with a scratch nightly version because development builds hide the setting. The window closes, and opens again on Advanced at the same size.

With the setting on, the nightly also closes and comes back on the same page at the same size. Quitting put.gd resets the page and size in both builds.
