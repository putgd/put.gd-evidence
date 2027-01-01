# Auto-scroll gives up in the middle of a long file list in Dolphin

For putgd/put.gd-desktop#4624. Made-up files in a Kubernetes lab container: KDE Plasma on Kubuntu (Wayland), AppImage builds.

Auto-scroll took a folder of 200 files named `0000 Test file.txt` to `0199 Test file.txt`.

- `before-stopped-halfway.png`: a build from `32f9ece10b`, which has nightly's capture code. Auto-scroll stopped and said that it lost track of the page. The saved image ends at file 100.
- `after-whole-folder.png`: a build from `b32cf1ef54`, which does not learn the distance per wheel turn from a step whose last picture it could not place. The saved image ends at file 199.

Both are crops of the bottom of the saved images. Early stops became fewer with the change, from 11 to 6 in 50 captures each, but did not go away.
