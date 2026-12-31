# Small problems found while using nightly 26.1231.12831 by hand

For put.gd-desktop issue 4480. Build: 26.1231.12831-nightly from its GitHub release. Desktops: Omarchy (AppImage) and GNOME on X11 (.deb), in lab containers, driven with real mouse and keyboard input. All content is made up. Server addresses are painted out.

- `album-still-open.png`: Omarchy. Share album was clicked right after typing the title. Nothing happened and the album is still "not shared yet".
- `sftp-agents-keys.png`: Omarchy. An SFTP destination that signs in with a stored password says it connects "with the agent's keys".
- `shortener-wrong-key.png`: Omarchy. Testing a link shortener with a wrong key.
- `shortener-not-tested.png`: Omarchy. Left: the test passes. Right: the same shortener right after Save, listed as "Not tested".
- `new-s3-red-line.png`: Omarchy. A new S3 destination before anything is typed.
- `screenshot-with-dimming.png`: GNOME. The whole monitor captured while a region was being recorded.
- `save-to-box.png`: GNOME. The information box on "Save to the local archive" after a recording.
