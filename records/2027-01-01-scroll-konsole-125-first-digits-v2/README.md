# Konsole at 125 %: the first digits of a line after each wheel step

For put.gd issue #3790 and pull request #4653. Auto-scroll over 260 numbered, made-up lines in Konsole, Kubuntu 26.04 (Plasma on Wayland) in a container, display scale 125 %, area 1000 x 910 pixels. Each picture shows three places of one saved image, enlarged twice.

- `before-konsole-125.png`: nightly 27.101.13227, lines 53, 161 and 197 lack their first digits. No warning was shown. 0 of 10 captures were whole.
- `after-konsole-125.png`: AppImage of commit 7b1f4acaccffc41c0657385f4969512feb4a60c3, the same lines are whole. All 10 captures have every digit of all 260 lines. The pull request's head has the same source and differs only in a test file.
