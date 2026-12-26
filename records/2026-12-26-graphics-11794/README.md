# Graphics checks on Linux desktops, 26 December 2026

Each of the 38 desktop and card combinations ran once. 20 passed. 7 passed both workflows but failed the hardware gate with a software Qt probe. 4 passed both workflows but used software H.264 where hardware encoding was required. 5 were blocked and 2 had a workflow failure.

Each job requested [26.1225.11794-nightly](https://github.com/putgd/put.gd-desktop/commit/8dd91cc1a5889030fa2eb70e3f60c8d0f8a58033) with [the test harness](https://github.com/putgd/test-harness/commit/ab808a804c6cb703492395b78e1c56c01d9d48e8) and [controller](https://github.com/putgd/lab/commit/22db3f8fbfa2c382fab6e18649bac79f5e8529f7). The workflows draw a pen stroke and record, edit and upload a synthetic clip to a local server.

52 recipe receipts confirmed the clean build at the linked commit.

11 rows use archived graphics extracts paired with launch logs. Extracts lack a run ID, observed build and screenshots. Where a hardware gate stopped collection, only package logs identify the version.

The probe uses a separate Qt context in the native session. One value covers both probes. The recorder reports the live encoder while writing frames. Counts must be positive. VA-API requires a matching device. Stock Fedora expects software H.264. Unknown means missing or insufficient matching evidence.

| Desktop profile | Requested card | Native Qt GL probe (pen / recording) | Live capture encoder | Pen / recording | Graphics result |
|---|---|---|---|---|---|
| fedora45-gnome-wayland | Intel UHD 770 | Intel | software (openh264enc) | pass / pass | pass |
| fedora45-gnome-wayland | AMD Radeon 740M | AMD | software (openh264enc) | pass / pass | pass |
| fedora-gnome-wayland | Intel UHD 770 | Intel | software (openh264enc) | pass / pass | pass |
| fedora-gnome-wayland | AMD Radeon 740M | AMD | software (openh264enc) | pass / pass | pass |
| fedora45-kde-wayland | Intel UHD 770 | Intel | software (openh264enc) | pass / pass | pass |
| fedora45-kde-wayland | AMD Radeon 740M | AMD | software (openh264enc) | pass / pass | pass |
| ubuntu-gnome-wayland | Intel HD 530 | Intel | VA-API (vah264lpenc) | pass / pass | pass |
| ubuntu-gnome-wayland | AMD Radeon 740M | AMD | VA-API (vah264enc) | pass / pass | pass |
| ubuntu-gnome-x11 | Intel UHD 770 | software (llvmpipe) | VA-API (vah264lpenc) | pass / pass | software Qt probe / hardware gate failed |
| ubuntu-gnome-x11 | AMD Radeon 740M | software (llvmpipe) | VA-API (vah264enc) | pass / pass | software Qt probe / hardware gate failed |
| kubuntu-kde-wayland | Intel UHD 770 | Intel | VA-API (vah264lpenc) | pass / pass | pass |
| kubuntu-kde-wayland | AMD Radeon 740M | AMD | VA-API (vah264enc) | pass / pass | pass |
| kubuntu-kde-x11 | Intel UHD 770 | software (llvmpipe) | VA-API (vah264lpenc) | pass / pass | software Qt probe / hardware gate failed |
| kubuntu-kde-x11 | AMD Radeon 740M | software (llvmpipe) | VA-API (vah264enc) | pass / pass | software Qt probe / hardware gate failed |
| mint-cinnamon-x11 | Intel HD 530 | software (llvmpipe) | VA-API (vah264lpenc) | pass / pass | software Qt probe / hardware gate failed |
| mint-cinnamon-x11 | AMD Radeon 740M | unknown | unknown | blocked / blocked | blocked |
| aurora-kde-wayland | Intel UHD 770 | Intel | VA-API (vah264lpenc) | pass / pass | pass |
| aurora-kde-wayland | AMD Radeon 740M | AMD | VA-API (vah264enc) | pass / pass | pass |
| omarchy-hyprland-wayland | Intel UHD 770 | Intel | VA-API (vah264lpenc) | pass / pass | pass |
| omarchy-hyprland-wayland | AMD Radeon 740M | AMD | VA-API (vah264enc) | pass / pass | pass |
| debian-kde-wayland | Intel UHD 770 | Intel | VA-API (vah264lpenc) | blocked / pass | blocked |
| debian-kde-wayland | AMD Radeon 740M | AMD | VA-API (vah264enc) | blocked / pass | blocked |
| neon-kde-wayland | Intel HD 530 | Intel | VA-API (vah264lpenc) | pass / pass | pass |
| neon-kde-wayland | AMD Radeon 740M | AMD | VA-API (vah264enc) | pass / pass | pass |
| neon-unstable-kde-wayland | Intel UHD 770 | Intel | VA-API (vah264lpenc) | fail / pass | pen failed |
| neon-unstable-kde-wayland | AMD Radeon 740M | AMD | VA-API (vah264enc) | fail / pass | pen failed |
| fedora-budgie-wayland | Intel UHD 770 | Intel | software (openh264enc) | pass / pass | pass |
| fedora-budgie-wayland | AMD Radeon 740M | AMD | software (openh264enc) | pass / pass | pass |
| fedora44-budgie-wayland | Intel UHD 770 | Intel | software (openh264enc) | blocked / pass | blocked |
| fedora44-budgie-wayland | AMD Radeon 740M | AMD | software (openh264enc) | blocked / pass | blocked |
| ubuntu-budgie-wayland | Intel HD 530 | Intel | VA-API (vah264lpenc) | pass / pass | pass |
| ubuntu-budgie-wayland | AMD Radeon 740M | AMD | VA-API (vah264enc) | pass / pass | pass |
| ubuntu-budgie-x11 | Intel UHD 770 | software (llvmpipe) | VA-API (vah264lpenc) | pass / pass | software Qt probe / hardware gate failed |
| ubuntu-budgie-x11 | AMD Radeon 740M | software (llvmpipe) | VA-API (vah264enc) | pass / pass | software Qt probe / hardware gate failed |
| nixos-kde-wayland | Intel UHD 770 | Intel | software (x264enc) | pass / pass | software H.264 / hardware encoder gate failed |
| nixos-kde-wayland | AMD Radeon 740M | AMD | software (x264enc) | pass / pass | software H.264 / hardware encoder gate failed |
| nixos-hyprland-wayland | Intel UHD 770 | Intel | software (x264enc) | pass / pass | software H.264 / hardware encoder gate failed |
| nixos-hyprland-wayland | AMD Radeon 740M | AMD | software (x264enc) | pass / pass | software H.264 / hardware encoder gate failed |
