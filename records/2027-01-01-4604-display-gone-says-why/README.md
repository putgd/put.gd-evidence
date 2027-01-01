# A recording that ends with its display says why

For the second half of putgd/put.gd-desktop#4604. Build cd7d6a5fad9cc25ec6851fe7600e4e3e859bc573 (GitHub packages run 53059637689), Kubuntu 26.04, KDE Plasma on Wayland, in a lab container. Only made-up content was recorded.

Three times: record, switch the display off with `kscreen-doctor --dpms off` after 8 seconds, switch it on again.

| Try | Recording ended after the display went off | Clip | Review, notification and `recording.inspect` |
| --- | --- | --- | --- |
| 1 | 0.32 s | 9.07 s | "Recording stopped at 0:09 because the desktop no longer shared the screen. ..." |
| 2 | 0.31 s | 9.03 s | the same |
| 3 | 0.33 s | 8.97 s | the same, 0:08 |

A recording stopped by hand on the same desktop shows no reason and no notification.

- `after-the-review-says-why.png`: the review after try 1.

The state before the change: [the review without a word](https://github.com/putgd/put.gd-evidence/tree/a00854ee417dfe2299d401bf0186ced7bc282f21/records/2026-12-31-kde-blank-display-ends-recording).

Not tested: an unplugged monitor, and the Stop Sharing button of GNOME.
