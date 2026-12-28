# Three list and document apps that lose the page at fractional display scales (#2708)

Scrolling captures on nightly 26.1228.11914 (cbb2cc8b7), 2026-12-28, in lab containers with a 1920×1080 screen: Fedora 45 GNOME Wayland (Shell 51.2, Files 51.2) and Fedora 45 Plasma Wayland (KWin 6.8.4, Dolphin 26.12.0, Okular). All files, names and text are made up.

- `files-lost.png`: GNOME Files list view, 167%, scrolled by hand. The saved picture beside the list as it stood when scrolling ended. put.gd warned.
- `files-wrong.png`: the same case in another run, with rows repeated and one name garbled, beside the same place in a correct capture. put.gd warned. This run used the same code plus a writer that saves the raw frames.
- `okular-lost.png`: a PDF in Okular, 150%, scrolled by hand. put.gd warned.
- `dolphin-lost.png`: Dolphin's Details view, 150%, scrolled by hand. put.gd warned.
