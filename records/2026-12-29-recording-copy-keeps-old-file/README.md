# A failed Save a copy of a recording keeps the file it was replacing

Package built by GitHub from put.gd-desktop pull request #4203 at `a92c0b822624c6e86db9b62830b8faf46b450be8` (Ubuntu 26.04) on a fresh Kubuntu 26.04 Plasma Wayland container, 2026-12-29. Later commits on the pull request change only a test. The recording shows put.gd's own Settings window. The folder is on a memory disk with 53 KB free. The new clip is 113 KB and the old `holiday.mp4` is 28 KB of made-up data.

Steps: record, open **Save a copy…**, type the name of the existing `holiday.mp4` and answer **Overwrite**.

- `after-1-replace-the-old-file.png`: the desktop asks whether to replace the old file.
- `after-2-save-failed.png`: the save fails because the disk is full.
- `after-3-old-file-still-there.png`: the folder afterwards. `holiday.mp4` is still there with its old size, and its checksum is unchanged. No other file is left, hidden ones included.

After making room, the same save replaced the old file with the new clip.
