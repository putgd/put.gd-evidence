# Auto-scroll leaves out rows of a long file list in Dolphin

For putgd/put.gd-desktop#4624 and #4625. Made-up files in a Kubernetes lab container: KDE Plasma on Kubuntu (Wayland), AppImage builds.

Auto-scroll took a folder of 200 files named `0000 Test file.txt` to `0199 Test file.txt`.

- `before-rows-missing-no-warning.png`: a build from `be80b67fa3`, which does not have the change in #4625. The saved image had 190 of 200 rows and no warning. File 54 is where file 44 belongs, and the list jumps from 51 to 62.
- `after-rows-missing-with-warning.png`: a build from `32f9ece10b`, the head of #4625. The saved image also had 190 rows: the list jumps from 65 to 76. This time the capture ended with "Parts of this image may be missing or repeated, so check it against the page."

Both are crops of the saved images. The change does not place rows better; it makes put.gd say so when rows may be missing.
