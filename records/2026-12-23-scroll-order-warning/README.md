# Scrolling capture: a warning when screens may be in the wrong order

Checks for [pull request 3334](https://github.com/putgd/put.gd-desktop/pull/3334), part of issue 2804. When a piece of a page appears again, one scroll step down can put the second screen above the first. The change leaves the picture as it is and adds a warning.

**Result:** accepted on this desktop. Every reversed capture carries the warning, no right capture does, and the pictures are the ones nightly saves.

## What ran where

- Desktop: `aurora-amd`, Aurora (Fedora 45), KDE Plasma on Wayland, 1920x1080 at 100%, 23 December 2026, 08:31 to 09:08 UTC.
- nightly: AppImage 26.1223.10101, SHA-256 `9f24e435f389ba3e321e986e5b076dec719ce1758c018fd8a77326197d1d40ac`.
- The change: CI AppImage 26.1223.10137-dev of `364a50e470053af0e7b74e5259dc83ebcad2b242`, SHA-256 `9a5a9587985ce1238a3c38b5caa4950f9d5228d65d900e1e31cf29a47a2cb0cc`, from [this CI run](https://github.com/putgd/put.gd-desktop/actions/runs/51287120802).

## Live captures

`live-captures.jsonl` has one line for each capture.

| Page | nightly | The change |
|---|---|---|
| `order.html?again&h=180`: the banner loads again further down, one wheel step | 6 of 6 reversed, nothing said | 5 of 5 reversed, all with the warning |
| `order.html?plain&h=180`: without the second banner | 5 of 5 right | 4 of 4 right, no warning |
| A real shop page of equal cards, one row every 616 to 653 px in an 855 px window, five jumps of more than half a window in each capture | 10 of 10 right | 10 of 10 right, no warning |
| Issue 2706, pinned header and footer, Chromium: rows that differ from the page | 10, 12, 10 | 9, 12, 10 |
| Issue 2706, Firefox | 18, 23, 33 | 25, 19, 24 |
| Issue 2822, Dolphin with numbered files | 3 of 3 lose the page and say so | 3 of 3 lose the page and say so, no new warning |

On the shop page, runs 1 to 5 use five equal jumps, and the check stays off after the first, because the tracker expects the same step again. Runs 11 to 15 change the jump every time, so every jump is checked. Page parts that stay in place while scrolling were hidden.

The saved pictures of the two builds are the same on `order.html` but for the window's rounded bottom corners, where the desktop behind shows through. On the shop page they are the same but for those corners and, in 3 of 10 pairs, a banner that the shop changes by itself. Its pictures are not kept here, because they show a real shop.

Some early runs don't count and are not in the file: in them, put.gd's own window or a message covered the page, which is a fault of the test script.

## Pictures

- `reversed-page-with-warning.png`, `reversed-history.png`, `reversed-cli-result.json`: the notice, History and the result of a reversed capture.
- `reversed-saved-change.png` and `reversed-saved-nightly.png`: what each build saved.
- `plain-page-no-warning.png`, `plain-history.png`, `plain-saved-change.png`: the same page without the second banner.

## Replays

- `repeating-pages.txt`, made by `rep.cpp`: 600 single steps of more than half a screen on made-up pages that repeat. 357 are placed right, and 41 of those get a false warning. This is the known false warning in the pull request.
- `replays-shop-page-video-and-4k.txt`: 1,741 right jumps on the saved shop page with no warning (`real.cpp`), 7,872 captures of the video simulation with no warning, and the times for 4K frames with the machine's load.
