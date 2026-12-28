# A scrolling capture finished by hand ends where the page is (#3995, pull request #4081)

Kubuntu 26.04, Plasma Wayland, in a container desktop at 1920 x 1080 and 100%. The page is made up: numbered rows of 40 px with a colour pattern. In each run the page was scrolled down too far with the mouse wheel, scrolled back up, and the capture finished.

- **Before:** unmodified nightly. `before-screen-at-done.png` and `before-saved.png` are from `cbb2cc8b7`, `before-saved-header-and-footer.png` is from `4d45ebd89`.
- **After:** a build of `452c56f54f6eff91d99bb5df1e46e9edb7c9b9ff`, an earlier version of pull request #4081. The code that these cases use did not change after it. What changed later is only when auto-scroll's own step back up stops counting. Taking over from auto-scroll was run again on `8fd5b28b7303504a476da8b14f0906bdeb284ce7`, which has the app code of the final version.

| Picture | What it shows |
| --- | --- |
| `before-screen-at-done.png` | The screen just before Done. The region ends in row 28, the bar says 2,376 px. |
| `before-saved.png` | The saved picture, 2,376 px tall. It goes on to row 59. |
| `after-screen-at-done.png` | The same place with the fix. The bar says 1,134 px. |
| `after-saved.png` | The saved picture, 1,134 px tall. It ends in row 28, where the region ended. |
| `before-saved-header-and-footer.png` | The same steps on a page with a fixed header and footer: 2,376 px. |
| `after-saved-header-and-footer.png` | With the fix: 1,134 px, the footer once at the new end. |

Heights with the fix, each equal to the height the bar showed before the end:

| Case | Nightly | With the fix |
| --- | --- | --- |
| Too far, back up | 2,376 | 1,134 |
| Back up, then down again | 2,997 | 2,997 |
| Finished above the start | 2,169 | 2,169 |
| All the way back to the start | 2,376 | 2,376 |
| One wheel notch (207 px) below the start | 1,962 | 927 |
| Up, too far down, back | 2,583 | 1,548 |
| Fixed header and footer | 2,376 | 1,134 |
| Taken over from auto-scroll, scrolled back | 2,583 | 1,341 |
