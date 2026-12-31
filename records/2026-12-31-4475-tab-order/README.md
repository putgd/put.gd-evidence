# Tab order in Settings and Destinations, on Kubuntu and Mint (put.gd-desktop #4475)

Real key presses in desktop containers of the Kubernetes lab, with made-up destinations. Each text file is one walk: Tab (or Shift+Tab, in the files ending in `back`) pressed again and again, and after each press the control that has the keyboard, its name and its position in the window.

| Files | Desktop | put.gd |
| --- | --- | --- |
| `nightly-*.txt` | Kubuntu 26.04, Wayland | nightly 26.1231.12823 |
| `fix-*.txt` | Kubuntu 26.04, Wayland | a build of da5f58ec12 |
| `mint-*.txt` | Linux Mint, Cinnamon, X11, Qt 6.4.2 | 26.1231.12874-dev, CI's Ubuntu 24.04 package, built from the same files as 60b2f3b4a4 |

- Walks with the fix: S3 with its advanced settings, WebDAV, a custom uploader with rows, Uguu, seven Settings pages, an Error log entry and "Retry saving". Mint goes through the same controls in the same order as Kubuntu. Shift+Tab was tried for S3, the custom uploader and the Error log.
- Positions of controls further down a page are those after the page scrolled to them, so they repeat.
- On nightly, "Retry saving" (`nightly-retry.txt`) comes before the page, and the uploader's rows and the Error log's facts come after the page, right before the tabs.
- `orders.tsv` is from a test, not from a desktop: the Tab order of 28 pages in the build before #4292, in nightly and with the fix.

First opening in a debug build, all three versions in turn on one machine that other jobs were also using, median of five runs:

| | Before #4292 | Nightly | Fix |
| --- | --- | --- | --- |
| Settings | 502 ms | 34 ms | 29 ms |
| Destinations | 584 ms | 67 ms | 69 ms |
| The same calculation each time | 70 ms | 71 ms | 70 ms |
