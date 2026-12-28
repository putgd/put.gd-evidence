# Firefox scrolling capture stops as a picture loads

[The saved nightly image](short.png) stops at row 2,070 of a 3,600-row synthetic page. The browser reached the bottom. The last sample on the page is number 89. The capture cuts through number 51.

A single disposable Kubuntu 26.04 Plasma Wayland desktop ran Firefox 162.0.2 at 1920 × 1080 and 100% scale with KDE screencast. The private harness ddd982a0fadca34eb3fffca5025420502cbf4b97 ran scroll_pane.paired3944. It used a fresh page and restarted put.gd for each sample, checked both binaries against the selected package, and alternated the order within ten pairs. The test mouse sent 16 wheel events per sample. Both losses had a truncation warning.

| DEB | Lost | Sample | Saved rows | Placed | Skipped |
| --- | --- | --- | --- | --- | --- |
| 26.1228.11914-dev+gcbb2cc8b7e67 | 1 of 10 | 5 | 2,070 | 79 | 149 |
| 26.1228.11916-dev+gfed62ba9d1c4 | 1 of 10 | 7 | 2,069 | 79 | 148 |

The test captured the 1920 × 892 pane. The 1360 × 480 picture replaces a grey placeholder at page position (280, 1480) when its top reaches 265 px from the pane's top. Capture lost track after placing the page at 1,178 px and 1,177 px respectively. The next frame was ambiguous in both cases, then a candidate failed the recovery check. Replaying each lossless input sequence through trackers from cbb2cc8b7e6776cc418895b3fdf23306ced6eec8 and fed62ba9d1c433d40fa0e70130dae614fadf8a8e in the lab reproduced both heights, skip counts and first three rejection reasons exactly. All 260 and 258 input frames were accounted for. Raw streams remain private.
