# Proton Drive opens the keyring unlock prompt on Fedora 45

[Issue #3976](https://github.com/putgd/put.gd-desktop/issues/3976) and [PR #4053](https://github.com/putgd/put.gd-desktop/pull/4053).

Both images come from native development builds in disposable Fedora 45 containers with Budgie 10.10.4, labwc 0.20.2 on Wayland, and oo7-daemon 0.7.3. Each container locks a fresh synthetic collection to reproduce the keyring state after automatic login. The Proton helper in these builds uses local Secret Service lookups and returns a synthetic folder. The images are cropped to Destinations.

- **Before** (`41536a8d1e86167c35e3fd820882be8141e5db15`). Refresh folders reports a locked keychain without opening a password prompt.
- **After** (`f8871693d2d4de2daf74ff2858e64c1c89eb177b`). The same action opens the system keyring prompt. The screenshot shows the empty password field. After entering the synthetic password, the pending refresh retries and loads the folder.
