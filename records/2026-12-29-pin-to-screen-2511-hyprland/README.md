# Pin to screen on Hyprland

[Desktop change #4124](https://github.com/putgd/put.gd-desktop/pull/4124) · [Issue #2511](https://github.com/putgd/put.gd-desktop/issues/2511) · [Arch package build](https://github.com/putgd/put.gd-desktop/actions/runs/52436101323)

The disposable Omarchy desktop ran Hyprland on Wayland with Arch package 26.1229.12021-dev+gf91591b15a5d. Commit `f91591b15a5d7cbe74dd6a80aa87f0c6b9606aff` combined the product at `a38b43131417fcc72479237ccc75a0f977c5d5ca` with the packaging workflow from #4129.

The cropped screenshots `hyprland-dark.png` and `hyprland-light.png` show the Close, Copy and Opacity controls above the pinned synthetic timetable. In both themes the picture stayed visible over a maximized window. A full-screen window covered it until that window left full-screen mode.
