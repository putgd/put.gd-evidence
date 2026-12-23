# Auto-scroll on GNOME while the thread that moves the pointer is slow

Kept from the work on [#3338](https://github.com/putgd/put.gd-desktop/issues/3338), fixed by
[#3558](https://github.com/putgd/put.gd-desktop/pull/3558). All runs are from 2026-12-23, in throwaway Ubuntu 26.04 virtual machines with
GNOME on Wayland, 2 processors and a drawn test page.

## The slow-down script

`slow_pointer_thread.py` is a recipe for put.gd's surface driver. It finds Mutter's input thread in GNOME Shell, keeps it on one processor
at the lowest priority and runs busy loops beside it. The rest of the Shell stays quick. Ten auto-scroll captures run that way, and nobody
touches the mouse. The recipe fails when one of them pauses. It was cut out of a larger scratch file with only a new file name and
introduction, and hasn't been run again since.

## The tries

| Build | Captures that paused by themselves | Files |
| --- | --- | --- |
| nightly 26.1223.10367, `ubuntu26.04-x86_64.deb` | 9 of 10 | `tries/nightly-10367.json`, `tries/nightly-10367-scroll.log.gz` |
| CI package of commit `aba0bf9a3f5f738482595c2fcb97381f74dda069` | 0 of 10 | `tries/with-fix.json`, `tries/with-fix-scroll.log.gz` |

The second package has the change of #3558 together with #3442, #3446 and #3450. It was built from a throwaway branch that is deleted now.
In the second capture with nightly the state had already gone on from "paused" to "lost" when it was read; `pausedBy` still says "pointer".

## The run that ended with "Lost the page"

`lost-page/` is from the check `scroll.auto_midway` with the second package, on a busy host. Moving the mouse paused auto-scroll at
10:15:33.331 (`paused.png`), as it should. Then the check turned the wheel by hand. After the picture at t=175101 put.gd got none for 443 ms.
In the next one, at t=175544, the page had moved 690 px (`lost.png`). The captured area is 720 px tall, so only 30 px were in both pictures,
and put.gd said "Lost the page".

The check was a copy from before [#3457](https://github.com/putgd/put.gd-desktop/pull/3457). It didn't wait until the page was drawn before
it turned the wheel again, which is [#3353](https://github.com/putgd/put.gd-desktop/issues/3353). The same check then passed 3 of 3 times
with this package and 4 of 4 times with nightly, still without that wait. One more run of each couldn't be judged, because the test mouse
never reached the page, and one with the package because the host was short of memory.
