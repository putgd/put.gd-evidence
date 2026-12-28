# Interrupted upload hidden in History after quitting put.gd mid-upload

Build: `26.1228.11926-nightly` (commit `eb17206518fbcc0549790f30efe5526450b1138a`).
Storage: synthetic loopback S3 fixture inside disposable lab containers.

- `kubuntu-history-hidden-interrupted.png`: Kubuntu 26.04 Plasma Wayland after quitting put.gd during an S3 upload and reopening History. The header shows `Failed (1)` and `Today 4 items`, while only 3 rows appear because the interrupted upload is filtered out.
- `fedora-gnome-history-hidden-interrupted.png`: Fedora 45 GNOME Wayland showing the same behavior (`Failed (3)` and `Today 11 items`, with the interrupted upload missing from the list).
