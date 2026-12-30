# Error log thumbnails past the first 64

[Issue #4307](https://github.com/putgd/put.gd-desktop/issues/4307), [pull request #4325](https://github.com/putgd/put.gd-desktop/pull/4325).

A local test server refused 91 uploads of generated pictures. Settings, Error log was then opened with the mouse: page 1 to its end, Older, page 2 to its end, Newer, down and up again. Both runs used a fresh Kubuntu Plasma Wayland container and the Ubuntu 26.04 package. The destination and every file are made up.

| Picture | Build | What it shows |
| --- | --- | --- |
| `before-page-2.png` | nightly 26.1230.12459 | Page 2, right after Older: no row has its picture |
| `after-page-2.png` | commit 97cb8d507084d7efd2ca741af4fd16c83c9860b7 | The same page with the fix: each row has its picture |
| `after-back-on-page-1.png` | commit 97cb8d507084d7efd2ca741af4fd16c83c9860b7 | Page 1 after going back and scrolling down and up |
