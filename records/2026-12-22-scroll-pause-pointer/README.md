# Auto-scroll: the pause sign, pages that redraw once per step, and false pauses at the start

Desktop counts for three fixes to scrolling capture's auto-scroll, 2026-12-22. The new build is put.gd 26.1222.9563-dev at commit `0540d6b91`, with all three. The old builds are 26.1222.9554-nightly on Mint and Kubuntu, and 26.1221.9027 on Omarchy and Budgie. All of them have the same scroll tracker.

After these runs the fix for issue 2820 was taken out of pull request 3011 into its own, 3048. The code of the other two is the same in both heads. The head without it, `5b75e5027`, was run once more on two slow cores: 5 of 5 starts were good (`omarchy-slowed/pr-head-two-slow-cores.jsonl`).

## The pause sign (issue 2937)

A mouse device moves to the pause sign on the bar and clicks it. The movement has already paused auto-scroll by then. A restart is a page that goes on scrolling after the click.

| Desktop | Old build restarted | New build restarted | New build, starting on purpose worked |
| --- | --- | --- | --- |
| Linux Mint, Cinnamon X11 | 5 of 5 | 0 of 10 | 20 of 20 |
| Kubuntu, Plasma Wayland | 5 of 5 | 0 of 10 | 20 of 20 |

- Starting on purpose was tried twice in each trial: a second click after the sign had changed, and a click after a pause by hand.
- `mint/` and `kubuntu/` hold one line for each trial. `first-*` is the first trial on that desktop. The first trial with the new build is not in the count of ten.
- `kubuntu/new-mouse-missed-once.jsonl` is an earlier count of ten. In one trial the test's mouse missed the button, so it did not test the click. Nothing restarted in the other nine. The test was corrected and all ten were repeated.
- `mint/pause-sign-before-after.png` shows the bar just before and after the click.

## Pages that redraw once per wheel step (issue 2820)

A GTK ruler page of 4,000 px on Omarchy (Hyprland), 1920×1080 at 100% scale, old and new build in turn, 12 runs each (`omarchy/ruler.jsonl`).

- Old: 7 of 12 stopped early with `no_movement`. The other five took 35 to 68 s.
- New: 0 of 12 stopped early. They took 14 to 20 s. All 12 pictures are 4,000 px tall and pixel for pixel the same as the page, so the mouse pointer is in none of them.
- A page that does not scroll still ends with `no_movement`, 4 of 4 with both builds: after 6.6 to 6.7 s with the old one and 7.1 to 7.3 s with the new one (`omarchy/page-that-does-not-scroll.jsonl`).

On Budgie (Fedora 45), the map check `scroll.text_views` captures a GTK and a Qt text view of 1,500 lines, each wide and narrow. The old build stopped early in 8 of 8 (counted earlier, see issue 2820). The new one stopped in 0 of 8 and always reached the end of the page (`budgie/text-views-second-run.log` has the second run). The four Qt pictures are right. The four GTK pictures have their last two lines damaged: that is issue 3047, with its own record, `2026-12-22-scroll-end-glow`.

## False pauses before the first wheel step (issue 2826)

Starts from the command line on Omarchy. A start counts as good when auto-scroll reaches its third wheel step. At normal speed neither build paused on our machine. With the whole virtual machine held on slow processor cores, the old build paused at the pointer's old place (`omarchy-slowed/`).

| The virtual machine runs on | Old build paused falsely | New build paused falsely |
| --- | --- | --- |
| two slow cores | 4 of 6 | 0 of 15 (10, and 5 with the head without 2820) |
| one slow core | 7 of 10 | 0 of 10 |
| one fast core | 0 of 6 | 0 of 10 |

- On one slow core, 2 of the 10 new starts paused with `pointer_unavailable`. That is an older safety pause: the desktop did not say within 250 ms where the pointer was.
- A mouse moved by hand still pauses the new build: 10 of 10 at normal speed. On slow cores it was 23 of 25: 14 of 15 on two (10 of 10, then 4 of 5 with the head without 2820) and 9 of 10 on one. In both misses the hand had started 0.15 or 0.3 s after the start and was still again after 0.5 or 0.66 s. `hand-not-seen.log` is the full log of the one on one slow core: put.gd sent its first motion after 0.77 s, and the desktop had reported none of the hand's movement by then. For the other one only the result line was kept, so the same cause is likely but not shown.
