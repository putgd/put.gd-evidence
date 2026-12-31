# Share album right after typing a title (#4502)

Kubuntu 26.04, KDE Plasma on Wayland, in a lab container on 2026-12-31. Real mouse and key input. Made-up pictures, and uploads only to the lab's own test server.

Each round opened an album with two pictures, typed a title, waited the time shown and clicked **Share album** once.

| Build | Shared with one click |
| --- | --- |
| Nightly 26.1231.12831 | 4 of 8. Every click 0.13 to 0.35 seconds after the last letter was lost |
| 26.1231.12876-dev+g7f92bc33edba, the package CI built for pull request 4514 | 8 of 8 |

- `before.png`: nightly, after a click 0.25 seconds after the last letter. The album is still "not shared yet".
- `after.png`: the pull request, after the same click. The album is shared and its link is copied.
- `clicks-before.txt` and `clicks-after.txt`: every round, in the order they ran.

Not tried by hand: a caption in place of the title, and other desktops.
