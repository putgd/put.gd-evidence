# Three scrolling capture fixes on a slowed Omarchy desktop, next to nightly

For [putgd/put.gd-desktop#3074](https://github.com/putgd/put.gd-desktop/pull/3074), [#3092](https://github.com/putgd/put.gd-desktop/pull/3092) and [#3093](https://github.com/putgd/put.gd-desktop/pull/3093).

Auto-scroll captures of a test page with 40 px rows, each with its own number and pattern, in Chromium on Omarchy (Hyprland, 1920x1080, 100%). The virtual machine had two processors and four busy loops next to the capture, so put.gd got only 3 to 6 frames a second. Both builds are AppImages and took turns:

- nightly 26.1222.9760, `5719eed23`
- the three fixes together, `6fe214ff6` (nightly `3c0fe347b` with #3093, which contains the other two)

| | Nightly | The three fixes |
| --- | --- | --- |
| Captures that finished | 10 | 10 |
| Complete, every row right | 9 | 10 |
| Wrong rows and a part missing, without a warning | 1 | 0 |
| Auto-scroll gave the wheel back, nothing saved | 3 | 2 |

`results.json` has all 25 attempts. `pixels` is a checksum of the saved picture's pixels; all 19 complete ones are equal.

- `nightly-4.png` is nightly's wrong capture: rows 93 to 96 are missing, and rows 84 to 92 are damaged.
- `fixes-4.png` is the capture right after it, with the three fixes.

In the five attempts without a picture, put.gd stopped scrolling and said so on its bar. Four times the desktop didn't say within 250 ms where the pointer was (`pointer_unavailable`). Once it had sent eight wheel steps without following any movement (`no_movement`, [#2820](https://github.com/putgd/put.gd-desktop/issues/2820)).
