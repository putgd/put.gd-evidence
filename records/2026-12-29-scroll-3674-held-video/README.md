# Auto-scroll past a video whose picture partly holds still

Part of putgd/put.gd-desktop#3674, pull request #4131.

[Before](before.png), first revision `585a6ae32c3faa8e8296c83616c80510650de1f2`, stops with a warning and saves only the 960 × 560 opening screen. It advances to 414 pixels of page scroll, then loses its evidence when some video rows hold still.

[After on AMD](after-amd.png) and [after on Intel](after-intel.png) are from approved head `33674108b8221a306900b9467512c259788fdaaf`. All three captures per GPU saved 960 × 2,800. Each of the 2,240 article rows matched the rendered browser reference pixel for pixel. All six joined once and warned about missing sections. The moving video itself has no single reference picture.

The DEB ran in disposable Kubuntu 26.04 Plasma Wayland containers with KDE screencast and KWin fake input. Firefox was 162.0.2. The verified renderers were AMD Radeon 740M and Mesa Intel HD Graphics 530. This is scrolling capture, so no video encoder was involved. Hardware outside those two GPUs was not tested.

The private harness was `fe26ad3a19ec9a1bef851a60585d8622028c7f91`, recipes `scroll_pane.auto_fox1`, `scroll_pane.auto_fox2`, `scroll_pane.auto_fox3`. Only synthetic video and article pixels are shown.

The new ten-frame 192 × 280 regression takes 0.28 seconds in the focused development CTest. A standalone GCC AddressSanitizer and UndefinedBehaviorSanitizer build took 0.326 seconds, with no diagnostics.
