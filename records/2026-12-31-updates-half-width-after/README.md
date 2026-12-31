# Update buttons in a half-width Settings window, after the fix for #4578

Two pictures from the UI catalog of commit 5a5eedcb00 with a made-up update state (test-only commit a76ef76e16): Settings → General → Updates while a nightly is on offer. They are rendered offscreen, not on a desktop. The texts of the status line are incomplete because the made-up state has no dates.

- `after-half-width.png`: 941 pixels wide. The buttons stand below each other, and the checkboxes, Check now and the card's right edge are visible.
- `after-wide.png`: 1500 pixels wide. The buttons stay in one row.

The pictures from before the fix are in 2026-12-31-updates-cut-off-half-width.
