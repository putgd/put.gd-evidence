# Scrolling capture damages text on Plasma X11 with compositing on

put.gd's own user guide (the Install page) in a full-screen Firefox at 1920×1080, captured as a scrolling capture of the
whole screen while the page was scrolled by hand with the mouse wheel. The desktop is a container with Kubuntu 26.04's
Plasma X11 session. KWin's compositing was on and drew in software.

- `stable-lost-line.png` and `stable-scraps.png`: one capture with the current stable, 26.1221.9027 (0dddb5d091ae). A line of text is gone and pieces of it stand under a heading further down. put.gd gave no warning.
- `nightly-doubled-heading.png`: a capture with nightly 26.1230.12573 (9d7878322638). put.gd warned that parts may be missing or repeated.
- `torn-frame.png`: the lower part of one raw frame as put.gd received it from X11 in another capture with the same nightly. The top is at one scroll position, the last rows at an earlier one.

The upper half of each comparison shows the same place in a capture made with compositing switched off, which matches the page there.
