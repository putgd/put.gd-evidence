# Quick redact on a second picture of a whole desktop

What was tested: Quick redact, All of these, in the image editor, on a fresh capture of a 1920x1080 desktop with Firefox, a terminal and a text editor.

- Build: 26.1222.9395 (`8e84091b328a76efe9a3d12876bed54a5269509b`), the published Ubuntu 24.04 .deb, checked against the release's SHA256SUMS. Default text engine.
- Desktop: Linux Mint 22.3, Cinnamon on X11, a physical lab machine.
- Date: 2026-12-22 (UTC).

put.gd added 90 marks and said so. Four private values stayed readable.

- `missed-password.png`: the password of a Wi-Fi network in a settings file. The engine read its label as `wifi_pasSword`.
- `missed-addresses.png`: three addresses of an inbox list. The engine read all three without their last dot.

All names, addresses, numbers and passwords are made up.
