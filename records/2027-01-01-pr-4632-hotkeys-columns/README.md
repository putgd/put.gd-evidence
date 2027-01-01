# PR #4632 (#4622): Settings -> Hotkeys balanced two-column layout

Before (`26.1231.13071-nightly`, commit `4496b7189088`) and after (`27.101.13198-dev+ga576390c08f5`, commit `a576390c08f50bf5affe8a7d73b73cafc0dc6328`) screenshots on Kubuntu 26.04 (KDE Wayland, `wayland-0`, 1920x1080 display).

- `before-100-hotkeys.png`: 100% text — Copy to clipboard is pushed off the bottom of the left column while the right column is half empty below Albums.
- `after-100-hotkeys.png`: 100% text — Screen capture sits on the left; Copy to clipboard, Upload, and Albums balance on the right, all visible without scrolling.
- `before-large-text-hotkeys.png`: 1.25x larger text (`PUTGD_TEXT_SCALE=1.25`) — Copy to clipboard is pushed completely off the bottom of the left column.
- `after-large-text-hotkeys.png`: 1.25x larger text (`PUTGD_TEXT_SCALE=1.25`) — Screen capture sits on the left; Copy to clipboard, Upload, and Albums balance on the right.
