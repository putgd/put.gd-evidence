# Before/after large multi-monitor desktop capture (#4741 / PR #4742)

Issue: putgd/put.gd-desktop#4741
Pull request: putgd/put.gd-desktop#4742 (head `eb4bc4452609ab3de9ad5ee8bf5d9320aa2e750a`)
Baseline: nightly `27.102.13383` (`a2babd702ef007879ae0da44bcc14093d03f8462`)
Settings: default resource limits (`limits.pendingImageBytes = 64 MiB`, `limits.imagePixels = 100 MP`, `limits.imageBytes = 512 MiB`)

## Images

- `before-omarchy-error-log.png`: Omarchy Wayland (Hyprland headless outputs) on nightly `27.102.13383` (AppImage). `Capture desktop` on three 4K screens (`11520 × 2160`) fails immediately with `image_memory_limit` ("Memory for queued images is full...") with nothing else queued.
- `after-omarchy-3x4k.png`: Omarchy Wayland on `eb4bc44526` (`archlinux` package, CI run `53265772621`). Saved `11520 × 2160` PNG (`15,762,873` bytes) from three 4K screens in a row at 100% (downscaled to 1440 px wide for preview).
- `after-omarchy-1440-4k-1440.png`: Omarchy Wayland on `eb4bc44526` (`archlinux` package, CI run `53265772621`). Saved `8960 × 2160` PNG (`19,809,769` bytes) from 4K between two 1440p screens at 100% (downscaled to 1440 px wide for preview).
- `after-omarchy-history.png`: Omarchy Wayland on `eb4bc44526` showing History with both full-desktop captures (`15.03 MB` and `18.89 MB`) and single-monitor captures completed locally with no errors.
- `after-kde-9600x2160.png`: Fedora 45 KDE Plasma Wayland (KWin ScreenShot2) on `eb4bc44526` (`fedora45` RPM, CI run `53265775229`). Saved `9600 × 2160` PNG (`12,803,886` bytes) across `1920 × 1080` + two `3840 × 2160` virtual outputs where nightly `27.102.13383` (`fedora45` RPM) failed with `image_memory_limit` (downscaled to 1440 px wide for preview).
