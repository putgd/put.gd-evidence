# Plasma live region selection outline fix (#4697)

PR #4731 (fixes #4697). Measured by GPT-6.3 Astra on Debian 13 KDE Plasma Wayland (Intel HD 530 OpenGL), `Ctrl+Alt+Y`, synthetic 480x320 `#407891` page, 130 ms after last move then release, with a 360 ms KWin pause requested 0.4 ms after release.

- `before-nightly.png`: `27.101.13313-nightly` — selection outline visible along all four edges.
- `after-307826b2.png`: `27.102.13372-dev+g307826b2d325` (PR #4731 head `307826b2d32550b2572d9491fa0d2b1c7d271fa6`) — clean edges with no outline.
