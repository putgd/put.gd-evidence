# Konsole at 125 %: the first digits of a line after each wheel step

For put.gd issue #3790. Auto-scroll over 260 numbered, made-up lines in Konsole, Kubuntu 26.04 (Plasma on Wayland) in a container, display scale 125 %, area 1000 x 910 pixels. Each picture shows three places of one saved image, enlarged twice.

- `before-konsole-125.png`: nightly 27.101.13227, lines 53, 161 and 197 lack their first digits. No warning was shown.
- `after-konsole-125.png`: commit b61aed9503650f6024b3b2c29a2cdf9fd1d80cb6, the same lines are whole.
