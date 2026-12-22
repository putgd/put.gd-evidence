# Quick redact leaves the outer dash ends of a private key's marker line

The published redaction pages (made-up text only) went through Quick redact in the real editor on Fedora, GNOME Wayland, with the published nightly v26.1222.9658-nightly AppImage (commit 9d59db7c1). All five kinds were on and the default text engine was used.

434 of 439 private items were covered completely. The other five are BEGIN or END marker lines of a made-up private key. The black bar starts or ends inside the row of dashes, so one to six pixel columns of the outer dashes stay visible. No letter can be read.

`dash-ends-default-engine.png` shows the original above and the saved picture below for each of the five, enlarged four times. The red outlines and the captions were added.

Two runs gave the same five items. The check is `text.redact_known`, code f4c7adbba.
