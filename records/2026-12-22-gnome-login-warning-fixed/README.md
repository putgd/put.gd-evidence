# The false "couldn't start the put.gd extension" warning on GNOME, before and after the fix (#2879)

Ubuntu 26.04, GNOME Wayland, AppImage, a new account in throwaway test guests, 2026-12-22.

- 26.1222.9395-nightly: the warning appeared after 10 of 10 log-outs and 1 of 4 restarts
- 26.1222.9466, a test build of commit 19124e02a with the fix: no warning after 8 log-outs and 3 restarts

put.gd started before GNOME reported its extension as running in all 11 logins on the test build, the situation that caused the warning.

`login-before-after.png` shows the desktop about 16 seconds after GNOME started, following a log-out.
