# Testing a link shortener (#4499, #4501)

Kubuntu 26.04, KDE Plasma on Wayland, in a lab container on 2026-12-31, with real mouse and key input. The app is the package CI built for pull request 4515 at f5408c8efb; only tests changed after that. The shortener is a small made-up Shlink server on the same desktop. Its address is covered.

- `after-wrong-key.png`: **Test connection** with a wrong key. The message names the key.
- `after-saved.png`: a new shortener with the right key was tested, renamed from "Demo links" to "Team links", then saved. The list says "Connected".

The pictures from before the change are in [the record of the hand test](../2026-12-31-hand-try-12831-small-problems): `shortener-wrong-key.png` and `shortener-not-tested.png`. They were taken on another desktop.

Not tried by hand: other shortener services, a real Shlink server, and other desktops.
