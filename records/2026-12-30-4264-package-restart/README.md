# Restarting put.gd after a system package update

These disposable container desktops started the published 26.1221.9027 release (0dddb5d091ae16a0d9a7a04959e8435c7e762d68) at login. I used a local-only desktop capture, a custom shortcut and synthetic data. I closed Settings and left the app running while updating just the putgd package.

## Before

I upgraded to the published 26.1230.12439-nightly packages (7b2de17ad47c813f832175c4e15e27cb29d0820e).

- On Fedora 44 GNOME 50.6 Wayland with the tray extension disabled, launching put.gd from the application menu failed. The old app stayed running. EGL on Wayland reported Mesa Intel HD Graphics 530.
- On Linux Mint Cinnamon 6.6.9 X11 using the Ubuntu 24.04 DEB, the desktop capture shortcut failed. The new helper rejected the old app's version with exit code 4. The original capture remained intact. GLX on the Mint test image reported llvmpipe.

Both images are crops of desktop notifications.

## With the restart prompt

The installed build was 26.1230.12447-dev+g40f11fd8bef2 from 40f11fd8bef2a79fa6b2f6b2bd5da671df7af679 in putgd/put.gd-desktop#4267. Each run compared the original History ID, path and SHA-256 digest. I compared every previous setting and checked that the new Pin, Pick color and Ruler shortcuts were empty.

On Kubuntu 26.04 Plasma 6.6.7 X11, I upgraded the DEB with APT while an image was open in the editor. The menu launch offered a restart. Choosing Restart put.gd explained why the edit had to finish first. Not now left it open. I closed the editor, clicked the tray icon and chose Restart put.gd. The old tray also showed its original error notification. The new window opened, one new resident ran, and the shortcut saved another capture. GLX reported llvmpipe.

I also reinstalled this same candidate DEB to test the handover between two copies that support it. It deferred while the editor was open, then handed over automatically when I closed the editor and launched put.gd again. This covered executable replacement with the same version.

On Fedora 44 GNOME 50.6 Wayland, I disabled the app indicator extension and verified that put.gd had no tray. After a DNF upgrade the menu opened the restart prompt. Restart put.gd opened the new app and the desktop shortcut saved a capture. Settings separately asked for a fresh login to load the updated GNOME extension. After logout and login, the extension reported ready and all four saved captures still matched. The logout recorded SIGTERM, with no crash record. EGL on Wayland reported Mesa Intel HD Graphics 530.

On Mint Cinnamon 6.6.9 X11 I repeated the APT upgrade. The failed capture opened a restart prompt alongside the old app's error notification. Two presses of the desktop shortcut left one prompt. Restart put.gd opened the candidate. The next two presses saved captures without another prompt. The failed capture is not replayed. GLX reported llvmpipe.

On each desktop putgd-cli ui.show printed the restart message without opening a window. After restarting, one new background process ran and there was no resident crash record. The screenshots show cropped notifications, prompts and the GNOME Settings window.
