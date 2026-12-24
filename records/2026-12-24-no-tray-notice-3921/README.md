# No-tray notification and Settings note on Fedora 44 GNOME (#3921)

Before and after screenshots from a stock Fedora 44 Workstation (GNOME 50 Wayland) guest without `gnome-shell-extension-appindicator`.

- **Before:** nightly `v26.1224.11523-nightly` Fedora 44 RPM (`before-settings-light.png`, `before-settings-dark.png`, `before-window-closed.png`).
- **After:** PR #3925 CI Fedora 44 RPM at commit `03b14fb1124c272e529a4600fab7e8d06547bdfa` (`after-settings-light.png`, `after-settings-dark.png`, `after-notification-first-close.png`, `after-extension-enabled.png`).

## Files

- `before-settings-light.png` / `after-settings-light.png`: Settings → General → Startup and notifications in light mode without a tray host.
- `before-settings-dark.png` / `after-settings-dark.png`: Settings → General → Startup and notifications in dark mode without a tray host.
- `before-window-closed.png` / `after-notification-first-close.png`: Desktop right after closing the main window for the first time without a tray host.
- `after-extension-enabled.png`: Settings → General after installing `gnome-shell-extension-appindicator`, logging out and back in, and enabling `appindicatorsupport@rgcjonas.gmail.com` — the tray icon appears in the top bar and the no-tray note hides automatically.
