# put.gd on Fedora GNOME without a tray icon

Fedora Workstation shows no tray icons: people have to install and turn on the AppIndicator extension themselves. This record shows what they see without it.

- Desktop: Fedora 44 GNOME (Wayland) in a virtual machine, as installed, 1280 × 800. No AppIndicator extension.
- Build: nightly 26.1224.11448, installed from its RPM.
- Date: 2026-12-24.

| Step | What happened |
| --- | --- |
| First start from the apps | The window opens on Settings. It asks to log out and in once, and says that captures have no output. Nothing says that there is no icon (`1-first-window.png`, after that login) |
| Window closed | put.gd keeps running. Nothing on the screen shows it, and no message says so (`2-window-closed.png`) |
| Opened again from the apps | The window comes back |
| Hotkey for a region, window closed | The selection starts, and the capture is saved |
| ☰ → Quit put.gd | Nothing of put.gd runs any more |
| Next login, Launch at login off (the default) | put.gd doesn't run |
| Next login, Launch at login on | put.gd runs and opens its window by itself |
| Settings → Advanced → Desktop support details, folded | "Tray: Unavailable", without advice (`3-the-only-word-about-it.png`) |
