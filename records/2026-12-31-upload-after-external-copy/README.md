# Upload from image editor or recording review does not copy link after copying in another app

- Build: `26.1231.13002-nightly` (also reproduced on stable `26.1221.9027`)
- Desktop: Kubuntu 26.04 (KDE Plasma, Wayland); also reproduced on Fedora 45 (GNOME, Wayland)
- Content: Synthetic document window and local test S3 destination only (no credentials or real URLs).

## Images

- `kubuntu-editor-upload-link-not-copied.png`: After opening the image editor, copying text in another window, and then clicking Upload, put.gd finishes uploading but shows "Uploaded. Link not copied because your clipboard changed. Copy it from History." even though nothing changed the clipboard after Upload was selected.
