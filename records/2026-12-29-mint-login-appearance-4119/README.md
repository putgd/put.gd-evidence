# Desktop appearance after a fresh Linux Mint login

[Issue #4119](https://github.com/putgd/put.gd-desktop/issues/4119) and [PR #4120](https://github.com/putgd/put.gd-desktop/pull/4120).

Both sessions ran Linux Mint 22.3 Cinnamon on X11 in fresh Kubernetes desktop containers with the light Mint-Y-Aqua desktop theme and Match the desktop enabled. The editor used the same synthetic solid-color image on both builds. The capture countdown was sampled before cancellation.

- `before-editor-dark.png` and `before-countdown-dark.png` show nightly 26.1228.11926 on Ubuntu 24.04 packaging, commit `eb17206518fbcc0549790f30efe5526450b1138a`. The editor header was RGB (24, 24, 27) and the countdown background was RGB (42, 42, 46).
- `after-editor-light.png` and `after-countdown-light.png` show 26.1229.11964-dev+g02492bb18401 on Ubuntu 24.04 packaging, commit `02492bb18401343be2c2df4b4d8853add7951d67`. The editor header was RGB (246, 246, 247) and the countdown background was RGB (238, 238, 239).
