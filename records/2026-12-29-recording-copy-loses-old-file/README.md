# A failed Save a copy of a recording deletes the file it was replacing

Published nightly 26.1229.12315 (Ubuntu 26.04 package) on a fresh Kubuntu 26.04 Plasma Wayland container, 2026-12-29. The recording is a made-up test pattern. The folder is on a 16 MB test disk with 225 KB free. The new clip is 458 KB and the old `holiday.mp4` is 60 KB of made-up data.

Steps: record, press **Save a copy…**, choose the existing `holiday.mp4` and answer **Yes** to replacing it.

- `before-1-replace-the-old-file.png`: the old file is there and put.gd asks whether to replace it.
- `before-2-save-failed.png`: the save fails because the disk is full.
- `before-3-old-file-gone.png`: the same folder afterwards. `holiday.mp4` is gone.

The `where-…` folders are markers that the check makes to know that the dialog shows the right folder.
