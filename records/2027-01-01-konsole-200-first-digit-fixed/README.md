# Konsole at 200 %: the first digit is whole again

[#4665](https://github.com/putgd/put.gd-desktop/issues/4665). Scrolling captures with Auto-scroll of a made-up build log in Konsole, Kubuntu 26.04 (Plasma Wayland, 200 % scale), lab container. Results are for an AppImage with the fix (249fbb1c12) unless another build is named.

- `before-and-after-200.png`: lines 0215 to 0228 of two saved pictures, the area of the text with the tab bar. Left: an AppImage of 641b1694fb that also keeps its frames, where the left half of the first digit is missing. Right: an earlier build of the fix (93f92d4d46).
- `before-and-after-whole-screen.png`: lines 0148 to 0165 with the whole screen selected. Left: put.gd 27.101.13251-nightly, where lines 0152 and 0153 have half a first digit. Right: with the fix.

Auto-scroll captures in which a first digit is damaged:

| What is selected | Nightly 27.101.13251 | With the fix |
| --- | --- | --- |
| The text, without the tab bar | not tried | 0 of 10 |
| The text and the tab bar | not tried | 0 of 10 |
| The whole window | 0 of 7 | 0 of 7 |
| The whole screen | 5 of 7 | 0 of 7 |

Ten captures recorded in Konsole at 200 % were played back through the tracker with the fix: no first digit is missing.

With the whole screen selected, a few letters still lose small pieces, with the fix as well as without it. That is [#4674](https://github.com/putgd/put.gd-desktop/issues/4674).
