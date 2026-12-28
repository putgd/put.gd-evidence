# Repeated strip on the first scroll (#2804)

Synthetic GTK-style ruler, rendered and stitched in disposable Kubernetes containers. These images are core tracker output, not desktop screenshots.

- Before: baseline `63d2d435012331409df653da9fe071b42afbfca9`, 100% scale, 800-row view, +86-row downward move, 100-row repeated strip: offset -700 and 1,500 output rows, with orderUnsure warning.
- After: candidate `354435ba48df5330cbde2b74b744eb0fc57cd916`, same fixture: offset +86 and 886 output rows, no order warning.

The repeated strip is intentionally present in the input. Images contain only generated bars and pseudo-glyphs. Real Kubuntu 26.04 Plasma Wayland browser checks are tracked separately on the PR.
