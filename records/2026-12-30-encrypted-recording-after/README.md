# An encrypted recording over 64 MB, with the fix (#4297)

Issue: putgd/put.gd-desktop#4297. Pull request: putgd/put.gd-desktop#4311.

A private DEB of commit cd001e55f1072a0e2b41046b9f30ca027111287b, Kubuntu 26.04, KDE Plasma on Wayland, in a lab container on 2026-12-30. Both destinations are on an S3 test server inside the same container: "Expiring links" and "Public links", with Encrypt on. The recording shows generated noise.

- `after-1-warning-before-upload.png`: the estimated size is over 64 MB, so the window warns and offers the other destination. Upload stays on.
- `after-2-review-stays-open.png`: after Upload the exported clip is 501 MB. The window is still there, says why, and Upload to "Expiring links" is off.
- `after-3-uploaded-to-the-other-destination.png`: "Upload to Public links instead" uploaded the same recording.

The [picture before the fix](../2026-12-30-encrypted-recording-before/README.md) shows the same steps on the nightly without it.
