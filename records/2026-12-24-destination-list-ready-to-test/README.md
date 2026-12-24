# The destination list says "Ready to test" for destinations without credentials

Two pictures of put.gd's Destinations page, taken on 2026-12-24 by the surface check `destinations.remove_question` on a real Aurora desktop (KDE Plasma, Wayland). Build: put.gd 26.1224.11411-nightly, AppImage, in a private profile with three made-up S3 destinations. None of the three has credentials. Run `20261224T153541Z-aurora-kde-wayland-5b4d`.

- `ready-to-test.png`: the page has just been opened. The selected destination says "Needs credentials"; the other two say "Ready to test".
- `after-one-click.png`: the second destination has been selected once, and now says "Needs credentials" too. The third still says "Ready to test".
