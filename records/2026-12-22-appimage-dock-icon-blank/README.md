# The AppImage's dock icon goes blank after put.gd is started again

Ubuntu 26.04, GNOME Shell 50.1 Wayland, put.gd 26.1221.9025-nightly AppImage. `dock.png`: the dock with put.gd's
window open, first start (left) and after it was quit and started twice more in the same login (right).

Five quits and starts in one login: the icon was there after the first, blank after the second to the fifth.
After each start `~/.local/share/applications/putgd-ui.desktop` named an icon in the new mount folder, for example
`Icon=/tmp/.mount_put.gdkJopnO/usr/share/icons/hicolor/scalable/apps/putgd.svg`, and that folder existed.
The blank icon was also there with 26.1222.9066-nightly and 26.1221.9027 after a channel switch and its restart.
