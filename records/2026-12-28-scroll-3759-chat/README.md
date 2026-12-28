# One chat snapshot beside a scrolling article

For putgd/put.gd-desktop#3759, a local synthetic article with a chat that adds a message every second. Each picture shows the rightmost 590 pixels of a saved 1620 × 3880 capture. The grey divider separates the first 900 rows from the last 900. The middle 2080 rows are omitted.

Both runs used Google Chrome 159.0.8154.112 with auto-scroll on a disposable Kubuntu 26.04 Plasma Wayland desktop at 1920 × 1080 and 100% scale, native DEB, KDE screencast and KWin fake input.

- Before, cbb2cc8b7e6776cc418895b3fdf23306ced6eec8 (26.1228.11914-dev+gcbb2cc8b7e67). The chat jumps from message 17 to 26. The input field is at the bottom of the picture. No warning appeared.
- After, c0624417bdcbb03820a38602da0658ca22a1361b (26.1228.11915-dev+gc0624417bdcb). The chat shows messages 2 through 21 and the input field together. The rest of the column is plain. The full article matched the reference in both runs.
