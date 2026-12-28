# Scrolling by hand past an opening video

Issue putgd/put.gd-desktop#3674. These are unedited History PNGs from a synthetic video followed by 56 numbered entries in Firefox 162.0.2. Each capture used 11 independent wheel events in a fresh Kubernetes Kubuntu Plasma Wayland desktop at 1920×1080, scale 100%, with the Ubuntu 26.04 DEB and KDE screencast. The Qt renderer probe reported AMD Radeon 740M hardware rendering. Firefox rendering was not independently measured. This still-image test exercised no recording encoder.

- before.png is from cbb2cc8b7e6776cc418895b3fdf23306ced6eec8, build 26.1228.11914-dev+gcbb2cc8b7e67. The page reached the bottom but the capture stopped at 960×560.
- after.png is from ea1d8646a5af22e3ef79823b31043f7cbe2462f4, build 26.1228.11915-dev+gea1d8646a5af. The image is 960×2800. The video looks uneven near its bottom. All 2240 pixel rows beneath it matched the browser reference exactly. The result warned to check for missing sections.

The private opening3674 trial used harness ae192706afd875a145872f89ad2098f6c8677b27 before and 4b29fc1d2d0c4e3541ae4b0dc219414be88778ab after. Only the separate slideshow control's baseline revision changed. The trial also asked auto-scroll to recover. That part failed on both builds and kept just the first screen.
