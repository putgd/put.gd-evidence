# Window buttons on Fedora 44 GNOME Wayland

Two fresh Kubernetes sessions used the same worker, desktop image, [Nightly 26.1225.11794](https://github.com/putgd/put.gd-desktop/commit/8dd91cc1a5889030fa2eb70e3f60c8d0f8a58033) and button-layout check. Both the desktop and the isolated profile reported the requested setting before History opened. The check restored the original desktop setting on exit.

**AppImage failed.** With `:minimize` selected, History showed only Close on the right. This picture was taken before cleanup.

![AppImage with only Close on the right](gnome-appimage.webp)

**RPM passed.** The check found only Minimize on the right at startup. It then verified three further layouts. The first saved RPM picture shows the next setting, `close,minimize,maximize:`, with all three buttons on the left.

![RPM with Close, Minimize and Maximize on the left](gnome-rpm.webp)

The two pictures show different steps of the same check. Each is a lossless crop of the title bar, with the original pixels at the original scale.
