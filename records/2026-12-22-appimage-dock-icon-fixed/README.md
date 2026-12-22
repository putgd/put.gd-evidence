# The AppImage's dock icon on GNOME, before and after #2932

Ubuntu 26.04, GNOME Wayland, throwaway test guests, 2026-12-22. put.gd was started six times in one login and quit in between.

- 26.1222.9395-nightly: the icon is there after the first two starts and blank after the other four
- 26.1222.9466, a test build of commit 19124e02a with the fix: the icon is there after all six

`dock-before-after.png` shows the dock after each start, put.gd's place marked.
