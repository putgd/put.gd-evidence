# The last lines of a GTK 4 page on four desktops, before and after the fix for the glow

2026-12-22. Issues [#3047](https://github.com/putgd/put.gd-desktop/issues/3047) and [#2820](https://github.com/putgd/put.gd-desktop/issues/2820), pull requests [#3061](https://github.com/putgd/put.gd-desktop/pull/3061) and [#3048](https://github.com/putgd/put.gd-desktop/pull/3048).

Every capture ran in a throwaway virtual machine with the installed package. The map suite's check `scroll.text_views` opened a GTK 4 text view of 150 numbered lines, drew the region, and let auto-scroll run to the end of the page. After each capture the last screen of the saved picture was compared with a screenshot of the desktop, pixel by pixel, without the scroll bar.

| Desktop | Build | Captures | Rows unlike the screen |
| --- | --- | --- | --- |
| GNOME, Fedora | nightly | 2 | 49 in both |
| GNOME, Fedora | #3061 and #3048 | 3 | 0 |
| Cinnamon on X11, Linux Mint | nightly | 2 | 32 and 33 |
| Cinnamon on X11, Linux Mint | #3061 and #3048 | 3 | 0 |
| Hyprland, Omarchy | #3061 and #3048 | 10 | 0 |
| Budgie, Fedora | nightly | 2 | stops after 1,363 of 3,000 rows |
| Budgie, Fedora | #3061 and #3048 | 10 | 2 pixels in 2 rows, one shade off, more than 600 rows above the end |
| Budgie, Fedora, scrolled by hand | nightly | 2 | the same 2 pixels |
| Budgie, Fedora, scrolled by hand | #3061 and #3048 | 2 | the same 2 pixels |

The page is 3,000 px high, and 2,700 px on Linux Mint, where the font is lower. The earlier captures with nightly on Omarchy and with #3048 alone on Budgie are in [the first record](../2026-12-22-scroll-end-glow/README.md): 3 of 3 and 7 of 7 damaged.

In one of the ten on Omarchy the desktop stalled at the end of the page for longer than the check waits, and the check pressed Done. put.gd ended nine by itself.

Builds: nightly is 26.1222.9658. "#3061 and #3048" is a package build of commit `1f875823a6b709f76b5fa25b4debe8d460f50e70`, before nightly's #3093 was merged into the two branches.

After nightly was merged in and the review of that merge was done, Budgie and Omarchy ran once more with a package build of the final code: commit `88b276eb337373c49be2f690e389bf92fa7132c2`, which is `146420f74` of #3061 and `5a50957c3` of #3048 together.

| Desktop, final code | Captures | Rows unlike the screen |
| --- | --- | --- |
| Hyprland, Omarchy | 3 | 0 |
| Budgie, Fedora | 3 | the same 2 pixels as above |

put.gd found the end of the page by itself in all six. GNOME and Linux Mint were not repeated with the final code.

213 earlier recordings of desktops, 32,415 frames, were played through nightly's scroll tracker and the final one: no step and no pixel differs. 53 of them show GTK, Qt and web pages, most at 125% scale.

- `gnome-last-lines.png`, `linux-mint-last-lines.png` and `omarchy-last-lines.png`: the last lines of two saved pictures, nightly above and the change below. The red frame is where nightly's differs. Enlarged twice, nothing else changed.
- `results.txt`: the comparison of each capture.
- `compare.py.txt` and `pictures.py.txt`: the scripts for both.
