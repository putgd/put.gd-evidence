# Linux Mint Cinnamon X11 resident opens helpers in Dark mode on Light desktop at login

Build: `26.1228.11926-nightly` (`eb1720651`, `ubuntu24.04` DEB)
Desktop: Linux Mint 22.3, Cinnamon on X11, default Light GTK theme `Mint-Y-Aqua` with put.gd Appearance set to "Match the desktop" (disposable Kubernetes containers, 1920x1080)

All images show synthetic desktop content only.

- `mint-login1-window-dark-next-to-light-xed.png`: Fresh login 1 — put.gd opened in Dark mode (`desktop: null, desktopSource: "unknown"`) next to Mint's default Light `xed` window.
- `mint-login2-editor-dark-over-light-settings.png`: Fresh login 2 — put.gd Settings opened in Light mode (`desktop: "light", desktopSource: "portal-gtk-theme"`), while the resident-spawned Image Editor opened in Dark mode right on top of it.
- `mint-login2-delay-pill-dark-on-light-desktop.png`: Fresh login 2 — the resident-spawned Capture delay countdown pill also opened in Dark mode on the Light desktop.
