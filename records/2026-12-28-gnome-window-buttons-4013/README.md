# AppImage window buttons on Fedora 44 GNOME Wayland

These synthetic History title bars show [issue #4013](https://github.com/putgd/put.gd-desktop/issues/4013) in fresh Kubernetes desktops on Fedora 44 with GNOME Shell 50.6 and native Qt Wayland. Both runs used the same desktop image and Intel UHD 770 renderer.

- The baseline AppImage, `26.1228.11894-dev+gb39bc804abdf` at `b39bc804abdf746dfb19b4bd151ffd2cfb14ff87`, displayed Close on the right when GNOME was set to `:minimize`. See `before-close-right.png`.
- The candidate AppImage, `26.1228.11895-dev+gc8ade8be83e0` at `c8ade8be83e09fb249ccc6453566a66baaefd150`, displayed Minimize on the right with the same startup setting. See `after-minimize-right.png`.
- Changing GNOME to `close,minimize,maximize:` moved all three controls to the left in the same open History window. See `after-live-buttons-left.png`.

The lab built and audited both AppImages from the named commits. The title bars retain their original pixel scale.
