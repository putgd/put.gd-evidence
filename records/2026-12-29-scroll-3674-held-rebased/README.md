# Auto-scroll past a partly held video after the nightly rebase

Part of putgd/put.gd-desktop#3674, pull request #4131.

The final DEB is `70be5376341e01be2fb95f0bc33705e32e371bdc`, rebased on nightly `dc4caab49704e7af69d9915263371089beba6122`. The only conflict was CMake's test list. Both the video and sideways groups were retained. Neon approved the exact commit.

[Before](before.png) is the 960 × 560 early stop with a warning from first revision `585a6ae32c3faa8e8296c83616c80510650de1f2`. [After on AMD](after-amd.png) and [after on Intel](after-intel.png) use the rebased commit. Each saved 960 × 2,800 and matched every pixel of the 2,240 article rows. Each joined once and warned about missing sections. The moving video itself has no single reference frame.

The app ran in disposable Kubuntu 26.04 Plasma Wayland containers, Firefox 162.0.2, KDE screencast and KWin fake input. The verified renderers were AMD Radeon 740M and Mesa Intel HD Graphics 530. There was no encoding step. Other hardware was untested.

The private harness was `fe26ad3a19ec9a1bef851a60585d8622028c7f91`, recipe `scroll_pane.auto_fox1`. Only synthetic content is shown. Three captures per GPU also passed before the rebase, as did #2706 and three #4092 captures.

The rebased compact ten-frame 192 × 280 development test passed in 0.03 seconds with no skips. The identical test before the rebase took 0.326 seconds in a standalone GCC AddressSanitizer and UndefinedBehaviorSanitizer build, with no diagnostics.

One preceding Intel attempt was blocked by duplicate recorder geometry and produced no capture result. The replacement used a fresh container.
