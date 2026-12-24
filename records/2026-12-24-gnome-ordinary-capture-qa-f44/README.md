# Ordinary screen capture QA on GNOME Wayland (f44)

Real-desktop exploratory QA of ordinary screen capture on Fedora 45 / GNOME Shell 51.2 (Wayland, `f44`), using the published nightly AppImage `26.1224.11138-nightly` (`5255eea91f89db0d32d3ffe15b02ad35d6ae8992`, GNOME extension v30) and earlier `26.1223.11098-nightly` (`28cb42423ef822078482a3e99f72ff6fb3959a10`) in a private XDG configuration directory, driven with kernel `uinput` mouse/keyboard input and real hotkeys.

All pictures in `pictures/` use made-up synthetic test windows and stock GNOME apps with no credentials or private data:

- `pictures/01-gnome-capture-latency.png` — Measured release/hotkey-to-clipboard latencies across capture modes (1920x1080 @ 100%).
- `pictures/02-gnome-dark-mode-window-stays-light.png` — GNOME Dark Style (`prefer-dark`): put.gd main window stays light while GNOME desktop, GTK 4 window, and put.gd's own selector pill are dark.
- `pictures/03-gnome-window-capture-drops-menu.png` — 3 s delayed Capture window vs Capture desktop with an open GTK 4 menu and hovered GTK 4 tooltip.
- `pictures/04-gnome-own-banner-in-next-capture.png` — put.gd's own "Saved locally" notification banner from the previous capture baked into the next desktop screenshot.
- `pictures/05-gnome-selector-hint-overlaps-topbar.png` — Region selector hint pill (`Drag to select · Esc to cancel`) overlapping GNOME's top bar clock in light and dark modes.
- `pictures/06-gnome-overview-hotkeys-ignored.png` — GNOME Activities Overview after pressing `Ctrl+Shift+1` (hotkey ignored; Overview search box focused).
