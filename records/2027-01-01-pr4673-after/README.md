# Unsaved destination blocking captures — after screenshots (#4673)

Sanitized Kubuntu 26.04 Plasma Wayland container screenshots captured on the `fix/unsaved-destination-blocks-capture` build (`v27.101.1-nightly`, tree `6d612e209eac`) with synthetic destinations (`Lab S3`, `Unused Draft S3`, `https://example.invalid`) only.

- `after-unused-draft-preserved.png`: After clicking **Capture region** while an unused half-finished destination (`Unused Draft S3`, empty bucket, `Folder in bucket: draft/prefix`) is in draft, the capture goes ahead without blocking and reopening Destinations preserves the draft word for word.
- `after-single-named-dialog.png`: After clearing the default destination's (`Lab S3`) bucket and clicking **Capture region** twice, only one dialog appears (no stacking), naming `Lab S3` and offering **Open Lab S3**.
- `after-button-opens-bucket.png`: Clicking **Open Lab S3** jumps straight to Destinations on `Lab S3` with the **Bucket** field focused.
