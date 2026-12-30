# Switching back to System keychain after a restart, with the fix

putgd/put.gd-desktop#4318, fixed in #4319. Recorded 2026-12-30 in a Kubuntu container (KDE Wayland) with the Ubuntu 26.04 package of commit `5371e8b9ff4c12997c8690923b3ad3739b2e725d`, a made-up WebDAV destination and a made-up login in a private keyring.

Steps: choose This session only, restart put.gd, choose System keychain. `back-to-keychain-after-restart-fixed.png` is the page after that: the stored login is "Locked in the system keychain" and Unlock saved credentials is there. The destination names its first entry, `putgd/webdav/ID`, again. Closing only the window between the two switches gives the same result.
