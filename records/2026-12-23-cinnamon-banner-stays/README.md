# A put.gd warning stays on the screen on Cinnamon and holds back later notifications

- **Build:** published nightly 26.1223.10101, AppImage. **Host:** `m74`, the real desktop, Linux Mint 22.3, Cinnamon 6.6.9 on X11.
- **When:** 2026-12-23, about 08:44Z to 09:51Z (02:44 to 03:51 CST).

## put.gd's own banner, no test mouse attached (`nomouse1.txt`)

A capture of 2,500 px in Firefox, scrolled by the page itself. At its end put.gd showed "Scrolling capture stopped / Stopped at 2,500 px. The page continues below." (`putgd-banner.png`). It asks for 10 seconds. It was still there 60 seconds later, with put.gd's "Saved locally" and another program's notification waiting behind it (`putgd-banner-blocks.png`). One click closed it, and the others came and went by themselves.

In every line, the list is: state (2 = shown), number waiting, title of the shown banner, urgency (3 = critical in Cinnamon), mouse over it.

## The same without put.gd (`fresh.txt`, `pairs.txt`, `clicks2.txt`)

`notify-send -u critical -t 10000` also stays and holds back the next one; an ordinary notification goes away after about four seconds (`plain-shown.png`, `plain-gone.png`). In `/usr/share/cinnamon/js/ui/messageTray.js`, `_updateState` never lets a critical notification expire.

Clicks on a critical banner were sometimes ignored: it took one to three clicks (`pairs.txt`, `clicks2.txt`). The mouse was moved and clicked by `xdotool` there, so this may differ with a hand on a mouse.

## How it was found

During the scrolling tests of the same night, 63 notifications of put.gd waited behind the first such banner for almost an hour. `closed.txt` lists the 20 "Scrolling capture stopped" banners that were then closed through Cinnamon's own objects. `state-before.txt` and `clicks.txt` have Cinnamon's state before that. `final.png` is the desktop afterwards.
