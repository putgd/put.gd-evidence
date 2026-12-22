# An AppImage deleted and put back while put.gd runs, on Kubuntu 26.04

Runs of 2026-12-22 on a Kubuntu 26.04 (Plasma, Wayland) test machine, for pull requests 3017 and 3018. Every case ran once. Launch at login was on.

- Before: the published nightly 26.1222.9554.
- After: test build 26.1222.9571, which has both changes.
- Newer build: test build 26.1222.9608, which has both changes and four others.

| File | What it shows |
| --- | --- |
| `kde-numbered-copy.png` | The tray after the restart, when the AppImage came back with a browser's "(1)" name. put.gd's icon is the small tree. |
| `kde-newer-build.png` | Settings after the restart, when 26.1222.9608 took the place of 26.1222.9571. |
| `kde-own-files.png` | Two files of the user's own are still there after put.gd was deleted for good. Both are small text files. |
