# Tray menu icons on X11, before and after

For putgd/put.gd-desktop#4452 and its fix, putgd/put.gd-desktop#4453. Each picture has the same open tray menu twice: before on the left, after on the right.

- Before: nightly 26.1231.12790, commit 9a4f222d462622e8b9663e481cfd22f1fed8c229.
- After: the branch at bd630972a7539ce76f4a277110e708dbce83079c, DEB packages built by GitHub.
- Desktops: lab containers on 2026-12-31. Kubuntu 26.04 with Plasma, Ubuntu 24.04 with GNOME and Ubuntu 24.04 with Budgie, all with an X11 session.
- In each run the desktop was changed from light to dark while put.gd went on running.
- The destination is made up and has no album pages, so "Make an album" and "Album from images…" are off.

The red squares in Ubuntu's menu are icons that the lab's desktop image lacks. They have nothing to do with put.gd.
