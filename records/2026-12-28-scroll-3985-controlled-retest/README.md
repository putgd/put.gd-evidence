# Scrolling capture #3985: controlled retest

Issue: https://github.com/putgd/put.gd-desktop/issues/3985

App: `4d45ebd893d8adc1f4d9e0984095861f5327d549`, native DEB
`26.1228.11908-dev+g4d45ebd893d8`. Desktop: disposable Kubernetes Kubuntu
26.04 Plasma Wayland, Breeze Dark, 100% scale (DPR 1). Browser: native
Mozilla Firefox 162.0.2. Frames: kde-screencast. Hardware rendering was not
assessed; video encoding is not applicable to this PNG capture.

`native-wheel-exact-edge.png` is an actual saved 956 by 3922 pixel capture
of synthetic row labels, a colored picture, and five genuine page rules.
The hand-drawn selection ends on a dark bottom window-frame row.

Three captures at that edge and three 4 pixels farther down all saved their
full expected height. The six artifacts had no repeated margin lines or
line through the picture at the first-screen boundary; all 30 genuine-rule
checks succeeded. Their sessions placed 992 frames with zero skips and
reported no lost tracking or truncation.

Separate scripted-canvas runs 4 and 15 pixels beyond the frame saved only
the first screen and visibly warned that tracking was lost. The 4-pixel
failure did not recur with real Firefox wheel scrolling.

The final harness stopped on an invalid History inspection request after
saving all six wheel captures. The overall recipe is therefore not a pass.
The original Aurora build and Tom's Hardware page remain untested here.
No app change or PR was made; the issue stays open.
