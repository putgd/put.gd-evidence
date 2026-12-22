# The 816 items on a real desktop

The 24 published `redact-*` pages, whole and cut to 1920×1080, were uploaded one by one to a local S3 server from Linux Mint 22.3 (Cinnamon, X11) in a fresh virtual machine with two processors. The check before an upload had all five kinds on Warn, and each question was answered with **Redact and upload**. The picture on the server was compared with the page. An item counts as left when any pixel of its text survives.

Both runs used the map suite's check `albums.known_pages` at `c2c533faecfa9b392707aad0fc9c513fea165e03`.

| | Published 26.1222.9658 `.deb` (`9d59db7c1`) | This fix, `.deb` of `1478a3821` |
| --- | --- | --- |
| Tesseract, items left | 17 of 816 | 1 of 816 |
| PaddleOCR, items left | 0 of 816 | 0 of 816 |

The item left with the fix is an access key ID on `redact-LiberationSans-Regular.ttf-11-True`, at 2200×1400.

The check asked on every page. Both runs end as failed, because the check expects nothing to be left.

An earlier run on Mint had 14 of 816 left with the same published build. Tesseract reads these pages a little differently with two processors than with four. Without a desktop, the published build leaves 17 with two and 14 with four, and the fix leaves 1 and 4.
