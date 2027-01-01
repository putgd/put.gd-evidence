# AppImage update shows raw Qt NetworkError name when download fails

Captured on Linux Mint 22.3 (Cinnamon X11 container) with put.gd `v27.101.13227-nightly` (`459b37de52`) AppImage during a mid-download network drop test.

- `nightly-network-error-mint.png`: After cutting the network connection mid-download, Settings -> General -> Updates shows `"The update wasn't installed: Can't download the new version: ConnectionRefusedError"` with the raw Qt enum name instead of plain English.
