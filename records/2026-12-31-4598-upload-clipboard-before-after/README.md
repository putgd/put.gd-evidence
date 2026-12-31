# Before and after: Upload from image editor after copying text in another app (#4598)

- Before: `26.1231.13002-nightly` on Kubuntu 26.04 (KDE Plasma, Wayland, Klipper active)
- After: PR #4600 (`f434afd1a0`) on Kubuntu 26.04 (KDE Plasma, Wayland, Klipper active)
- Content: Synthetic document window and local test S3 destination only (no credentials or real URLs).

## Images

- `before-kubuntu-editor-upload.png`: Before the fix — after opening the image editor, copying text in `Sample Notes`, and selecting Upload, put.gd notifies *"Uploaded. Link not copied because your clipboard changed. Copy it from History."*
- `after-kubuntu-editor-upload.png`: After the fix — performing the same steps notifies *"Uploaded. Link copied to clipboard."* and copies the uploaded share link to the clipboard.
