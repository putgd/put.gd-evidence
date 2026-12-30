# Colors of saved recordings in Firefox and Chrome, before and after #4291

Pull request [putgd/put.gd-desktop#4291](https://github.com/putgd/put.gd-desktop/pull/4291), issue [#4290](https://github.com/putgd/put.gd-desktop/issues/4290).

Kubuntu 26.04, Plasma Wayland, in a disposable container with an AMD Radeon 740M. put.gd recorded flat patches of red (255, 0, 0), green (0, 255, 0), blue (0, 0, 255), gray 128 and gray 40, and saved the recording as an H.264 MP4 with `h264_vaapi`. Each picture is a KWin screenshot of that MP4 playing full screen, made smaller without smoothing. The colors are made up for the test.

- Before: 26.1230.12459-nightly, commit `38e5c973426f61f91d28e3180ddcad5b730b85ac`.
- After: the package of pull request head `f46b2d4f4b365b06bc26ebb0b737ed04577d7cac` (26.1230.12478-dev).

| Picture | Red | Green | Blue |
| --- | --- | --- | --- |
| `before-firefox-1080p.png` | 255, 24, 0 | 0, 214, 0 | 0, 15, 255 |
| `after-firefox-1080p.png` | 254, 0, 0 | 1, 254, 0 | 0, 0, 255 |
| `before-chrome-640x360.png` | 248, 36, 0 | 63, 250, 0 | 26, 35, 255 |
| `after-chrome-640x360.png` | 255, 0, 0 | 1, 254, 0 | 0, 0, 255 |

Both grays are exact in all four. Firefox 162, Chrome 159 with its default hardware decoding.
