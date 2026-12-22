# Quick redact on a picture of a whole desktop

What was tested: Quick redact, All of these, in the image editor, on a capture of a 1920x1080 desktop with Firefox, a terminal and a text editor.

- Build: 26.1222.9395 (`8e84091b328a76efe9a3d12876bed54a5269509b`), the published Ubuntu 24.04 .deb, checked against the release's SHA256SUMS. Default text engine.
- Desktop: Linux Mint 22.3, Cinnamon on X11, a physical lab machine.
- Date: 2026-12-22 (UTC).

put.gd added 93 marks in 2.8 seconds and said so.

- `missed-address.png`: one address in an inbox list stayed readable. The engine read it without its last dot, three times out of three.
- `log-lines.png`: the status code and size at the end of web server log lines were covered as phone numbers.

All names, addresses and numbers are made up.
