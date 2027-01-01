# Konsole at 200 %: the first digit is whole again

[#4665](https://github.com/putgd/put.gd-desktop/issues/4665). Scrolling captures with Auto-scroll of a made-up build log in Konsole with its tab bar, Kubuntu 26.04 (Plasma Wayland, 200 % scale), lab container.

`before-and-after-200.png`: lines 0215 to 0228 of two saved pictures. Left: an AppImage of 641b1694fb that also keeps its frames, where the left half of the first digit is missing. Right: an AppImage with the fix (93f92d4d46).

- 20 Auto-scroll captures with the fix, 10 with and 10 without the tab bar: no first digit is damaged, and all ten of each kind show the same lines.
- Six captures recorded in Konsole at 200 %, played back through the tracker: without the fix first digits are missing in two of them (4 and 40 lines), with it in none.
