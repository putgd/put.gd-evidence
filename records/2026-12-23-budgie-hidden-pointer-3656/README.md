# Budgie hidden-pointer notification (#3656 / PR #3660)

Verified in a fresh two-monitor Fedora 45 Budgie Wayland guest (`budgie-wayland`, two 1280×800 virtual monitors) using the exact PR #3660 AppImage build (`26.1223.10922-dev+gd3d37a4640d6`, commit `d3d37a4640d6679f7b232565637728479d1ba1c7`).

## Steps and result

1. Opened a fullscreen window hiding the mouse pointer on monitor 2 (`Virtual-2`), moved the pointer onto monitor 2, and invoked **Capture monitor** (`monitor`).
2. `CursorOutputProbe` returned `capture_target` (`no output reported the cursor`), and Budgie displayed the notification popup on monitor 1 (`Virtual-1`) with the **Save diagnostics for this capture** button.
3. The full body text renders in two lines without truncation:

   > Move the mouse to show the pointer and
   > try again, or use Capture region.

## Screenshot

- `budgie-hidden-pointer-notification.png` — Monitor 1 (`Virtual-1`) showing the complete notification popup.
