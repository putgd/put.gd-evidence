# The image editor follows the desktop's window button layout

Issue putgd/put.gd-desktop#4306, pull request putgd/put.gd-desktop#4321.

Fresh desktop containers: Ubuntu 26.04 GNOME (Wayland) and Kubuntu 26.04 Plasma (Wayland), with the ubuntu26.04 DEB.
Before is the published nightly 26.1230.12486. After is the CI package of commit 31bd4b7d4011669a43c51c69262bb802a4ad41e1.
The picture being edited is made up.

History (behind) and the image editor (in front) are both open. Each run set a close-only layout, then changed the
desktop's own setting to Close, Minimize, Maximize on the left while both windows were open, then back to the right.
The shown buttons were read from the accessibility tree at each step.

- Before: History followed every layout on both desktops. The editor always showed Minimize, Maximize, Close on the right.
- After: the editor matched History at every step on both desktops.

Files named `close-only` show the close-only layout. Files named `left` show the layout after the live change.
Cinnamon, MATE and the AppImage were not run.
