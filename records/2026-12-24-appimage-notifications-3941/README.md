# AppImage notifications kept in Plasma's notification list (#3941)

Verification for PR #3946 (branch `fix/appimage-notifications-kept-3941`, head `bb83f41ee540f85d027e41d17cdca73cc154de3f`; `src/` unchanged from CI-built package `26.1224.11583-dev+g9cb9aee6c77d` at `95a5cc4d7ce197ed4c6e479411c9b6cb33a954cd`).

## Environments and results

1. **Kubuntu 26.04.1 LTS (KDE Plasma 6.6.6, KWin Wayland, guest overlay, no put.gd DEB installed)**
   - **Before (`v26.1224.11523-nightly` AppImage):** Triggered "Local save failed" with **Save diagnostics for this capture**. D-Bus `Notify` sent `desktop-entry="putgd"` and `app_icon="putgd"`. Popup showed no header icon and a blank grey file icon in the body (`kubuntu-appimage-before-popup.png`). After the 10-second popup closed, Plasma's notification list reported "No unread notifications" (`kubuntu-appimage-before-list.png`).
   - **After (CI AppImage `26.1224.11583-dev+g9cb9aee6c77d`):** D-Bus `Notify` sent `desktop-entry="putgd-ui"` and the cached `putgd.svg` path. Popup showed put.gd's icon in both header and body (`kubuntu-appimage-after-popup.png`). After the 10-second popup closed, the notification remained in Plasma's notification list with put.gd's icon and its **Save diagnostics for this capture** button (`kubuntu-appimage-after-list.png`). Clicking the button from the list saved a diagnostics archive (`putgd-diagnostics-20261224-185607Z.zip`) and displayed "Diagnostics saved".

2. **Kubuntu 26.04.1 LTS (KDE Plasma 6.6.6, KWin Wayland, guest overlay, CI Ubuntu 26.04 DEB `26.1224.11583~dev+g9cb9aee6c77d`)**
   - Unchanged behavior: D-Bus `Notify` sent `desktop-entry="putgd"` and `app_icon="putgd"`. After the 10-second popup closed, the notification remained in Plasma's list with put.gd's icon, settings button, and working **Save diagnostics for this capture** button (`kubuntu-deb-after-list.png`), saving `putgd-diagnostics-20261224-185725Z.zip`.

3. **Ubuntu 26.04.1 LTS (GNOME Shell 50.1, Wayland, guest overlays, no put.gd DEB installed, CI AppImage `26.1224.11583-dev+g9cb9aee6c77d`)**
   - Notification list: D-Bus `Notify` sent `desktop-entry="putgd-ui"` and cached `putgd.svg`. After the popup faded, the notification remained grouped under put.gd with put.gd's icon and its **Save diagnostics for this capture** button (`ubuntu-gnome-appimage-list.png`); clicking the button from the list saved `putgd-diagnostics-20261224-190038Z.zip`.
   - Banner dismissal during capture with unmodified `nightly` GNOME extension (version 33): While put.gd's "Saved locally" banner was visibly on screen (`ubuntu-gnome-banner-before-capture.png`), a desktop capture dismissed the banner cleanly and saved a banner-free screenshot (`ubuntu-gnome-banner-after-capture.png`).

4. **Aurora (`testing-45.20261215.8`, KDE Plasma 6.8.4 Wayland, physical desktop, no put.gd package installed, CI AppImage `26.1224.11583-dev+g9cb9aee6c77d`)**
   - Short after-run in an isolated data directory with `applications` linked to the session's applications directory: `AppRun` registered `putgd-ui.desktop`, D-Bus `Notify` sent `desktop-entry="putgd-ui"` and cached `putgd.svg`, and Plasma emitted no `NotificationClosed` after 13 seconds (keeping "Local save failed" with `save-diagnostics` in Plasma's notification list). All temporary desktop entries were removed on exit.
