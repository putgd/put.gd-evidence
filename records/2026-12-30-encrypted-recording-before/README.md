# An encrypted recording over 64 MB, before the fix (#4297)

Issue: putgd/put.gd-desktop#4297. Pull request: putgd/put.gd-desktop#4311.

put.gd 26.1230.12459-nightly (commit 38e5c973426f61f91d28e3180ddcad5b730b85ac, without the fix), DEB, Kubuntu 26.04, KDE Plasma on Wayland, in a lab container on 2026-12-30. The destination is an S3 test server inside the same container, with expiring links and Encrypt on. The recording shows generated noise.

`before-upload-failed-in-history.png`: Upload was pressed in the review window. The window closed, and the 523 MB upload failed in History because the destination's links can't serve an encrypted file over 64 MB.
