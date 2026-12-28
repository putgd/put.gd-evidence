# Large scroll steps beside changing side panels

Issue: putgd/put.gd-desktop#3725.

These are unmodified core tracker canvas outputs, rendered in a disposable Kubernetes dev build container. They are synthetic test evidence, not desktop captures. BGRx canvas bytes were serialized losslessly to PNG inside the container. All content is invented prose glyphs and generated picture texture. No raw lab logs or desktop metadata are included.

Before: tracker implementation at baseline `298d3de0954a726d3c2ee51df117ec132c7ca8e7`, running the added regression fixture. After: implementation and fixture at `4781f72556d80da6ae9e06f61de9bbc4fee75a74` (tree `91d35a5c3b9ed94f428f9c8c6706cf059d5543f2`). The test inputs and serializer are identical on both sides.

- `before-left160.png` / `after-left160.png`: left slideshow, 160 px steps, 960 × 3920 output. Measured side scraps below the first viewport and before the final viewport: 7176 → 0 pixels. Main-text differences: 0 on both.
- `before-right180.png` / `after-right180.png`: right advert, 180 px steps, 960 × 4340 output. Same measured region: 39768 → 0 pixels. Main-text differences: 0 on both.

The complete images are shown without cropping. The fixture intentionally leaves the panel pinned even on the last frame; legacy final-screen caption remnants at the bottom are outside the measured region. The native browser fixture releases its panel before the footer and is verified separately. These images do not establish footer correctness or native desktop behavior.
