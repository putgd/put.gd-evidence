# Quick redact on ordinary windows

What was tested: Quick redact, All of these, in the image editor, on fresh captures of a 1920x1080 desktop with one ordinary window each: a mail list in Firefox, a terminal, a text editor.

- Build: 26.1222.9395 (`8e84091b328a76efe9a3d12876bed54a5269509b`), the published Ubuntu 24.04 .deb, checked against the release's SHA256SUMS. Default text engine.
- Desktop: Linux Mint 22.3, Cinnamon on X11, a physical lab machine.
- Date: 2026-12-22 (UTC).

The private values and their places were written down before each run and compared with the saved picture.

- `api-token.png`: the terminal picture, 15 of 16 private values covered. The value of `API_TOKEN` stayed readable. The engine read its label as `T0KEN`, with a zero.
- `mail-times.png`: the mail list, 23 of 23 private values covered. Four plain times got an "email" mark too.

All names, addresses, numbers, tokens and passwords are made up.
