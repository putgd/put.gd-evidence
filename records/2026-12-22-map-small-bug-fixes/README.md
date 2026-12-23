# Small bugs from the map tests: before and after

Real desktop runs on 2026-12-22. Before is the published stable 26.1221.9027 (0dddb5d091ae). After is
26.1222.9267-dev+g2fa57ba3dbc3, a test build with the fixes of putgd/put.gd-desktop#2897 to #2901.

| Picture | Issue | Desktop |
| --- | --- | --- |
| crop-fields-before-after.png | putgd/put.gd-desktop#2857 | Aurora, KDE Plasma, Wayland (AppImage) |
| history-30-days-before-after.png | putgd/put.gd-desktop#2855 | Aurora, KDE Plasma, Wayland (AppImage) |
| gnome-region-hint-without-animations.png | putgd/put.gd-desktop#2861 | Ubuntu, GNOME, animations off (virtual machine) |
| region-selector-pointer-monitor-budgie.png | putgd/put.gd-desktop#2860 | Fedora Budgie, two monitors (virtual machine) |
| region-selector-pointer-monitor-omarchy.png | putgd/put.gd-desktop#2860 | Omarchy, Hyprland, two monitors (virtual machine) |
| hyprland-window-recording-controls.png | putgd/put.gd-desktop#2866 | Omarchy, Hyprland (virtual machine) |

What a screen reader is given in Settings (putgd/put.gd-desktop#2862), same desktop, read over AT-SPI:

| Text on screen | 26.1221.9027 | Test build |
| --- | --- | --- |
| The update result | "Status" | the text on screen |
| "None recorded." | "Last unclean exit" | "None recorded." |
| "3 files · 0.03 MB · oldest record …" | "Log folder size, file count and oldest record" | the text on screen |

## Second batch

gnome-controls-shown-again.png (putgd/put.gd-desktop#2896): a headless GNOME Shell 50.1 session on Ubuntu 26.04 in a
container, with test build 26.1222.9267-dev. Before is the GNOME extension of that build, after is the same extension with the
fix of putgd/put.gd-desktop#2929. In a clip of the same steps the controls are in 98 of 220 frames before and in 0 of 214 after.

editor-look-with-another-padding.png (putgd/put.gd-desktop#2887): the editor's Style tool on a Hyprland desktop (NixOS), with
Paper chosen first and Large padding after it. Left is the nightly 26.1222.9395, right is test build 26.1222.9466 (19124e02a9ec)
with the fix of putgd/put.gd-desktop#2925.

plasma-recording-slip.png (putgd/put.gd-desktop#2891): Aurora, KDE Plasma, Wayland, after a drag of 3 pixels in the recording area
picker. Left is the nightly 26.1222.9395, right is test build 26.1222.9466 (19124e02a9ec) with the fix of putgd/put.gd-desktop#2926.

gnome-recording-slip.png (putgd/put.gd-desktop#2878): Fedora 44, GNOME, Wayland (virtual machine), the same drag of 3 pixels and
the same two builds.

omarchy-tray-icon-pale-bar.png (putgd/put.gd-desktop#2928): put.gd's tray icon, first from the left, on Omarchy's bar with a dark
theme, a light theme and a pale bar from the user's own shell.toml. Left 26.1222.9395, right test build 26.1222.9466 with the fix
of putgd/put.gd-desktop#2938. Contrast against the bar: 11.7, 2.1 and 2.1 before; 11.7, 10.6 and 10.9 after.

omarchy-countdown-monitor.png (putgd/put.gd-desktop#2934): Omarchy with two monitors, Capture monitor from the tray menu with a
delay of 5 seconds, pointer on the left monitor, active window on the right one. Same two builds, fix of
putgd/put.gd-desktop#2936. The fault came in 4 of 12 tries before and in 0 of 6 after.

gnome-paused-controls-whole.png (putgd/put.gd-desktop#2965): Fedora 44, GNOME, Wayland (virtual machine), one screen of 1280 by
800, a paused recording of the whole screen, with test build 26.1222.9515 (6102f871e94a) and the fix of
putgd/put.gd-desktop#2968. Stop was whole after 30 of 30 pauses. With the nightly 26.1222.9395 it was cut off after 23 of 30.

2970-aurora-9395.png, 2970-aurora-9516.png, 2970-mint-9395.png, 2970-mint-9516.png (putgd/put.gd-desktop#2970): the diagnostics
package window opened, closed and opened again on Fedora 45 KDE Plasma (Wayland) and Linux Mint 22.3 Cinnamon (X11, virtual
machine), with the nightly 26.1222.9395 and test build 26.1222.9516 with the fix of putgd/put.gd-desktop#2972. Return on a
reopened window saved the package 0 of 6 and 2 of 12 times before, 12 of 12 times on each after.

2956-check-now-before-after.png (putgd/put.gd-desktop#2956): Settings, General, Updates on Ubuntu 26.04 GNOME (Wayland, virtual
machine) with Orca 50.2, after Check now was pressed with the keyboard. Nightly 26.1222.9395 and an unpublished test build,
26.1222.9518, with the fix of putgd/put.gd-desktop#2974. The update feed is a local one, so the offered version doesn't exist.

## Soft shadow

soft-shadow-today-and-fixed.png and soft-shadow-whole-screenshots.png (putgd/put.gd-desktop#3030): drawn by put.gd's own
renderer (`putgd::style::render`), once with nightly's code at 5632f808a5 ("today") and once with the fix ("fixed"). The
screenshot in them is `docs/readme/shots/edit-light.webp`, scaled to 1280 and 720 pixels wide. The backdrops are Paper and Amber.

`link-domain-before-after.png` (#3033): an S3 destination in put.gd on a virtual screen, with `http://cdn.example.com` typed as Link domain. Above, nightly at 5632f808a; below, the PR at 4ddad57e6. The page is cropped to the field and the message.

`refused-message-before-after.png` (#3041): the same destination and virtual screen. A refused Link domain was typed first and then the saved one again. Above, the code of #3033 at 4ddad57e6, which doesn't have this fix; below, the PR at 0538c5fe7.

`numbered-copy-first-login.png` (#3018): Ubuntu 26.04, GNOME, virtual machine, the first login after the known AppImage was deleted and the same file came back as "… (1).AppImage" (Chrome's name, above) or "…(1).AppImage" (Firefox's name, below). Left, nightly 26.1222.9554; right, test build 26.1222.9571 (9215036c6) with #3017 and #3018.

`locked-keyring-gnome.png`, `locked-keyring-kde.png` (#3057, #3058): the notification after an upload while the keyring is locked, on Ubuntu 26.04 GNOME and Kubuntu 26.04 KDE Plasma (virtual machines). Left, nightly 26.1222.9554; right, test build 26.1222.9737 (14f04f95c). The S3 login belongs to a test server on the same machine and is made up, as is the Proton account.

`locked-keyring-gnome-unlocked.png`, `locked-keyring-kde-unlocked.png` (#3058): the same S3 login with the test build. The desktop asks for the keyring's password after Unlock saved credentials was pressed, and the next upload works.

`own-window-and-menu-mint.png` (#2081, #3076): pictures saved by Capture monitor on Linux Mint 22.3 (virtual machine, window effects on). Above and middle, nightly 26.1222.9554, started from the window's menu and from the tray menu (Cinnamon was kept busy at the click for the tray one); below, test build 26.1222.9762 (5f6ed1b37) with the fix in #3083, started from the window's menu with Cinnamon kept busy for 150 ms. The red boxes were added. Mint's own Update Manager was open in the last one. The names in the window are made-up test captures.

## Kubuntu 26.04, KDE Plasma, Wayland (virtual machine), 19:05 to 19:30 UTC

Logins, server and buckets are made up. Before is the nightly 26.1222.9760.

| Picture | Issue | After |
| --- | --- | --- |
| half-typed-bucket-kubuntu.png | putgd/put.gd-desktop#3105 | 26.1222.9791-dev+g0c635d8ae2f2, the package of putgd/put.gd-desktop#3108's own CI run |
| sign-out-locked-kubuntu.png | putgd/put.gd-desktop#3080 | 26.1222.9785, a test build with putgd/put.gd-desktop#3089 and #3091 |
| remove-destination-locked-kubuntu.png | putgd/put.gd-desktop#3080 | the same test build |
| last-destination-removed-kubuntu.png | putgd/put.gd-desktop#3091 | the same test build |

What was in the wallet, by the names of its entries only: on 26.1222.9760 both Nextcloud logins were still there after "Signed
out" and after the removal. On the test build the login was gone after the wallet was unlocked and Sign out pressed again.

`menu-capture-kubuntu.png`, `menu-capture-contrast-kubuntu.png` (#3076): Kubuntu 26.04, KDE Plasma with animations on (virtual machine), Capture monitor chosen from the menu in put.gd's window, 50 times with each build. Before is nightly 26.1222.9760. The first version of the fix is test build 26.1222.9785, the fix as it is now is test build 26.1222.9806. In the second picture every pixel that differs from a capture taken with no window open is white. The part above the panel was compared.

## Notification clicks and a locked keychain on GNOME, 19:50 to 20:30 UTC

Virtual machines, made-up logins and made-up captures. Before is the nightly 26.1222.9658.

| Picture | Issue | Desktop | After |
| --- | --- | --- | --- |
| remove-destination-locked-gnome.png | putgd/put.gd-desktop#3080 | Fedora 44 GNOME, Wayland | test build 26.1222.9837 with putgd/put.gd-desktop#3089, #3091 and #3124 |
| notification-click-gnome.png | putgd/put.gd-desktop#3109 | Fedora 44 GNOME, Wayland | test build 26.1222.9828 with putgd/put.gd-desktop#3126 |
| notification-click-kubuntu.png | putgd/put.gd-desktop#3109 | Kubuntu 26.04, KDE Plasma, Wayland | the same test build |

recording-start-before-after.png (putgd/put.gd-desktop#3100): one recording each, started with the hotkey on Fedora 45 Budgie
(Wayland, virtual machine). Before is the nightly 26.1222.9658, after is test build 26.1222.9772 with
putgd/put.gd-desktop#3107. The number and the stripes come from a test page that changes all the time.
cover-click-ubuntu.png (putgd/put.gd-desktop#3117): the review window of a made-up recording on Ubuntu 26.04 (GNOME, Wayland,
virtual machine, 1280 × 800), before and after one click on the cover. Before is the nightly 26.1222.9658, after is test build
26.1223.9926 with putgd/put.gd-desktop#3158.
appimage-fresh-ubuntu.png (putgd/put.gd-desktop#2823): a double-click on the AppImage in Files on Ubuntu 26.04 (GNOME, Wayland,
virtual machine) with the package list of a fresh installation, so without libopengl0. Before is the stable 26.1221.9027, after is
test build 26.1222.9931 with putgd/put.gd-desktop#3154.
remove-destination-login-gnome.png and remove-destination-login-kubuntu.png (putgd/put.gd-desktop#3090): removing a made-up
destination on Ubuntu 26.04 (GNOME) and Kubuntu 26.04 (KDE Plasma), Wayland, virtual machines, with the keychain locked and its
question cancelled. Test build 26.1222.9923 with putgd/put.gd-desktop#3142.
recording-waiting-gnome.png and recording-waiting-kubuntu.png (putgd/put.gd-desktop#3156): the record hotkey while Firefox covers
the review window, on the same two systems. Before is the nightly 26.1222.9658, after is test build 26.1223.9963 with
putgd/put.gd-desktop#3193.
history-open-browser-forward.png (putgd/put.gd-desktop#3127): a click on Open in History with Firefox behind put.gd, on the same
two systems. Before is the nightly 26.1222.9658, after is test build 26.1222.9921 with putgd/put.gd-desktop#3146.
error-log-unlock-gnome.png (putgd/put.gd-desktop#3125): Unlock saved credentials in the Error log after an upload to the guest's
own test server failed because the keyring was locked, on Ubuntu 26.04 (GNOME, Wayland, virtual machine). Before is the nightly
26.1222.9658, after is test build 26.1223.9960 with putgd/put.gd-desktop#3191.
cover-click-stable-9027.png (putgd/put.gd-desktop#3117): the same click in the released stable AppImage 26.1221.9027, on Ubuntu
26.04 (GNOME, Wayland, virtual machine, 1280 × 800), and a frame of the saved MP4. The note is made up.
scroll-frame-mint.png (putgd/put.gd-desktop#3097): the top of two scrolling captures of a made-up page on a real Linux Mint 22.3
desktop (Cinnamon, X11). Before is the nightly 26.1222.9826, after is test build 26.1222.9923 with putgd/put.gd-desktop#3143.
closing-menu-omarchy.png (putgd/put.gd-desktop#3076): Capture monitor from the menu in put.gd's window on Omarchy (Hyprland,
virtual machine) with animations of 800 ms, and the difference from a picture without any window. Before is the nightly
26.1222.9658, after is test build 26.1222.9922 with putgd/put.gd-desktop#3141.
